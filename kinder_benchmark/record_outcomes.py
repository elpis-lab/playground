"""Record one planner outcome without replacing existing videos or reports.

The optional computation budget excludes rendering and encoding. A source timeout
cutoff is a separate, explicitly labelled mode; it is never reported as a new timeout.
"""

import argparse
from contextlib import contextmanager
from dataclasses import asdict
from importlib.metadata import version
import inspect
import json
import math
import os
from pathlib import Path
import signal
import time

import kinder

from .catalog import catalog
from .evaluation import EpisodeResult, load_agent, summarize
from .video import VideoRecorder


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def reuse_staging_peer(directory, env_id, seed, *, wait_seconds=1800, poll_seconds=0.25):
    """Reuse an exact-seed gallery recording for this repository's staging jobs.

Other explicit output directories retain their ordinary independent behavior.
Only finalized media and matching one-episode metadata are linked into staging.
"""
    directory = Path(directory).resolve()
    staging = (REPOSITORY_ROOT / ".venv/video_staging").resolve()
    if not directory.is_relative_to(staging):
        return None
    stem = f"{env_id.removeprefix('kinder/')}_planner_seed-{seed}"
    gallery = REPOSITORY_ROOT / "vidoes"
    video, report, lock = [gallery / (stem + suffix)
                           for suffix in (".mp4", ".json", ".recording.lock")]
    waited = lock.exists()
    if not waited and not video.exists():
        return None
    deadline = time.monotonic() + wait_seconds
    if waited:
        print(f"Waiting for existing recording: {video}", flush=True)
    while lock.exists():
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError(f"Peer recording did not finalize within {wait_seconds:g}s: {lock}")
        time.sleep(min(poll_seconds, remaining))
    if not video.is_file() or not report.is_file() or video.stat().st_size == 0:
        raise FileNotFoundError(f"Peer recording has no complete video/report pair: {video}")
    data = json.loads(report.read_text())
    episodes = data.get("episodes", [])
    if (data.get("environment") != env_id or data.get("seeds") != [seed]
            or len(episodes) != 1 or episodes[0].get("seed") != seed
            or not isinstance(episodes[0].get("terminated"), bool)):
        raise ValueError(f"Peer recording metadata does not match {env_id}, seed {seed}: {report}")
    directory.mkdir(parents=True, exist_ok=True)
    target_video, target_report = directory / video.name, directory / report.name
    # Atomic exclusive publication on the repository filesystem. Both source
    # files remain intact, and an existing staging path can never be replaced.
    os.link(video, target_video)
    os.link(report, target_report)
    return {"status": "skipped_existing", "environment": env_id, "seed": seed,
            "video": str(target_video), "report": str(target_report),
            "reused_from": str(video), "waited_for_peer": waited}


class ComputationTimeout(TimeoutError):
    """The episode exhausted its computation budget."""


class ComputationBudget:
    """Count reset/planning/simulation time, leaving rendering outside the timer."""

    def __init__(self, seconds=None):
        self.seconds = seconds
        self.elapsed = 0.0

    @contextmanager
    def computing(self):
        previous_handler = None
        if self.seconds is not None:
            remaining = self.seconds - self.elapsed
            if remaining <= 0:
                raise ComputationTimeout("Episode computation budget exhausted")
            if signal.getitimer(signal.ITIMER_REAL) != (0.0, 0.0):
                raise RuntimeError("Cannot replace an already active SIGALRM timer")
            previous_handler = signal.getsignal(signal.SIGALRM)

            def expired(_signum, _frame):
                raise ComputationTimeout("Episode computation budget exhausted")

            signal.signal(signal.SIGALRM, expired)
        started = time.perf_counter()
        try:
            if self.seconds is not None:
                signal.setitimer(signal.ITIMER_REAL, remaining)
            yield
        finally:
            if self.seconds is not None:
                signal.setitimer(signal.ITIMER_REAL, 0)
                signal.signal(signal.SIGALRM, previous_handler)
            self.elapsed += time.perf_counter() - started


def actual_outcome(result, *, max_steps, stop_after_steps=None, source_outcome=None):
    if result.terminated:
        return "success"
    if result.timed_out:
        return "scene_timeout"
    if stop_after_steps is not None and result.steps >= stop_after_steps:
        if source_outcome == "scene_timeout":
            return "source_timeout_cutoff"
        if stop_after_steps < max_steps:
            return "recording_cutoff"
    return "step_limit" if result.steps >= max_steps else "environment_truncation"


class OutcomeRecorder(VideoRecorder):
    """Finalize captions using actual outcomes and publish without replacement."""

    def __init__(self, *args, max_steps, stop_after_steps=None, source_outcome=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.outcome_options = dict(max_steps=max_steps, stop_after_steps=stop_after_steps,
                                    source_outcome=source_outcome)

    def finish(self, result):
        outcome = actual_outcome(result, **self.outcome_options)
        status = {
            "success": "SUCCESS - environment goal reached",
            "scene_timeout": "INCOMPLETE - computation time limit reached",
            "source_timeout_cutoff": "INCOMPLETE - source timeout replay cutoff",
            "recording_cutoff": "INCOMPLETE - recording cutoff reached",
            "step_limit": "INCOMPLETE - step limit reached",
            "environment_truncation": "INCOMPLETE - environment truncated",
        }[outcome]
        final = self._label(*self.last, status)
        for _ in range(2 * self.fps):
            self.writer.append_data(final)
        self.writer.close()
        self.writer = None
        # The temporary is on the same filesystem; hard linking is atomic and
        # raises FileExistsError rather than overwriting a concurrent recording.
        os.link(self.temporary, self.path)
        self.temporary.unlink()
        self.temporary = None
        print(f"Video saved to {self.path}", flush=True)


def record_episode(env, agent_class, *, seed, max_steps, recorder, budget,
                   stop_after_steps=None):
    """Record each completed action; preserve the last complete frame on timeout."""
    completed, reward_sum = 0, 0.0
    terminated = truncated = timed_out = False

    def draw():
        recorder.draw(recorder.render(env), seed=seed, step=completed,
                      total_reward=reward_sum)

    try:
        with budget.computing():
            observation, info = env.reset(seed=seed)
        draw()
        with budget.computing():
            options = {"env_id": env.spec.id} if "env_id" in inspect.signature(agent_class).parameters else {}
            agent = agent_class(observation_space=env.observation_space,
                                action_space=env.action_space, seed=seed, **options)
        limit = max_steps if stop_after_steps is None else stop_after_steps
        for step in range(1, limit + 1):
            with budget.computing():
                action = agent.act(observation, info)
                if not env.action_space.contains(action):
                    raise ValueError(f"Invalid action at seed {seed}, step {step}: {action}")
                transition = env.step(action)
            observation, reward, terminated, truncated, info = transition
            completed = step
            reward_sum += float(reward)
            draw()
            if terminated or truncated:
                break
    except ComputationTimeout:
        timed_out = True
        if recorder.last is None:
            # Reset may have timed out before an initial frame was recorded.
            # An unreadable environment raises here instead of publishing a fake video.
            draw()
    result = EpisodeResult(seed, reward_sum, completed, bool(terminated), bool(truncated), timed_out)
    recorder.finish(result)
    return result


def record(env_id, *, seed, max_steps, directory, expected_outcome, fps=60,
           stop_after_steps=None, source_outcome=None, source_report=None,
           source_timeout_seconds=None, timeout_seconds=None):
    """Record an exact variant/seed, returning metadata or an existing-video notice."""
    if seed < 0 or max_steps < 1 or fps < 1:
        raise ValueError("seed must be nonnegative; max_steps and fps must be positive")
    if stop_after_steps is not None and not 0 <= stop_after_steps <= max_steps:
        raise ValueError("stop_after_steps must be between zero and max_steps")
    if expected_outcome not in ("success", "failure"):
        raise ValueError("expected_outcome must be success or failure")
    if timeout_seconds is not None and (not math.isfinite(timeout_seconds) or timeout_seconds <= 0):
        raise ValueError("timeout_seconds must be positive and finite")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    stem = f"{env_id.removeprefix('kinder/')}_planner_seed-{seed}"
    video, report = [directory / (stem + suffix) for suffix in (".mp4", ".json")]
    if video.exists():
        return {"status": "skipped_existing", "environment": env_id, "seed": seed, "video": str(video)}
    if report.exists():
        raise FileExistsError(f"Existing metadata is protected: {report}")
    peer = reuse_staging_peer(directory, env_id, seed)
    if peer is not None:
        return peer
    lock = directory / (stem + ".recording.lock")
    with lock.open("x"):
        pass
    recorder = env = None
    started = time.perf_counter()
    budget = ComputationBudget(timeout_seconds)
    try:
        registered = catalog()
        family = next((name for name, ids in registered.items() if env_id in ids), None)
        if family is None:
            raise ValueError(f"Unknown or unavailable variant: {env_id}")
        agent_class = load_agent("planner", family)
        recorder = OutcomeRecorder(video, env_id, fps=fps, max_steps=max_steps,
                                   stop_after_steps=stop_after_steps, source_outcome=source_outcome)
        env = kinder.make(env_id, max_episode_steps=max_steps, render_mode="rgb_array")
        result = record_episode(env, agent_class, seed=seed, max_steps=max_steps,
                                recorder=recorder, budget=budget, stop_after_steps=stop_after_steps)
        outcome = actual_outcome(result, max_steps=max_steps, stop_after_steps=stop_after_steps,
                                 source_outcome=source_outcome)
        matched = result.terminated == (expected_outcome == "success")
        data = {
            "environment": env_id, "kindergarden": version("kindergarden"),
            "agent": "planner", "first_seed": seed, "seeds": [seed],
            "max_steps": max_steps, "workers": 1,
            "summary": summarize([result]), "episodes": [asdict(result)],
            "expected_outcome": expected_outcome, "actual_outcome": outcome,
            "recording": {
                "video": video.name, "fps": fps, "stop_after_steps": stop_after_steps,
                "outcome_matches_expected": matched,
                "computation_seconds": budget.elapsed,
                "elapsed_seconds": time.perf_counter() - started,
                "timeout_seconds": timeout_seconds,
                "timeout_accounting": "Reset, agent construction, planning, validation and simulation; excludes rendering and encoding.",
                "source": {"report": str(source_report) if source_report else None,
                           "outcome": source_outcome, "timeout_seconds": source_timeout_seconds},
            },
        }
        if timeout_seconds is not None:
            data["timeout_seconds"] = timeout_seconds
        with report.open("x") as stream:
            json.dump(data, stream, indent=2)
            stream.write("\n")
        print(json.dumps({"environment": env_id, "seed": seed, "outcome": outcome,
                          "steps": result.steps, "matches_expected": matched}), flush=True)
        return data
    finally:
        try:
            if env is not None:
                env.close()
        finally:
            try:
                if recorder is not None:
                    recorder.close()
            finally:
                lock.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env", required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--max-steps", type=int, default=7000)
    parser.add_argument("--directory", type=Path, default=Path("vidoes"))
    parser.add_argument("--expected-outcome", choices=("success", "failure"), required=True)
    parser.add_argument("--fps", type=int, default=60)
    parser.add_argument("--stop-after-steps", type=int)
    parser.add_argument("--source-outcome", choices=("success", "step_limit", "scene_timeout"))
    parser.add_argument("--source-report")
    parser.add_argument("--source-timeout-seconds", type=float)
    parser.add_argument("--timeout-seconds", type=float)
    args = vars(parser.parse_args())
    args["env_id"] = args.pop("env")
    try:
        result = record(**args)
    except (ValueError, FileExistsError) as exc:
        parser.exit(1, f"{exc}\n")
    if result.get("status") == "skipped_existing":
        print(json.dumps(result), flush=True)
    elif not result["recording"]["outcome_matches_expected"]:
        parser.exit(2, "Recorded outcome differs from expectation; actual result preserved.\n")


if __name__ == "__main__":
    main()
