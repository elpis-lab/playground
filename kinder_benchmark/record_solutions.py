"""Record one seed for each implemented planner's documented benchmark."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import escape
import json
import os
from pathlib import Path
import subprocess
import sys

from .catalog import ROOT, catalog
from .evaluation import load_agent
from .suite import planner_families


def recording_targets():
    registered = catalog()
    targets = []
    budgets = {"BalanceBeam3D": 1500, "DynPushT2D": 2000,
               "DynScoopPour2D": 2500, "SweepSimple3D": 7000}
    for family in planner_families():
        variants = registered.get(family, [])
        target = getattr(load_agent("planner", family), "benchmark_env_id", None)
        if target is None and len(variants) == 1:
            target = variants[0]
        if target is None:
            # Older planners specify their representative variant in a saved report.
            documented = set()
            for path in (ROOT / family / "results/planner").glob("*.json"):
                data = json.loads(path.read_text())
                if data.get("environment") in variants:
                    documented.add(data["environment"])
            if len(documented) == 1:
                target = documented.pop()
        if target not in variants:
            raise ValueError(f"Cannot select an available documented variant for {family}")
        targets.append((target, budgets.get(family, 1000)))
    # Begin with the requested 100-cube attempt, and include the solved smaller variant.
    targets.sort(key=lambda job: (job[0] != "kinder/ScoopPour3D-o100-v0", job[0]))
    targets.append(("kinder/ScoopPour3D-o10-v0", 1000))
    return targets


def write_index(directory, records):
    records = sorted(records, key=lambda row: (row["environment"] != "kinder/ScoopPour3D-o100-v0", row["environment"]))
    (directory / "index.json").write_text(json.dumps(records, indent=2) + "\n")
    lines = ["# Planner videos", "", "One fresh rollout per variant, seed 0 by default. "
             "Playback contains one frame per action, a one-second initial still and a two-second final still. "
             "Runs stop at the environment's first goal flag or the step limit; this is not a separate settling validation.", "",
             "Open [index.html](index.html) for the video gallery.", "",
             "| Benchmark | Seed | Outcome | Steps | Video |", "| --- | ---: | --- | ---: | --- |"]
    cards = []
    for row in records:
        name = row["environment"].removeprefix("kinder/")
        outcome = row["outcome"]
        video = row.get("video")
        link = f"[MP4]({video})" if video else "—"
        lines.append(f"| {name} | {row['seed']} | {outcome} | {row.get('steps', '—')} | {link} |")
        if video:
            poster = f' poster="{escape(row["poster"], quote=True)}"' if row.get("poster") else ""
            cards.append(f'<article><h2>{escape(name)}</h2><p>Seed {row["seed"]} · {escape(outcome)} · '
                         f'{row["steps"]} steps · {row["fps"]} FPS</p><video controls preload="none" '
                         f'src="{escape(video, quote=True)}"{poster}></video><p><a href="{escape(video, quote=True)}">'
                         'Download MP4</a></p></article>')
    (directory / "README.md").write_text("\n".join(lines) + "\n")
    (directory / "index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<title>KinDER solution videos</title><style>body{font:16px system-ui;background:#f3f5f8;'
        'color:#192331;max-width:1100px;margin:32px auto;padding:0 20px}article{background:white;'
        'padding:20px;margin:24px 0;border-radius:12px}h2{font-size:18px;overflow-wrap:anywhere}'
        'video{width:100%;max-height:650px;background:#111}a{color:#1258b0}</style>'
        '<h1>KinDER solution videos</h1><p>Fresh planner runs. Each video states whether the goal was reached. '
        'Playback omits planning delays. The final frame is held for two seconds.</p>' + "".join(cards) + '</html>'
    )


def record(job, directory, seed, fps):
    env_id, limit = job
    stem = f"{env_id.removeprefix('kinder/')}_planner_seed-{seed}"
    video, report, log = [directory / (stem + suffix) for suffix in (".mp4", ".json", ".log")]
    base = {"environment": env_id, "seed": seed, "fps": fps, "max_steps": limit}
    if not (video.exists() and report.exists()):
        command = [sys.executable, "-m", "kinder_benchmark", "--env", env_id,
                   "--agent", "planner", "--seed", str(seed), "--episodes", "1",
                   "--max-steps", str(limit), "--fps", str(fps), "--video", str(video),
                   "--output", str(report)]
        print(f"Recording {env_id} (seed {seed}, limit {limit})", flush=True)
        with log.open("w") as stream:
            completed = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT)
        if completed.returncode:
            return {**base, "outcome": "ERROR", "log": log.name}
    data = json.loads(report.read_text())
    assert data["environment"] == env_id and data["seeds"] == [seed]
    assert data["max_steps"] == limit
    import imageio.v2 as imageio

    with imageio.get_reader(video) as reader:
        metadata = reader.get_meta_data()
        initial = reader.get_data(0)
    if metadata["fps"] != fps:
        raise ValueError(f"Existing video has different FPS: {video}")
    result = data["episodes"][0]
    from PIL import Image

    poster = directory / (stem + ".jpg")
    Image.fromarray(initial).save(poster, quality=85)
    return {**base, "video": video.name, "report": report.name, "steps": result["steps"],
            "poster": poster.name,
            "duration_seconds": metadata["duration"],
            "outcome": "Solved" if result["terminated"] else "Incomplete (step limit)"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path("vidoes"))
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--fps", type=int, default=60)
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--skip-env", action="append", default=[], help="Omit a variant already being recorded")
    args = parser.parse_args()
    if args.seed < 0 or args.fps < 1 or args.jobs < 1:
        parser.error("seed must be nonnegative; fps and jobs must be positive")
    os.environ.setdefault("MUJOCO_GL", "egl")
    os.environ.setdefault("LP_NUM_THREADS", str(max(1, min(8, (os.cpu_count() or 2) // args.jobs))))
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    directory = args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    jobs = [job for job in recording_targets() if job[0] not in args.skip_env]
    if not jobs:
        parser.error("No recording targets remain")
    # Finish the requested first video before dispatching the remaining jobs.
    records = [record(jobs[0], directory, args.seed, args.fps)]
    write_index(directory, records)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        pending = [pool.submit(record, job, directory, args.seed, args.fps) for job in jobs[1:]]
        for future in as_completed(pending):
            row = future.result()
            records.append(row)
            write_index(directory, records)
            print(f"[{len(records)}/{len(jobs)}] {row['environment']}: {row['outcome']}", flush=True)
    if any(row["outcome"] == "ERROR" for row in records):
        raise SystemExit("Some recordings failed; see the logs in the output directory")


if __name__ == "__main__":
    main()
