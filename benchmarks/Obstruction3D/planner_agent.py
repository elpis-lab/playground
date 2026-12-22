"""Top-down pick-and-place for KinDER's Obstruction3D table."""

from math import acos, atan2, cos, pi, sin

import numpy as np


TABLE_Z = 0.075
CARRY_Z = 0.265
# The grasp marker extends 35 mm below the tool frame. Keep its bottom
# just inside the object and open the fingers within 5 mm of the support.
GRASP_HEIGHT = 0.032
RELEASE_GAP = 0.0025


def configuration(xy, z, roll):
    """Solve planar Kinova IK for a downward-facing gripper at (x, y, z)."""
    # Translate the base with the object. At a fixed 69 cm reach, joints
    # 2, 4 and 6 suffice for a lift with a constant tool orientation.
    reach = 0.69
    upper, forearm = 0.42076, 0.31436
    # Shoulder and tool offsets from the TidyBot / Gen3 geometry in v0.
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.27961
    bend = acos((dx**2 + dz**2 - upper**2 - forearm**2) / (2 * upper * forearm))
    shoulder = atan2(dx, dz) - atan2(forearm * sin(bend), upper + forearm * cos(bend))
    return np.array([
        xy[0] - reach, xy[1] - 0.001348, 0,
        0, shoulder, -pi, -bend, 0, shoulder + bend - pi, roll,
    ])


def parking_spot(start, occupied):
    """Find a nearby clear spot on the table, including space for the fingers."""
    candidates = (
        np.array([x, y])
        for x in (0.17, 0.30, 0.43)
        for y in (-0.33, -0.17, 0, 0.17, 0.33)
    )
    clear = (p for p in candidates if all(np.linalg.norm(p - q) > 0.14 for q in occupied))
    return min(clear, key=lambda p: np.linalg.norm(p - start))


def choose_grasp(name, centers, half_sizes):
    """Align the fingers parallel to the separating face of the closest block."""
    nearest = np.inf
    away = np.zeros(2)
    roll = pi / 2
    for other, center in centers.items():
        if other == name:
            continue
        delta = centers[name] - center
        gaps = np.abs(delta) - half_sizes[other][:2]
        axis = np.argmax(gaps)
        if gaps[axis] < nearest and gaps[axis] < 0.09:
            nearest = gaps[axis]
            away = np.zeros(2)
            away[axis] = np.sign(delta[axis])
            roll = pi / 2 if axis == 0 else 0
    # In a tight cluster move slightly outward as the lift begins. Otherwise
    # interpolating in joint space can bow into the adjacent obstacle.
    offset = 0.008 * away
    retreat = 0.009 * away if nearest < 0.05 else np.zeros(2)
    return roll, offset, retreat


def waypoints(state):
    """Clear the goal from tallest obstruction to shortest, then place the block."""
    obstacles = [obj.name for obj in state if obj.name.startswith("obstruction")]
    names = obstacles + ["target_block"]
    centers = {n: np.array(state.get_object_pose(n).position[:2]) for n in names}
    half_sizes = {n: state.get_object_half_extents(n) for n in names}
    tops = {n: state.get_object_pose(n).position[2] + half_sizes[n][2] for n in names}
    goal = np.array(state.target_region_pose.position[:2])
    goal_top = state.target_region_pose.position[2] + state.target_region_half_extents[2]
    occupied = [goal, *centers.values()]

    for name in sorted(obstacles, key=tops.get, reverse=True) + ["target_block"]:
        start = centers[name]
        if name == "target_block":
            destination, support = goal, goal_top
        else:
            if np.max(np.abs(start - goal)) > 0.12:
                continue
            destination = parking_spot(start, occupied)
            occupied.append(destination)
            support = TABLE_Z

        roll, offset, retreat = choose_grasp(name, centers, half_sizes)
        pickup = start + offset
        release = destination + offset
        pick_z = tops[name] + GRASP_HEIGHT
        place_z = support + 2 * half_sizes[name][2] + GRASP_HEIGHT + RELEASE_GAP

        yield configuration(pickup, CARRY_Z, roll), 0
        yield configuration(pickup, pick_z, roll), -1
        if retreat.any():
            yield configuration(pickup + retreat, pick_z + 0.025, roll), 0
        yield configuration(pickup + retreat, CARRY_Z, roll), 0
        yield configuration(release, CARRY_Z, roll), 0
        yield configuration(release, place_z, roll), 1
        yield configuration(release, CARRY_Z, roll), 0
        centers[name] = destination


class Agent:
    """Track waypoints with bounded base and joint deltas from the observation."""

    benchmark_env_id = "kinder/Obstruction3D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.plan = iter(())
        self.target = None

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.target is None:
            self.target = next(self.plan, None)
            if self.target is None:
                # A missed grasp can leave the episode running after the last
                # waypoint. Recompute the transfers using the latest poses.
                self.plan = waypoints(state)
                self.target = next(self.plan)
        goal, gripper = self.target
        base = state.base_pose
        delta = goal - np.array([base.x, base.y, base.rot, *state.joint_positions])
        steps = max(1, int(np.ceil(np.max(abs(delta) / self.action_space.high[:-1]))))
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = gripper
            self.target = None
        return action
