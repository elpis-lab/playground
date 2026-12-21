"""End-to-end checks for empty and obstructed target surfaces."""

import unittest

from kinder_benchmark.evaluation import evaluate, load_agent


class PlannerTest(unittest.TestCase):
    def test_resolves_all_reported_unobstructed_failures(self):
        # Exact unsolved seeds from reports/planner_results_300.md. These cover
        # tipping, a rotation blocked by the wall, and unsafe wall-side lowering.
        seeds = [7, 10, 17, 35, 50, 53, 54, 59, 64, 74, 75, 97, 112, 137,
                 151, 156, 157, 185, 196, 197, 219, 228, 229, 242, 249, 250,
                 269, 274, 279, 283, 296, 298]
        results = evaluate(
            load_agent("planner", "DynObstruction2D"),
            env_id="kinder/DynObstruction2D-o0-v0", seeds=seeds,
            max_steps=1000, progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_preserves_successes_near_both_walls(self):
        # Previously solved scenes that caught regressions during the fix.
        results = evaluate(
            load_agent("planner", "DynObstruction2D"),
            env_id="kinder/DynObstruction2D-o0-v0",
            seeds=[0, 1, 19, 116, 132, 135, 139, 158, 203, 205, 243, 299],
            max_steps=1000, progress=False,
        )
        for result in results:
            with self.subTest(seed=result.seed):
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_pushes_in_both_directions_and_near_a_wall(self):
        # Both directions, crowded goal, block near wall, tilted finish and
        # a robot starting close to the left wall.
        results = evaluate(
            load_agent("planner", "DynObstruction2D"),
            env_id="kinder/DynObstruction2D-o2-v0",
            seeds=[0, 1, 5, 9, 512, 901],
            # Clearing an occupied goal and carrying upright takes more
            # actions than the former single push.
            max_steps=1000,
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

    def test_same_seed_obstructed_video_regressions(self):
        # Exact seeds of the preserved failure videos: a narrow target,
        # two broad goal blockers, and a blocker pinned near the far wall.
        for variant, seed in [(1, 7), (2, 10), (3, 7)]:
            with self.subTest(variant=variant, seed=seed):
                result, = evaluate(
                    load_agent("planner", "DynObstruction2D"),
                    env_id=f"kinder/DynObstruction2D-o{variant}-v0",
                    seeds=[seed], max_steps=7000, progress=False,
                )
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)

    def test_preserves_pushes_when_fingers_cannot_fit_between_blocks(self):
        # Approaching these crowded goals with open fingers hits a neighbor.
        # Retain the short ordinary push instead of needlessly clearing them.
        for variant, seed in [(1, 181), (2, 84), (3, 137), (3, 258)]:
            with self.subTest(variant=variant, seed=seed):
                result, = evaluate(
                    load_agent("planner", "DynObstruction2D"),
                    env_id=f"kinder/DynObstruction2D-o{variant}-v0",
                    seeds=[seed], max_steps=1000, progress=False,
                )
                self.assertTrue(result.terminated)
                self.assertFalse(result.truncated)


if __name__ == "__main__":
    unittest.main()
