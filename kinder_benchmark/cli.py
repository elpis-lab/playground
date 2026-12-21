"""Create or evaluate benchmark-local KinDER agents."""

import argparse
import json
import math
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path

from .catalog import ROOT, catalog, scaffold, select, unavailable
from .evaluation import ENV_ID, evaluate, load_agent, summarize
from .suite import planner_families, run_suite
from .visualization import VisualizationClosed


def result_path(family, agent, env_id):
    return ROOT / family / "results" / agent / f"{env_id.removeprefix('kinder/')}.json"


def save(path, env_id, agent, max_steps, workers, results, timeout=None):
    report = {
        "environment": env_id,
        "kindergarden": version("kindergarden"),
        "agent": agent,
        "first_seed": results[0].seed,
        "seeds": [result.seed for result in results],
        "max_steps": max_steps,
        "workers": workers,
        "summary": summarize(results),
        "episodes": [asdict(result) for result in results],
    }
    if timeout is not None:
        report["timeout_seconds"] = timeout
        report["summary"]["scene_timeouts"] = sum(r.timed_out for r in results)
    else:
        for episode in report["episodes"]:
            episode.pop("timed_out")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Results saved to {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env", help="Family, full KinDER ID, or all")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="Show registered variants and planner coverage")
    mode.add_argument("--new-agent", metavar="NAME", help="Create missing agent files")
    mode.add_argument("--agent", default="random", help="Local agent name (default random)")
    mode.add_argument(
        "--all-planners", action="store_true",
        help="Run all registered variants of every local planner and write Markdown",
    )
    parser.add_argument("--episodes", "--num-seeds", type=int, default=10, help="Seeds per variant")
    parser.add_argument("--max-steps", type=int, default=1000)
    parser.add_argument(
        "--timeout", "--scene-timeout", type=float, metavar="SECONDS",
        help="Wall-clock limit per scene from reset through the final step (default unlimited)",
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--seed", type=int, default=0, help="First environment/agent seed")
    selection.add_argument("--seeds", type=int, nargs="+", help="Explicit scene seeds")
    parser.add_argument("--workers", type=int, default=1, help="Parallel episode processes")
    parser.add_argument(
        "--render", "--visualize", action="store_true",
        help="Show a live agent viewer (requires --workers 1)",
    )
    parser.add_argument("--fps", type=int, default=20, help="Viewer/video actions per second")
    parser.add_argument("--video", type=Path, help="Save one episode as MP4, with or without --render")
    parser.add_argument("--paused", action="store_true", help="Start the viewer paused")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--output", type=Path, help="Markdown for --all-planners, JSON for one variant")
    output.add_argument("--save", action="store_true", help="Save in each benchmark's results folder")
    args = parser.parse_args()
    if args.timeout is not None and (not math.isfinite(args.timeout) or args.timeout <= 0):
        parser.error("--timeout must be a positive, finite number of seconds")
    if args.render and args.workers != 1:
        parser.error("--render requires --workers 1")
    if args.paused and not args.render:
        parser.error("--paused requires --render")
    if args.fps <= 0:
        parser.error("--fps must be positive")
    if args.render and (args.list or args.new_agent is not None):
        parser.error("--render is only available when running an agent")
    if args.video and (args.all_planners or args.list or args.new_agent is not None):
        parser.error("--video requires a single benchmark run")
    if args.video and (args.workers != 1 or args.timeout is not None):
        parser.error("--video requires --workers 1 and no --timeout")
    if args.video and len(args.seeds or range(args.episodes)) != 1:
        parser.error("--video requires --episodes 1 or exactly one --seeds value")
    families = catalog()
    if args.list:
        planners = set(planner_families()).intersection(families)
        total = sum(map(len, families.values()))
        covered = sum(len(families[name]) for name in planners)
        print(f"Planners found for {len(planners)}/{len(families)} families "
              f"covering {covered}/{total} registered variants")
        for family, ids in families.items():
            status = "planner" if family in planners else "no planner"
            count = "1 variant" if len(ids) == 1 else f"{len(ids)} variants"
            print(f"{family} ({count}, {status})", *ids, sep="\n  ")
        for family in unavailable(families):
            print(f"{family} (unavailable, check backend installation)")
        return
    if min(args.episodes, args.max_steps, args.workers) <= 0 or args.seed < 0:
        parser.error("--episodes/--max-steps/--workers must be positive and --seed nonnegative")
    if args.seeds and (min(args.seeds) < 0 or len(set(args.seeds)) != len(args.seeds)):
        parser.error("--seeds must contain unique nonnegative integers")
    if args.all_planners:
        if args.env is not None or args.render or args.save:
            parser.error("--all-planners cannot be combined with --env, --render or --save")
        path = args.output or Path("planner_results.md")
        if path.suffix.lower() != ".md":
            parser.error("--all-planners requires a Markdown (.md) output path")
        seeds = args.seeds or list(range(args.seed, args.seed + args.episodes))
        try:
            ok = run_suite(families, seeds, args.max_steps, args.workers, path, timeout=args.timeout)
        except ValueError as exc:
            parser.error(str(exc))
        if not ok:
            parser.exit(1, f"Some benchmarks encountered errors. See {path}\n")
        return
    try:
        jobs = select(families, args.env if args.env is not None else ENV_ID)
        selected = sorted({family for family, _ in jobs})
        if args.new_agent is not None:
            for family in selected:
                path = scaffold(family, args.new_agent)
                print(f"Created {path}" if path else f"{family}: keeping existing agent")
            return
        if args.output and len(jobs) != 1:
            parser.error("--output requires a single variant. Use --save for multiple IDs.")
        if args.video and len(jobs) != 1:
            parser.error("--video requires a single variant")
        agents = {family: load_agent(args.agent, family) for family in selected}
    except ValueError as exc:
        parser.error(str(exc))

    failed = []
    for family, env_id in jobs:
        print(f"Environment: {env_id}\nAgent: {args.agent}", flush=True)
        try:
            results = evaluate(
                agents[family], env_id=env_id, episodes=args.episodes,
                max_steps=args.max_steps, seed=args.seed, seeds=args.seeds,
                workers=args.workers, render=args.render, fps=args.fps, paused=args.paused,
                timeout=args.timeout,
                **({"video": args.video} if args.video is not None else {}),
            )
        except VisualizationClosed:
            print("Visualization stopped. No report saved for the interrupted variant.")
            return
        except Exception as exc:
            if len(jobs) == 1:
                raise
            failed.append(env_id)
            print(f"Failed {env_id}: {exc}", flush=True)
            continue
        summary = summarize(results)
        print(f"Average reward (total per episode): {summary['average_reward']:.2f}")
        print(f"Reward standard deviation: {summary['reward_std']:.2f}")
        print(f"Success rate: {summary['success_rate']:.1%}")
        print(f"Average steps: {summary['average_steps']:.1f}")
        if args.timeout is not None:
            print(f"Scene timeouts: {sum(r.timed_out for r in results)}")
        if args.save or args.output:
            path = args.output or result_path(family, args.agent, env_id)
            save(path, env_id, args.agent, args.max_steps, args.workers, results, args.timeout)
    if failed:
        parser.exit(1, f"Failed environments: {', '.join(failed)}\n")
