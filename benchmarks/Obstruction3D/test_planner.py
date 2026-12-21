"""Tests for top-down grasp geometry and real KinDER rollouts."""

import unittest

import numpy as np

from kinder_benchmark.evaluation import evaluate, load_agent

from .planner_agent import choose_grasp, parking_spot


class ObstructionPlannerTests(unittest.TestCase):
    def test_grasp_moves_away_from_adjacent_obstacle(self):
        centers = {"a": np.array([0.2, 0.0]), "b": np.array([0.2, -0.032])}
        sizes = {name: (0.015, 0.015, 0.015) for name in centers}
        roll, offset, retreat = choose_grasp("a", centers, sizes)
        self.assertEqual(roll, 0)
        self.assertGreater(offset[1], 0)
        self.assertGreater(retreat[1], 0)

    def test_parking_leaves_the_goal_and_previous_spot_clear(self):
        start = np.array([0.3, 0.0])
        first = parking_spot(start, [start])
        second = parking_spot(start, [start, first])
        for occupied in (start, first):
            self.assertGreater(np.linalg.norm(second - occupied), 0.14)

    def test_two_obstructions_and_tight_grasps(self):
        episodes = evaluate(
            load_agent("planner", "Obstruction3D"),
            env_id="kinder/Obstruction3D-o2-v0",
            seeds=[2, 3, 86], max_steps=100, progress=False,
        )
        for episode in episodes:
            with self.subTest(seed=episode.seed):
                self.assertTrue(episode.terminated)
                self.assertEqual(episode.reward, -episode.steps)
