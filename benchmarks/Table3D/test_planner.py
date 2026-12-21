"""Check the physical lift and clearance around the other cube."""

import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import load_agent


class TablePlannerTests(unittest.TestCase):
    def test_pick_and_lift(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/Table3D-o2-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        planner = load_agent("planner", "Table3D")
        # A separated pair and two close pairs offset along different axes.
        for seed in (0, 91, 238):
            with self.subTest(seed=seed):
                obs, info = env.reset(seed=seed)
                initial = env.observation_space.devectorize(obs)
                agent = planner(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=42,
                )
                for _ in range(100):
                    action = agent.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    if done or truncated:
                        break

                self.assertTrue(done)
                final = env.observation_space.devectorize(obs)
                held = final.grasped_object
                self.assertIn(held, {"cube0", "cube1"})
                self.assertGreater(final.get_object_pose(held).position[2], 0.4 + 0.1)
                other = "cube1" if held == "cube0" else "cube0"
                np.testing.assert_allclose(
                    final.get_object_pose(other).position,
                    initial.get_object_pose(other).position,
                    atol=1e-5,
                )
