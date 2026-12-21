"""Integration test for the wheelchair arm controller."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class LimbPlannerTests(unittest.TestCase):
    def test_reaches_measured_goal_with_valid_torques(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id, max_episode_steps=1000)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=7)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=7,
        )
        for _ in range(1000):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, truncated, info = env.step(action)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        self.assertLess(np.abs(observation[17:23] - observation[29:35]).sum(), 0.1)


if __name__ == "__main__":
    unittest.main()
