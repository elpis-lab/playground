"""Lift each cube over the barrier and toss it into the bin with TidyBot."""

from dataclasses import dataclass
from math import acos, atan2, cos, pi, sin, sqrt

import numpy as np


ROBOT_FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]
LATERAL_OFFSET = 0.00135


@dataclass(frozen=True)
class Waypoint:
    pose: np.ndarray
    close: bool
    dwell: int
    arm_limit: float = 0.07
    base_limit: float = 0.025
    timed: bool = False


def grasp_pose(x, y, z, yaw):
    """Solve the two-link arm in the vertical plane for a downward pinch."""
    upper, lower = 0.42076, 0.31436
    reach = 0.54
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - reach, y - LATERAL_OFFSET, 0, 0, shoulder, pi, -bend, 0,
        shoulder + bend - pi, pi / 2 + yaw,
    ])


def plan(state, cube_name, offset=0.0):
    """Align with the faces of the resting cube, then face the bin."""
    cube = state.get_object_from_name(cube_name)
    target = state.get_object_from_name("bin_0")
    x, y = (state.get(cube, axis) for axis in ("x", "y"))
    bx, by = (state.get(target, axis) for axis in ("x", "y"))
    yaw = 2 * atan2(state.get(cube, "qz"), state.get(cube, "qw"))
    grasp = grasp_pose(x, y, 0.035, yaw)

    # The fully extended arm and cube reach 1.16 m beyond the base.
    # Leave 21 cm for free flight and extend high to clear the barrier
    # before lowering the arm to the nearly horizontal launch pose.
    # With a second cube, launch farther back to keep the mobile
    # base clear of the next grasp. Aim at separate halves of the bin.
    base_x = bx - 1.16 - (0.48 if offset else 0.21)
    by += offset
    high = np.array([
        base_x, by - LATERAL_OFFSET, 0, 0, 0.82, pi, 0, 0, 0, pi / 2,
    ])
    launch = high.copy()
    launch[4] = 1.54
    return [
        Waypoint(grasp_pose(x, y, 0.15, yaw), False, 5, 0.09, 0.07),
        Waypoint(grasp, False, 7),
        Waypoint(grasp, True, 25, timed=True),
        Waypoint(grasp_pose(x, y, 0.28, yaw), True, 5),
        Waypoint(grasp_pose(x, y, 0.42, 0), True, 5),
        Waypoint(high, True, 4, 0.095),
        Waypoint(launch, True, 10, 0.09),
    ]


class Agent:
    """Track joint targets and compute a forward impulse at release."""

    benchmark_env_id = "kinder/Tossing3D-o1-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None
        self.index = 0
        self.dwell = 0

    def _next_throw(self, state):
        self.cube_name = self.remaining.pop(0)
        offset = -0.05 if self.remaining else (0.05 if self.waypoints else 0.0)
        self.waypoints = plan(state, self.cube_name, offset)
        self.index = self.dwell = 0

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            # Throw the cube closest to the approach path first.
            cubes = [o for o in state if o.name.startswith("cube_")]
            cubes.sort(key=lambda o: state.get(o, "x"))
            self.remaining = [o.name for o in cubes]
            self._next_throw(state)
        elif self.index > len(self.waypoints) and self.remaining:
            self._next_throw(state)
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.index == len(self.waypoints):
            cube = state.get_object_from_name(self.cube_name)
            target = state.get_object_from_name("bin_0")
            # Release from rest. Aim for the cube centre 4.5 cm above
            # the bin base (2 cm floor plus the cube's half height).
            drop = state.get(cube, "z") - state.get(target, "z") - 0.045
            if drop > 0:
                flight_time = sqrt(2 * drop / 9.81)
                speed = (state.get(target, "x") - state.get(cube, "x")) / flight_time
                # At 10 Hz, a 1 cm base command during opening imparts
                # about 0.167 m/s to the cube in this arm configuration.
                action[0] = np.clip(speed / 16.7, 0, self.action_space.high[0])
            self.index += 1
        elif self.index < len(self.waypoints):
            goal = self.waypoints[self.index]
            robot = state.get_object_from_name("robot")
            delta = goal.pose - [state.get(robot, field) for field in ROBOT_FIELDS]
            delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
            action[:2] = np.clip(delta[:2], -goal.base_limit, goal.base_limit)
            action[2:10] = np.clip(delta[2:], -goal.arm_limit, goal.arm_limit)
            action[-1] = goal.close
            # Allow a fixed closing time despite contact forces at the floor.
            if goal.timed or np.max(np.abs(delta)) < 0.012:
                self.dwell += 1
            if self.dwell >= goal.dwell:
                self.index += 1
                self.dwell = 0
        return action
