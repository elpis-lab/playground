"""Feedback pick-and-place controller for the standard three-cube balance task."""

from math import acos, atan2, cos, pi, sin

import numpy as np


CUBES = ("large_block", "small_block_1", "small_block_2")
ROBOT_FIELDS = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
    f"pos_arm_joint{i}" for i in range(1, 8)
]


def configuration(x, y, z, roll):
    """Solve for the mobile base and a downward grasp aligned with the cube."""
    # Gen3 link lengths, shoulder and fingertip offsets in metres.
    yaw, reach, lateral = 1.05, 0.54, 0.00135
    upper, lower = 0.42076, 0.31436
    dx = reach - 0.1199
    dz = z + 0.287455 - 0.67961
    bend = acos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = atan2(dx, dz) - atan2(lower * sin(bend), upper + lower * cos(bend))
    return np.array([
        x - reach * cos(yaw) + lateral * sin(yaw),
        y - reach * sin(yaw) - lateral * cos(yaw),
        yaw, 0, shoulder, -pi, -bend, 0, shoulder + bend - pi, pi / 2 - yaw + roll,
    ])


class Agent:
    """Move observed cubes to mass-balanced beam slots with a physical gripper."""

    benchmark_env_id = "kinder/BalanceBeam3D-o3-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.queue = None
        self.index = 0
        self.dwell = 0
        self.elapsed = 0
        self.retries = 0
        self.failed = False
        self.failure_reason = None

    def make_plan(self, state):
        """Construct grasp, lift, carry, release and settle targets."""
        objects = {obj.name: obj for obj in state}
        beam = objects["seesaw_1"]
        bx, by = [state.get(beam, field) for field in ("x", "y")]
        queue = []
        for name, shift in zip(CUBES, (0.0, -0.085, 0.085)):
            obj = objects[name]
            x, y, z = [state.get(obj, field) for field in ("x", "y", "z")]
            qw, qx, qy, qz = [
                state.get(obj, field) for field in ("qw", "qx", "qy", "qz")
            ]
            yaw = np.arctan2(
                2 * (qw * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz)
            )

            def pose(px, py, pz):
                return configuration(px, py, pz, yaw)

            queue.extend([
                (pose(x, y, 0.2), 0.0, 3),
                (pose(x, y, z + 0.012), 0.0, 8),
                (pose(x, y, z + 0.012), 1.0, 25),
                (pose(x, y, 0.22), 1.0, 8),
                (pose(bx, by + shift, 0.32), 1.0, 8),
                (pose(bx, by + shift, 0.32), 0.0, 20),
                (pose(bx, by + shift, 0.32), 0.0, 20),
                (pose(bx, by + shift, 0.32), 0.0, 5),
            ])
        return queue

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if self.queue is None:
            self.queue = self.make_plan(state)
        robot = next(obj for obj in state if "robot" in obj.type.name)
        q = np.array([state.get(robot, field) for field in ROBOT_FIELDS])
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        if self.failed or self.index >= len(self.queue):
            return action

        # Keep checking the cube during transport. It can slip out even when
        # the initial lift succeeded. Wait for a falling cube to land first.
        if self.index % 8 == 4:
            obj = state.get_object_from_name(CUBES[self.index // 8])
            if state.get(obj, "z") < 0.03:
                self.retries += 1
                if self.retries > 2:
                    self.failed = True
                    self.failure_reason = "failed_lift"
                    return action
                fresh = self.make_plan(state)
                self.index -= 4
                self.queue[self.index:] = fresh[self.index:]
                self.dwell = 0
                self.elapsed = 0

        goal, grip, hold = self.queue[self.index]
        delta = goal - q
        delta[2:] = (delta[2:] + np.pi) % (2 * np.pi) - np.pi
        action[:10] = np.clip(delta, -0.07, 0.07)
        if self.index % 8 == 4:
            # A lateral jolt at the start of a carry can eject a small cube.
            action[:2] = np.clip(delta[:2], -0.03, 0.03)
        action[-1] = grip
        self.elapsed += 1
        # Closing or opening at an already-reached pose can introduce a small
        # contact-induced tracking error. Give the gripper time to move, then
        # let the following observed lift determine whether the grasp worked.
        timed_gripper_phase = self.index % 8 in (2, 5, 6, 7)
        if timed_gripper_phase or np.max(np.abs(delta)) < 0.025:
            self.dwell += 1
            if self.dwell >= hold:
                self.index += 1
                self.dwell = 0
                self.elapsed = 0
        else:
            self.dwell = 0
        if self.elapsed >= 300:
            self.failed = True
            self.failure_reason = "motion_timeout"
        return action
