"""Discover local planners and benchmark them on the same seeds."""

import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing, nullcontext
from dataclasses import dataclass, field
from functools import partial
from importlib.metadata import version

import kinder

from .catalog import ROOT
from .evaluation import EpisodeResult, load_agent, run_episode, summarize


def planner_families():
    """Include both standalone planner modules and packages."""
    return sorted(
        folder.name for folder in ROOT.iterdir()
        if (folder / "planner_agent.py").is_file()
        or (folder / "planner_agent" / "__init__.py").is_file()
    )


def _load_planner(family, variants):
    if not variants:
        raise ValueError("Unavailable in KinDER. Check backend dependencies.")
    agent = load_agent("planner", family)
    target = getattr(agent, "benchmark_env_id", None)
    if target is None:
        return agent, variants
    if target not in variants:
        raise ValueError(f"Unknown variant {target} for {family}")
    return agent, [target]


def describe(env):
    """Keep the object fields compact, even for scenes with many objects."""
    metadata = env.metadata
    task = metadata.get("description", "").strip().split("\n\n", 1)[0]
    variant = metadata.get("variant_specific_description", "").strip()
    if variant and variant != "No variant-specific description available.":
        # The first sentence gives the object counts. Later ones may repeat the goal.
        task += " " + variant.split(". ", 1)[0].rstrip(".") + "."
    obs, action = env.observation_space, env.action_space
    fields = {}
    for obj in getattr(obs, "constant_objects", []):
        features = tuple(obs.type_features[obj.type])
        fields.setdefault(features, []).append(obj.name)
    if fields:
        observation = "\n".join(
            f"- **{', '.join(names)}** — {', '.join(features)}"
            for features, names in fields.items()
        )
    else:
        observation = metadata.get("observation_space_description") or str(obs)
    controls = metadata.get("action_space_description") or str(action)
    # KinDER's 2D action descriptions begin with a generic table introduction.
    controls = controls.strip().removeprefix(
        "The entries of an array in this Box space correspond to the following action features:\n"
    )
    controls = controls.replace(
        "The open / close logic is: <-0.5 is close, >0.5 is open, and otherwise no change.",
        "The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.",
    ).replace(
        "The last two entries are grasp commands: above zero asks the arm to hold the cube,\n"
        "at or below zero asks it to let go.",
        "The last two entries control each arm’s grasp. Positive values request a hold "
        "and other values request release.",
    )
    return "\n\n".join([
        " ".join(task.split()) or "No task description available.",
        f"#### Observation space · `{obs.shape}` · `{obs.dtype}`",
        observation.strip(),
        f"#### Action space · `{action.shape}` · `{action.dtype}`",
        controls,
    ])


@dataclass
class Benchmark:
    name: str
    description: str = ""
    results: list[EpisodeResult] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def row(self):
        count = len(self.results)
        successes = sum(result.terminated for result in self.results)
        rate = steps = "—"
        if count:
            summary = summarize(self.results)
            rate = f"{summary['success_rate']:.1%}"
            steps = f"{summary['average_steps']:.2f}"
        label = self.name.removeprefix("kinder/")
        return (
            f"| [{label}](#{label.lower()}) | {count} | {successes} | {rate} | "
            f"{steps} | {len(self.errors)} |"
        )

    def details(self):
        parts = [f"### {self.name.removeprefix('kinder/')}", self.description]
        missed = sorted(r.seed for r in self.results if not r.terminated)
        if missed:
            parts.append("**Unsolved seeds** " + ", ".join(map(str, missed)))
        if self.errors:
            parts.append("#### Errors\n\n" + "\n".join(f"- {e}" for e in self.errors))
        return "\n\n".join(parts)


def _run_batch(seeds, *, env_id, agent, max_steps):
    """Reuse one environment per worker and preserve results if a seed fails."""
    batch = Benchmark(env_id)
    with closing(kinder.make(env_id, max_episode_steps=max_steps)) as env:
        batch.description = describe(env)
        for seed in seeds:
            try:
                batch.results.append(run_episode(env, agent, seed, max_steps))
            except Exception as exc:
                batch.errors.append(f"Seed {seed} — {type(exc).__name__} {exc}")
    return batch


def _report(benchmarks, seeds, max_steps, workers, progress):
    seed_list = ", ".join(map(str, seeds))
    if len(seeds) > 2 and seeds == list(range(seeds[0], seeds[0] + len(seeds))):
        seed_list = f"{seeds[0]}–{seeds[-1]}"
    runs = sum(len(b.results) for b in benchmarks)
    successes = sum(r.terminated for b in benchmarks for r in b.results)
    lines = [
        "# KinDER planner benchmark", "",
        f"**{successes} successes in {runs} completed runs** · {progress} planners checked", "",
        f"KinDER {version('kindergarden')} · Seeds {seed_list} · "
        f"Step limit {max_steps} · Worker limit {workers}", "",
        "Success requires KinDER termination. Average steps include timeouts. "
        "Errors are excluded from the run count and averages.", "",
        "| Benchmark | Runs | Successes | Success rate | Average steps | Errors |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
        *(b.row() for b in benchmarks),
        "", "## Tasks and spaces", "",
        "\n\n".join(b.details() for b in benchmarks),
    ]
    return "\n".join(lines) + "\n"


def run_suite(families, seeds, max_steps, workers, output):
    """Write progress after each benchmark and return whether all ran cleanly."""
    names = planner_families()
    if not names:
        raise ValueError("No planner modules or packages found")
    output.parent.mkdir(parents=True, exist_ok=True)
    count = min(workers, len(seeds))
    batches = [seeds[i::count] for i in range(count)]
    executor = nullcontext()
    if count > 1:
        executor = ProcessPoolExecutor(
            max_workers=count, mp_context=multiprocessing.get_context("spawn"),
            initializer=kinder.register_all_environments,
        )
    benchmarks = []
    with executor as pool:
        run = pool.map if pool else map
        for index, family in enumerate(names, 1):
            progress = f"{index}/{len(names)}"
            print(f"[{progress}] {family}", flush=True)
            try:
                agent, variants = _load_planner(family, families.get(family))
            except Exception as exc:
                benchmarks.append(Benchmark(family, errors=[str(exc)]))
                print(f"  {exc}", flush=True)
            else:
                for env_id in variants:
                    benchmark = Benchmark(env_id)
                    benchmarks.append(benchmark)
                    evaluate = partial(_run_batch, env_id=env_id, agent=agent, max_steps=max_steps)
                    try:
                        for batch in run(evaluate, batches):
                            benchmark.description = batch.description
                            benchmark.results.extend(batch.results)
                            benchmark.errors.extend(batch.errors)
                    except Exception as exc:
                        benchmark.errors.append(f"{type(exc).__name__} {exc}")
                    print(benchmark.row(), flush=True)
            report = _report(benchmarks, seeds, max_steps, workers, progress)
            output.write_text(report, encoding="utf-8")
    print(f"Planner report saved to {output}")
    return not any(b.errors for b in benchmarks)
