"""Real rollouts for direct placement and two-arm relay."""

import importlib.util
import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import load_agent


@unittest.skipUnless(importlib.util.find_spec("prpl_kinematics"), "Requires the Vega extra")
class VegaPickPlaceTests(unittest.TestCase):
    def test_grasp_and_release(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/VegaPickPlace3D-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        cls = load_agent("planner", "VegaPickPlace3D")
        for seed, expected in [(0, {"right"}), (1, {"left", "right"})]:
            with self.subTest(seed=seed):
                obs, info = env.reset(seed=seed)
                policy = cls(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=42,
                )
                holders = set()
                for _ in range(100):
                    action = policy.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(obs)
                    if state.holder:
                        holders.add(state.holder)
                    if done or truncated:
                        break
                self.assertTrue(done)
                self.assertEqual(holders, expected)
                self.assertIsNone(state.holder)
                np.testing.assert_allclose(state.cube_position[:2], state.target_position[:2], atol=0.01)
                self.assertAlmostEqual(state.cube_position[2], 0.58, places=5)
