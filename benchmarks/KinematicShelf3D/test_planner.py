"""Verify actual shelf support and releases beyond the v0 height check."""

import unittest

import kinder

from .planner_agent import Agent


class ShelfTests(unittest.TestCase):
    def test_distinct_supported_books(self):
        kinder.register_all_environments()
        # Include a tight withdrawal and two adjacent books in the three-book case.
        for count, seed in ((1, 0), (2, 0), (3, 0), (3, 49), (3, 98), (5, 0), (10, 0)):
            with self.subTest(count=count, seed=seed):
                limit = max(100, count * 30)
                env = kinder.make(
                    f"kinder/KinematicShelf3D-o{count}-v0", max_episode_steps=limit
                )
                self.addCleanup(env.close)
                obs, info = env.reset(seed=seed)
                agent = Agent(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=seed,
                )
                grasps = set()
                for _ in range(limit):
                    action = agent.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(obs)
                    cubes = [obj for obj in state if obj.name.startswith("cube")]
                    grasps.update(c.name for c in cubes if state.get(c, "grasp_active"))
                    if done or truncated:
                        break
                self.assertTrue(done)
                self.assertEqual(len(grasps), count)
                shelf = state.get_object_from_name("shelf")
                shelf_top = state.get(shelf, "pose_z") + 3 * (0.254 + 0.0127) + 0.0127 / 2
                centers = []
                for cube in cubes:
                    self.assertFalse(state.get(cube, "grasp_active"))
                    x = state.get(cube, "pose_x") - state.get(shelf, "pose_x")
                    y = state.get(cube, "pose_y") - state.get(shelf, "pose_y")
                    self.assertLess(abs(x) + state.get(cube, "half_extent_x"), 0.60198 / 2)
                    self.assertLess(abs(y) + state.get(cube, "half_extent_y"), 0.254 / 2)
                    bottom = state.get(cube, "pose_z") - state.get(cube, "half_extent_z")
                    self.assertGreater(bottom, shelf_top)
                    self.assertLess(bottom - shelf_top, 0.005)
                    for u, v in centers:
                        self.assertTrue(abs(x - u) > 0.1 or abs(y - v) > 0.05)
                    centers.append((x, y))
