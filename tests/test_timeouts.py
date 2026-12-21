"""Exercise the wall clock with real, spawned KinDER workers."""

import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from kinder_benchmark import cli, suite
from kinder_benchmark.evaluation import evaluate


class SlowPlanner:
    benchmark_env_id = "kinder/Motion2D-p3-v0"

    def __init__(self, *, action_space, observation_space, seed):
        self.seed = seed
        self.action = np.zeros(action_space.shape, dtype=action_space.dtype)
        self.count = 0

    def act(self, observation, info):
        self.count += 1
        if self.seed == 1 and self.count == 2:
            time.sleep(30)
        return self.action


class SceneTimeoutTests(unittest.TestCase):
    def test_blocked_action_timeout_keeps_steps_and_replaces_worker(self):
        before = time.monotonic()
        results = evaluate(
            SlowPlanner, env_id=SlowPlanner.benchmark_env_id,
            seeds=[1, 0], workers=1, max_steps=3, timeout=0.5, progress=False,
        )
        self.assertLess(time.monotonic() - before, 25)
        self.assertEqual([r.seed for r in results], [1, 0])
        self.assertEqual([r.timed_out for r in results], [True, False])
        self.assertEqual([r.steps for r in results], [1, 3])
        self.assertEqual([r.reward for r in results], [-1, -3])
        self.assertTrue(all(r.truncated and not r.terminated for r in results))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "result.json"
            cli.save(path, SlowPlanner.benchmark_env_id, "planner", 3, 1, results, timeout=0.5)
            report = json.loads(path.read_text())
        self.assertEqual(report["summary"]["scene_timeouts"], 1)
        self.assertEqual(report["timeout_seconds"], 0.5)
        self.assertTrue(report["episodes"][0]["timed_out"])

    def test_parallel_suite_distinguishes_timeout_and_step_limit(self):
        catalog = {"Motion2D": [SlowPlanner.benchmark_env_id]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "report.md"
            with patch.object(cli, "catalog", return_value=catalog), patch.object(
                suite, "planner_families", return_value=["Motion2D"]
            ), patch.object(suite, "load_agent", return_value=SlowPlanner), patch(
                "sys.argv", ["kinder-bench", "--all-planners", "--workers", "2", "--num-seeds", "3",
                             "--timeout", "0.5", "--max-steps", "3", "--output", str(path)]
            ):
                cli.main()
            report = path.read_text()
        self.assertIn("Scene timeout 0.5 s", report)
        self.assertIn("| 3 | 0 | 0.0% | 2.33 | 1 | 0 |", report)
        self.assertIn("**Scene timeout seeds** 1", report)
        self.assertIn("**Unsolved seeds** 0, 1, 2", report)
