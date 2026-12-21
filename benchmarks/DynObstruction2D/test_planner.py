"""End-to-end checks for the two-obstruction variant."""

import unittest

from kinder_benchmark.evaluation import evaluate, load_agent


class PlannerTest(unittest.TestCase):
    def test_pushes_in_both_directions_and_near_a_wall(self):
        # Both directions, crowded goal, block near wall, tilted finish and
        # a robot starting close to the left wall.
        results = evaluate(
            load_agent("planner", "DynObstruction2D"),
            env_id="kinder/DynObstruction2D-o2-v0",
            seeds=[0, 1, 5, 9, 512, 901],
            max_steps=100,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)
                self.assertEqual(result.reward, -result.steps)

    def test_recovers_reported_stalled_pushes(self):
        results = evaluate(
            load_agent("planner", "DynObstruction2D"),
            env_id="kinder/DynObstruction2D-o2-v0",
            seeds=[58, 125, 162, 179, 280],
            max_steps=1000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)


if __name__ == "__main__":
    unittest.main()
