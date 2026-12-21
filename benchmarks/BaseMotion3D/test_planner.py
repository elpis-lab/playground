"""Integration checks for the BaseMotion3D planner."""

import unittest

from kinder_benchmark.evaluation import evaluate, load_agent


class BaseMotionPlannerTests(unittest.TestCase):
    def test_free_space_and_wall_targets(self):
        # Seed 56 needs an offset and seed 72 also needs a turn at the wall.
        results = evaluate(
            load_agent("planner", "BaseMotion3D"),
            env_id="kinder/BaseMotion3D-v0",
            seeds=[0, 1, 16, 56, 72],
            max_steps=6,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertEqual(result.reward, -result.steps)
