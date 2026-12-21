"""Integration checks for all three Packing3D variants."""

import unittest

import kinder

from .planner_agent import Agent


class PackingTests(unittest.TestCase):
    def test_all_parts_seated_in_rack(self):
        kinder.register_all_environments()
        # Include both single-triangle shapes in p2 and all three pairings
        # of right and equilateral triangles in p3.
        for count, seed in ((1, 0), (2, 4), (2, 5), (3, 0), (3, 2), (3, 5)):
            with self.subTest(count=count, seed=seed):
                env = kinder.make(f"kinder/Packing3D-p{count}-v0", max_episode_steps=100)
                self.addCleanup(env.close)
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
                self.assertEqual(picked, {f"part{i}" for i in range(count)})
                self.assertIsNone(state.grasped_object)
                self.assertTrue(all(state.is_part_inside_rack(name) for name in picked))
