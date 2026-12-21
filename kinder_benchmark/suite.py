"""Discover local planners and benchmark them on the same seeds."""

import atexit
import multiprocessing
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from contextlib import closing
from dataclasses import dataclass, field
from importlib.metadata import version
from time import monotonic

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
    return load_agent("planner", family), variants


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

    def row(self, show_timeouts=False):
        count = len(self.results)
        successes = sum(result.terminated for result in self.results)
        rate = steps = "—"
        if count:
            summary = summarize(self.results)
            rate = f"{summary['success_rate']:.1%}"
            steps = f"{summary['average_steps']:.2f}"
        label = self.name.removeprefix("kinder/")
        timeouts = f"{sum(r.timed_out for r in self.results)} | " if show_timeouts else ""
        return (
            f"| [{label}](#{label.lower()}) | {count} | {successes} | {rate} | "
            f"{steps} | {timeouts}{len(self.errors)} |"
        )

    def details(self):
        parts = [f"### {self.name.removeprefix('kinder/')}", self.description]
        missed = sorted(r.seed for r in self.results if not r.terminated)
        if missed:
            parts.append("**Unsolved seeds** " + ", ".join(map(str, missed)))
        expired = sorted(r.seed for r in self.results if r.timed_out)
        if expired:
            parts.append("**Scene timeout seeds** " + ", ".join(map(str, expired)))
        if self.errors:
            parts.append("#### Errors\n\n" + "\n".join(f"- {e}" for e in sorted(self.errors)))
        return "\n\n".join(parts)


class _Worker:
    """Keep just the current environment open across consecutive seeds."""

    def __init__(self, max_steps):
        self.max_steps = max_steps
        self.env_id = None
        self.env = None

    def close(self):
        if self.env is not None:
            self.env.close()
            self.env = self.env_id = None

    def run(self, env_id, agent, seed):
        episode = Benchmark(env_id)
        try:
            if self.env_id != env_id:
                self.close()
                self.env = kinder.make(env_id, max_episode_steps=self.max_steps)
                self.env_id = env_id
                episode.description = describe(self.env)
            episode.results.append(run_episode(self.env, agent, seed, self.max_steps))
        except Exception as exc:
            episode.errors.append(f"Seed {seed} — {type(exc).__name__} {exc}")
        return episode


_worker: _Worker


def _init_worker(max_steps):
    global _worker
    kinder.register_all_environments()
    _worker = _Worker(max_steps)
    atexit.register(_worker.close)


def _run_job(job):
    return _worker.run(*job)


def _completed(jobs, workers, max_steps, timeout=None):
    """Feed a shared queue across family boundaries and consume in finish order."""
    jobs = iter(jobs)
    if timeout is not None:
        from .timed import timed_episodes

        with closing(timed_episodes(jobs, workers, max_steps, timeout, describe=describe)) as stream:
            for env_id, seed, description, outcome in stream:
                episode = Benchmark(env_id, description)
                if isinstance(outcome, Exception):
                    episode.errors.append(f"Seed {seed} — {outcome}")
                else:
                    episode.results.append(outcome)
                yield episode
        return
    if workers <= 1:
        with closing(_Worker(max_steps)) as worker:
            for job in jobs:
                yield worker.run(*job)
        return

    with ProcessPoolExecutor(
        max_workers=workers, mp_context=multiprocessing.get_context("spawn"),
        initializer=_init_worker, initargs=(max_steps,),
    ) as pool:
        # Keep a small backlog so reporting never stalls dispatch. Avoid
        # allocating one future per scene for large sweeps.
        pending = set()
        while True:
            while len(pending) < 2 * workers:
                job = next(jobs, None)
                if job is None:
                    break
                pending.add(pool.submit(_run_job, job))
            if not pending:
                return
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                yield future.result()


def _family_table(families, successes, seed_count):
    """Count variants separately from scenes, including pending and failed runs."""
    rows = [
        "## Results by family", "",
        "| Family | Registered variants | Solved on ≥1 seed | Solved on all seeds |",
        "| --- | ---: | ---: | ---: |",
    ]
    total = any_seed = all_seeds = 0
    for family, variants in families.items():
        counts = [successes.get(env_id, 0) for env_id in variants]
        some = sum(n > 0 for n in counts)
        every = counts.count(seed_count)
        rows.append(f"| {family} | {len(counts)} | {some} | {every} |")
        total += len(counts)
        any_seed += some
        all_seeds += every
    rows.append(f"| **Total** | **{total}** | **{any_seed}** | **{all_seeds}** |")
    return rows


def _report(benchmarks, seeds, max_steps, workers, progress, timeout=None, *, families):
    seed_list = ", ".join(map(str, seeds))
    if len(seeds) > 2 and seeds == list(range(seeds[0], seeds[0] + len(seeds))):
        seed_list = f"{seeds[0]}–{seeds[-1]}"
    runs = sum(len(b.results) for b in benchmarks)
    successes = {b.name: sum(r.terminated for r in b.results) for b in benchmarks}
    errors = sum(len(b.errors) for b in benchmarks)
    limit = f" · Scene timeout {timeout:g} s" if timeout else ""
    column = "Scene timeouts | " if timeout else ""
    divider = "---: | " if timeout else ""
    lines = [
        "# KinDER planner benchmark", "",
        f"**{sum(successes.values())} successes in {runs} completed runs** · {errors} errors", "",
        progress, "",
        f"KinDER {version('kindergarden')} · Seeds {seed_list} · "
        f"Step limit {max_steps} · Worker limit {workers}{limit}", "",
        "Success requires KinDER termination. Average steps include timeouts. "
        "Errors are excluded from the run count and averages.", "",
        *_family_table(families, successes, len(seeds)), "",
        "## Results by variant", "",
        f"| Benchmark | Runs | Successes | Success rate | Average steps | {column}Errors |",
        f"| --- | ---: | ---: | ---: | ---: | {divider}---: |",
        *(b.row(show_timeouts=timeout is not None) for b in benchmarks),
        "", "## Tasks and spaces", "",
        "\n\n".join(b.details() for b in benchmarks),
    ]
    return "\n".join(lines) + "\n"


def run_suite(families, seeds, max_steps, workers, output, timeout=None):
    """Schedule independent episodes across the entire suite."""
    names = planner_families()
    if not names:
        raise ValueError("No planner modules or packages found")
    output.parent.mkdir(parents=True, exist_ok=True)
    planner_variants = {name: families.get(name, []) for name in names}
    benchmarks = {}
    agents = {}
    for family in names:
        try:
            agent, variants = _load_planner(family, families.get(family))
        except Exception as exc:
            benchmarks[family] = Benchmark(family, errors=[str(exc)])
            print(f"{family} — {exc}", flush=True)
            continue
        for env_id in variants:
            benchmarks[env_id] = Benchmark(env_id)
            agents[env_id] = agent

    # Order by environment for reuse, but never wait for a variant to finish
    # before dispatching seeds from the next one.
    jobs = ((env_id, agent, seed) for env_id, agent in agents.items() for seed in seeds)
    total = len(agents) * len(seeds)
    checked = len(benchmarks) - len(agents)

    def checkpoint():
        active = [b for b in benchmarks.values() if b.results or b.errors]
        progress = (
            f"{len(names)} planner families · {len(agents)} scheduled variants · "
            f"{total} scheduled runs · {checked}/{len(benchmarks)} rows finished"
        )
        report = _report(active, seeds, max_steps, workers, progress, timeout,
                         families=planner_variants)
        output.write_text(report, encoding="utf-8")

    print(f"Scheduling {total} episodes across {len(agents)} variants "
          f"in {len(names)} planner families with up to {workers} workers", flush=True)
    last_update = monotonic()
    for index, episode in enumerate(_completed(jobs, min(workers, total), max_steps, timeout), 1):
        benchmark = benchmarks[episode.name]
        if episode.description:
            benchmark.description = episode.description
        benchmark.results.extend(episode.results)
        benchmark.errors.extend(episode.errors)
        finished = len(benchmark.results) + len(benchmark.errors) == len(seeds)
        if finished:
            checked += 1
            print(benchmark.row(show_timeouts=timeout is not None), flush=True)
        if finished or monotonic() - last_update >= 10:
            print(f"[{index}/{total}] episodes processed", flush=True)
            checkpoint()
            last_update = monotonic()
    if not total:
        checkpoint()
    print(f"Planner report saved to {output}")
    return not any(b.errors for b in benchmarks.values())
