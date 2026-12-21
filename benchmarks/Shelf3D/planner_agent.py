"""Place two cubes on the third level of the TidyBot cupboard."""

from math import acos, atan2, cos, pi, sin

import numpy as np


FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]


def pose(x, y, z, tilt=0.0):
    """Solve for a pinch point, tilting toward the shelf from vertical."""
    # TidyBot Gen3 link lengths and wrist-to-pinch distance in metres.
    upper, lower, hand = 0.42076, 0.31436, 0.287455
    # Keep the wrist 54 cm ahead of the mobile base. The base accounts
    # for the extra horizontal reach as the hand pitches forward.
    dx = 0.54 - 0.1199
    dz = z + hand * cos(tilt) - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - 0.54 - hand * sin(tilt), y - 0.00135, 0, 0, shoulder, -pi,
        -bend, 0, shoulder + bend - pi + tilt, pi / 2,
    ])


def plan(state):
    """Yield joint targets, gripper settings, dwell steps and speed limits."""
    shelf = state.get_object_from_name("cupboard_1")
    sx, sy, sz = (state.get(shelf, axis) for axis in "xyz")
    # The third board has two clearances below it and three thicknesses.
    surface = sz + 2 * 0.254 + 3 * 0.0127
    for name, offset in [("cube1", -0.12), ("cube2", 0.12)]:
        cube = state.get_object_from_name(name)
        x, y = (state.get(cube, axis) for axis in "xy")
        grasp = pose(x, y, 0.032)
        hover = pose(x, y, 0.2)
        yield hover, 0, 6, 0.09
        yield grasp, 0, 7, 0.05
        yield grasp, 1, 22, 0.05
        yield hover, 1, 6, 0.045

        # Rotate around the finger closing axis before insertion so the
        # wrist clears the roof. Allow for the cube hanging below the pinch.
        approach = pose(sx - 0.32, sy + offset, surface + 0.088, 1.1)
        drop = pose(sx - 0.052, sy + offset, surface + 0.064, 1.1)
        yield approach, 1, 9, 0.033
        yield drop, 1, 8, 0.025
        yield drop, 0, 21, 0.025
        yield approach, 0, 6, 0.05


class Agent:
    """Track a pick-and-place plan using the observed base and arm joints."""

    benchmark_env_id = "kinder/Shelf3D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None
        self.target = None
        self.dwell = 0
        self.grip_change = False

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            self.waypoints = plan(state)
            self.target = next(self.waypoints)

        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.target is None:
            return action
        target, grip, wait, speed = self.target
        robot = state.get_object_from_name("robot")
        delta = target - [state.get(robot, field) for field in FIELDS]
        delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
        action[:-1] = np.clip(delta, -speed, speed)
        action[-1] = grip

        # Finger contact can briefly displace the arm when closing on a
        # cube. Hold the same target for a fixed time during grip changes.
        if self.grip_change or np.max(np.abs(delta)) < 0.012:
            self.dwell += 1
        if self.dwell >= wait:
            self.target = next(self.waypoints, None)
            self.grip_change = self.target is not None and self.target[1] != grip
            self.dwell = 0
        return action
