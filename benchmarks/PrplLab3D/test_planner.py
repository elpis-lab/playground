"""Verify physical countertop placement in addition to KinDER termination."""

import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import load_agent


class PrplLabPlannerTests(unittest.TestCase):
    def test_floor_to_counter(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/PrplLab3D-o2-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        agent_class = load_agent("planner", "PrplLab3D")
        # The small gap on seed 2363 obstructs a centered grasp.
        for seed in (0, 2363):
            with self.subTest(seed=seed):
                observation, info = env.reset(seed=seed)
                agent = agent_class(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=seed,
                )
                held = set()
                for _ in range(100):
                    action = agent.act(observation, info)
                    self.assertTrue(env.action_space.contains(action))
                    observation, _, terminated, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(observation)
                    if state.grasped_object is not None:
                        held.add(state.grasped_object)
                    if terminated or truncated:
                        break
                self.assertTrue(terminated)
                self.assertEqual(held, {"cube0", "cube1"})
                self.assertIsNone(state.grasped_object)

                # Check footprints against Countertop1_link and the gap between
                # each block's bottom and the countertop top in the v0 model.
                centers = []
                for name in sorted(held):
                    pose = state.get_object_pose(name)
                    np.testing.assert_allclose(np.abs(pose.orientation), [0, 0, 0, 1], atol=1e-4)
                    x, y, z = pose.position
                    hx, hy, hz = state.get_object_half_extents(name)
                    self.assertTrue(1.636 + hx < x < 2.249 - hx)
                    self.assertTrue(1.388 + hy < y < 2.022 - hy)
                    self.assertTrue(0 <= z - hz - 0.8276 < 0.003)
                    centers.append(x)
                self.assertGreater(abs(centers[1] - centers[0]), 0.10)
