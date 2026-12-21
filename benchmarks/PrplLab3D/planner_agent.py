"""Top-down pick and place for the two floor blocks in PrplLab3D."""

from math import acos, atan2, cos, pi, sin

import numpy as np


def configuration(x, y, z, roll):
    """Return the mobile base and seven joint positions for a downward grasp."""
    # Keep the arm in its vertical plane. The base supplies the translation
    # and the last joint compensates for yaw to align the fingers with the block.
    yaw, reach, lateral = 1.05, 0.54, 0.00135
    # Kinova link lengths, shoulder offsets and wrist-to-tool distance in metres.
    upper, lower = 0.42076, 0.31436
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    wrist = shoulder + bend - pi
    return np.array([
        x - reach * cos(yaw) + lateral * sin(yaw),
        y - reach * sin(yaw) - lateral * cos(yaw),
        yaw, 0, shoulder, -pi, -bend, 0, wrist, pi / 2 - yaw + roll,
    ])


def plan(state):
    """Keep blocks level and use a separate landing spot for each one."""
    cubes = sorted(o for o in state if o.name.startswith("cube"))
    if len(cubes) not in (1, 2):
        raise ValueError("Expected one or two PrplLab3D blocks")
    # Countertop1_link on the lab fixture, relative to the lab origin.
    lab_x, lab_y, lab_z = state.get_object_pose("prpl_lab").position
    counter_z = lab_z + 0.8276
    for i, cube in enumerate(cubes):
        x, y, z = state.get_object_pose(cube.name).position
        offset_x = offset_y = roll = 0.0
        if i + 1 < len(cubes):
            other = state.get_object_pose(cubes[i + 1].name).position
            dx, dy = x - other[0], y - other[1]
            if abs(dx) < 0.07 and abs(dy) < 0.105:
                # Pinch the exposed corner so the outer finger can pass
                # around the adjacent block. Preserve this offset at release.
                sx, sy = np.sign(dx), np.sign(dy)
                offset_x, offset_y = sx * 0.042, sy * 0.012
                roll = sx * sy * 0.75

        def pose(px, py, pz):
            return configuration(px + offset_x, py + offset_y, pz, roll)

        slot_x, slot_y = lab_x + 2.77 + 0.17 * i, lab_y - 0.51
        approach = pose(x, y, z + 0.135)
        transit = pose(slot_x, slot_y - 0.31, counter_z + 0.1124)
        above = pose(slot_x, slot_y, counter_z + 0.1124)
        # The grasp marker sits 3 cm above the centre. Leave a 2 mm gap
        # at release to avoid penetration of the countertop collision mesh.
        yield approach, 0
        yield pose(x, y, z + 0.03), -1
        yield approach, 0
        yield transit, 0
        yield above, 0
        yield pose(slot_x, slot_y, counter_z + z + 0.03 + 0.002), 1
        if i + 1 < len(cubes):
            yield above, 0
            yield transit, 0


class Agent:
    """Track waypoints using the observed robot state and action limits."""

    benchmark_env_id = "kinder/PrplLab3D-o2-v0"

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
        joints = np.array([base.x, base.y, base.rot, *state.joint_positions])
        goal, gripper = self.target
        delta = goal - joints
        steps = max(1, int(np.ceil(np.max(np.abs(delta) / self.action_space.high[:-1]))))
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = gripper
            self.target = next(self.waypoints, None)
        return action
