"""Vertical pick-and-place planner for kinder/Packing3D-p2-v0."""

from math import acos, atan2, cos, pi, sin

import numpy as np


def configuration(x, y, z):
    """Compute base and arm positions for a downward grasp at (x, y, z)."""
    # With joints 1, 3, 5 and 7 fixed, the Kinova arm reduces to a planar
    # two-link chain. Dimensions in metres from the TidyBot and Gen3 URDFs.
    upper, forearm = 0.42076, 0.31436
    shoulder_x, shoulder_z = 0.1199, 0.27961
    wrist_to_tool = 0.287455
    # Translate the base so that the wrist stays a fixed distance ahead.
    reach, lateral = 0.65, 0.001348
    dx = reach - shoulder_x
    dz = z + wrist_to_tool - shoulder_z
    bend = acos((dx**2 + dz**2 - upper**2 - forearm**2) / (2 * upper * forearm))
    shoulder = atan2(dx, dz) - atan2(forearm * sin(bend), upper + forearm * cos(bend))
    wrist = shoulder + bend - pi
    return np.array([
        x - reach, y - lateral, 0.0,
        0.0, shoulder, -pi, -bend, 0.0, wrist, pi / 2,
    ])


def plan(state):
    """Generate an approach, grasp, carry and release for each part."""
    rack_x, rack_y, rack_z = state.rack_pose.position
    wall_thickness = 0.01
    part_half_height = 0.01
    floor = rack_z - state.rack_half_extents[2] + wall_thickness
    # At this tool height the bottom of a carried part clears even the
    # other part's peg, and a lift fits in a single 0.2-radian action.
    carry_z = 0.235
    # The peg sits over the part centroid, which differs from the body
    # origin on right triangles. Sort along the rack to avoid crossing.
    poses = sorted(state.part_poses.values(), key=lambda pose: pose.position[1])
    if len(poses) != 2:
        raise ValueError("This planner expects the two-part Packing3D-p2 variant")
    # The joint-space lift bows slightly toward +x. Take the farther
    # part first so that the lift moves away from its neighbour.
    picks = sorted(zip(poses, (-1, 1)), key=lambda pick: -pick[0].position[0])
    for index, (pose, side) in enumerate(picks):
        x, y, z = pose.position
        slot = rack_y + side * 0.07
        # Hold the 5 cm peg between the fingers. Keep 2.5 mm clearance
        # above the rack floor, within KinDER's 5 mm support tolerance.
        grasp_offset = 0.065
        release_z = floor + part_half_height + 0.0025 + grasp_offset
        yield configuration(x, y, carry_z), 0
        yield configuration(x, y, z + grasp_offset), -1
        yield configuration(x, y, carry_z), 0
        yield configuration(rack_x, slot, carry_z), 0
        yield configuration(rack_x, slot, release_z), 1
        if index == 0:
            yield configuration(rack_x, slot, carry_z), 0


class Agent:
    """Track the next waypoint using observed joint positions and base pose."""

    benchmark_env_id = "kinder/Packing3D-p2-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            self.waypoints = iter(plan(state))
            self.target = next(self.waypoints)
        base = state.base_pose
        current = np.array([base.x, base.y, base.rot, *state.joint_positions])
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.target is not None:
            goal, gripper = self.target
            delta = goal - current
            steps = int(np.ceil(np.max(np.abs(delta) / self.action_space.high[:-1])))
            action[:-1] = delta / max(steps, 1)
            if steps <= 1:
                action[-1] = gripper
                self.target = next(self.waypoints, None)
        return action
