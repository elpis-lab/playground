"""Top-down analytical grasp planner for a desk-mounted Franka FR3."""

from math import acos, atan2, cos, hypot, sin

import numpy as np


def configuration(x, y, z):
    """Compute arm joints for a downward, axis-aligned grasp in the mount frame."""
    # With joints 3 and 5 straight, shoulder, elbow and wrist are coplanar.
    # Account for the offsets of the elbow, flange and gripper pads in fr3.xml.
    azimuth = atan2(y, x)
    radial = hypot(x, y) - 0.088
    vertical = z + 0.107 + 0.146 - 0.333
    upper = hypot(0.316, 0.0825)
    lower = hypot(0.384, 0.0825)
    bend = acos((radial**2 + vertical**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(radial, vertical) - atan2(
        lower * sin(bend), upper + lower * cos(bend)
    ) - atan2(0.0825, 0.316)
    elbow = -bend - atan2(0.0825, 0.316) - atan2(0.0825, 0.384)
    return np.array([azimuth, shoulder, 0, elbow, 0, shoulder - elbow, azimuth])


class Agent:
    """Pick the cube and carry it to the middle of the desk's goal region."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.plan = None
        self.hold = 0

    def make_plan(self, state):
        robot = state.get_object_from_name("robot")
        cube = state.get_object_from_name("cube1")
        desk = state.get_object_from_name("desk_1")
        bx, by = [state.get(robot, f"pos_base_{axis}") for axis in "xy"]
        x, y = state.get(cube, "x") - bx, state.get(cube, "y") - by
        gx, gy = state.get(desk, "x") + 0.05 - bx, state.get(desk, "y") + 0.195 - by
        # KinDER fixes the mount at the desk's nominal height.
        z = state.get(cube, "z") - 0.75 + 0.010
        grasp = configuration(x, y, z)
        lift = configuration(x, y, z + 0.10)
        carry = configuration(gx, gy, z + 0.10)
        place = configuration(gx, gy, z + 0.02)
        return [
            (lift, 0, 4), (grasp, 0, 5), (grasp, 1, 10),
            (lift, 1, 4), (carry, 1, 4), (place, 1, 4), (place, 0, 12),
        ]

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.plan is None:
            self.plan = self.make_plan(state)
            self.rest = self.plan[-1]
        robot = state.get_object_from_name("robot")
        q = np.array([state.get(robot, f"pos_arm_joint{i}") for i in range(1, 8)])
        goal, grip, duration = self.plan[0] if self.plan else self.rest
        delta = goal - q
        self.hold = self.hold + 1 if np.max(np.abs(delta)) < 0.02 else 0
        if self.plan and self.hold >= duration:
            self.plan.pop(0)
            self.hold = 0
        return np.append(np.clip(delta, -0.06, 0.06), grip).astype(self.action_space.dtype)
