"""Coverage for automated planner discovery, scoring and Markdown output."""

import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event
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

    def test_list_counts_only_registered_planners(self):
        self.families["RandomOnly"] = ["kinder/RandomOnly-v0"]
        with patch("sys.argv", ["kinder-bench", "--list"]), patch.object(
            cli, "planner_families", return_value=["Example", "Unavailable"]
        ), patch.object(cli, "unavailable", return_value=[]), patch("builtins.print") as output:
            cli.main()
        output.assert_any_call("Planners found for 1/2 families covering 2/3 registered variants")
        output.assert_any_call("RandomOnly (1 variant, no planner)", "kinder/RandomOnly-v0", sep="\n  ")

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
        self.assertEqual([c.args[0] for c in make.call_args_list], self.families["Example"])
        self.assertEqual(env.seeds, [0, 1, 2] * 2)
        self.assertTrue(env.closed)
        report = self.output.read_text()
        self.assertIn("2 scheduled variants · 6 scheduled runs", report)
        self.assertIn("| Example | 2 | 2 | 0 |", report)
        self.assertIn("| Missing | 0 | 0 | 0 |", report)
        for variant in self.families["Example"]:
            self.assertIn(f"### {variant.removeprefix('kinder/')}", report)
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

        def solve(env, agent, seed, limit):
            return suite.EpisodeResult(seed, -1, 1, True, False)

        with patch.object(suite, "planner_families", return_value=["Example"]), patch.object(
            suite, "load_agent", return_value=Generic
        ), patch("kinder.make", side_effect=[SmallEnv(), SmallEnv()]) as make, patch.object(
            suite, "run_episode", side_effect=solve
        ) as run:
            self.command("--seeds", "8", "12", "--output", str(self.output))
        self.assertEqual([c.args[0] for c in make.call_args_list], self.families["Example"])
        self.assertEqual([c.args[2] for c in run.call_args_list], [8, 12, 8, 12])
        self.assertTrue(all(c.args[0].closed for c in run.call_args_list))
        self.assertIn("| Example | 2 | 2 | 2 |", self.output.read_text())

    def test_agent_can_request_public_variant_id(self):
        received = []

        class GoalPlanner(ExamplePlanner):
            def __init__(self, *, env_id, **kwargs):
                received.append(env_id)
                super().__init__(**kwargs)

        def make(env_id, **kwargs):
            env = SmallEnv()
            env.spec = gym.envs.registration.EnvSpec(id=env_id)
            return env

        with patch.object(suite, "planner_families", return_value=["Example"]), patch.object(
            suite, "load_agent", return_value=GoalPlanner
        ), patch("kinder.make", side_effect=make):
            self.command("--num-seeds", "1", "--output", str(self.output))
        self.assertEqual(received, self.families["Example"])

    def test_slow_episode_does_not_block_later_benchmarks(self):
        # Hold the first seed until a different benchmark finishes. The queue
        # must refill more than once while this seed occupies one worker.
        released = Event()
        jobs = [(name, None, seed) for name in ("First", "Next") for seed in range(6)]

        def run(job):
            if job == jobs[0]:
                self.assertTrue(released.wait(timeout=5), "Later seeds were blocked")
            return job

        with patch.object(
            suite, "ProcessPoolExecutor", return_value=ThreadPoolExecutor(2)
        ), patch.object(
            suite, "_run_job", side_effect=run
        ):
            completed = []
            for job in suite._completed(jobs, workers=2, max_steps=10):
                completed.append(job)
                if job == jobs[-1]:
                    released.set()
        self.assertCountEqual(completed, jobs)
        self.assertEqual(completed[-1], jobs[0])

    def test_workers_can_outnumber_seeds(self):
        with patch.object(suite, "planner_families", return_value=["Example"]), patch.object(
            suite, "load_agent", return_value=object
        ), patch.object(suite, "_completed", return_value=[]) as dispatch:
            self.command("--num-seeds", "1", "--workers", "5", "--output", str(self.output))
        self.assertEqual(dispatch.call_args.args[1], 2)

    def test_default_output_and_seed_count(self):
        with patch.object(cli, "run_suite", return_value=True) as run:
            self.command("--seed", "20", "--num-seeds", "3", "--workers", "2")
        run.assert_called_once_with(
            self.families, [20, 21, 22], 1000, 2, Path("planner_results.md"), timeout=None,
        )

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
            ("--timeout", "0"), ("--timeout", "-1"), ("--timeout", "nan"), ("--timeout", "inf"),
        ]:
            with self.subTest(args=args), patch("sys.stderr"), self.assertRaises(SystemExit) as status:
                self.command(*args)
            self.assertEqual(status.exception.code, 2)
