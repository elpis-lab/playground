"""Pack the floor cubes into a box, then carry the box to the table."""

from functools import partial
from math import acos, atan2, cos, pi, sin

import numpy as np


def configuration(x, y, z, yaw=0.0):
    """Choose a base pose and Gen3 arm configuration for a downward grasp."""
    # Fix four arm joints to work in a vertical plane. The two-link inverse
    # kinematics uses the TidyBot shoulder and tool offsets in metres.
    reach, lateral = 0.58, 0.001348
    upper, lower = 0.42076, 0.31436
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    wrist = shoulder + bend - pi
    return np.array([
        x - reach * cos(yaw) + lateral * sin(yaw),
        y - reach * sin(yaw) - lateral * cos(yaw),
        yaw, 0, shoulder, -pi, -bend, 0, wrist, pi / 2,
    ])


def plan(state):
    """Yield configuration targets with gripper commands on arrival."""
    tx, ty, tz = state.get_object_pose("table").position
    table_top = tz + state.get_object_half_extents("table")[2]
    table_right = tx + state.get_object_half_extents("table")[0]
    bx, by, bz = state.get_object_pose("box0").position
    cubes = [state.get_object_pose(obj.name).position for obj in sorted(state)
             if obj.name.startswith("cube")]

    # For scenes on the far side, take the base around the table before
    # lowering the hand. Stay just inside the +/- pi wrap boundary.
    heading, yaw = 1, 0.0
    if bx > table_right or (bx > tx - 0.35 and any(x > table_right for x, _, _ in cubes)):
        heading, yaw = -1, pi - 1e-5
        detour_y = ty + (0.80 if cubes[0][1] > ty else -0.80)
        yield configuration(tx - 0.02, detour_y, 0.52), 0
        yield configuration(tx + 0.45, detour_y, 0.52, yaw), 0
    at = partial(configuration, yaw=yaw)

    # Grasp the midpoint of the short wall farther from the table. If a
    # cube is too near a wall for the fingers to fit, move the box first.
    rim = 0.145 if by > ty else -0.145
    grasp_z = bz + 0.11
    gap = 0.002

    def blocked(cx, cy):
        return any(abs(x - cx) < 0.21 and abs(y - cy) < 0.28 for x, y, _ in cubes)

    if blocked(bx, by):
        yield at(bx, by + rim, 0.28), 0
        yield at(bx, by + rim, grasp_z), -1
        yield at(bx, by + rim, 0.30), 0
        # A second cube in the retreat path can block the box or the base
        # during loading. In that case move sideways away from the table.
        if blocked(bx - heading * 0.38, by):
            by += np.sign(rim) * 0.50
        elif not blocked(bx - heading * 0.19, by):
            bx -= heading * 0.19
        else:
            bx -= heading * 0.38
        yield at(bx, by + rim, 0.30), 0
        grasp_z += gap
        yield at(bx, by + rim, grasp_z), 1
        yield at(bx, by + rim, 0.30), 0

    # The inner floor is 1 cm above the box bottom. Lower the cubes into
    # separate slots with a 2 mm gap above the floor on release.
    floor_z = grasp_z - 0.20
    for (x, y, z), offset in zip(cubes, (0.045, -0.045)):
        slot_y = by + offset
        yield at(x, y, 0.28), 0
        yield at(x, y, z + 0.03), -1
        yield at(x, y, 0.28), 0
        yield at(bx, slot_y, 0.28), 0
        yield at(bx, slot_y, floor_z + z + 0.03 + gap), 1
        yield at(bx, slot_y, 0.28), 0

    # Back away as the arm lifts to compensate for the arc of the wrist
    # near the table edge. The simulator carries both cubes inside the box.
    yield at(bx, by + rim, 0.28), 0
    yield at(bx, by + rim, grasp_z), -1
    yield at(bx - heading * 0.18, by + rim, table_top + 0.25), 0
    yield at(tx, ty + rim, table_top + 0.25), 0
    yield at(tx, ty + rim, table_top + 0.21 + gap), 1
    yield at(tx, ty + rim, table_top + 0.32), 0


class Agent:
    """Track waypoints with bounded base and joint increments."""

    benchmark_env_id = "kinder/Transport3D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            self.waypoints = plan(state)
            self.target = next(self.waypoints)

        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.target is None:
            return action
        base = state.base_pose
        current = np.array([base.x, base.y, base.rot, *state.joint_positions])
        goal, gripper = self.target
        delta = goal - current
        steps = max(1, int(np.ceil(np.max(np.abs(delta) / self.action_space.high[:-1]))))
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = gripper
            self.target = next(self.waypoints, None)
        return action
