"""Geometry and physical transfer tests for ScoopPour3D."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent, grasp
from .validate import count_transfers


class ScoopPourTests(unittest.TestCase):
    def test_dense_pile_respects_reach_and_rim_clearance(self):
        source = np.array([0.5, -0.20, 0.45])
        cubes = np.array([
            [x, y, 0.475]
            for x in np.linspace(0.55, 0.68, 10)
            for y in np.linspace(-0.21, -0.09, 10)
        ])
        x, y = grasp(cubes, source, None)
        self.assertLessEqual(x, 0.57)
        self.assertLessEqual(abs(y - source[1]), 0.091)

    def test_grasp_prefers_aligned_pair_then_changes_location(self):
        source = np.array([0.5, -0.20, 0.45])
        cubes = np.array([
            [0.51, -0.21, 0.475],
            [0.51, -0.19, 0.475],
            [0.44, -0.17, 0.475],
            [0.51, 0.20, 0.485],
        ])
        first = grasp(cubes, source, None)
        np.testing.assert_allclose(first, [0.51, -0.20])
        np.testing.assert_allclose(grasp(cubes, source, first), [0.44, -0.17])
        self.assertIsNone(grasp(cubes[-1:], source, None))

    def test_physical_transfer(self):
        # Use the smaller pile for a quick MuJoCo regression. The full pile
        # is substantially slower and has a separate benchmark report.
        kinder.register_all_environments()
        env = kinder.make("kinder/ScoopPour3D-o10-v0")
        self.addCleanup(env.close)
        observation, info = env.reset(seed=0)
        self.assertEqual(count_transfers(env.observation_space.devectorize(observation)), 0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )
        for _ in range(130):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, done, truncated, info = env.step(action)
            if done or truncated:
                break
        state = env.observation_space.devectorize(observation)
        self.assertGreaterEqual(count_transfers(state), 1)
        target = state[state.get_object_from_name("bin_green_0")][:3]
        cubes = np.array([state[o][:3] for o in state if o.name.startswith("cube_")])
        # Require a cube near the center of the tray resting on its floor.
        offset = cubes - target - [0, 0, 0.025]
        self.assertTrue(np.any((np.abs(offset) < [0.10, 0.08, 0.003]).all(axis=1)))


if __name__ == "__main__":
    unittest.main()
