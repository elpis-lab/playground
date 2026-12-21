"""Plan a suction grasp, carry the hook, then push or pull the movable button."""

from collections import deque
from dataclasses import dataclass

import numpy as np


# Fixed world dimensions for kinder/PushPullHook2D-v0.
WIDTH, HEIGHT, TABLE_Y = 3.5, 2.5, 1.25
MARGIN = 0.001


def inside_room(vertices):
    return (
        (vertices.real.min(axis=-1) > MARGIN)
        & (vertices.imag.min(axis=-1) > MARGIN)
        & (vertices.real.max(axis=-1) < WIDTH - MARGIN)
        & (vertices.imag.max(axis=-1) < HEIGHT - MARGIN)
    )


def wrap(angle):
    return (angle + np.pi) % (2 * np.pi) - np.pi


def pose(z, heading):
    return np.array([z.real, z.imag, heading])


def position(q):
    return q[..., 0] + 1j * q[..., 1]


def delta(start, goal):
    change = goal - start
    change[..., 2] = wrap(change[..., 2])
    return change


@dataclass
class Hook:
    """Hook coordinates use the outer elbow as origin and the shaft along -x."""

    length: float
    bend: float
    width: float

    @property
    def vertices(self):
        w = self.width
        return np.array([
            0, -self.length, -self.length - 1j * w, -w - 1j * w,
            -w - 1j * self.bend, -1j * self.bend,
        ])

    def distance(self, z):
        """Distance from points in the hook frame to the union of its two bars."""
        x, y = -z.real, -z.imag
        shaft = np.hypot(x - x.clip(0, self.length), y - y.clip(0, self.width))
        end = np.hypot(x - x.clip(0, self.width), y - y.clip(0, self.bend))
        return np.minimum(shaft, end)

    def contacts(self):
        """Local contact points paired with their outward normal."""
        for d in np.arange(0.08, self.bend, 0.05):
            yield -1j * d, 1
            if d > self.width + 0.07:
                yield -self.width - 1j * d, -1
        for d in np.arange(0.08, self.length, 0.05):
            yield -d, 1j
            if d > self.width + 0.07:
                yield -d - 1j * self.width, -1j


@dataclass(frozen=True)
class Stroke:
    """Hook orientation and elbow positions for a straight push or pull."""

    rotation: complex
    pre: complex
    first: complex
    last: complex
    count: int


class Planner:
    """Use complex numbers for planar positions and unit rotations."""

    def __init__(self, state, limits, rng):
        objects = {obj.name: obj for obj in state}

        def values(name, *features):
            return [float(state.get(objects[name], f)) for f in features]

        self.robot = np.array(values("robot", "x", "y", "theta"))
        self.base, self.arm, self.reach, self.pad = values(
            "robot", "base_radius", "arm_joint", "arm_length", "gripper_width"
        )
        self.hook = Hook(*values("hook", "length_side1", "length_side2", "width"))
        x, y, self.angle = values("hook", "x", "y", "theta")
        self.elbow = complex(x, y)
        self.button = complex(*values("movable_button", "x", "y"))
        self.target = complex(*values("target_button", "x", "y"))
        (self.radius,) = values("movable_button", "radius")
        (target_radius,) = values("target_button", "radius")
        self.tolerance = self.radius + target_radius - 2 * MARGIN
        self.limits = limits[:3]
        self.rng = rng

    def base_clear(self, z):
        r = self.base + MARGIN
        return (
            (z.real > r) & (z.real < WIDTH - r)
            & (z.imag > r) & (z.imag < TABLE_Y - r)
        )

    def reachable(self, q):
        # While approaching, the retracted gripper fits inside a 0.112 disk.
        z = position(q)
        local = (z - self.elbow) * np.exp(-1j * self.angle)
        return self.base_clear(z) & (self.hook.distance(local) > 0.112)

    def clear(self, q, grasp):
        """Check transport poses (base x, base y, hook angle) before contact."""
        z = position(q)
        rotation = np.exp(1j * q[..., 2])
        local = (self.button - z) / rotation + grasp
        vertices = z[..., None] + rotation[..., None] * (self.hook.vertices - grasp)
        return (
            self.base_clear(z)
            & (self.hook.distance(local) > self.radius + 0.0001)
            & inside_room(vertices)
        )

    def interpolate(self, a, b, subdivisions):
        """Subdivide each bounded action for collision checks, excluding the start."""
        change = delta(a, b)
        n = max(1, int(np.ceil(np.max(np.abs(change) / self.limits))))
        return a + np.linspace(0, 1, n * subdivisions + 1)[1:, None] * change

    def detour(self, start, goal, valid):
        """Bidirectional RRT-Connect, checking intermediate poses on each edge."""
        trees = [[start], [goal]]
        parents = [[-1], [-1]]

        def edge(a, b):
            samples = self.interpolate(a, b, 4)
            return samples[3::4], valid(samples).reshape(-1, 4).all(axis=1)

        def extend(i, target):
            nodes = np.asarray(trees[i])
            distances = np.max(abs(delta(nodes, target)) / self.limits, axis=1)
            index = distances.argmin()
            points, ok = edge(nodes[index], target)
            for point, free in zip(points, ok):
                if not free:
                    return index, False
                parents[i].append(index)
                index = len(trees[i])
                trees[i].append(point)
            return index, True

        def trace(i, index):
            branch = []
            while index != -1:
                branch.append(trees[i][index])
                index = parents[i][index]
            return branch

        for _ in range(180):
            sample = self.rng.uniform([0.12, 0.12, -np.pi], [3.38, 1.13, np.pi])
            i = int(len(trees[0]) > len(trees[1]))
            a, _ = extend(i, sample)
            b, connected = extend(1 - i, trees[i][a])
            if connected:
                path = trace(i, a)[::-1] + trace(1 - i, b)[1:]
                if i:
                    path.reverse()
                for _ in range(35):
                    j, k = sorted(self.rng.integers(len(path), size=2))
                    if k - j < 2:
                        continue
                    points, ok = edge(path[j], path[k])
                    if len(points) < k - j and ok.all():
                        path[j + 1:k] = list(points[:-1])
                return np.asarray(path[1:])
        return None

    def grasps(self):
        # Put the suction zone just inside either face of the long shaft.
        for side in (-1, 1):
            heading = wrap(self.angle - side * np.pi / 2)
            face = 0 if side == 1 else -self.hook.width
            for arm in (0.14, self.reach):
                y = face + side * (arm + 1.25 * self.pad)
                for d in np.arange(0.22, self.hook.length - 0.03, 0.05):
                    grasp = complex(-d, y)
                    base = self.elbow + np.exp(1j * self.angle) * grasp
                    q = pose(base, heading)
                    if not self.reachable(q):
                        continue
                    path = self.interpolate(self.robot, q, 2)
                    # Allow the first action to leave an initial narrow clearance.
                    approach = path[1::2] if self.reachable(path[1:]).all() else None
                    yield grasp, arm, approach

    def strokes(self):
        """Align a face with the goal, allowing small deviations within the target."""
        vector = self.target - self.button
        # KinDER displaces a touching button by the vector from the nearest
        # point on the hook to its center. Maintain that gap on every step.
        stride = self.radius * 0.88
        for tilt in (0, -0.25, 0.25, -0.5, 0.5):
            direction = vector / abs(vector) * np.exp(1j * tilt)
            for count in range(1, 8):
                if abs(vector - count * stride * direction) < self.tolerance:
                    break
            else:
                continue
            for point, normal in self.hook.contacts():
                rotation = direction / normal
                # Stop just short of the button, then engage the chosen face.
                pre = self.button - point * rotation - direction * (self.radius + 0.01)
                first = self.button - point * rotation - direction * stride
                last = first + direction * stride * (count - 1)
                yield Stroke(rotation, pre, first, last, count)

    def candidates(self, picks):
        """Rank combinations by estimated action count before path planning."""
        offsets = np.array([p[0] for p in picks])
        starts = self.elbow + offsets * np.exp(1j * self.angle)
        # Try grasps with a clear straight approach before searching around the tool.
        costs = np.array([len(path) if path is not None else 100 for _, _, path in picks])
        options = []
        for stroke in self.strokes():
            ends = stroke.pre + offsets * stroke.rotation
            valid = self.base_clear(ends) & self.base_clear(stroke.last + offsets * stroke.rotation)
            if not valid.any():
                continue
            # A straight translation stays in bounds if both endpoints do.
            elbows = np.array([stroke.pre, stroke.last])[:, None]
            if not inside_room(elbows + stroke.rotation * self.hook.vertices).all():
                continue
            distance = ends - starts
            steps = np.maximum(abs(distance.real), abs(distance.imag)) / self.limits[0]
            turn = abs(wrap(np.angle(stroke.rotation) - self.angle)) / self.limits[2]
            scores = costs + np.maximum(steps, turn) + stroke.count
            for i in np.flatnonzero(valid):
                options.append((scores[i], i, stroke))

        return sorted(options, key=lambda x: x[0])

    def plan(self):
        picks = list(self.grasps())
        tried = set()
        best = None
        detours = 0
        for rank, (score, i, stroke) in enumerate(self.candidates(picks)):
            if best is not None and (score >= len(best) or detours >= 6):
                break
            grasp, arm, approach = picks[i]
            start = pose(self.elbow + grasp * np.exp(1j * self.angle), self.angle)
            offset = grasp * stroke.rotation
            goal = pose(stroke.pre + offset, np.angle(stroke.rotation))
            if approach is None:
                if i in tried:
                    continue
                tried.add(i)
                heading = wrap(self.angle - np.sign(grasp.imag) * np.pi / 2)
                approach = self.detour(self.robot, pose(position(start), heading), self.reachable)
                if approach is None:
                    continue
                picks[i] = grasp, arm, approach
            carry = self.interpolate(start, goal, 4)
            if self.clear(carry, grasp).all():
                carry = carry[3::4]
            elif rank % 32 == 0 or i in tried:
                # Nearby grasps often share the same obstruction. Sample a
                # subset for the more expensive search around the button.
                detours += 1
                carry = self.detour(start, goal, lambda q: self.clear(q, grasp))
                if carry is None:
                    continue
            else:
                continue
            if best is None or len(approach) + len(carry) + stroke.count < len(best):
                push = np.linspace(stroke.first, stroke.last, stroke.count) + offset
                best = self.actions(approach, arm, start, carry, push)
        if best is None:
            raise RuntimeError("Could not find a collision-free hook trajectory")
        return best

    def actions(self, approach, arm, start, carry, stroke):
        """Switch on suction at the grasp and keep the arm fixed during transport."""
        path = np.vstack([self.robot, approach])
        actions = [[*change, 0, 0] for change in delta(path[:-1], path[1:])]
        actions[-1][3:] = [arm - self.arm, 1]
        # The rigid grasp keeps the hook and robot heading changes identical.
        path = np.vstack([start, carry])
        actions.extend([*change, 0, 1] for change in delta(path[:-1], path[1:]))
        for dz in np.diff(stroke, prepend=position(carry[-1])):
            actions.append([dz.real, dz.imag, 0, 0, 1])
        return actions


class Agent:
    """Follow a plan computed from the observation, using the seed only for RRT."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.rng = np.random.default_rng(seed)
        self.actions = deque()

    def act(self, observation, info):
        if not self.actions:
            state = self.observation_space.devectorize(observation)
            robot = state.get_object_from_name("robot")
            if state.get(robot, "vacuum") > 0.5:
                # An unfinished stroke needs a fresh grasp. Release before retracting.
                return np.zeros(5, dtype=self.action_space.dtype)
            if state.get(robot, "arm_joint") > state.get(robot, "base_radius") + MARGIN:
                action = np.zeros(5, dtype=self.action_space.dtype)
                action[3] = self.action_space.low[3]
                return action
            planner = Planner(state, self.action_space.high, self.rng)
            self.actions.extend(planner.plan())
        action = np.clip(self.actions.popleft(), self.action_space.low, self.action_space.high)
        return action.astype(self.action_space.dtype)
