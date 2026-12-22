"""Top-down grasps and shelf insertions for the TidyBot cupboard tasks."""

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


def long_axis(state, rod):
    """World direction of the rod, including tilt and rolls onto another face."""
    w, x, y, z = (state.get(rod, key) for key in ("qw", "qx", "qy", "qz"))
    return np.array([2 * (x * y - w * z), 1 - 2 * (x * x + z * z), 2 * (y * z + w * x)])


def grasp_choice(state, rod):
    """Choose an exposed end and its observed height for a downward grasp."""
    axis = long_axis(state, rod)
    yaw = (atan2(axis[1], axis[0]) + pi / 2) % pi - pi / 2
    direction = 1 if np.dot(axis[:2], [cos(yaw), sin(yaw)]) > 0 else -1
    center = np.array([state.get(rod, key) for key in ("x", "y", "z")])
    others = [obj for obj in state if obj.name.startswith("cuboid_") and obj != rod]

    def clearance(sign):
        point = center - sign * 0.125 * axis
        distances = []
        for other in others:
            other_axis = long_axis(state, other)
            delta = point - np.array([state.get(other, key) for key in ("x", "y", "z")])
            along = np.clip(delta @ other_axis, -0.15, 0.15)
            distances.append(np.linalg.norm(delta - along * other_axis) - 0.015)
        return min(distances, default=1.0)

    # Prefer a small rotation unless the other end avoids a nearby rod.
    usual, alternate = clearance(direction), clearance(-direction)
    if usual < 0.08 and alternate > usual + 0.02:
        direction = -direction
        yaw = (yaw + 2 * pi) % (2 * pi) - pi
    return center - direction * 0.125 * axis, yaw


def placed(state, index, count):
    """Check the rod center against its designated shelf region."""
    rod = state.get_object_from_name(f"cuboid_{index}")
    cupboard = state.get_object_from_name(f"cupboard_{1 if count <= 2 else index}")
    floor = state.get(cupboard, "z") + (0.14 if count >= 3 and index < 3 else 0.02)
    return (abs(state.get(rod, "x") - state.get(cupboard, "x")) <= 0.15
            and abs(state.get(rod, "y") - state.get(cupboard, "y")) <= 0.05
            and floor <= state.get(rod, "z") <= floor + 0.4)


def plan(state, index, count):
    """Yield joint targets, gripper commands, dwell times and speed limits."""
    rod = state.get_object_from_name(f"cuboid_{index}")
    cupboard = state.get_object_from_name(f"cupboard_{1 if count <= 2 else index}")
    # In o3–o6 the first three rods go on shelf 1. Its floor is one
    # opening (10 cm) and one shelf (2 cm) above the bottom surface.
    height = 0.12 if count >= 3 and index < 3 else 0
    # In o2 both rods share the same narrow shelf. Stack the second.
    if count == 2:
        other = state.get_object_from_name(f"cuboid_{1 - index}")
        if state.get(other, "x") > state.get(cupboard, "x") - 0.15:
            height = 0.03
    x, y = (state.get(rod, k) for k in ("x", "y"))
    cx, cy = (state.get(cupboard, k) for k in ("x", "y"))

    axis = long_axis(state, rod)
    # Local y is the rod's long axis. Either end can lead, so choose the
    # direction requiring at most a quarter turn to point along world x.
    yaw = 2 * atan2(state.get(rod, "qz"), state.get(rod, "qw")) % pi - pi / 2
    if count == 1:
        yield from single_rod_plan(x, y, yaw, cx, cy)
        return

    # Use the actual endpoint height for tilted or stacked rods. Carry
    # above the remaining rods, then insert beyond the shelf edge.
    (x, y, end_z), yaw = grasp_choice(state, rod)
    grasp_z = max(0.035, end_z + 0.02)
    grasp = pose(x, y, grasp_z, yaw)
    yield pose(x, y, max(0.16, grasp_z + 0.08), yaw), 0, 3, 0.099
    yield grasp, 0, 3, 0.099
    yield grasp, 1, 8, 0.099
    if state.get(rod, "x") + 0.15 * abs(axis[0]) > cx - 0.17:
        # A failed insertion can lodge the tip below a shelf. Pull it out
        # at its observed height before lifting past the shelf above it.
        x -= 0.30
        yield pose(x, y, grasp_z, yaw), 1, 8, 0.04
    yield pose(x, y, max(0.16 + height, grasp_z + 0.1), yaw), 1, 3, 0.085
    yield pose(cx - 0.52, cy, 0.16 + height), 1, 6, 0.067
    release = pose(cx - 0.23, cy, 0.092 + height)
    yield release, 1, 4, 0.05
    yield release, 0, 9, 0.05
    yield pose(cx - 0.43, cy, 0.11 + height), 0, 2, 0.08


def single_rod_plan(x, y, yaw, cx, cy):
    """Follow the original deeper placement using a final push."""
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

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None
        self.target = None
        self.dwell = 0
        self.elapsed = 0
        self.timed_grip = False
        self.attempts = {}

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            rods = [obj for obj in state if obj.name.startswith("cuboid_")]
            rods.sort(key=lambda obj: state.get(obj, "x"))
            self.pending = [int(obj.name.split("_")[1]) for obj in rods]
            self.count = len(rods)
            self.waypoints = plan(state, self.pending.pop(0), self.count)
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
            if self.target is None and not self.pending and self.count > 1:
                # Revisit missed placements using fresh observations after
                # other rods have been removed from the crowded pickup area.
                for index in range(self.count):
                    if not placed(state, index, self.count) and self.attempts.get(index, 0) < 6:
                        self.attempts[index] = self.attempts.get(index, 0) + 1
                        self.pending.append(index)
            if self.target is None and self.pending:
                self.waypoints = plan(state, self.pending.pop(0), self.count)
                self.target = next(self.waypoints)
            self.timed_grip = self.target is not None and np.array_equal(
                self.target[0], goal
            )
            self.elapsed = self.dwell = 0
        return action
