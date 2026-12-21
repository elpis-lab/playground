"""Evaluate agents on seeded KinDER scenes, optionally with a live viewer."""

import importlib
import inspect
import math
import multiprocessing
from contextlib import closing
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import partial
from statistics import fmean, pstdev
from textwrap import fill

import kinder

from .visualization import Viewer


ENV_ID = "kinder/ClutteredRetrieval2D-o10-v0"


@dataclass
class EpisodeResult:
    seed: int
    reward: float
    steps: int
    terminated: bool
    truncated: bool
    timed_out: bool = False


def load_agent(name: str, family="ClutteredRetrieval2D"):
    """Load a benchmark-local module or package exporting Agent."""
    if not name.isidentifier() or not family.isidentifier():
        raise ValueError("Agent name must be a Python identifier, such as random")
    module_name = f"benchmarks.{family}.{name}_agent"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name and (module_name == exc.name or module_name.startswith(exc.name + ".")):
            raise ValueError(f"Agent not found: benchmarks/{family}/{name}_agent") from exc
        raise  # Preserve missing dependencies inside an existing agent.
    agent_class = getattr(module, "Agent", None)
    if not callable(agent_class) or not callable(getattr(agent_class, "act", None)):
        raise ValueError(f"{module_name} must define an Agent class with an act method")
    return agent_class


def print_problem(env):
    """Explain the task and selected variant using KinDER's own metadata."""
    description = env.metadata.get("description", "").strip()
    description = description.split("\n\n", 1)[0]
    variant = env.metadata.get("variant_specific_description", "")
    for label, text in (("Problem", description), ("Variant", variant)):
        text = " ".join(text.split())
        if text:
            print(fill(f"{label}: {text}", width=100, subsequent_indent="  "), flush=True)
    if not description:
        print("Problem: This environment does not provide a task description.", flush=True)


def _evaluate_one(seed, *, agent_class, max_steps, env_id, description_seed=None):
    return evaluate(
        agent_class, episodes=1, max_steps=max_steps, seed=seed, progress=False,
        env_id=env_id, describe=seed == description_seed,
    )[0]


def _print_progress(result, index, episodes):
    outcome = "success" if result.terminated else "step limit"
    if result.timed_out:
        outcome = "scene timeout"
    print(
        f"[{index + 1:3}/{episodes}] seed={result.seed} "
        f"reward={result.reward:.1f} steps={result.steps} {outcome}",
        flush=True,
    )


def run_episode(env, agent_class, seed, max_steps, viewer=None, *, on_step=None, recorder=None):
    """Run one seed with a fresh agent in an open KinDER environment."""
    observation, info = env.reset(seed=seed)
    # Tasks with identical state layouts can have different goals. Only
    # pass the public variant ID to agents that explicitly request it.
    options = {}
    if "env_id" in inspect.signature(agent_class).parameters:
        options["env_id"] = env.spec.id
    agent = agent_class(
        observation_space=env.observation_space,
        action_space=env.action_space,
        seed=seed,
        **options,
    )
    total_reward = 0.0
    def draw(step):
        if viewer is not None or recorder is not None:
            frame = recorder.render(env) if recorder is not None else env.render()
            for output in (viewer, recorder):
                if output is not None:
                    output.draw(frame, seed=seed, step=step, total_reward=total_reward)

    draw(0)
    for step in range(1, max_steps + 1):
        if viewer is not None:
            viewer.wait_for_step()
        action = agent.act(observation, info)
        if not env.action_space.contains(action):
            raise ValueError(f"Invalid action at seed {seed}, step {step}: {action}")
        observation, reward, terminated, truncated, info = env.step(action)
        total_reward += float(reward)
        if on_step is not None:
            on_step(step, total_reward)
        draw(step)
        if terminated or truncated:
            break
    result = EpisodeResult(
        seed, total_reward, step, bool(terminated), bool(truncated)
    )
    if recorder is not None:
        recorder.finish(result)
    return result


def evaluate(
    agent_class, *, episodes=10, max_steps=1000, seed=0, progress=True,
    workers=1, seeds=None, env_id=ENV_ID, render=False, fps=20, paused=False, describe=None,
    timeout=None, video=None,
):
    """Evaluate scene seeds; task descriptions follow progress unless overridden."""
    if episodes <= 0 or max_steps <= 0 or workers <= 0 or seed < 0:
        raise ValueError("episodes/max_steps/workers must be positive and seed nonnegative")
    if fps <= 0:
        raise ValueError("fps must be positive")
    if render and workers != 1:
        raise ValueError("Rendering requires workers=1")
    if paused and not render:
        raise ValueError("paused requires render=True")
    episode_seeds = list(range(seed, seed + episodes)) if seeds is None else list(seeds)
    if not episode_seeds or any(s < 0 for s in episode_seeds):
        raise ValueError("Explicit seeds must be a nonempty list of nonnegative integers")
    if len(set(episode_seeds)) != len(episode_seeds):
        raise ValueError("Explicit seeds must not contain duplicates")
    episodes = len(episode_seeds)
    if video is not None and (episodes != 1 or workers != 1 or timeout is not None):
        raise ValueError("Video recording requires one episode, workers=1, and no --timeout")
    if describe is None:
        describe = progress
    if timeout is not None:
        from .timed import timed_episodes

        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("timeout must be positive and finite")
        jobs = ((env_id, agent_class, s) for s in episode_seeds)
        completed = timed_episodes(
            jobs, min(workers, episodes), max_steps, timeout,
            description_seed=episode_seeds[0] if describe else None,
            viewer_options={"fps": fps, "paused": paused} if render else None,
        )
        by_seed = {}
        with closing(completed):
            for index, (_, scene, _, result) in enumerate(completed):
                if isinstance(result, Exception):
                    raise result
                by_seed[scene] = result
                if progress:
                    _print_progress(result, index, episodes)
        return [by_seed[s] for s in episode_seeds]
    if workers > 1:
        # Each process owns its environment and agent. Seeds and result order match
        # sequential evaluation, regardless of scheduling.
        evaluate_seed = partial(
            _evaluate_one, agent_class=agent_class, max_steps=max_steps, env_id=env_id,
            description_seed=episode_seeds[0] if describe else None,
        )
        results = []
        with ProcessPoolExecutor(
            max_workers=min(workers, episodes),
            mp_context=multiprocessing.get_context("spawn"),
        ) as pool:
            for index, result in enumerate(pool.map(evaluate_seed, episode_seeds)):
                results.append(result)
                if progress:
                    _print_progress(result, index, episodes)
        return results
    kinder.register_all_environments()
    render_options = {"render_mode": "rgb_array"} if render or video is not None else {}
    env = None
    results = []
    viewer = None
    recorder = None
    try:
        if video is not None:
            from .video import VideoRecorder

            recorder = VideoRecorder(video, env_id, fps=fps)
        # Create and paint SDL's window before MuJoCo creates its GL context.
        if render:
            viewer = Viewer(env_id, fps=fps, paused=paused)
        env = kinder.make(env_id, max_episode_steps=max_steps, **render_options)
        if describe:
            print_problem(env)
        for index, episode_seed in enumerate(episode_seeds):
            result = run_episode(env, agent_class, episode_seed, max_steps, viewer, recorder=recorder)
            results.append(result)
            if progress:
                _print_progress(result, index, episodes)
    finally:
        try:
            if env is not None:
                env.close()
        finally:
            try:
                if viewer is not None:
                    viewer.close()
            finally:
                if recorder is not None:
                    recorder.close()
    return results


def summarize(results):
    """Average reward is the mean episode return, not the mean step reward."""
    return {
        "episodes": len(results),
        "average_reward": fmean(result.reward for result in results),
        "reward_std": pstdev(result.reward for result in results),
        "success_rate": fmean(result.terminated for result in results),
        "average_steps": fmean(result.steps for result in results),
    }
