"""Top-down grasp planning for trays of small, heavy cubes."""

import numpy as np


def configuration(x, y, z):
    """Planar TidyBot inverse kinematics, with a vertical gripper closing along y."""
    # The base faces along x. Keep the arm at constant reach so the base
    # can carry a grasp horizontally without changing the joint angles.
    reach = 0.74
    a, b = 0.42076, 0.31436
    dx, dz = reach - 0.1199, z + 0.287455 - 0.67961
    bend = np.arccos((dx**2 + dz**2 - a**2 - b**2) / (2 * a * b))
    shoulder = np.arctan2(dx, dz) - np.arctan2(b * np.sin(bend), a + b * np.cos(bend))
    return np.array([
        x - reach, y - 0.00135, 0, 0, shoulder, np.pi, -bend, 0,
        shoulder + bend - np.pi, np.pi / 2,
    ])


def grasp(cubes, source, previous):
    """Score rows of cubes by alignment and clearance under both open pads."""
    inside = (np.abs(cubes[:, :2] - source[:2]) < [0.20, 0.12]).all(axis=1)
    points = cubes[inside, :2]
    if not len(points):
        return None

    # Sample at cube centers and pair midpoints, then count cubes in a
    # narrow channel between the pads. Penalize other cubes below either pad.
    dx, dy = np.abs(points[:, None] - points).transpose(2, 0, 1)
    a, b = np.where(np.triu((dx < 0.009) & (dy < 0.042)))
    candidates = (points[a] + points[b]) / 2
    candidates[:, 0] = np.clip(candidates[:, 0], 0.32, 0.57)
    candidates[:, 1] = np.clip(candidates[:, 1], source[1] - 0.091, source[1] + 0.091)
    dx, dy = np.abs(candidates[:, None] - points).transpose(2, 0, 1)
    aligned = (dx < 0.007) & (dy < 0.019)
    under_pad = (dx < 0.016) & (dy > 0.019) & (dy < 0.038)
    score = (aligned * (1 - 40 * dx)).sum(axis=1) - under_pad.sum(axis=1)
    if previous is not None:
        score -= 5 * (np.linalg.norm(candidates - previous, axis=1) < 0.022)
    return candidates[np.argmax(score)]


class Agent:
    """Repeatedly pinch small groups, verify lift and carry to the green bin."""

    benchmark_env_id = "kinder/ScoopPour3D-o100-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.plan = self._plan()

    def _move(self, x, y, z, grip, steps, tolerance=0):
        goal = configuration(x, y, z)
        for _ in range(steps):
            delta = goal - self.joints
            delta[2:] = (delta[2:] + np.pi) % (2 * np.pi) - np.pi
            if np.max(np.abs(delta)) < tolerance:
                break
            # The base follows position targets much faster than the arm.
            delta[3:] *= 1.7
            yield np.r_[np.clip(delta, -0.1, 0.1), grip]

    def _plan(self):
        # Unfold away from the island to clear the raised left rim.
        height = 0.603
        yield from self._move(0.05, self.source[1], height, 0.45, 85, 0.008)
        previous = None
        while True:
            pick = grasp(self.cubes, self.source, previous)
            if pick is None:
                return
            x, y = pick
            previous = pick
            yield from self._move(x, y, height, 0.45, 14, 0.003)
            # Bin floor is 20 mm above its origin. Closed fingers extend
            # approximately 43 mm below the nominal pinch marker.
            z = self.source[2] + 0.063
            yield from self._move(x, y, z, 0.45, 16, 0.002)
            yield from self._move(x, y, z, 1, 8)
            yield from self._move(x, y, height, 1, 12, 0.012)
            if not np.any(self.cubes[:, 2] > self.source[2] + 0.087):
                continue
            tx, ty = self.target[:2]
            yield from self._move(tx, ty, height, 1, 11, 0.012)
            yield from self._move(tx, ty, height, 0, 5)

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        objects = {obj.name: state[obj] for obj in state}
        self.joints = objects["robot"][:10]
        self.source = objects["bin_yellow_0"][:3]
        self.target = objects["bin_green_0"][:3]
        self.cubes = np.array([v[:3] for k, v in objects.items() if k.startswith("cube_")])
        action = next(self.plan, np.zeros(self.action_space.shape))
        return action.astype(self.action_space.dtype)
