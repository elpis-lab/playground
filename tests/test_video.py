"""Check encoded frames, rollout equivalence, and cleanup on recording errors."""

import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path
from unittest.mock import patch

import gymnasium as gym
import numpy as np

try:
    import imageio.v2 as imageio
except ImportError:
    imageio = None

from benchmarks.ClutteredRetrieval2D.random_agent import Agent
from kinder_benchmark.evaluation import ENV_ID, evaluate
from tests.test_evaluation import SmallEnv


@unittest.skipUnless(imageio is not None and find_spec("imageio_ffmpeg"), "Install the video extra")
class VideoTests(unittest.TestCase):
    def test_mp4_preserves_rollout_and_contains_initial_and_final_frames(self):
        with tempfile.TemporaryDirectory() as folder:
            for seed in (0, 1):
                results = []
                for recording in (False, True):
                    env = SmallEnv()
                    env.render = lambda: np.full((20, 40, 3), env.steps * 60, dtype=np.uint8)
                    output = Path(folder) / f"seed-{seed}.mp4"
                    with patch("kinder.register_all_environments"), patch(
                        "kinder.make", return_value=gym.wrappers.TimeLimit(env, max_episode_steps=3)
                    ) as make, patch("kinder_benchmark.evaluation.Viewer") as viewer:
                        result = evaluate(
                            Agent, seed=seed, episodes=1, max_steps=3, fps=12,
                            progress=False, video=output if recording else None,
                        )[0]
                    results.append(result)
                    self.assertTrue(env.closed)
                    viewer.assert_not_called()
                    if recording:
                        make.assert_called_once_with(ENV_ID, max_episode_steps=3, render_mode="rgb_array")
                        with imageio.get_reader(output) as reader:
                            count = reader.count_frames()
                            self.assertEqual(count, 3 * 12 + result.steps)
                            self.assertEqual(reader.get_meta_data()["fps"], 12)
                            initial = reader.get_data(0)
                            final = reader.get_data(count - 1)
                            self.assertLess(initial[:20, 302:338].mean(), 3)
                            self.assertAlmostEqual(final[:20, 302:338].mean(), result.steps * 60, delta=3)
                            self.assertGreater(final[20:].std(), 10)  # Captions are visible.
                self.assertEqual(results[0], results[1])

    def test_agent_failure_closes_encoder_and_removes_partial_video(self):
        class BrokenAgent(Agent):
            def act(self, observation, info):
                raise RuntimeError("agent failed")

        with tempfile.TemporaryDirectory() as folder:
            env = SmallEnv()
            with patch("kinder.register_all_environments"), patch("kinder.make", return_value=env):
                with self.assertRaisesRegex(RuntimeError, "agent failed"):
                    evaluate(BrokenAgent, episodes=1, video=Path(folder) / "broken.mp4")
            self.assertTrue(env.closed)
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_rejects_unsupported_combinations_and_preserves_existing_video(self):
        for options in ({"episodes": 2}, {"workers": 2}, {"timeout": 10}):
            with self.subTest(options=options), patch("kinder.make") as make:
                settings = {"episodes": 1, "video": "test.mp4", **options}
                with self.assertRaises(ValueError):
                    evaluate(Agent, **settings)
                make.assert_not_called()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "existing.mp4"
            path.write_bytes(b"existing video")
            with patch("kinder.register_all_environments"), patch("kinder.make") as make:
                with self.assertRaises(FileExistsError):
                    evaluate(Agent, episodes=1, video=path)
                make.assert_not_called()
            self.assertEqual(path.read_bytes(), b"existing video")
