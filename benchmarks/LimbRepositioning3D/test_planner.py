"""Integration test for the limb controller across scenes and limbs."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class LimbPlannerTests(unittest.TestCase):
    def test_reaches_measured_goal_with_valid_torques(self):
        kinder.register_all_environments()
        for variant, seed in (
            ("wheelchair-left-arm", 7),
            ("bed-right-leg", 7),
            ("isolated-right-arm", 7),
            ("human-left-arm", 1),  # Robot elbow starts below its lower limit.
        ):
            with self.subTest(variant=variant, seed=seed):
                self._check_rollout(variant, seed)

    def _check_rollout(self, variant, seed):
        env_id = f"kinder/LimbRepositioning3D-{variant}-v0"
        env = kinder.make(env_id, max_episode_steps=1000)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=seed)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=seed,
            env_id=env_id,
        )
        self.assertEqual(agent.model.variant, variant)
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
