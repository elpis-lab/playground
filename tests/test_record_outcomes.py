"""Check recording budgets and preservation of existing media."""

from contextlib import contextmanager
import json
from pathlib import Path
import signal
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import gymnasium as gym
import numpy as np

from kinder_benchmark import record_outcomes as recording


class TinyEnv:
    action_space = gym.spaces.Discrete(1)
    observation_space = gym.spaces.Discrete(3)
    spec = SimpleNamespace(id="kinder/Test-v0")

    def __init__(self, *, reset_delay=0):
        self.reset_delay = reset_delay
        self.steps = 0
        self.unwrapped = self

    def reset(self, seed):
        time.sleep(self.reset_delay)
        self.steps = 0
        return 0, {}

    def step(self, action):
        self.steps += 1
        return self.steps, -1, self.steps == 2, False, {}

    def render(self):
        return np.full((32, 32, 3), self.steps * 40, dtype=np.uint8)

    def close(self):
        pass


class TinyAgent:
    def __init__(self, **kwargs):
        pass

    def act(self, observation, info):
        return 0


class MemoryRecorder:
    def __init__(self, render_delay=0):
        self.last = None
        self.steps = []
        self.render_delay = render_delay

    def render(self, env):
        time.sleep(self.render_delay)
        return env.render()

    def draw(self, frame, *, seed, step, total_reward):
        self.last = (frame, seed, step, total_reward)
        self.steps.append(step)

    def finish(self, result):
        self.result = result


class OutcomeRecordingTests(unittest.TestCase):
    def test_staging_waits_for_peer_and_reuses_without_rendering(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            gallery = root / "vidoes"
            gallery.mkdir()
            stem = "Test-v0_planner_seed-0"
            video, report, lock = [gallery / (stem + suffix)
                                  for suffix in (".mp4", ".json", ".recording.lock")]
            lock.touch()
            data = {"environment": "kinder/Test-v0", "seeds": [0],
                    "episodes": [{"seed": 0, "terminated": True}]}

            def finalize_peer():
                time.sleep(0.03)
                video.write_bytes(b"completed peer video")
                report.write_text(json.dumps(data))
                lock.unlink()

            peer = threading.Thread(target=finalize_peer)
            peer.start()
            directory = root / ".venv/video_staging/job"
            try:
                with patch.object(recording, "REPOSITORY_ROOT", root), patch.object(
                    recording, "catalog"
                ) as discover:
                    result = recording.record("kinder/Test-v0", seed=0, max_steps=3,
                                              directory=directory, expected_outcome="success")
                discover.assert_not_called()
                self.assertEqual(result["status"], "skipped_existing")
                self.assertTrue(result["waited_for_peer"])
                self.assertEqual((directory / video.name).read_bytes(), b"completed peer video")
                self.assertEqual(json.loads((directory / report.name).read_text()), data)
                self.assertEqual((directory / video.name).stat().st_ino, video.stat().st_ino)
                self.assertEqual(video.read_bytes(), b"completed peer video")
            finally:
                peer.join()

    def test_staging_rejects_wrong_seed_and_leaves_other_directories_alone(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            gallery = root / "vidoes"
            gallery.mkdir()
            video = gallery / "Test-v0_planner_seed-0.mp4"
            report = video.with_suffix(".json")
            video.write_bytes(b"existing peer video")
            report.write_text(json.dumps({"environment": "kinder/Test-v0", "seeds": [1],
                                          "episodes": [{"seed": 1, "terminated": True}]}))
            with patch.object(recording, "REPOSITORY_ROOT", root):
                self.assertIsNone(recording.reuse_staging_peer(root / "custom", "kinder/Test-v0", 0))
                with self.assertRaisesRegex(ValueError, "metadata does not match"):
                    recording.reuse_staging_peer(root / ".venv/video_staging/job", "kinder/Test-v0", 0)
            self.assertEqual(video.read_bytes(), b"existing peer video")

    def test_staging_peer_wait_is_bounded_without_removing_peer_lock(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            gallery = root / "vidoes"
            gallery.mkdir()
            lock = gallery / "Test-v0_planner_seed-0.recording.lock"
            lock.touch()
            with patch.object(recording, "REPOSITORY_ROOT", root), self.assertRaises(TimeoutError):
                recording.reuse_staging_peer(root / ".venv/video_staging/job", "kinder/Test-v0", 0,
                                             wait_seconds=0.005, poll_seconds=0.001)
            self.assertTrue(lock.exists())

    def test_timeout_after_step_returns_keeps_last_committed_frame(self):
        class TimeoutOnSecondStepExit:
            def __init__(self):
                self.calls = 0

            @contextmanager
            def computing(self):
                self.calls += 1
                yield
                # Reset, agent initialization, first step, then second step.
                if self.calls == 4:
                    raise recording.ComputationTimeout("Timer expired on context exit")

        env = TinyEnv()
        recorder = MemoryRecorder()
        result = recording.record_episode(
            env, TinyAgent, seed=0, max_steps=3,
            recorder=recorder, budget=TimeoutOnSecondStepExit(),
        )
        self.assertEqual(env.steps, 2)  # The interrupted transition advanced the simulator.
        self.assertEqual(result.steps, 1)
        self.assertEqual(result.reward, -1)
        self.assertFalse(result.terminated)
        self.assertTrue(result.timed_out)
        self.assertEqual(recorder.steps, [0, 1])
        self.assertEqual(recorder.last[2], result.steps)
        self.assertTrue(np.all(recorder.last[0] == 40))

    def test_computation_timeout_preserves_last_completed_action(self):
        class SlowSecondAction(TinyAgent):
            def act(self, observation, info):
                if observation == 1:
                    time.sleep(1)
                return 0

        recorder = MemoryRecorder(render_delay=0.03)
        previous_handler = signal.getsignal(signal.SIGALRM)
        result = recording.record_episode(
            TinyEnv(), SlowSecondAction, seed=0, max_steps=3,
            recorder=recorder, budget=recording.ComputationBudget(0.04),
        )
        self.assertTrue(result.timed_out)
        self.assertEqual(result.steps, 1)
        self.assertEqual(recorder.steps, [0, 1])
        self.assertEqual(signal.getitimer(signal.ITIMER_REAL), (0.0, 0.0))
        self.assertEqual(signal.getsignal(signal.SIGALRM), previous_handler)

    def test_slow_rendering_does_not_exhaust_computation_budget(self):
        recorder = MemoryRecorder(render_delay=0.03)
        result = recording.record_episode(
            TinyEnv(), TinyAgent, seed=0, max_steps=3,
            recorder=recorder, budget=recording.ComputationBudget(0.02),
        )
        self.assertTrue(result.terminated)
        self.assertFalse(result.timed_out)
        self.assertEqual(recorder.steps, [0, 1, 2])

    def test_reset_timeout_records_initial_frame_when_readable(self):
        recorder = MemoryRecorder()
        result = recording.record_episode(
            TinyEnv(reset_delay=1), TinyAgent, seed=0, max_steps=3,
            recorder=recorder, budget=recording.ComputationBudget(0.02),
        )
        self.assertTrue(result.timed_out)
        self.assertEqual(result.steps, 0)
        self.assertEqual(recorder.steps, [0])

    def test_source_timeout_cutoff_is_not_a_new_timeout(self):
        recorder = MemoryRecorder()
        result = recording.record_episode(
            TinyEnv(), TinyAgent, seed=0, max_steps=3, stop_after_steps=1,
            recorder=recorder, budget=recording.ComputationBudget(),
        )
        self.assertFalse(result.timed_out)
        self.assertFalse(result.terminated)
        self.assertEqual(recording.actual_outcome(
            result, max_steps=3, stop_after_steps=1, source_outcome="scene_timeout"
        ), "source_timeout_cutoff")

    def test_existing_media_and_orphan_metadata_are_preserved(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            video = directory / "Test-v0_planner_seed-0.mp4"
            video.write_bytes(b"existing")
            with patch.object(recording, "catalog") as discover:
                result = recording.record("kinder/Test-v0", seed=0, max_steps=3,
                                          directory=directory, expected_outcome="success")
            self.assertEqual(result["status"], "skipped_existing")
            self.assertEqual(video.read_bytes(), b"existing")
            discover.assert_not_called()
            report = directory / "Test-v0_planner_seed-1.json"
            report.write_text("existing metadata")
            with self.assertRaises(FileExistsError):
                recording.record("kinder/Test-v0", seed=1, max_steps=3,
                                 directory=directory, expected_outcome="success")
            self.assertEqual(report.read_text(), "existing metadata")

    def test_actual_success_is_saved_even_when_failure_was_expected(self):
        import imageio.v2 as imageio

        with tempfile.TemporaryDirectory() as temporary:
            with patch.object(recording, "catalog", return_value={"Test": ["kinder/Test-v0"]}), patch.object(
                recording, "load_agent", return_value=TinyAgent
            ), patch.object(recording.kinder, "make", return_value=TinyEnv()):
                data = recording.record("kinder/Test-v0", seed=0, max_steps=3, fps=2,
                                        directory=temporary, expected_outcome="failure")
            self.assertEqual(data["actual_outcome"], "success")
            self.assertFalse(data["recording"]["outcome_matches_expected"])
            self.assertTrue(data["episodes"][0]["terminated"])
            directory = Path(temporary)
            report = json.loads(next(directory.glob("*.json")).read_text())
            self.assertEqual(report, data)
            with imageio.get_reader(next(directory.glob("*.mp4"))) as reader:
                self.assertEqual(reader.count_frames(), 8)
            self.assertFalse(list(directory.glob("*.recording.lock")))

    def test_publishing_does_not_replace_a_concurrent_video(self):
        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "same.mp4"
            recorder = recording.OutcomeRecorder(video, "test", fps=1, max_steps=1)
            recorder.draw(np.zeros((32, 32, 3), dtype=np.uint8), seed=0, step=0, total_reward=0)
            video.write_bytes(b"concurrent existing video")
            result = recording.EpisodeResult(0, 0, 0, False, False, True)
            try:
                with self.assertRaises(FileExistsError):
                    recorder.finish(result)
                self.assertEqual(video.read_bytes(), b"concurrent existing video")
            finally:
                recorder.close()


if __name__ == "__main__":
    unittest.main()
