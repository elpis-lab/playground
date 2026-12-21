"""Regression checks for the island transfer policy."""

from math import pi
import unittest

import kinder
import numpy as np

from .planner_agent import Agent, SLOTS, in_goal, pose


class SweepTests(unittest.TestCase):
    def test_release_grid_tracks_target_variant(self):
        for location, x, y in [
            ("left_side_of_the_kitchen_island", 0.5, 1.1875),
            ("right_side_of_the_kitchen_island", 0.5, -1.1875),
            ("right_side_of_the_kitchen_counter", 2.62, -1.1875),
        ]:
            with self.subTest(location=location):
                agent = Agent(observation_space=None, action_space=None, seed=0,
                              env_id=f"kinder/SweepSimple3D-o50-sweep_the_blocks_to_the_{location}-v0")
                self.assertTrue(np.all(np.abs(agent.slots - [x, y]) < [.375, .1875]))
                agent.c = np.array([[x, y], [1.5, 0.]])
                np.testing.assert_array_equal(agent.placed(), [True, False])

    def test_release_grid(self):
        self.assertGreaterEqual(len(SLOTS), 50)
        self.assertTrue(np.all(in_goal(SLOTS)))
        distances = np.linalg.norm(SLOTS[:, None] - SLOTS[None, :], axis=2)
        np.fill_diagonal(distances, np.inf)
        self.assertGreater(np.min(distances), .044)

    def test_ik_stays_within_joint_limits(self):
        for height in (.019, .084, .15):
            q = pose(1.5, 0., height, pi / 2, 0)
            self.assertAlmostEqual(q[1], -.54)
            self.assertAlmostEqual(q[4] - q[6] - q[8], pi)
            self.assertLess(abs(q[4]), 2.24)
            self.assertLess(abs(q[6]), 2.57)
            self.assertLess(abs(q[8]), 2.09)

    def test_action_and_replanning(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        try:
            obs, info = env.reset(seed=0)
            original = obs.copy()
            policy = Agent(observation_space=env.observation_space,
                           action_space=env.action_space, seed=0)
            self.assertTrue(env.action_space.contains(policy.act(obs, info)))
            np.testing.assert_array_equal(obs, original)
            first = next(iter(policy.attempts))
            self.assertNotEqual(policy.choose()[1], first)
            policy.c[:, :2] = SLOTS[:50]
            policy.c[first, :2] = (1.02, .1)
            _, selected, yaw, roll = policy.choose()
            self.assertEqual(selected, first)
            self.assertGreater(pose(1.02, .1, .019, yaw, roll)[0], 1.25)
        finally:
            env.close()


if __name__ == "__main__":
    unittest.main()
