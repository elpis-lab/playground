"""Integration checks for the dynamic hook controller."""

import unittest

from kinder_benchmark.evaluation import evaluate, load_agent


class DynPushPullHookTests(unittest.TestCase):
    def test_crowded_overhead_approach(self):
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o5-v0",
            seeds=[0, 1, 2],
            max_steps=7000,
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
            seeds=[17, 45, 114, 160, 191],
            max_steps=7000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_pull_and_reposition(self):
        # An accessible handle, a right-wall target, and a blocked handle.
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o1-v0",
            seeds=[0, 1, 2, 3, 4, 6, 18, 29],
            max_steps=7000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertEqual(result.reward, -result.steps)

    def test_wall_adjacent_and_high_handles(self):
        # Floor-bound approach, high handle, wrapped heading, and a nearly
        # horizontal handle that must slide away from the left wall.
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o0-v0",
            seeds=[54, 58, 153, 197, 291],
            max_steps=7000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_horizontal_approach_stays_above_clutter(self):
        # Diagonal reaching, premature lifting, and pursuing an overhead
        # obstruction could force these targets through a side wall. A block
        # already pushed clear sideways must not be chased to the robot's limit.
        results = evaluate(
            load_agent("planner", "DynPushPullHook2D"),
            env_id="kinder/DynPushPullHook2D-o5-v0",
            seeds=[8, 9, 13, 17, 33, 41, 84, 133, 142, 156, 157, 282],
            max_steps=7000,
            progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)
