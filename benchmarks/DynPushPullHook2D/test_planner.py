"""Integration checks for the dynamic hook controller."""

import unittest

from kinder_benchmark.evaluation import evaluate, load_agent


class DynPushPullHookTests(unittest.TestCase):
    def test_crowded_sweep_and_overhead_approach(self):
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o5-v0",
            seeds=[0, 1, 2],
            max_steps=1000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_recovers_reported_wall_and_missed_pull_failures(self):
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o1-v0",
            seeds=[17, 114, 160, 191],
            max_steps=1000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_sweep_pull_and_reposition(self):
        # An accessible handle, a right-wall target, and a blocked handle.
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o1-v0",
            seeds=[0, 1, 2, 3, 4, 6, 18, 29],
            max_steps=100,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertEqual(result.reward, -result.steps)
