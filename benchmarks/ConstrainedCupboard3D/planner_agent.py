"""Top-down grasp and end push for the single-rod TidyBot cupboard task."""

from math import acos, atan2, cos, pi, sin

import numpy as np


ROBOT_FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]


def pose(x, y, z, yaw=0.0):
    """Downward grasp at the pinch site with the base facing the shelf."""
    # The base supplies horizontal travel. Solve the two-link arm in the
    # x-z plane, then use the wrist to point down and align with the rod.
    upper, lower = 0.42076, 0.31436
    dx = 0.54 - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - 0.54, y - 0.00135, 0, 0, shoulder, -pi, -bend, 0,
        shoulder + bend - pi, pi / 2 + yaw,
    ])


def plan(state):
    """Yield joint targets, gripper commands, dwell times and speed limits."""
    rod = state.get_object_from_name("cuboid_0")
    cupboard = state.get_object_from_name("cupboard_1")
    x, y = (state.get(rod, k) for k in ("x", "y"))
    cx, cy = (state.get(cupboard, k) for k in ("x", "y"))

    # Local y is the rod's long axis. Either end can lead, so choose the
    # direction requiring at most a quarter turn to point along world x.
    yaw = 2 * atan2(state.get(rod, "qz"), state.get(rod, "qw")) % pi - pi / 2
    x -= 0.12 * cos(yaw)
    y -= 0.12 * sin(yaw)
    grasp = pose(x, y, 0.035, yaw)
    yield pose(x, y, 0.145, yaw), 0, 6, 0.08
    yield grasp, 0, 8, 0.05
    yield grasp, 1, 25, 0.067
    yield pose(x, y, 0.12, yaw), 1, 6, 0.067

    # Complete the rotation before the tip enters the 8 cm opening. Carry
    # high enough to clear the lip even when the long end sags in the grasp.
    yield pose(cx - 0.52, cy, 0.12), 1, 10, 0.067
    yield pose(cx - 0.34, cy, 0.12), 1, 8, 0.067
    yield pose(cx - 0.311, cy, 0.12), 1, 8, 0.03
    release = pose(cx - 0.311, cy, 0.09)
    yield release, 1, 8, 0.03
    yield release, 0, 35, 0.03

    # The wrist cannot fit through the opening. Back off with open fingers,
    # then close behind the trailing end and slide the rod onto the shelf.
    behind = pose(cx - 0.41, cy, 0.09)
    yield behind, 0, 5, 0.05
    yield behind, 1, 24, 0.05
    yield pose(cx - 0.41, cy, 0.052), 1, 5, 0.05
    yield pose(cx - 0.243, cy, 0.052), 1, 10, 0.012
    yield pose(cx - 0.40, cy, 0.095), 0, 35, 0.05


class Agent:
    """Track poses using observed joint and base positions."""

    benchmark_env_id = "kinder/ConstrainedCupboard3D-o1-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None
        self.target = None
        self.dwell = 0
        self.elapsed = 0
        self.timed_grip = False

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            self.waypoints = plan(state)
            self.target = next(self.waypoints)

        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.target is None:
            return action

        robot = state.get_object_from_name("robot")
        goal, grip, hold, limit = self.target
        delta = goal - [state.get(robot, field) for field in ROBOT_FIELDS]
        delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
        action[:-1] = np.clip(delta, -limit, limit)
        action[-1] = grip

        # Contact forces during a stationary grip change can hold the arm
        # outside its normal tolerance until we lift or withdraw.
        self.elapsed += 1
        if self.timed_grip or np.max(np.abs(delta)) < 0.009:
            self.dwell += 1
        if self.dwell >= hold or self.elapsed >= 160:
            self.target = next(self.waypoints, None)
            self.timed_grip = self.target is not None and np.array_equal(
                self.target[0], goal
            )
            self.elapsed = self.dwell = 0
        return action
