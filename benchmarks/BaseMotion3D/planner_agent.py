"""Feedback navigation for KinDER BaseMotion3D-v0."""

import numpy as np


class Agent:
    """Move the base toward the target while leaving the arm folded."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.previous = None
        self.attempt = 0

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        robot = state.get_object_from_name("robot")
        target = state.get_object_from_name("target")
        base = np.array([state.get(robot, f"pos_base_{axis}") for axis in "xy"])
        goal = np.array([state.get(target, axis) for axis in "xy"])

        # The fixed room mesh obstructs some targets along the negative-y
        # boundary. Aim just inside the 5 cm goal disk on the open side.
        if goal[1] < -1.9:
            # A rejected translation leaves the base unchanged. Try other
            # points on the disk to clear a corner or the end of the wall.
            if np.array_equal(base, self.previous):
                self.attempt += 1
            angle = self.attempt * np.pi / 12
            goal += 0.04999 * np.array([np.sin(angle), np.cos(angle)])

        self.previous = base
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        action[:2] = goal - base
        if self.attempt:
            # Turning the base can fit a corner past the wall even when
            # translating to the near edge of the disk was rejected.
            action[2] = self.action_space.low[2]
        return np.clip(action, self.action_space.low, self.action_space.high)
