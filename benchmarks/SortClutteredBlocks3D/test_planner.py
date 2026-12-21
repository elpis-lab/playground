"""Check grasp geometry and a full four-cube MuJoCo episode."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent, select


class SortPlannerTests(unittest.TestCase):
    def test_selects_top_cube_of_stack(self):
        cubes = np.array([
            [0, 0, 0.41, 1, 0, 0, 0],
            [0.003, 0, 0.429, 1, 0, 0, 0],
        ])
        bins = np.array([[-0.1, 0.15, 0.4], [0.1, 0.15, 0.4]])
        index, _, _ = select(cubes, bins, 0)
        self.assertEqual(index, 1)

    def test_grasps_parallel_to_row_of_neighbors(self):
        # Two close pairs, each separated by 22 mm along y. Pinching
        # along y would trap the other cube under a descending finger.
        cubes = np.array([
            [x, y, 0.41, 1, 0, 0, 0]
            for x in (-0.03, 0.03)
            for y in (-0.011, 0.011)
        ])
        bins = np.tile([0.1, 0.15, 0.4], (4, 1))
        index, angle, xy = select(cubes, bins, 0)
        self.assertAlmostEqual(abs(angle), np.pi / 2)
        self.assertLessEqual(np.linalg.norm(xy - cubes[index, :2]), 0.0061)

    def test_sort_four_cubes(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )
        for _ in range(1000):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, truncated, info = env.step(action)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        state = env.observation_space.devectorize(observation)
        positions = {obj.name: state[obj][:3] for obj in state}
        for i, color in enumerate(("red", "green", "blue", "yellow"), start=1):
            offset = positions[f"cube{i}"] - positions[f"bin_{color}"]
            self.assertLess(np.max(np.abs(offset[:2])), 0.03)
            self.assertGreater(offset[2], 0.015)
            self.assertLess(offset[2], 0.09)


if __name__ == "__main__":
    unittest.main()
