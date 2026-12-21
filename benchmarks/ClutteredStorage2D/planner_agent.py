"""Observation-based shelf packing with collision-checked pick-and-place motions."""

from collections import deque

import numpy as np

from benchmarks.ClutteredRetrieval2D.planner_agent.geometry import (
    World as RectangleWorld, difference, rotation, wrap,
)
from benchmarks.ClutteredRetrieval2D.planner_agent.motion import cost, plan


class World(RectangleWorld):
    """The shelf opening is free space; only its two bookends are obstacles."""

    def __init__(self, state, held=None, grasp=None):
        objects = {obj.name: obj for obj in state}
        shelf = objects["shelf"]
        self.shelf_min = np.array([state.get(shelf, "x1"), state.get(shelf, "y1")])
        self.shelf_size = np.array([state.get(shelf, "width1"), state.get(shelf, "height1")])
        self.shelf_max = self.shelf_min + self.shelf_size
        rectangles = {}
        for name, obj in objects.items():
            if not name.startswith("block"):
                continue
            half = np.array([state.get(obj, "width"), state.get(obj, "height")]) / 2
            angle = state.get(obj, "theta")
            center = np.array([state.get(obj, "x"), state.get(obj, "y")]) + rotation(angle) @ half
            rectangles[name] = (center, angle, half)
        # ClutteredStorage2D has a fixed 5 x 3 room and an axis-aligned shelf.
        for name, left, right in (
            ("shelf_left", 0.0, self.shelf_min[0]),
            ("shelf_right", self.shelf_max[0], 5.0),
        ):
            if right > left:
                half = np.array([(right - left) / 2, self.shelf_size[1] / 2])
                rectangles[name] = (np.array([left, self.shelf_min[1]]) + half, 0.0, half)
        super().__init__(state, held, grasp, bounds=(5.0, 3.0), rectangles=rectangles)

    def inside(self, name):
        center, angle, half = self.rectangles[name]
        extent = np.abs(rotation(angle)) @ half
        return bool(np.all(center - extent >= self.shelf_min)
                    and np.all(center + extent <= self.shelf_max))

    def collision(self, q, margin=0.0002):
        if super().collision(q, margin):
            return True
        # Vacuum remains active during transport and can acquire another block
        # without a solid-body collision. Keep that region clear as well.
        return self.held is not None and any(
            name.startswith("block") for name in self.suction_names(q)
        )


class Agent:
    """Move existing shelf blocks to a back row, then insert upright front blocks."""

    benchmark_env_id = "kinder/ClutteredStorage2D-b7-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.limits = np.asarray(action_space.high[:4], dtype=float) * .999
        self.queue = deque()
        self.expected = None
        self.targets = None
        self.failures = 0

    def layout(self, world):
        blocks = [name for name in world.rectangles if name.startswith("block")]
        back = sorted((name for name in blocks if world.inside(name)),
                      key=lambda name: world.rectangles[name][0][0])
        front = sorted((name for name in blocks if name not in back),
                       key=lambda name: world.rectangles[name][0][0])
        targets = []
        for names, angle in ((back, 0.0), (front, np.pi / 2)):
            for index, name in enumerate(names):
                half = world.rectangles[name][2]
                x = world.shelf_min[0] + world.shelf_size[0] * (index + .5) / len(names)
                if angle == 0:
                    y = world.shelf_max[1] - half[1] - .006
                else:
                    y = world.shelf_min[1] + half[0] + .006
                targets.append((name, np.array([x, y]), angle))
        return targets

    def at_target(self, world, name, center, angle):
        current, theta, _ = world.rectangles[name]
        angular_error = abs(wrap(2 * (theta - angle))) / 2
        return np.linalg.norm(current - center) < .003 and angular_error < .01

    def grasps(self, world, name, target_angle):
        center, angle, half = world.rectangles[name]
        candidates = []
        # A broad face reaches the back row; an end grasp inserts a vertical block.
        sides = (1,) if target_angle == 0 else (0, 2)
        for side in sides:
            face = wrap(angle + side * np.pi / 2)
            normal, lateral = rotation(face).T
            depth, width = half[side % 2], half[1 - side % 2]
            for tilt in (0.0, -.15, .15):
                theta = wrap(face + tilt)
                gap = 1.2 * world.gripper[0] * np.cos(tilt)
                gap += world.gripper[1] / 2 * abs(np.sin(tilt))
                for arm in (world.arm_max, .5, .3, world.radius):
                    for shift in (0.0, -.5 * width, .5 * width):
                        base = center - normal * (depth + gap)
                        base -= rotation(theta)[:, 0] * arm
                        base += lateral * shift
                        q = np.array([*base, theta, arm])
                        if (not world.collision(q) and world.suction_names(q) == {name}
                                and world.connected(world.q, q)):
                            candidates.append(q)
        candidates.sort(key=lambda q: cost(world.q, q, self.limits))
        return candidates

    def destinations(self, carrying, grasp, center, angle):
        offset, relative_angle, _ = carrying.relative
        goals = []
        for block_angle in (angle, wrap(angle + np.pi)):
            theta = wrap(block_angle - relative_angle)
            if np.sin(theta) < .8:
                continue  # Insert from the open front of the shelf.
            for arm in (carrying.arm_max, .5, .3, carrying.radius):
                base = center - rotation(theta) @ (
                    offset + np.array([arm + carrying.gripper[0] / 2, 0])
                )
                q = np.array([*base, theta, arm])
                if not carrying.collision(q):
                    goals.append(q)
        goals.sort(key=lambda q: cost(grasp, q, self.limits))
        return goals

    def transfer(self, world, name, center, angle):
        for grasp in self.grasps(world, name, angle)[:36]:
            carrying = World(world.state, held=name, grasp=grasp)
            goals = self.destinations(carrying, grasp, center, angle)
            if not goals:
                continue
            approach = plan(world, world.q, grasp, self.limits, self.rng, iterations=300)
            if approach is None:
                continue
            for goal in goals[:3]:
                transport = plan(carrying, grasp, goal, self.limits, self.rng, iterations=400)
                if transport is None:
                    continue
                commands = [(q, 0.0) for q in approach[1:]]
                if commands:
                    commands[-1] = (commands[-1][0], 1.0)
                else:
                    commands.append((grasp, 1.0))
                commands.extend((q, 1.0) for q in transport[1:])
                commands.append((goal, 0.0))
                return commands
        return None

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        world = World(state)
        if self.targets is None:
            self.targets = self.layout(world)
        if self.expected is not None and np.max(np.abs(difference(self.expected, world.q))) > .002:
            self.queue.clear()
        if not self.queue:
            if state.get(world.objects["robot"], "vacuum") > .5:
                self.expected = world.q.copy()
                return np.zeros(5, dtype=self.action_space.dtype)
            pending = [target for target in self.targets if not self.at_target(world, *target)]
            # Finish the back row before filling the entrance.
            back = [target for target in pending if target[2] == 0]
            for target in back or pending:
                commands = self.transfer(world, *target)
                if commands:
                    self.queue.extend(commands)
                    self.failures = 0
                    break
            if not self.queue:
                self.failures += 1
                # Retry from a different collision-free local configuration.
                for _ in range(100):
                    q = world.q + self.rng.uniform(-self.limits, self.limits)
                    q[2] = wrap(q[2])
                    q[3] = np.clip(q[3], world.radius, world.arm_max)
                    if not world.collision(q):
                        self.queue.append((q, 0.0))
                        break
                if not self.queue:
                    self.queue.append((world.q, 0.0))
        q, vacuum = self.queue.popleft()
        action = np.zeros(5, dtype=self.action_space.dtype)
        action[:4] = difference(world.q, q)
        action[4] = vacuum
        self.expected = q.copy()
        return np.clip(action, self.action_space.low, self.action_space.high)
