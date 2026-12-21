"""Exercise the planner on the actual VegaMotion3D environment."""

import importlib.util
import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import load_agent


@unittest.skipUnless(importlib.util.find_spec("prpl_kinematics"), "Requires the Vega extra")
class VegaMotionTests(unittest.TestCase):
    def test_reach_high_near_body_and_low_targets(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/VegaMotion3D-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        cls = load_agent("planner", "VegaMotion3D")
        for seed in (0, 1, 6):
            with self.subTest(seed=seed):
                obs, info = env.reset(seed=seed)
                policy = cls(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=42,
                )
                for _ in range(100):
                    action = policy.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    if done or truncated:
                        break
                self.assertTrue(done)
                state = env.observation_space.devectorize(obs)
                position = policy.position(np.asarray(state.arm_joint_positions))
                self.assertLess(np.linalg.norm(position - state.target_position), 0.1)
