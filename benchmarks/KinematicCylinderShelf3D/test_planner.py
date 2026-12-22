"""Check actual side grasps and releases on the top board."""

import unittest

import kinder

from .planner_agent import Agent


class CylinderShelfTests(unittest.TestCase):
    def test_supported_cylinders(self):
        kinder.register_all_environments()
        # The two cylinders in the second scene are only 72 mm apart.
        for count, seed in ((1, 0), (2, 4538), (3, 2)):
            with self.subTest(count=count):
                env = kinder.make(
                    f"kinder/KinematicCylinderShelf3D-o{count}-v0", max_episode_steps=175
                )
                self.addCleanup(env.close)
                obs, info = env.reset(seed=seed)
                agent = Agent(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=seed,
                )
                grasps = set()
                for _ in range(175):
                    action = agent.act(obs, info)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, done, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(obs)
                    if state.grasped_object:
                        grasps.add(state.grasped_object)
                    if done or truncated:
                        break

                self.assertTrue(done)
                self.assertIsNone(state.grasped_object)
                self.assertEqual(len(grasps), count)
                sx, sy, sz = state.get_object_pose("shelf").position
                top = sz + 3 * (0.254 + 0.0127) + 0.0127 / 2
                centers = []
                for name in grasps:
                    obj = state.get_object_from_name(name)
                    x, y, z = state.get_object_pose(name).position
                    radius = state.get(obj, "half_extent_x")
                    self.assertLess(abs(x - sx) + radius, 0.60198 / 2)
                    self.assertLess(abs(y - sy) + radius, 0.254 / 2)
                    gap = z - state.get(obj, "half_extent_z") - top
                    self.assertGreater(gap, 0)
                    self.assertLess(gap, 0.005)
                    self.assertTrue(all(abs(x - c) > 2 * radius for c in centers))
                    centers.append(x)
