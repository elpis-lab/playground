"""Pick and lift a cube from KinDER's Table3D table."""

from math import acos, atan2, cos, pi, sin

import numpy as np


def configuration(x, y, z, roll):
    """Solve planar Kinova IK for a downward-facing gripper at (x, y, z)."""
    # A 68 cm reach keeps the mobile base clear of the near table edge.
    # Lengths and offsets are in metres from the v0 TidyBot and Gen3 links.
    reach = 0.68
    upper, forearm = 0.42076, 0.31436
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - forearm**2) / (2 * upper * forearm))
    shoulder = atan2(dx, dz) - atan2(forearm * sin(bend), upper + forearm * cos(bend))
    return np.array([
        x - reach, y - 0.001348, 0,
        0, shoulder, -pi, -bend, 0, shoulder + bend - pi, roll,
    ])


def plan(state):
    """Pick the front cube, closing the fingers parallel to its exposed face."""
    cubes = sorted(state.get_object_pose(o.name).position for o in state if o.name.startswith("cube"))
    x, y, z = cubes[0]
    roll = pi / 2
    if len(cubes) > 1:
        cx, cy, _ = min(cubes[1:], key=lambda p: (p[0] - x)**2 + (p[1] - y)**2)
        if abs(cy - y) > cx - x and abs(cy - y) < 0.11:
            roll = 0

    # The grasp marker extends 3.5 cm beneath the tool. Leave a 3 cm
    # clearance over the top of the 5 cm cube when closing.
    above = configuration(x, y, z + 0.17, roll)
    yield above, 0
    yield configuration(x, y, z + 0.055, roll), -1
    yield above, 0


class Agent:
    """Follow the pick waypoints with bounded base and arm movements."""

    benchmark_env_id = "kinder/Table3D-o2-v0"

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

        goal, gripper = self.target
        base = state.base_pose
        delta = goal - np.array([base.x, base.y, base.rot, *state.joint_positions])
        steps = max(1, int(np.ceil(np.max(abs(delta) / self.action_space.high[:-1]))))
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = gripper
            self.target = next(self.waypoints, None)
        return action
