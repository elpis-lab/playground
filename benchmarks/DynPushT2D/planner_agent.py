"""Feedback pushing using contact sampling and an independent Pymunk predictor."""
import heapq
import numpy as np
import pymunk
from shapely import Polygon, Point, LineString
from shapely.ops import unary_union

def rot(a):
    c, s = (np.cos(a), np.sin(a))
    return np.array([[c, -s], [s, c]])

class Agent:

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.waypoints = []
        self.push = None
        self.remaining = 0
        self.plans = 0
        self.failed_pose = None

    def read(self, obs):
        s = self.observation_space.devectorize(obs)
        objects = {o.name: o for o in s}

        def values(name, features):
            return np.array([s.get(objects[name], f) for f in features.split()])
        self.pose = values('tblock', 'x y theta')
        self.goal = values('goal_tblock', 'x y theta')
        self.robot = values('robot', 'x y')
        self.radius = float(values('robot', 'radius')[0])
        w, lh, lv = values('tblock', 'width length_horizontal length_vertical')
        self.polys = [np.array([[-lh / 2, 0], [-lh / 2, -w], [lh / 2, -w], [lh / 2, 0]]), np.array([[-w / 2, -w], [-w / 2, -w - lv], [w / 2, -w - lv], [w / 2, -w]])]
        self.goalpoints = np.concatenate(self.polys) @ rot(self.goal[2]).T + self.goal[:2]
        self.shape = unary_union([Polygon(p @ rot(self.pose[2]).T + self.pose[:2]) for p in self.polys]).buffer(1e-09, join_style=2)

    def loss(self, pose):
        points = np.concatenate(self.polys) @ rot(pose[2]).T + pose[:2]
        angle = (pose[2] + np.pi) % (2 * np.pi) - np.pi
        angular = (angle - self.goal[2] + np.pi) % (2 * np.pi) - np.pi
        branch_penalty = 0.05 if abs(angle - self.goal[2]) > np.pi else 0.0
        return np.mean(np.sum((points - self.goalpoints) ** 2, axis=1)) + 0.2 * angular ** 2 + branch_penalty

    def predict(self, start, direction, steps=3):
        # Independent prediction world built solely from observed geometry.
        # The evaluated environment is never accessed or modified.
        space = pymunk.Space()
        space.damping = 0.0
        space.collision_slop = 0.001
        body = pymunk.Body(1, 1)
        shapes = [pymunk.Poly(body, p.tolist()) for p in self.polys]
        for shape in shapes:
            shape.density = 1.0
            shape.friction = 1.0
        space.add(body, *shapes)
        body.angle = self.pose[2]
        body.position = tuple(self.pose[:2])
        robot = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
        circle = pymunk.Circle(robot, self.radius)
        circle.friction = 1.0
        space.add(robot, circle)
        robot.position = tuple(start)
        for _ in range(steps):
            target = np.array(robot.position) + direction
            for _ in range(10):
                velocity = np.array(robot.velocity) + (50 * (target - np.array(robot.position)) - 5 * np.array(robot.velocity)) * 0.1
                robot.velocity = tuple(velocity)
                for _ in range(10):
                    space.step(0.01)
        pose = np.array([*body.position, body.angle])
        vertices = np.concatenate(self.polys) @ rot(pose[2]).T + pose[:2]
        if np.any(vertices < 0.08) or np.any(vertices > 4.92):
            return np.inf
        return self.loss(pose)

    def route(self, target):
        # Inflate the T by the dot radius and navigation clearance.
        obstacle = self.shape.buffer(self.radius + 0.035, quad_segs=2)
        vertices = np.array(obstacle.exterior.coords)[:-1]
        nodes = [self.robot, target] + [p for p in vertices if np.all(p > 0.105) and np.all(p < 4.895)]
        graph = [[] for _ in nodes]
        for i, a in enumerate(nodes):
            for j in range(i + 1, len(nodes)):
                b = nodes[j]
                if not LineString([a, b]).crosses(obstacle) and (not obstacle.contains(Point((a + b) / 2))):
                    distance = np.linalg.norm(a - b)
                    graph[i].append((j, distance))
                    graph[j].append((i, distance))
        queue = [(0.0, 0)]
        dist = {0: 0.0}
        parent = {}
        while queue:
            d, i = heapq.heappop(queue)
            if d != dist[i]:
                continue
            if i == 1:
                path = []
                while i:
                    path.append(nodes[i])
                    i = parent[i]
                return path[::-1]
            for j, c in graph[i]:
                if d + c < dist.get(j, np.inf):
                    dist[j] = d + c
                    parent[j] = i
                    heapq.heappush(queue, (d + c, j))
        return None

    def choose(self, scale=1.0):
        self.plans += 1
        vertices = np.array(self.shape.exterior.coords)
        baseline = self.loss(self.pose)
        candidates = []
        for a, b in zip(vertices[:-1], vertices[1:]):
            tangent = (b - a) / np.linalg.norm(b - a)
            normal = np.array([-tangent[1], tangent[0]])
            midpoint = (a + b) / 2
            if self.shape.contains(Point(midpoint + normal * 0.001)):
                normal = -normal
            for fraction in (0.15, 0.35, 0.5, 0.65, 0.85):
                start = a + fraction * (b - a) + normal * (self.radius + 0.045)
                if self.shape.distance(Point(start)) < self.radius + 0.04 or np.any(start < 0.11) or np.any(start > 4.89):
                    continue
                for tilt in (-0.5, 0.0, 0.5):
                    direction = rot(tilt) @ -normal
                    direction *= min(0.045, max(0.004, np.sqrt(baseline) * 0.3) * scale) / max(np.max(np.abs(direction)), 1.0)
                    contact = start - normal * 0.033
                    value = self.predict(contact, direction)
                    improvement = baseline - value
                    if improvement > 1e-07:
                        candidates.append((-improvement / (0.4 + np.linalg.norm(start - self.robot) * 0.1), start, contact, direction))
        candidates.sort(key=lambda item: item[0])
        for _, start, contact, direction in candidates:
            path = self.route(start)
            if path:
                self.waypoints = path + [contact]
                self.push = direction
                self.remaining = 3
                return
        if scale == 1.0:
            return self.choose(0.5)
        if scale == 0.5:
            return self.choose(2.0)
        self.failed_pose = self.pose.copy()

    def move(self, target):
        # Preserve the visibility edge direction when bounding movement.
        delta = target - self.robot
        return (delta * min(1.0, 0.045 / max(np.max(np.abs(delta)), 1e-12))).astype(self.action_space.dtype)

    def act(self, observation, info):
        self.read(observation)
        while self.waypoints and np.linalg.norm(self.waypoints[0] - self.robot) < 0.004:
            self.waypoints.pop(0)
        if self.waypoints:
            return self.move(self.waypoints[0])
        if self.remaining:
            self.remaining -= 1
            return self.push.astype(self.action_space.dtype)
        # Retreat outside the navigation envelope before selecting a contact.
        if self.shape.distance(Point(self.robot)) < self.radius + 0.06:
            from shapely.ops import nearest_points
            nearest = np.array(nearest_points(self.shape, Point(self.robot))[0].coords[0])
            direction = self.robot - nearest
            if np.linalg.norm(direction) < 1e-06:
                direction = self.rng.normal(size=2)
            return (direction / np.linalg.norm(direction) * 0.035).astype(self.action_space.dtype)
        if self.plans >= 100 or (self.failed_pose is not None and np.linalg.norm(self.pose - self.failed_pose) < 1e-05):
            return np.zeros(2, dtype=self.action_space.dtype)
        self.choose()
        if self.waypoints:
            return self.move(self.waypoints[0])
        return np.zeros(2, dtype=self.action_space.dtype)
