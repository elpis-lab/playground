"""Pick up a floor cube with TidyBot and carry it to a marked square."""

from math import acos, atan2, cos, pi, sin

import numpy as np


# Fixed ground region in PickPlace3D-o1.json, absent from observations.
GOAL_XY = (1.1, 0.5)


def pose(x, y, z):
    """Solve TidyBot's planar arm with a vertical wrist and 54 cm reach."""
    upper, lower = 0.42076, 0.31436
    dx, dz = 0.54 - 0.1199, z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - 0.54, y - 0.00135, 0, 0, shoulder, pi, -bend, 0,
        shoulder + bend - pi, pi / 2,
    ])


class Agent:
    """Track arm and base waypoints, retrying from the observed cube position."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.plan = self._plan()

    def _move(self, target, grip, speed, dwell, tolerance=0.012):
        for _ in range(100):
            delta = target - self.robot
            delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
            yield np.r_[np.clip(delta, -speed, speed), grip]
            if np.max(np.abs(delta)) < tolerance:
                dwell -= 1
                if dwell == 0:
                    return

    def _plan(self):
        while True:
            x, y = self.cube[:2]
            above = pose(x, y, 0.18)
            grasp = pose(x, y, 0.032)
            yield from self._move(above, 0, 0.09, 5)
            yield from self._move(grasp, 0, 0.05, 6)
            # Allow a slight joint deflection when the pads contact the cube.
            yield from self._move(grasp, 1, 0.05, 18, tolerance=0.035)
            yield from self._move(above, 1, 0.045, 5)
            if self.cube[2] < 0.10:
                continue

            # Correct for slip at pickup and limit acceleration during transit.
            target = GOAL_XY + np.array([x, y]) - self.cube[:2]
            yield from self._move(pose(*target, 0.18), 1, 0.025, 5)
            # Open above the goal volume so the cube lands without the hand.
            release = pose(*target, 0.14)
            yield from self._move(release, 1, 0.045, 4)
            yield from self._move(release, 0, 0.045, 20)
            yield from self._move(pose(*target, 0.18), 0, 0.06, 5)

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        self.robot = state[state.get_object_from_name("robot")][:10]
        self.cube = state[state.get_object_from_name("cube1")][:3]
        return next(self.plan).astype(self.action_space.dtype)
