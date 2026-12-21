"""Random baseline implementing the benchmark's agent interface."""


class Agent:
    """A fresh instance is created for every episode."""

    def __init__(self, *, observation_space, action_space, seed: int):
        self.observation_space = observation_space
        self.action_space = action_space
        self.action_space.seed(seed)

    def act(self, observation, info):
        """Return one valid action given the latest observation and info."""
        return self.action_space.sample()
