"""Observation-only top-grasp planner that clears a blocked target surface."""
from collections import deque
import numpy as np
from benchmarks.ClutteredRetrieval2D.planner_agent.geometry import World as BaseWorld, difference, rotation
from benchmarks.ClutteredRetrieval2D.planner_agent.motion import edge, plan


class World(BaseWorld):
    def __init__(self, state, held=None, grasp=None):
        rectangles = {}
        for obj in state:
            if obj.name in ('robot', 'target_surface'):
                continue
            half = np.array([state.get(obj, 'width'), state.get(obj, 'height')]) / 2
            angle = state.get(obj, 'theta')
            center = np.array([state.get(obj, 'x'), state.get(obj, 'y')]) + rotation(angle) @ half
            rectangles[obj.name] = (center, angle, half)
        width = (1 + np.sqrt(5)) / 2
        rectangles['table'] = (np.array([width / 2, .05]), 0., np.array([width / 2, .05]))
        super().__init__(state, held, grasp, bounds=(width, 1.), rectangles=rectangles)


class Agent:
    benchmark_env_id = "kinder/Obstruction2D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.limits = np.asarray(action_space.high[:4], dtype=float) * .999
        self.queue = deque()
        self.expected = None
        self.relocated = set()

    def route(self, world, start, goal):
        if world.collision(start, margin=0.) or world.collision(goal):
            return None
        direct = edge(world, start, goal, self.limits)
        if direct is not None:
            return [start] + direct
        # Carry above every table-top object, keeping the block upright.
        for height in (.65, .78, .87):
            a, b = start.copy(), goal.copy()
            a[1] = b[1] = height
            first = edge(world, start, a, self.limits)
            middle = edge(world, a, b, self.limits)
            last = edge(world, b, goal, self.limits)
            if first is not None and middle is not None and last is not None:
                return [start] + first + middle + last
        return None

    def grasps(self, world, name):
        center, _, half = world.rectangles[name]
        result = []
        # All initial objects are axis aligned; transfers preserve that rotation.
        # Close to a wall the base may only fit over an edge of the block.
        clearance = world.radius + .001
        xs = np.clip(center[0] + half[0] * np.array([0., -.4, .4]),
                     clearance, world.bounds[0] - clearance)
        for x in np.unique(xs):
            for arm in (.1, .15, .2):
                q = np.array([x, center[1] + half[1] + .012 + arm, -np.pi / 2, arm])
                if not world.collision(q) and world.suction_names(q) == {name}:
                    result.append(q)
        return result

    def transfer(self, world, name, destinations):
        if not destinations:
            return None
        best = None
        for grasp in self.grasps(world, name):
            approach = self.route(world, world.q, grasp)
            if approach is None:
                approach = plan(world, world.q, grasp, self.limits, self.rng, iterations=100)
            if approach is None:
                continue
            carrying = World(world.state, held=name, grasp=grasp)
            origin = world.rectangles[name][0]
            for center in destinations:
                goal = grasp.copy()
                goal[:2] += center - origin
                transport = self.route(carrying, grasp, goal)
                if transport is None:
                    continue
                commands = [(q, 0.) for q in approach[1:]]
                if commands:
                    commands[-1] = (commands[-1][0], 1.)
                else:
                    commands = [(grasp, 1.)]
                commands.extend((q, 1.) for q in transport[1:])
                commands.append((goal, 0.))
                if best is None or len(commands) < len(best):
                    best = commands
                # Destinations are in preference order for this grasp.
                break
        return best

    def make_plan(self, world):
        surface = world.objects['target_surface']
        surface_half = world.state.get(surface, 'width') / 2
        target_x = world.state.get(surface, 'x') + surface_half
        target_half = world.rectangles['target_block'][2]
        # A block overlapping one edge of the surface can leave enough room
        # for an off-center placement. Prefer moving only actual blockers.
        slack = surface_half - target_half[0] - .001
        goals = []
        blockers = set()
        for x in (target_x, target_x - slack, target_x + slack):
            goal = np.array([x, .101 + target_half[1]])
            hits = {name for name, hit in zip(world.names, world.box_hits(goal, 0., target_half))
                    if hit and name.startswith('obstruction')}
            blockers.update(hits)
            if not hits:
                goals.append(goal)
        commands = self.transfer(world, 'target_block', goals)
        if commands:
            return commands
        obstacles = [name for name in world.rectangles if name.startswith('obstruction') and name not in self.relocated]
        obstacles.sort(key=lambda name: (name not in blockers, -world.rectangles[name][2][1]))
        for name in obstacles:
            half = world.rectangles[name][2]
            candidates = []
            others = World(world.state, held=name, grasp=world.q)
            for x in np.linspace(.06 + half[0], world.bounds[0] - .06 - half[0], 41):
                if abs(x - target_x) < half[0] + target_half[0] + .075:
                    continue
                center = np.array([x, .101 + half[1]])
                hits = others.box_hits(center, 0., half, margin=.02)
                if not any(hit for obstacle, hit in zip(others.names, hits) if obstacle != 'table'):
                    candidates.append(center)
            candidates.sort(key=lambda center: np.linalg.norm(center - world.rectangles[name][0]))
            commands = self.transfer(world, name, candidates[:8])
            if commands:
                self.relocated.add(name)
                return commands
        return None

    def act(self, observation, info):
        world = World(self.observation_space.devectorize(observation))
        if self.expected is not None and np.max(np.abs(difference(self.expected, world.q))) > .002:
            self.queue.clear()
            self.relocated.clear()
        if not self.queue:
            if world.state.get(world.objects['robot'], 'vacuum') > .5:
                self.expected = world.q.copy()
                return np.zeros(5, dtype=self.action_space.dtype)
            commands = self.make_plan(world)
            if commands:
                self.queue.extend(commands)
            else:
                self.relocated.clear()
                self.queue.append((world.q, 0.))
        q, vacuum = self.queue.popleft()
        action = np.zeros(5, dtype=self.action_space.dtype)
        action[:4] = difference(world.q, q)
        action[4] = vacuum
        self.expected = q.copy()
        return np.clip(action, self.action_space.low, self.action_space.high)
