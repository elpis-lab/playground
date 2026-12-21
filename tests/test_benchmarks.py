"""Check per-family policy isolation, discovery, and multi-variant reporting."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from kinder_benchmark import catalog, cli
from kinder_benchmark.evaluation import EpisodeResult, load_agent
from kinder_benchmark.visualization import VisualizationClosed


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for module in (catalog, cli):
            change = patch.object(module, "ROOT", self.root)
            change.start()
            self.addCleanup(change.stop)
        self.families = {
            "Motion2D": ["kinder/Motion2D-p0-v0", "kinder/Motion2D-p1-v0"],
            "Table3D": ["kinder/Table3D-o1-v0"],
        }

    def run_cli(self, *args):
        with patch.object(cli, "catalog", return_value=self.families), patch(
            "sys.argv", ["kinder-bench", *args]
        ), patch("builtins.print"):
            cli.main()

    def test_selection(self):
        self.assertEqual(len(catalog.select(self.families, "all")), 3)
        self.assertEqual(len(catalog.select(self.families, "Motion2D")), 2)
        variant = "kinder/Table3D-o1-v0"
        self.assertEqual(catalog.select(self.families, variant), [("Table3D", variant)])
        with self.assertRaises(ValueError):
            catalog.select(self.families, "missing")
        catalog.scaffold("Unavailable", "random")
        with self.assertRaisesRegex(ValueError, "Unavailable"):
            catalog.select(self.families, "all")

    def test_scaffold_keeps_customizations_and_packages(self):
        self.run_cli("--env", "all", "--new-agent", "mine")
        motion = self.root / "Motion2D" / "mine_agent.py"
        table = self.root / "Table3D" / "mine_agent.py"
        self.assertEqual(motion.read_text(), table.read_text())
        motion.write_text("# customized")
        self.run_cli("--env", "all", "--new-agent", "mine")
        self.assertEqual(motion.read_text(), "# customized")
        self.assertIn("class Agent", table.read_text())
        (motion.parent / "planner_agent").mkdir()
        self.assertIsNone(catalog.scaffold("Motion2D", "planner"))
        with self.assertRaises(ValueError):
            catalog.scaffold("Motion2D", "../bad")

    def test_per_variant_results_use_local_agents(self):
        result = EpisodeResult(0, -1.0, 1, False, True)
        with patch.object(cli, "evaluate", return_value=[result]) as run:
            self.run_cli("--env", "all", "--save", "--max-steps", "1", "--episodes", "1")
        self.assertEqual(run.call_count, 3)
        self.assertIsNot(load_agent("random", "Motion2D"), load_agent("random", "Table3D"))
        for call in run.call_args_list:
            env_id = call.kwargs["env_id"]
            family = next(key for key, ids in self.families.items() if env_id in ids)
            self.assertIs(call.args[0], load_agent("random", family))
            path = cli.result_path(family, "random", env_id)
            self.assertEqual(json.loads(path.read_text())["environment"], env_id)
        self.assertEqual(
            load_agent("planner", "ClutteredRetrieval2D").__module__,
            "benchmarks.ClutteredRetrieval2D.planner_agent.main",
        )

    def test_batch_reports_failure_and_continues(self):
        result = EpisodeResult(0, -1.0, 1, False, True)
        with patch.object(cli, "evaluate", side_effect=[RuntimeError("failed"), [result]]), patch(
            "sys.stderr"
        ), self.assertRaises(SystemExit) as exit_status:
            self.run_cli("--env", "Motion2D", "--save")
        self.assertEqual(exit_status.exception.code, 1)
        self.assertEqual(len(list(self.root.rglob("*.json"))), 1)

    def test_visualized_run_saves_complete_results_and_forwards_controls(self):
        result = EpisodeResult(7, -1.0, 1, False, True)
        with patch.object(cli, "evaluate", return_value=[result]) as run:
            self.run_cli(
                "--env", "kinder/Motion2D-p0-v0", "--visualize", "--paused",
                "--fps", "5", "--seeds", "7", "--save",
            )
        self.assertTrue(run.call_args.kwargs["render"])
        self.assertTrue(run.call_args.kwargs["paused"])
        self.assertEqual(run.call_args.kwargs["fps"], 5)
        path = cli.result_path("Motion2D", "random", "kinder/Motion2D-p0-v0")
        self.assertEqual(json.loads(path.read_text())["seeds"], [7])

    def test_closing_viewer_stops_batch_without_overwriting_report(self):
        path = cli.result_path("Motion2D", "random", "kinder/Motion2D-p0-v0")
        path.parent.mkdir(parents=True)
        path.write_text("previous report")
        with patch.object(cli, "evaluate", side_effect=VisualizationClosed) as run:
            self.run_cli("--env", "Motion2D", "--render", "--save")
        self.assertEqual(run.call_count, 1)
        self.assertEqual(path.read_text(), "previous report")

    def test_invalid_viewer_options_fail_before_evaluation(self):
        for options in (
            ("--render", "--workers", "2"), ("--paused",),
            ("--render", "--fps", "0"), ("--render", "--list"),
            ("--render", "--new-agent", "mine"),
        ):
            with self.subTest(options=options), patch.object(cli, "evaluate") as run, patch(
                "sys.stderr"
            ), self.assertRaises(SystemExit) as status:
                self.run_cli(*options)
            self.assertEqual(status.exception.code, 2)
            run.assert_not_called()
