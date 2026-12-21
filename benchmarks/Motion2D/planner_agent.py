"""Visibility-graph navigation through observed narrow passages."""

from collections import deque
import heapq

import numpy as np
from shapely import LineString, box

from benchmarks.ClutteredRetrieval2D.planner_agent.geometry import difference
from benchmarks.ClutteredRetrieval2D.planner_agent.motion import interpolate


class Agent:
    """Retract and face right, then follow a collision-free planar shortest path."""

    benchmark_env_id = "kinder/Motion2D-p3-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.limits = np.asarray(action_space.high[:4], dtype=float) * .999
        self.queue = deque()
        self.expected = None

    def route(self, state, clearance=.001):
        objects = {obj.name: obj for obj in state}
        robot = objects['robot']
        q = np.array([state.get(robot, f) for f in ('x', 'y', 'theta', 'arm_joint')])
        radius = state.get(robot, 'base_radius')
        # With the arm retracted and heading zero, this rectangle contains the
        # entire robot, including the gripper. Extra clearance absorbs float32 error.
        extent = np.array([radius + state.get(robot, 'gripper_width') / 2, radius]) + clearance
        lower, upper = extent, 2.5 - extent
        obstacles = []
        nodes = [q[:2].copy()]
        for name, obj in objects.items():
            if not name.startswith('obstacle'):
                continue
            origin = np.array([state.get(obj, 'x'), state.get(obj, 'y')])
            size = np.array([state.get(obj, 'width'), state.get(obj, 'height')])
            lo, hi = np.minimum(origin, origin + size) - extent, np.maximum(origin, origin + size) + extent
            obstacles.append(box(*lo, *hi))
            for x in (lo[0], hi[0]):
                for y in (lo[1], hi[1]):
                    point = np.array([x, y])
                    if np.all(point >= lower) and np.all(point <= upper):
                        nodes.append(point)
        target = objects['target_region']
        goal_lo = np.array([state.get(target, 'x'), state.get(target, 'y')]) + .002
        goal_hi = np.minimum(goal_lo + np.array([state.get(target, 'width'), state.get(target, 'height')]) - .004, upper)
        first_goal = len(nodes)
        # Candidate entry heights include projections of every visibility vertex.
        nodes.extend(np.array([goal_lo[0], np.clip(point[1], goal_lo[1], goal_hi[1])])
                     for point in list(nodes))
        nodes.append((goal_lo + goal_hi) / 2)
        graph = [[] for _ in nodes]
        for i, a in enumerate(nodes):
            for j in range(i + 1, len(nodes)):
                b = nodes[j]
                if np.linalg.norm(a - b) < 1e-10:
                    clear = True
                else:
                    segment = LineString([a, b])
                    clear = all(segment.relate_pattern(obstacle, 'F********') for obstacle in obstacles)
                if clear:
                    distance = float(np.max(np.abs(b - a) / self.limits[:2]))
                    graph[i].append((j, distance))
                    graph[j].append((i, distance))
        distances = [float('inf')] * len(nodes)
        distances[0] = 0.0
        parent = {}
        frontier = [(0.0, 0)]
        while frontier:
            distance, i = heapq.heappop(frontier)
            if distance != distances[i]:
                continue
            if i >= first_goal:
                path = [nodes[i]]
                while i:
                    i = parent[i]
                    path.append(nodes[i])
                return q, radius, path[::-1]
            for j, weight in graph[i]:
                candidate = distance + weight
                if candidate < distances[j]:
                    distances[j] = candidate
                    parent[j] = i
                    heapq.heappush(frontier, (candidate, j))
        # A passage at the room boundary can have only a fraction of a
        # millimetre of spare room. Relax planning clearance, never robot size.
        if clearance > 1.1e-6:
            return self.route(state, clearance / 10)
        raise RuntimeError('No collision-free route through the observed passages')

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        robot = next(obj for obj in state if obj.name == 'robot')
        current = np.array([state.get(robot, f) for f in ('x', 'y', 'theta', 'arm_joint')])
        if self.expected is not None and np.max(np.abs(difference(self.expected, current))) > .002:
            self.queue.clear()
        if not self.queue:
            start, radius, route = self.route(state)
            aligned = np.array([*start[:2], 0.0, radius])
            self.queue.extend(interpolate(start, aligned, self.limits))
            for point in route[1:]:
                goal = np.array([*point, 0.0, radius])
                self.queue.extend(interpolate(aligned, goal, self.limits))
                aligned = goal
        goal = self.queue.popleft()
        action = np.zeros(5, dtype=self.action_space.dtype)
        action[:4] = difference(current, goal)
        self.expected = goal.copy()
        return np.clip(action, self.action_space.low, self.action_space.high)
