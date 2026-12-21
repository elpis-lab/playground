"""Position-only differential inverse kinematics for Vega's right arm."""

from functools import lru_cache

import numpy as np
from scipy.optimize import lsq_linear


@lru_cache(maxsize=1)
def robot_model():
    """Load the optional Vega model once, when the planner is first used."""
    from prpl_kinematics.robots import make_vega

    return make_vega()


class Agent:
    """Choose a bounded joint update from the latest observed target error."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.robot = robot_model()
        self.arm = self.robot.manipulators["right"]
        self.group = self.robot.groups[self.arm.group]
        self.low, self.high = self.group.bounds()

    def position(self, q):
        """Keep all other joints at the v0 home configuration."""
        config = {**self.robot.home, **self.group.to_configuration(q)}
        return self.robot.tree.forward_kinematics(self.arm.ee_frame, config).t

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        q = np.asarray(state.arm_joint_positions, dtype=float)
        current = self.position(q)

        # Estimate how each joint moves the end effector along x, y and z.
        eye = np.eye(len(q))
        epsilon = 1e-5
        jacobian = np.column_stack([
            (self.position(q + h) - current) / epsilon for h in epsilon * eye
        ])

        # Minimize the predicted position error with a small motion penalty.
        # Enforce the arm's joint limits and the per-step action bounds together.
        bounds = (
            np.maximum(self.low - q, self.action_space.low),
            np.minimum(self.high - q, self.action_space.high),
        )
        delta = lsq_linear(
            np.vstack((jacobian, 0.1 * eye)),
            np.r_[state.target_position - current, np.zeros_like(q)],
            bounds=bounds,
            method="bvls",
        ).x
        return np.clip(delta, *bounds).astype(self.action_space.dtype)
