"""Check grasp geometry, task assignments and MuJoCo placements."""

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

    def _run(self, env_id, steps):
        kinder.register_all_environments()
        env = kinder.make(env_id)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
            env_id=env_id,
        )
        for _ in range(steps):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, truncated, info = env.step(action)
            if terminated or truncated:
                break
        state = env.observation_space.devectorize(observation)
        return agent, terminated, {obj.name: state[obj][:3] for obj in state}

    def test_cupboard_first_placement(self):
        agent, _, positions = self._run(
            "kinder/SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0", 270
        )
        self.assertEqual(set(agent.names), set(positions) - {"robot", "cupboard_0"})
        offset = positions["red_cube1"] - positions["cupboard_0"]
        self.assertLess(abs(offset[0]), 0.13)
        self.assertLess(abs(offset[1]), 0.2)
        self.assertTrue(0.02 <= offset[2] <= 0.04)

    def test_twenty_cube_goals(self):
        for kind in ("bins", "bowls"):
            with self.subTest(kind=kind):
                agent, _, positions = self._run(
                    f"kinder/SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_{kind}-v0",
                    190,
                )
                self.assertEqual(agent.names, [f"cube{i}" for i in range(1, 21)])
                colors = ("red", "green", "blue", "yellow")
                for i, color in enumerate(colors):
                    if kind == "bins":
                        goal = positions[f"bin_{color}"]
                    else:
                        goal = [
                            -0.1 if i < 2 else 0.1,
                            0.15 if i in (1, 2) else -0.15,
                            0.4,
                        ]
                    for j in range(5 * i, 5 * i + 5):
                        np.testing.assert_allclose(agent.bins[j], goal, atol=0.002)
                # Check that a real pick and release has reached a matching goal.
                distances = [
                    np.max(np.abs(positions[name][:2] - goal[:2]))
                    for name, goal in zip(agent.names, agent.bins)
                ]
                self.assertLess(min(distances), 0.03 if kind == "bins" else 0.05)

    def test_sort_four_cubes(self):
        _, terminated, positions = self._run(Agent.benchmark_env_id, 1000)
        self.assertTrue(terminated)
        for i, color in enumerate(("red", "green", "blue", "yellow"), start=1):
            offset = positions[f"cube{i}"] - positions[f"bin_{color}"]
            self.assertLess(np.max(np.abs(offset[:2])), 0.03)
            self.assertGreater(offset[2], 0.015)
            self.assertLess(offset[2], 0.09)


if __name__ == "__main__":
    unittest.main()
