# KinDER agent benchmarks

Each [benchmark folder](benchmarks/) owns its agents and results. KinDER 0.2.5
provides 33 families with 125 variants, including the optional Vega environments.
For example, [Motion2D](benchmarks/Motion2D/) has one editable
[random policy](benchmarks/Motion2D/random_agent.py) and
[six separate reports](benchmarks/Motion2D/results/random/) for different passage counts.
[ClutteredRetrieval2D](benchmarks/ClutteredRetrieval2D/) also contains the original
planner, demo, geometry tests, and historical measurements.
[ClutteredStorage2D](benchmarks/ClutteredStorage2D/README.md) includes a shelf-packing
planner that solved all 20 tested seven-block scenes with a 1,000-action limit.
[PushPullHook2D](benchmarks/PushPullHook2D/) includes a planner that grasps
the hook and pushes or pulls the movable button onto its target.
Observation-based planners are also available for
[Motion2D](benchmarks/Motion2D/README.md),
[Obstruction2D](benchmarks/Obstruction2D/README.md), and
[StickButton2D](benchmarks/StickButton2D/README.md).

## Setup

Use Python 3.10–3.12 and install in editable mode from the repository root.

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[all]'
kinder-bench --list
```

The `all` extra adds the Vega backend. For the other families, `pip install -e .`
suffices. The CLI reads the installed [KinDER](https://github.com/Princeton-Robot-Planning-and-Learning/kindergarden)
registry. A full sweep reports missing benchmark families if a backend is unavailable.

On headless Ubuntu, MuJoCo needs `libosmesa6`. If you use the copy unpacked
inside this checkout's virtual environment, set the library path in your shell.

```bash
export LD_LIBRARY_PATH="$PWD/.venv/osmesa/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
```

KinDER downloads about 1 GB of
MimicLabs assets on first use. LimbRepositioning3D builds IKFast on first use
and needs a C++ compiler, Python headers, BLAS, LAPACK, and the Fortran runtime.
When using OpenBLAS on Ubuntu with `liblapack.a` in `/usr/lib/x86_64-linux-gnu`,
export `LAPACK_DIR=/usr/lib/x86_64-linux-gnu`. Run the first episode with one
worker so the initial build and downloads finish before parallel use.

## Benchmark all planners

From the repository root, run every implemented planner on the same seeds
and write [planner_results.md](planner_results.md).

```bash
source .venv/bin/activate
kinder-bench --all-planners --num-seeds 10 --workers 4
```

The command discovers `planner_agent.py` files and `planner_agent/` packages
under `benchmarks/`. It skips random-only folders. Each current planner runs
on its documented variant. For a new planner, set `benchmark_env_id` on its
`Agent` class to target one variant. Without that attribute, the suite runs
every registered variant in that family.

The defaults are 10 seeds starting at 0, one worker and a limit of 1,000
actions per episode. Workers share one queue across all benchmarks. Each
job runs one seed. Jobs are grouped by environment so workers can reuse
it, and a free worker can start the next benchmark while other workers
finish slower scenes. The pool size is limited by the total number of
episodes across the suite.

`--episodes` is an alias for `--num-seeds`. Use `--seeds 3 7 42` for an
explicit list, or change the starting seed, action limit and report path.

```bash
kinder-bench --all-planners --seed 100 --num-seeds 50 --workers 8 \
    --max-steps 100 --output reports/planners-100-149.md
```

The report updates when a benchmark finishes and roughly every 10 seconds
as new results arrive. It replaces the file at the selected path. Rows stay
in benchmark order and show partial results while the suite runs. The table
includes completed runs, successes, success rates and average steps including
timeouts. Click a benchmark name to see the task, observation
fields, action definitions and any unsolved seeds. A missing backend or a
planner error appears in the report and sets a nonzero exit status after the
remaining benchmarks finish. The suite leaves the per-variant JSON files alone.

### Limit time per scene

By default, episodes have a step limit and unlimited computation time.
Use `--timeout` to set a wall-clock budget in seconds for each seed.
For example, this run allows up to 60 seconds and 1,000 actions per scene.

```bash
kinder-bench --all-planners --num-seeds 300 --workers 30 \
    --timeout 60 --output reports/planners-60s.md
```

The clock starts immediately before the environment resets for that seed.
It includes reset, agent construction, planning, simulation and any time
spent rendering or paused. Queue time, worker startup and environment
creation are excluded. The same option works with `--env` for a single
benchmark. Fractional seconds are supported.

The first limit reached ends the scene. If a planner gets stuck inside an
action, the evaluator stops that worker and starts a replacement for pending
work. A scene timeout counts as an unsuccessful run with the steps and reward
completed so far, possibly zero. The Markdown report lists scene timeouts
separately from step limits and errors. Timed JSON reports record
`timeout_seconds` and a `timed_out` flag for each episode.

## Create an agent

```bash
kinder-bench --env Motion2D --new-agent greedy
# Edit benchmarks/Motion2D/greedy_agent.py
kinder-bench --env Motion2D --agent greedy --max-steps 100 --save
```

Use `--env all --new-agent greedy` to create independent starter files everywhere.
Existing files and packages are preserved. For a new KinDER family, run
`--new-agent random` to generate its random baseline policy.

Replace the starter's `act(observation, info)` with your policy. Each episode
gets a fresh `Agent` with keyword arguments `observation_space`, `action_space`,
and `seed`. The evaluator checks each action against the environment's action
space. Larger agents can use a `<name>_agent/` package exporting `Agent` from
`__init__.py`, as in [the planner](benchmarks/ClutteredRetrieval2D/planner_agent/).

## Kinematic3D, Vega and Dynamic2D planners

Each benchmark has its own `planner` agent. Select a specific variant by its
full ID. This loop runs the same seeds 0–9 and 100-action limit used for the
random baselines.

```bash
for variant in BaseMotion3D-v0 KinematicShelf3D-o3-v0 Obstruction3D-o2-v0 \
    Packing3D-p2-v0 PrplLab3D-o2-v0 Table3D-o2-v0 Transport3D-o2-v0 \
    VegaMotion3D-v0 VegaPickPlace3D-v0 DynObstruction2D-o2-v0 DynPushPullHook2D-o1-v0
do
    kinder-bench --env "kinder/$variant" --agent planner --max-steps 100
done
```

See the benchmark folders for algorithms, test commands and limitations.
To try 100 more scenes, add `--seed 300 --episodes 100 --workers 6` to a
run. Keep `--save` for the standard comparison, as it replaces the report
for that agent and variant. Use `--output` to keep a separate report.

| Benchmark | Task | Results by seed |
| --- | --- | --- |
| [BaseMotion3D](benchmarks/BaseMotion3D/) | Navigate the mobile base to the target disk. | [Planner](benchmarks/BaseMotion3D/results/planner/BaseMotion3D-v0.json) · [Random](benchmarks/BaseMotion3D/results/random/BaseMotion3D-v0.json) |
| [KinematicShelf3D](benchmarks/KinematicShelf3D/) | Place three books on the shelf. | [Planner](benchmarks/KinematicShelf3D/results/planner/KinematicShelf3D-o3-v0.json) · [Random](benchmarks/KinematicShelf3D/results/random/KinematicShelf3D-o3-v0.json) |
| [Obstruction3D](benchmarks/Obstruction3D/) | Clear the target area and place the block inside it. | [Planner](benchmarks/Obstruction3D/results/planner/Obstruction3D-o2-v0.json) · [Random](benchmarks/Obstruction3D/results/random/Obstruction3D-o2-v0.json) |
| [Packing3D](benchmarks/Packing3D/) | Fit both parts into the rack. | [Planner](benchmarks/Packing3D/results/planner/Packing3D-p2-v0.json) · [Random](benchmarks/Packing3D/results/random/Packing3D-p2-v0.json) |
| [PrplLab3D](benchmarks/PrplLab3D/) | Move two cubes from the floor to the countertop. | [Planner](benchmarks/PrplLab3D/results/planner/PrplLab3D-o2-v0.json) · [Random](benchmarks/PrplLab3D/results/random/PrplLab3D-o2-v0.json) |
| [Table3D](benchmarks/Table3D/) | Lift either cube more than 10 cm above the table. | [Planner](benchmarks/Table3D/results/planner/Table3D-o2-v0.json) · [Random](benchmarks/Table3D/results/random/Table3D-o2-v0.json) |
| [Transport3D](benchmarks/Transport3D/) | Move both cubes and the box onto the table. | [Planner](benchmarks/Transport3D/results/planner/Transport3D-o2-v0.json) · [Random](benchmarks/Transport3D/results/random/Transport3D-o2-v0.json) |
| [VegaMotion3D](benchmarks/VegaMotion3D/) | Reach the target sphere with Vega’s right arm. | [Planner](benchmarks/VegaMotion3D/results/planner/VegaMotion3D-v0.json) · [Random](benchmarks/VegaMotion3D/results/random/VegaMotion3D-v0.json) |
| [VegaPickPlace3D](benchmarks/VegaPickPlace3D/) | Move the cube onto the target patch and release it. | [Planner](benchmarks/VegaPickPlace3D/results/planner/VegaPickPlace3D-v0.json) · [Random](benchmarks/VegaPickPlace3D/results/random/VegaPickPlace3D-v0.json) |
| [DynObstruction2D](benchmarks/DynObstruction2D/) | Clear the goal surface and place the block on it. | [Planner](benchmarks/DynObstruction2D/results/planner/DynObstruction2D-o2-v0.json) · [Random](benchmarks/DynObstruction2D/results/random/DynObstruction2D-o2-v0.json) |
| [DynPushPullHook2D](benchmarks/DynPushPullHook2D/) | Pull the target block to the middle wall. | [Planner](benchmarks/DynPushPullHook2D/results/planner/DynPushPullHook2D-o1-v0.json) · [Random](benchmarks/DynPushPullHook2D/results/random/DynPushPullHook2D-o1-v0.json) |

## Dynamic planners

These controllers use observation feedback to push the T-shaped object, scoop
and pour particles with a hook, or place three cubes on the balance beam.
See each benchmark's documentation for validation results and limitations:
[DynPushT2D](benchmarks/DynPushT2D/README.md),
[DynScoopPour2D](benchmarks/DynScoopPour2D/README.md), and
[BalanceBeam3D](benchmarks/BalanceBeam3D/README.md).

| Planner | Tested scenes | Result | Action limit |
| --- | --- | --- | --- |
| DynPushT2D | Seeds 0–9 | 10/10 solved | 2,000 |
| DynScoopPour2D | Seeds 0, 1, 10, 14 | 2/4 solved; wall-adjacent hooks timed out | 2,500 |
| BalanceBeam3D | Seeds 0, 1, 10 | 3/3 stable after release and settling | 1,500 |

These are limited validation sets, not guarantees for every scene.

```bash
source .venv/bin/activate
kinder-bench --env kinder/DynPushT2D-t1-v0 --agent planner --render --episodes 1 --max-steps 2000 --fps 60
kinder-bench --env kinder/DynScoopPour2D-o30-v0 --agent planner --render --episodes 1 --max-steps 2500 --fps 60
kinder-bench --env kinder/BalanceBeam3D-o3-v0 --agent planner --render --episodes 1 --max-steps 1500 --fps 60
```

Omit `--render` for evaluation. The standard success flag can precede physical
settling: BalanceBeam checks a broad region above the beam, and ScoopPour uses
the previous observation. Their benchmark folders document additional checks
that continue through settling.

## Visualize agents

Use `--render` (or `--visualize`) from a desktop terminal to open a live viewer.
Any benchmark-local agent can be selected with `--agent`.

```bash
source .venv/bin/activate
kinder-bench --env kinder/ClutteredStorage2D-b7-v0 --agent random --render --max-steps 100
kinder-bench --env kinder/Motion2D-p3-v0 --agent planner --render --max-steps 200
kinder-bench --env kinder/Obstruction2D-o2-v0 --agent planner --render --max-steps 200
kinder-bench --env kinder/PushPullHook2D-v0 --agent planner --render --max-steps 100
kinder-bench --env kinder/StickButton2D-b3-v0 --agent random --render --max-steps 100
kinder-bench --env kinder/KinematicShelf3D-o3-v0 --agent planner --render --seeds 1 --fps 10
kinder-bench --env kinder/VegaPickPlace3D-v0 --agent planner --render --seeds 1 --fps 10
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --render --seeds 3 --fps 10
```

Space pauses/resumes, N advances one action and pauses, and Esc or closing the
window stops the run. Add `--paused` to inspect the initial scene or `--fps 10`
to slow playback (default 20 actions per second; rendering and planning can be
slower). Images fit the window while preserving their aspect ratio.

The viewer uses the same seeds, action validation, rewards, and episode limits
as evaluation. By default it runs 10 scenes, advancing automatically at episode
end and closing after the last scene. Use `--episodes 1`, `--seed`, or `--seeds`
to select scenes. Families run their variants sequentially. Rendering requires
`--workers 1`; `--save` and `--output` work after a variant finishes, but quitting
early does not save a partial report for that variant. A graphical display is
required for the live window.

## Run baselines

Every run prints the problem's goal and selected variant details from KinDER's
metadata before the first action. This also applies to `--render`, parallel
runs, and each variant in a batch.

The checked-in suite uses seeds 0–9 and a **100-action limit** per episode.
Use the same budget when comparing a new agent against these reports.

```bash
# One variant, with an optional custom output file
kinder-bench --env kinder/Motion2D-p2-v0 --max-steps 100 --output /tmp/motion.json

# Every variant of one family
kinder-bench --env Motion2D --agent random --max-steps 100 --save

# Rebuild the complete random baseline
kinder-bench --env all --agent random --episodes 10 --max-steps 100 --save
```

`--save` replaces each successful run's
`benchmarks/<family>/results/<agent>/<variant>.json`. Without an output option,
runs only print results. Batch evaluation continues after a failed variant and
exits with an error listing failures. Earlier reports for failed variants remain
in place.

Each JSON report includes the seeds, episode returns, step counts, termination
and truncation flags, and summary statistics. Average reward is the mean of
episode sums. Success rate counts episodes with KinDER's termination flag.
A time limit alone counts as truncation.

Use `--seed 100 --episodes 10` for seeds 100–109 or `--seeds 96 232 249` for
specific scenes. `--workers 4` parallelizes episodes within each variant.
The default remains 10 episodes of up to 1,000 actions on
`kinder/ClutteredRetrieval2D-o10-v0`.

```bash
kinder-bench --agent planner --seeds 96 232 249
python -m benchmarks.ClutteredRetrieval2D.demo --paused --seed 42
python -m unittest discover -v
```
