"""Coverage for automated planner discovery, scoring and Markdown output."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import gymnasium as gym
import numpy as np

from kinder_benchmark import cli, suite
from tests.test_evaluation import SmallEnv


class ExamplePlanner:
    benchmark_env_id = "kinder/Example-o2-v0"

    def __init__(self, *, seed, **kwargs):
        self.seed = seed

    def act(self, observation, info):
        if self.seed == 2:
            raise RuntimeError("No route")
        return np.zeros(1, dtype=np.float32)


class PlannerSuiteTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.output = self.root / "reports" / "run.md"
        self.families = {"Example": ["kinder/Example-o1-v0", ExamplePlanner.benchmark_env_id]}
        self.enter_patch(patch.object(suite, "ROOT", self.root))
        self.enter_patch(patch.object(cli, "catalog", return_value=self.families))
        self.enter_patch(patch("builtins.print"))

    def enter_patch(self, change):
        change.start()
        self.addCleanup(change.stop)

    def command(self, *args):
        with patch("sys.argv", ["kinder-bench", "--all-planners", *args]):
            cli.main()

    def test_discovery_and_failures(self):
        for file in (
            "RandomOnly/random_agent.py", "Example/planner_agent.py",
            "Missing/planner_agent/__init__.py", "Other/test_planner.py",
        ):
            path = self.root / file
            path.parent.mkdir(parents=True)
            path.touch()
        self.assertEqual(suite.planner_families(), ["Example", "Missing"])
        env = SmallEnv()
        env.metadata = {
            "description": "Reach the goal.",
            "variant_specific_description": "There are two blocks.",
            "observation_space_description": "Robot state",
            "action_space_description": "Move the robot",
        }
        with patch.object(suite, "load_agent", return_value=ExamplePlanner) as load, patch(
            "kinder.make", return_value=gym.wrappers.TimeLimit(env, max_episode_steps=4)
        ) as make, patch("sys.stderr"), self.assertRaises(SystemExit) as status:
            self.command("--episodes", "3", "--max-steps", "4", "--output", str(self.output))
        self.assertEqual(status.exception.code, 1)
        load.assert_called_once_with("planner", "Example")
        make.assert_called_once_with(ExamplePlanner.benchmark_env_id, max_episode_steps=4)
        self.assertEqual(env.seeds, [0, 1, 2])
        self.assertTrue(env.closed)
        report = self.output.read_text()
        self.assertIn("| 2 | 1 | 50.0% | 3.00 | 1 |", report)
        self.assertIn("**Unsolved seeds** 1", report)
        self.assertIn("Seed 2 — RuntimeError No route", report)
        self.assertIn("Unavailable in KinDER", report)
        self.assertNotIn("RandomOnly", report)
        self.assertIn("Reach the goal. There are two blocks.", report)
        self.assertIn("Robot state", report)
        self.assertIn("Move the robot", report)

    def test_new_planner_without_variant_runs_all_registered_variants(self):
        class Generic:
            pass

        with patch.object(suite, "planner_families", return_value=["Example"]), patch.object(
            suite, "load_agent", return_value=Generic
        ), patch.object(suite, "_run_batch", return_value=suite.Benchmark("Example")) as run:
            self.command("--seeds", "8", "12", "--output", str(self.output))
        self.assertEqual([c.kwargs["env_id"] for c in run.call_args_list], self.families["Example"])
        self.assertTrue(all(c.args == ([8, 12],) for c in run.call_args_list))

    def test_default_output_and_seed_count(self):
        with patch.object(cli, "run_suite", return_value=True) as run:
            self.command("--seed", "20", "--num-seeds", "3", "--workers", "2")
        run.assert_called_once_with(self.families, [20, 21, 22], 1000, 2, Path("planner_results.md"))

    def test_parallel_motion_report(self):
        folder = self.root / "Motion2D"
        folder.mkdir()
        (folder / "planner_agent.py").touch()
        self.families["Motion2D"] = ["kinder/Motion2D-p3-v0"]
        self.command(
            "--seed", "5", "--num-seeds", "3", "--workers", "2",
            "--max-steps", "1", "--output", str(self.output),
        )
        report = self.output.read_text()
        self.assertIn("Seeds 5–7", report)
        self.assertIn("| 3 | 0 | 0.0% | 1.00 | 0 |", report)
        self.assertIn("**Unsolved seeds** 5, 6, 7", report)
        self.assertIn("#### Observation space", report)
        self.assertIn("**robot**", report)
        self.assertIn("#### Action space", report)
        self.assertIn("dtheta", report)

    def test_rejects_invalid_combinations(self):
        for args in [
            ("--env", "Example"), ("--agent", "random"), ("--save",), ("--render",),
            ("--num-seeds", "0"), ("--workers", "0"), ("--output", "file.json"),
        ]:
            with self.subTest(args=args), patch("sys.stderr"), self.assertRaises(SystemExit) as status:
                self.command(*args)
            self.assertEqual(status.exception.code, 2)
