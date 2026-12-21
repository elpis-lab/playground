"""Integration checks for pick-and-place in Packing3D-p2."""

import unittest

import kinder

from .planner_agent import Agent


class PackingTests(unittest.TestCase):
    def test_both_triangle_shapes_and_same_side_starts(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/Packing3D-p2-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        # Right triangle on the same side as the box, then an equilateral
        # triangle on the opposite side. Use independent planner and scene seeds.
        for seed in (4, 5):
            with self.subTest(seed=seed):
                obs, info = env.reset(seed=seed)
                policy = Agent(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=42,
                )
                picked = set()
                for _ in range(100):
                    action = policy.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(obs)
                    if state.grasped_object is not None:
                        picked.add(state.grasped_object)
                    if done or truncated:
                        break
                self.assertTrue(done)
                self.assertEqual(picked, {"part0", "part1"})
                self.assertIsNone(state.grasped_object)
                self.assertTrue(all(state.is_part_inside_rack(name) for name in picked))
