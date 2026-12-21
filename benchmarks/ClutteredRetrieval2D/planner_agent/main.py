"""Observation-only pick/place planner, with clutter relocation when necessary."""

from collections import deque

import numpy as np

from .geometry import World, difference, rotation, wrap
from .motion import cost, plan


class Agent:
    benchmark_env_id = "kinder/ClutteredRetrieval2D-o10-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.limits = np.asarray(action_space.high[:4], dtype=float) * 0.999
        self.queue = deque()
        self.expected = None
        self.relocated = set()
        self.planning_failures = 0

    def grasps(self, world, name):
        center, angle, half = world.rectangles[name]
        candidates = []
        for side in range(4):
            face_angle = wrap(angle + side * np.pi / 2)
            normal = rotation(face_angle)[:, 0]
            lateral = rotation(face_angle)[:, 1]
            depth, width = half[side % 2], half[1 - side % 2]
            for tilt in (0, -np.pi / 8, np.pi / 8, -np.pi / 4, np.pi / 4):
                theta = wrap(face_angle + tilt)
                forward = rotation(theta)[:, 0]
                # Keep the physical gripper clear while its suction zone overlaps
                # the face, including angled approaches to tightly packed clutter.
                gap = 1.2 * world.gripper[0] * np.cos(tilt)
                gap += world.gripper[1] / 2 * abs(np.sin(tilt))
                for arm in (world.arm_max, 0.15, world.radius):
                    for shift in (0, -0.6 * width, 0.6 * width):
                        position = center - normal * (depth + gap) - forward * arm + lateral * shift
                        q = np.array([*position, theta, arm])
                        if (not world.collision(q) and world.suction_names(q) == {name}
                                and world.connected(world.q, q)):
                            candidates.append(q)
        candidates.sort(key=lambda q: cost(world.q, q, self.limits))
        return candidates

    def destinations(self, world, grasp, center):
        offset, relative_angle, half = world.relative
        candidates = []
        # The square target fits in its goal at any orientation when centered.
        for theta in [grasp[2]] + list(grasp[2] + np.arange(1, 16) * np.pi / 8):
            for arm in sorted({grasp[3], world.arm_max, world.radius}):
                base = center - rotation(theta) @ (offset + np.array([arm + world.gripper[0] / 2, 0]))
                q = np.array([*base, wrap(theta), arm])
                if not world.collision(q):
                    candidates.append(q)
        candidates.sort(key=lambda q: cost(grasp, q, self.limits))
        return candidates

    def transfer(self, world, name, centers, attempts=36):
        best = None
        best_length = np.inf
        grasps = self.grasps(world, name)
        for grasp in grasps[:attempts]:
            carrying = World(world.state, held=name, grasp=grasp)
            goals = []
            for center in centers:
                goals.extend(self.destinations(carrying, grasp, center)[:3])
            goals.sort(key=lambda q: cost(grasp, q, self.limits))
            if not goals:
                continue
            lower_bound = cost(world.q, grasp, self.limits) + cost(grasp, goals[0], self.limits)
            if lower_bound >= best_length:
                continue
            approach = plan(world, world.q, grasp, self.limits, self.rng)
            if approach is None:
                continue
            for goal in goals[:4]:
                if len(approach) - 1 + cost(grasp, goal, self.limits) >= best_length:
                    continue
                transport = plan(carrying, grasp, goal, self.limits, self.rng)
                if transport is None:
                    continue
                # Enable suction on the last approach action. It engages on the
                # next transition, as specified by KinDER's dynamics.
                commands = [(q, 0.0) for q in approach[1:]]
                if commands:
                    commands[-1] = (commands[-1][0], 1.0)
                else:
                    commands.append((grasp, 1.0))
                commands.extend((q, 1.0) for q in transport[1:])
                if name != "target_block":
                    commands.append((goal, 0.0))
                if len(commands) < best_length:
                    best, best_length = commands, len(commands)
        return best

    def make_plan(self, world):
        target_center = world.rectangles["target_block"][0]
        goal_center = world.rectangles["target_region"][0]
        result = self.transfer(world, "target_block", [goal_center])
        if result:
            return result
        # Clear nearby movable obstacles, then replan the retrieval from feedback.
        obstacles = [name for name in world.rectangles if name.startswith("obstruction") and name not in self.relocated]
        # A goal region is collision-free floor, so the generator can put clutter
        # inside it. Clear those blockers before clearing the pickup area.
        _, goal_angle, _ = world.rectangles["target_region"]
        target_half = world.rectangles["target_block"][2]
        goal_blockers = {
            world.names[i] for i in np.flatnonzero(
                world.box_hits(goal_center, goal_angle, target_half)
            )
        }
        priorities = {}
        for name in obstacles:
            hypothetical = world.state.copy()
            del hypothetical.data[world.objects[name]]
            open_grasps = len(self.grasps(World(hypothetical), "target_block"))
            priorities[name] = (
                name not in goal_blockers,
                -open_grasps,
                np.linalg.norm(world.rectangles[name][0] - target_center),
            )
        obstacles.sort(key=priorities.get)
        storage = [
            np.array([x, y]) for x in np.arange(0.3, 2.3, 0.4) for y in np.arange(0.3, 2.3, 0.4)
            if np.linalg.norm(np.array([x, y]) - target_center) > 0.65
            and np.linalg.norm(np.array([x, y]) - goal_center) > 0.4
        ]
        for name in obstacles:
            centers = sorted(storage, key=lambda p: np.linalg.norm(p - world.rectangles[name][0]))[:6]
            result = self.transfer(world, name, centers, attempts=4)
            if result:
                self.relocated.add(name)
                return result
        return None

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        world = World(state)
        if self.expected is not None and np.max(np.abs(difference(self.expected, world.q))) > 0.002:
            self.queue.clear()
        if not self.queue:
            # Release any incidental grasp before constructing another task plan.
            robot = world.objects["robot"]
            if state.get(robot, "vacuum") > 0.5:
                action = np.zeros(5, dtype=self.action_space.dtype)
                self.expected = world.q.copy()
                return action
            commands = self.make_plan(world)
            if commands:
                self.queue.extend(commands)
                self.planning_failures = 0
            else:
                self.planning_failures += 1
                # Bounded, collision-checked exploration changes the approach if
                # the finite planning budget was exhausted.
                for _ in range(100):
                    delta = self.rng.uniform(-self.limits, self.limits)
                    q = world.q + delta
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
        action = np.clip(action, self.action_space.low, self.action_space.high)
        self.expected = q.copy()
        return action
