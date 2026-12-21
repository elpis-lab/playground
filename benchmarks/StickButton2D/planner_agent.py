"""Observation-only contact planning with a suction-held stick."""
from collections import deque
import numpy as np
from benchmarks.ClutteredRetrieval2D.planner_agent.geometry import World as BaseWorld, rotation, wrap, difference
from benchmarks.ClutteredRetrieval2D.planner_agent.motion import plan, cost


class World(BaseWorld):
    def __init__(self, state, held=None, grasp=None):
        stick = next(o for o in state if o.name == 'stick')
        half = np.array([state.get(stick, 'width'), state.get(stick, 'height')]) / 2
        angle = state.get(stick, 'theta')
        center = np.array([state.get(stick, 'x'), state.get(stick, 'y')]) + rotation(angle) @ half
        super().__init__(state, held, grasp, bounds=(3.5, 2.5), rectangles={'stick': (center, angle, half)})

    def connected(self, a, b):
        return True  # The circular base's free space is a single rectangular strip.

    def collision(self, q, margin=.0002):
        if (q[3] < self.radius - 1e-6 or q[3] > self.arm_max + 1e-6
                or np.any(q[:2] < self.radius + margin)
                or q[0] > 3.5 - self.radius - margin
                or q[1] > 1.25 - self.radius - margin):
            return True
        heading = rotation(q[2])[:, 0]
        boxes = [(q[:2] + heading*q[3], q[2], self.gripper/2),
                 (q[:2] + heading*q[3]/2, q[2], np.array([q[3]/2, self.gripper[0]/4]))]
        for center, angle, half in boxes:
            if not self.box_in_room(center, angle, half, margin):
                return True
            if not self.held and np.any(self.box_hits(center, angle, half, margin)):
                return True
        if self.held and not self.box_in_room(*self.carried_box(q), margin=margin):
            return True
        return False


class Agent:
    benchmark_env_id = "kinder/StickButton2D-b3-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.limits = np.array(action_space.high[:4], dtype=float)*.999
        self.queue = deque()
        self.expected = None

    def route(self, world, goals):
        goals.sort(key=lambda q: cost(world.q, q, self.limits))
        for goal in goals[:40]:
            path = plan(world, world.q, goal, self.limits, self.rng, iterations=400, smooth=35)
            if path is not None:
                return path[1:] or [goal]
        return None

    def grasp(self, world):
        center, angle, half = world.rectangles['stick']
        candidates = []
        for side in range(4):
            face = angle+side*np.pi/2
            normal, lateral = rotation(face).T
            depth, width = half[side%2], half[1-side%2]
            for shift in np.linspace(-.95*width, .95*width, 9):
                for tilt in (0, -.35, .35):
                    theta = wrap(face+tilt)
                    gap = 1.2*world.gripper[0]*np.cos(tilt)+world.gripper[1]/2*abs(np.sin(tilt))
                    for arm in (world.arm_max, world.radius):
                        base = center-normal*(depth+gap)+lateral*shift-rotation(theta)[:,0]*arm
                        q = np.array([*base, theta, arm])
                        if not world.collision(q) and world.suction_names(q)=={'stick'}:
                            candidates.append(q)
        buttons = [o for o in world.state if o.name.startswith('button')
                   and world.state.get(o, 'color_g') < .5]
        reachable = []
        for q in candidates:
            carrying = World(world.state, held='stick', grasp=q)
            if all(self.button_goals(carrying, button) for button in buttons):
                reachable.append(q)
        path = self.route(world, reachable or candidates)
        if path:
            return [(q, 0.) for q in path[:-1]]+[(path[-1], 1.)]
        return None

    def button_goals(self, world, button):
        goals = []
        p = np.array([world.state.get(button, f) for f in ('x','y')])
        if not world.held:
            for theta in (world.q[2], 0, np.pi/2, np.pi, -np.pi/2):
                for arm in (world.radius, world.arm_max):
                    base = np.clip(p, [world.radius+.002]*2, [3.5-world.radius-.002, 1.25-world.radius-.002])
                    q = np.array([*base, theta, arm])
                    if np.linalg.norm(base-p) < world.radius+.04 and not world.collision(q):
                        goals.append(q)
        else:
            offset, relative_angle, half = world.relative
            for angle in (0, -.2, .2, -.5, .5):
                theta = wrap(angle-relative_angle)
                for along in np.linspace(-half[1]+.01, half[1]-.01, 15):
                    center = p-rotation(angle)@np.array([0., along])
                    for arm in (world.arm_max, world.radius):
                        base = center-rotation(theta)@(offset+np.array([arm+world.gripper[0]/2, 0]))
                        q = np.array([*base, theta, arm])
                        if not world.collision(q):
                            goals.append(q)
        return goals

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        robot = next(o for o in state if o.name=='robot')
        world = World(state)
        vacuum_on = state.get(robot, 'vacuum') > .5
        held = vacuum_on and world.suction_names(world.q) == {'stick'}
        if held:
            world = World(state, held='stick')
        elif vacuum_on:
            self.queue.clear()
            self.expected = world.q.copy()
            return np.zeros(5, dtype=self.action_space.dtype)
        if self.expected is not None and np.max(np.abs(difference(self.expected, world.q)))>.002:
            self.queue.clear()
        if not self.queue:
            buttons = [o for o in state if o.name.startswith('button') and state.get(o,'color_g')<.5]
            buttons.sort(key=lambda b: np.linalg.norm(np.array([state.get(b,'x'),state.get(b,'y')])-world.q[:2]))
            for button in buttons:
                path = self.route(world, self.button_goals(world, button))
                if path:
                    self.queue.extend((q, float(held)) for q in path)
                    break
            if not self.queue and not held:
                self.queue.extend(self.grasp(world) or [])
            if not self.queue:
                # Release to change grasp when the present tool attachment cannot reach.
                self.queue.append((world.q, 0.))
        q, vacuum = self.queue.popleft()
        action = np.zeros(5, dtype=self.action_space.dtype)
        action[:4] = difference(world.q, q)
        action[4] = vacuum
        self.expected = q.copy()
        return np.clip(action, self.action_space.low, self.action_space.high)
