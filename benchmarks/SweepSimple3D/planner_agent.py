"""Clear the floor by carrying individual cubes around the island corner."""

from math import acos, atan2, cos, pi, sin

import numpy as np


def pose(x, y, h, yaw, roll):
    """Analytical IK for the downward facing Kinova gripper."""
    dx, dz = 0.54 - 0.1199, h + 0.311 - 0.67961
    u, v = 0.42076, 0.31436
    bend = acos((dx * dx + dz * dz - u * u - v * v) / (2 * u * v))
    shoulder = atan2(dx, dz) - atan2(v * sin(bend), u + v * cos(bend))
    return np.array([
        x - 0.54 * cos(yaw) + 0.00138 * sin(yaw),
        y - 0.54 * sin(yaw) - 0.00138 * cos(yaw),
        yaw, 0, shoulder, pi, -bend, 0, shoulder + bend - pi, roll,
    ])


SLOTS = np.array([(x, y) for x in np.linspace(.79, .21, 11)
                  for y in np.linspace(-1.32, -1.095, 5)])


def in_goal(cubes):
    return ((cubes[:, 0] >= .125) & (cubes[:, 0] <= .875)
            & (cubes[:, 1] >= -1.375) & (cubes[:, 1] <= -1.0))


class Agent:
    """Move cubes around the island and release them into free grid slots."""

    benchmark_env_id = "kinder/SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0"

    def __init__(self, *, observation_space, action_space, seed, env_id=benchmark_env_id):
        self.observation_space = observation_space
        self.action_space = action_space
        # Left-side targets require approaching the cubes from +y. The
        # counter goal is the same size as the island goal, shifted along x.
        self.direction = -1 if "_left_side_" in env_id else 1
        self.offset = 2.12 if "_kitchen_counter-" in env_id else 0.
        self.slots = SLOTS * [1, self.direction] + [self.offset, 0]
        self.plan = self.moves()
        self.attempts = {}

    def act(self, observation, info):
        s = self.observation_space.devectorize(observation)
        self.q = s.data[s.get_object_from_name("robot")][:10]
        self.c = np.array([s.data[o][:7] for o in s if o.name.startswith("cube_")])
        return next(self.plan, np.zeros(11, dtype=self.action_space.dtype))

    def move(self, goal, grip=0, *, speed=.10, steps=100, tol=.003):
        for _ in range(steps):
            d = goal - self.q
            d[2:] = (d[2:] + pi) % (2 * pi) - pi
            if np.max(np.abs(d)) < tol:
                break
            a = np.zeros(11, dtype=self.action_space.dtype)
            a[:2] = np.clip(d[:2], -speed, speed)
            a[2:] = np.clip(np.r_[d[2:] * 1.6, 0], -.1, .1)
            a[-1] = grip
            yield a

    def placed(self, cubes=None):
        """Test cube centers against the goal for this variant."""
        if cubes is None:
            cubes = self.c
        return in_goal((cubes[:, :2] - [self.offset, 0]) * [1, self.direction])

    def choose(self):
        best = None
        for i in np.flatnonzero(~self.placed()):
            x, y, z, w, qx, qy, qz = self.c[i]
            yaw = self.direction * acos(np.clip((x - np.clip(x, 1.285, 1.835)) / .54, -.65, .65))
            yaw_change = atan2(sin(yaw - self.q[2]), cos(yaw - self.q[2]))
            theta = atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
            others = np.delete(self.c[:, :2], i, axis=0) - [x, y]
            for k in range(2):
                angle = theta + k * pi / 2
                roll = (angle - yaw - self.q[9] + pi / 2) % pi - pi / 2 + self.q[9]
                axis = np.array([cos(angle), sin(angle)])
                jam = np.any((np.abs(others @ axis) < .071)
                             & (np.abs(others @ [-axis[1], axis[0]]) < .027))
                cost = (self.attempts.get(i, 0)*10 + jam*5 + .2*y*self.direction
                        + abs(roll - self.q[9]) + abs(yaw_change) + .1*x)
                best = min(best, (cost, i, yaw, roll)) if best else (cost, i, yaw, roll)
        return best

    def moves(self):
        first = True
        while not np.all(self.placed()):
            _, i, yaw, roll = self.choose()
            self.attempts[i] = self.attempts.get(i, 0) + 1
            x, y = self.c[i, :2]
            # If neighboring cubes repeatedly block a finger, straddle the
            # pair and close along the line between their centers.
            if self.attempts[i] > 1:
                distances = np.linalg.norm(self.c[:, :2] - [x, y], axis=1)
                distances[i] = np.inf
                j = np.argmin(distances)
                if distances[j] < .054:
                    dx, dy = self.c[j, :2] - [x, y]
                    x, y = x + dx / 2, y + dy / 2
                    angle = atan2(dy, dx)
                    roll = (angle - yaw - self.q[9] + pi / 2) % pi - pi / 2 + self.q[9]
            # Carry the final cube above the goal ceiling until release.
            last_cube = np.count_nonzero(~self.placed()) == 1
            height = .15 if last_cube else .084
            high = pose(x, y, height, yaw, roll)
            low = pose(x, y, .019, yaw, roll)
            corner = high.copy()
            corner[:2] = [1.49, -1.70 * self.direction]
            if first and self.direction < 0 and self.q[1] < 0:
                # The large left-side scene starts across the island.
                staging = self.q.copy()
                staging[:2] = [1.49, -1.70]
                yield from self.move(staging)
                staging[1] = 1.70
                yield from self.move(staging)
            yield from self.move(corner, steps=110 if first else 28, tol=.022)
            first = False
            yield from self.move(high, steps=50, tol=.006)
            yield from self.move(low, steps=14, tol=.002)
            dwell = 18 if last_cube else 8
            yield from self.move(low, 1, steps=dwell, tol=0)
            yield from self.move(high, 1, steps=dwell, tol=0)
            if self.c[i, 2] < .035:
                yield from self.move(high, steps=6, tol=0)
                continue
            # Sometimes two adjacent cubes are lifted together. Keep
            # both above the goal until release in this case as well.
            if not last_cube and np.all(self.placed() | (self.c[:, 2] >= .035)):
                height = .15
                high = pose(x, y, height, yaw, roll)
                yield from self.move(high, 1, steps=12, tol=.004)
                corner[2:] = high[2:]
            distances = np.linalg.norm(self.slots[:, None, :] - self.c[None, :, :2], axis=2)
            clearance = distances.min(axis=1)
            free = clearance > .044
            slot = self.slots[np.argmax(free) if np.any(free) else np.argmax(clearance)]
            drop = pose(*slot, height, yaw, roll)
            corner[1] = drop[1]
            yield from self.move(corner, 1, speed=.09, steps=42, tol=.015)
            yield from self.move(drop, 1, speed=.09, steps=30, tol=.009)
            yield from self.move(drop, 1, steps=3, tol=0)
            yield from self.move(drop, steps=6, tol=0)
