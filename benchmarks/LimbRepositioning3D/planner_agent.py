"""Feedback torque control for KinDER's seated left arm."""

import weakref

import numpy as np
from kinder.envs.dynamic3d.limbrepositioning3d import (
    ObjectCentricLimbRepositioning3DEnv,
)
from kinder.envs.kinematic3d.utils import extend_joints_to_include_fingers


class Agent:
    """Fit local inverse dynamics to track a damped limb motion."""

    benchmark_env_id = "kinder/LimbRepositioning3D-wheelchair-left-arm-v0"

    def __init__(self, *, observation_space, action_space, seed: int):
        # An independent DIRECT client, initialized from the variant geometry.
        # The measured joint poses on the first call determine the actual weld.
        self.model = ObjectCentricLimbRepositioning3DEnv(variant="wheelchair-left-arm")
        weakref.finalize(self, self.model.close)
        self.grasp_initialized = False
        self.torque_limits = action_space.high

    def _linearize(self, robot_q, robot_v, limb_q, limb_v):
        """Estimate joint acceleration as drift + response @ torque."""
        robot = self.model.robot.arm
        limb = self.model.limb
        position = extend_joints_to_include_fingers(robot_q.tolist())
        velocity = extend_joints_to_include_fingers(robot_v.tolist())

        def predict(torque):
            # Start every probe from the same observed state. Keep the weld
            # fixed across steps to preserve its restoring forces.
            robot.set_joints(position, joint_velocities=velocity)
            limb.set_joints(limb_q.tolist(), joint_velocities=limb_v.tolist())
            if not self.grasp_initialized:
                self.model._reweld_limb()
                self.grasp_initialized = True
            self.model._apply_torques(torque)
            return np.array(robot.get_joint_velocities()[:7] + limb.get_joint_velocities())

        dt = self.model.config.dt
        free = predict([0.0] * 7)
        drift = (free - np.concatenate((robot_v, limb_v))) / dt
        response = np.column_stack([(predict(t) - free) / dt for t in np.eye(7)])
        return drift, response

    def act(self, observation, info):
        state = np.asarray(observation, dtype=float)
        robot_q, robot_v = state[3:10], state[10:17]
        limb_q, limb_v, goal = state[17:23], state[23:29], state[29:35]
        drift, response = self._linearize(robot_q, robot_v, limb_q, limb_v)

        # Critically damp the six limb joints. A lower-weight penalty on
        # robot motion prevents drift in the redundant arm degree of freedom.
        frequency = 5.0
        limb_acc = frequency**2 * (goal - limb_q) - 2 * frequency * limb_v
        robot_acc = -2 * frequency * robot_v
        rhs = np.concatenate((robot_acc, limb_acc)) - drift
        response[:7] *= 0.04
        rhs[:7] *= 0.04

        # Regularize weakly actuated directions, then scale all torques
        # together so saturation preserves the computed direction.
        matrix = np.vstack((response, 0.05 * np.eye(7)))
        torque = np.linalg.lstsq(matrix, np.pad(rhs, (0, 7)), rcond=None)[0]
        scale = max(1.0, np.max(np.abs(torque) / self.torque_limits))
        return (torque / scale).astype(np.float32)
