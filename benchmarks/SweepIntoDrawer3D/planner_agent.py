"""Pull the middle drawer open and sweep the cubes with closed fingertips."""

from collections import deque
from math import acos, atan2, cos, pi, sin

import numpy as np


ROBOT_FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]


def pose(x, y, z, reach=0.816, tilt=0.0):
    """Solve the planar TidyBot arm for a pinch site facing the island."""
    # The base faces -x. Tilt the wrist toward the island to put the
    # fingertips between handle and drawer while keeping the palm clear.
    upper, lower = 0.42076, 0.31436
    dx = reach - 0.1199 - 0.287455 * sin(tilt)
    dz = z + 0.287455 * cos(tilt) - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    wrist = shoulder + bend - pi + tilt
    return np.array([
        x + reach, y + 0.00135, pi, 0, shoulder, pi, -bend, 0, wrist, pi / 2,
    ])


def open_drawer():
    """Yield joint targets, speed bounds and dwell times for the pull."""

    def hook(x, z):
        return pose(x, 0, z, reach=0.55, tilt=0.44)

    yield hook(0.922, 0.392), 0.085, 4
    yield hook(0.916, 0.340), 0.030, 8
    yield hook(1.087, 0.340), 0.009, 4
    yield hook(1.087, 0.395), 0.040, 4
    # Back away before straightening the wrist so the fingers do not
    # push the drawer shut as the arm extends.
    yield hook(1.240, 0.532), 0.085, 4
    yield pose(1.12, 0, 0.548), 0.085, 4


def sweep(state):
    """Sweep the rearmost remaining cube, with room behind it to descend."""
    cubes = [
        (state.get(obj, "x"), state.get(obj, "y"))
        for obj in state
        if obj.name.startswith("cube_") and state.get(obj, "z") > 0.44
    ]
    if not cubes:
        return
    x, y = min(cubes)
    # The countertop edge is at x=0.875. The low target keeps the pads
    # pressed against the counter so they don't ride over a 2 cm cube.
    yield pose(x - 0.036, y, 0.548), 0.085, 4
    yield pose(x - 0.036, y, 0.492), 0.085, 4
    yield pose(0.905, y, 0.492), 0.009, 4
    yield pose(0.905, y, 0.548), 0.085, 4


class Agent:
    """Replan each push after observing the result of the previous one."""

    benchmark_env_id = "kinder/SweepIntoDrawer3D-o5-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.queue = deque(open_drawer())
        self.dwell = self.elapsed = 0

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        action[-1] = 1.0
        if not self.queue:
            self.queue.extend(sweep(state))
        if not self.queue:
            return action

        goal, limit, hold = self.queue[0]
        robot = state.get_object_from_name("robot")
        delta = goal - [state.get(robot, field) for field in ROBOT_FIELDS]
        delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
        action[:-1] = np.clip(delta, -limit, limit)

        if np.max(np.abs(delta)) < 0.018:
            self.dwell += 1
        self.elapsed += 1
        if self.dwell >= hold or self.elapsed >= 125:
            self.queue.popleft()
            self.dwell = self.elapsed = 0
        return action
