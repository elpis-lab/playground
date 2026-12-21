"""Side-grasp cylinders with the TidyBot and place them on the top board."""

from collections import deque
from math import acos, atan2, cos, pi, sin

import numpy as np


def configuration(x, y, z, yaw=pi / 2):
    """Solve planar Kinova IK with the fingers straddling an upright cylinder."""
    # Link lengths and shoulder height from the v0 TidyBot-Kinova. Use the
    # mobile base to keep the wrist 34 cm ahead of the shoulder at all heights.
    upper, forearm = 0.42076, 0.31436
    dx, dz = 0.34, z - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - forearm**2) / (2 * upper * forearm))
    shoulder = atan2(dx, dz) - atan2(forearm * sin(bend), upper + forearm * cos(bend))
    # Base to shoulder, shoulder to wrist, wrist to tool, then 15 mm from
    # the tool center to the cylinder axis to leave clearance for the palm.
    reach = 0.1199 + dx + 0.287455 + 0.015
    lateral = 0.00135
    return np.array([
        x - reach * cos(yaw) + lateral * sin(yaw),
        y - reach * sin(yaw) - lateral * cos(yaw),
        yaw, 0, shoulder, -pi, -bend, 0, shoulder + bend - pi / 2, pi / 2,
    ])


def select_pick(points):
    """Prefer a straight approach from the shelf front, turning for close pairs."""
    for yaw in sorted(np.arange(-11, 13) * pi / 12, key=lambda a: abs(a - pi / 2)):
        for x, y in points:
            # A neighbor must be beyond the fingertips or clear the side of
            # the open gripper and wrist throughout the approach and lift.
            if all(
                (u - x) * cos(yaw) + (v - y) * sin(yaw) > 0.046
                or abs((v - y) * cos(yaw) - (u - x) * sin(yaw)) > 0.13
                for u, v in points if (u, v) != (x, y)
            ):
                return x, y, yaw
    raise ValueError("No clear approach to the cylinders")


def plan(state):
    """Build pick, lift, insertion and withdrawal waypoints from the scene."""
    sx, sy, sz = state.get_object_pose("shelf").position
    # Four boards, 254 mm clear spacing. Release inside the 5 mm support band.
    top = sz + 3 * (0.254 + 0.0127) + 0.0127 / 2
    grasp_z = 0.11
    points = sorted(
        state.get_object_pose(o.name).position[:2]
        for o in state if o.name.startswith("cylinder")
    )
    count = len(points)
    for i in range(count):
        x, y, yaw = select_pick(points)
        points.remove((x, y))
        yield configuration(x, y, 0.4, yaw), 0
        yield configuration(x, y, 0.21, yaw), 0
        yield configuration(x, y, grasp_z, yaw), -1
        yield configuration(x, y, 0.21, yaw), 0
        yield configuration(x, y, 0.4, yaw), 0

        slot = sx + 0.18 * (i - (count - 1) / 2)
        place_z = grasp_z + top + 0.0025
        outside = configuration(slot, sy - 0.24, place_z)
        yield outside, 0
        yield configuration(slot, sy - 0.07, place_z), 1
        if points:
            yield outside, 0


class Agent:
    """Track the planned waypoints using the current base and joint positions."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = deque()

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if not self.waypoints:
            self.waypoints.extend(plan(state))
        goal, grip = self.waypoints[0]
        base = state.base_pose
        delta = goal - np.array([base.x, base.y, base.rot, *state.joint_positions])
        steps = max(1, int(np.ceil(np.max(abs(delta) / self.action_space.high[:-1]))))
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = grip
            self.waypoints.popleft()
        return action
