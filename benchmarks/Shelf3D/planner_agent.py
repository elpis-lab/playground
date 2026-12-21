"""Place cubes on the third level of the TidyBot cupboard."""

from math import acos, atan2, cos, pi, sin

import numpy as np


FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]


def pose(x, y, z, tilt=0.0, reach=0.48):
    """Solve for a pinch point, tilting toward the shelf from vertical."""
    # TidyBot Gen3 link lengths and wrist-to-pinch distance in metres.
    upper, lower, hand = 0.42076, 0.31436, 0.287455
    # Reach is the wrist's horizontal distance from the base. The pinch
    # point extends farther forward as the hand pitches toward the shelf.
    dx = reach - 0.1199
    dz = z + hand * cos(tilt) - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - reach - hand * sin(tilt), y - 0.00135, 0, 0, shoulder, -pi,
        -bend, 0, shoulder + bend - pi + tilt, pi / 2,
    ])


def plan(state):
    """Yield joint targets, gripper settings, dwell steps and speed limits."""
    shelf = state.get_object_from_name("cupboard_1")
    sx, sy, sz = (state.get(shelf, axis) for axis in "xyz")
    # The third board has two clearances below it and three thicknesses.
    surface = sz + 2 * 0.254 + 3 * 0.0127
    cubes = sorted(o for o in state if o.name.startswith("cube"))
    # Keep the fingers clear of previous placements and the side panels.
    # For six and eight cubes, fill the back row before the front row.
    width = len(cubes) if len(cubes) <= 4 else len(cubes) // 2
    span = min(0.19, 0.12 * (width - 1))
    offsets = np.linspace(-span, span, width)
    for i, cube in enumerate(cubes):
        offset = offsets[i % width]
        depth = -0.052 if len(cubes) <= 4 else (0.025 if i < width else -0.085)
        x, y = (state.get(cube, axis) for axis in "xy")
        grasp = pose(x, y, 0.032)
        hover = pose(x, y, 0.088)
        yield hover, 0, 1, 0.099
        yield grasp, 0, 2, 0.099
        yield grasp, 1, 6, 0.099
        yield hover, 1, 1, 0.099

        # Rotate around the finger closing axis before insertion so the
        # wrist clears the roof. Allow for the cube hanging below the pinch.
        approach = pose(sx - 0.32, sy + offset, surface + 0.063, 1.46, 0.72)
        drop = pose(sx + depth, sy + offset, surface + 0.055, 1.46, 0.72)
        yield approach, 1, 2, 0.099
        yield drop, 1, 3, 0.075
        yield drop, 0, 6, 0.075
        # A previous lift can bump another cube. Refresh the scene before
        # computing the next grasp, once the arm has withdrawn.
        state = yield approach, 0, 1, 0.09


class Agent:
    """Track a pick-and-place plan using the observed base and arm joints."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = None
        self.target = None
        self.dwell = 0
        self.grip_change = False

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.waypoints is None:
            self.waypoints = plan(state)
            self.target = next(self.waypoints)

        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.target is None:
            return action
        target, grip, wait, speed = self.target
        robot = state.get_object_from_name("robot")
        delta = target - [state.get(robot, field) for field in FIELDS]
        delta[2:] = (delta[2:] + pi) % (2 * pi) - pi
        action[:-1] = np.clip(delta, -speed, speed)
        action[-1] = grip

        # Finger contact can briefly displace the arm when closing on a
        # cube. Hold the same target for a fixed time during grip changes.
        if self.grip_change or np.max(np.abs(delta)) < 0.012:
            self.dwell += 1
        if self.dwell >= wait:
            try:
                self.target = self.waypoints.send(state)
            except StopIteration:
                self.target = None
            self.grip_change = self.target is not None and self.target[1] != grip
            self.dwell = 0
        return action
