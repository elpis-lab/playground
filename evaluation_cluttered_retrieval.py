"""Evaluate agents on seeded ClutteredRetrieval2D scenes without rendering."""

import argparse
import importlib
import json
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass
from functools import partial
from pathlib import Path
from statistics import fmean, pstdev

import kinder


ENV_ID = "kinder/ClutteredRetrieval2D-o10-v0"


@dataclass
class EpisodeResult:
    seed: int
    reward: float
    steps: int
    terminated: bool
    truncated: bool


def load_agent(name: str):
    """Resolve --agent random to agents/random_agent/main.py:Agent."""
    if not name.isidentifier():
        raise ValueError("Agent name must be a Python identifier, such as random")
    module_name = f"agents.{name}_agent.main"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name and (module_name == exc.name or module_name.startswith(exc.name + ".")):
            raise ValueError(f"Agent not found: agents/{name}_agent/main.py") from exc
        raise  # Preserve missing dependencies inside an existing agent.
    agent_class = getattr(module, "Agent", None)
    if not callable(agent_class) or not callable(getattr(agent_class, "act", None)):
        raise ValueError(f"{module_name} must define an Agent class with an act method")
    return agent_class


def _evaluate_one(seed, *, agent_class, max_steps):
    return evaluate(
        agent_class, episodes=1, max_steps=max_steps, seed=seed, progress=False
    )[0]


def _print_progress(result, index, episodes):
    outcome = "success" if result.terminated else "time limit"
    print(
        f"[{index + 1:3}/{episodes}] seed={result.seed} "
        f"reward={result.reward:.1f} steps={result.steps} {outcome}",
        flush=True,
    )


def evaluate(agent_class, *, episodes=10, max_steps=1000, seed=0, progress=True, workers=1, seeds=None):
    """Evaluate a consecutive range, or an explicit list of scene seeds."""
    if episodes <= 0 or max_steps <= 0 or workers <= 0 or seed < 0:
        raise ValueError("episodes/max_steps/workers must be positive and seed nonnegative")
    episode_seeds = list(range(seed, seed + episodes)) if seeds is None else list(seeds)
    if not episode_seeds or any(s < 0 for s in episode_seeds):
        raise ValueError("Explicit seeds must be a nonempty list of nonnegative integers")
    if len(set(episode_seeds)) != len(episode_seeds):
        raise ValueError("Explicit seeds must not contain duplicates")
    episodes = len(episode_seeds)
    if workers > 1:
        # Each process owns its environment and agent. Seeds and result order match
        # sequential evaluation, regardless of scheduling.
        run_episode = partial(_evaluate_one, agent_class=agent_class, max_steps=max_steps)
        results = []
        with ProcessPoolExecutor(
            max_workers=min(workers, episodes),
            mp_context=multiprocessing.get_context("spawn"),
        ) as pool:
            for index, result in enumerate(pool.map(run_episode, episode_seeds)):
                results.append(result)
                if progress:
                    _print_progress(result, index, episodes)
        return results
    kinder.register_all_environments()
    env = kinder.make(ENV_ID, max_episode_steps=max_steps)
    results = []
    try:
        for index, episode_seed in enumerate(episode_seeds):
            observation, info = env.reset(seed=episode_seed)
            agent = agent_class(
                observation_space=env.observation_space,
                action_space=env.action_space,
                seed=episode_seed,
            )
            total_reward = 0.0
            for step in range(1, max_steps + 1):
                action = agent.act(observation, info)
                if not env.action_space.contains(action):
                    raise ValueError(f"Invalid action at seed {episode_seed}, step {step}: {action}")
                observation, reward, terminated, truncated, info = env.step(action)
                total_reward += float(reward)
                if terminated or truncated:
                    break
            result = EpisodeResult(
                episode_seed, total_reward, step, bool(terminated), bool(truncated)
            )
            results.append(result)
            if progress:
                _print_progress(result, index, episodes)
    finally:
        env.close()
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", required=True, help="Loads agents/<name>_agent/main.py")
    parser.add_argument("--episodes", type=int, default=10)
    parser.add_argument("--max-steps", type=int, default=1000)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--seed", type=int, default=0, help="First environment/agent seed")
    selection.add_argument("--seeds", type=int, nargs="+", help="Explicit scene seeds; episode count equals list length")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes")
    parser.add_argument("--output", type=Path, help="Optionally save all results as JSON")
    args = parser.parse_args()
    if args.episodes <= 0 or args.max_steps <= 0 or args.workers <= 0 or args.seed < 0:
        parser.error("--episodes/--max-steps/--workers must be positive; --seed must be nonnegative")
    if args.seeds is not None and (any(s < 0 for s in args.seeds) or len(set(args.seeds)) != len(args.seeds)):
        parser.error("--seeds must contain unique nonnegative integers")
    try:
        agent_class = load_agent(args.agent)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Environment: {ENV_ID}\nAgent: {args.agent}", flush=True)
    results = evaluate(
        agent_class, episodes=args.episodes, max_steps=args.max_steps, seed=args.seed,
        workers=args.workers,
        **({"seeds": args.seeds} if args.seeds is not None else {}),
    )
    summary = summarize(results)
    print(f"\nAverage reward (total per episode): {summary['average_reward']:.2f}")
    print(f"Reward standard deviation: {summary['reward_std']:.2f}")
    print(f"Success rate: {summary['success_rate']:.1%}")
    print(f"Average steps: {summary['average_steps']:.1f}")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(
                {
                    "environment": ENV_ID,
                    "agent": args.agent,
                    "first_seed": results[0].seed,
                    "seeds": [result.seed for result in results],
                    "max_steps": args.max_steps,
                    "workers": args.workers,
                    "summary": summary,
                    "episodes": [asdict(result) for result in results],
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
        print(f"Results saved to {args.output}")


if __name__ == "__main__":
    main()
