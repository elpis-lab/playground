# KinDER agent benchmarks

The [outcome video gallery](https://elpis-lab.github.io/playground/) presents all
125 variants, including success, failure, and fixed-seed comparison videos.
The original [gallery URL](https://elpis-lab.github.io/playground/vidoes/outcomes.html)
and benchmark anchors also work on GitHub Pages.

The [Pages workflow](https://github.com/elpis-lab/playground/blob/main/.github/workflows/pages.yml)
packages gallery, report, and benchmark updates from `main`, updates the
`gh-pages` publishing branch, and requests GitHub's Pages deployment. It copies
the existing HTML and its linked assets without running benchmarks or generating
videos. To build the same site locally, run `python3 tools/build_pages.py`; the
output is `build/pages/`.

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
The [Dynamic3D results](#dynamic3d-planners) include
navigation, object manipulation and limb repositioning.

## Families, variants and seeds

KinDER 0.2.5 supplies **33 task families and 125 registered variants**.
Each family has its own planner and random agent. A family such as Motion2D
contains related tasks. A variant such as `kinder/Motion2D-p3-v0` specifies
a configuration, in this case three passages. Seeds select different scenes
within the same variant. Run `kinder-bench --list` to see the registered
IDs, counts and planner availability for your installation.

| Category | Families | Variants | Variants per family |
| --- | ---: | ---: | --- |
| Kinematic2D | 6 | 24 | ClutteredRetrieval2D (3), ClutteredStorage2D (4), Motion2D (6), Obstruction2D (5), PushPullHook2D (1), StickButton2D (5) |
| Dynamic2D | 4 | 12 | DynObstruction2D (4), DynPushPullHook2D (3), DynPushT2D (1), DynScoopPour2D (4) |
| Kinematic3D | 8 | 24 | BaseMotion3D (1), KinematicCylinderShelf3D (3), KinematicShelf3D (5), Obstruction3D (5), Packing3D (3), PrplLab3D (2), Table3D (3), Transport3D (2) |
| Kinematic3Dv2 | 2 | 2 | VegaMotion3D (1), VegaPickPlace3D (1) |
| Dynamic3D | 13 | 63 | BalanceBeam3D (1), ConstrainedCupboard3D (6), Dynamo3D (3), FrankaPickPlace3D (1), LimbRepositioning3D (16), PickPlace3D (1), Rearrange3D (10), ScoopPour3D (6), Shelf3D (6), SortClutteredBlocks3D (4), SweepIntoDrawer3D (1), SweepSimple3D (6), Tossing3D (2) |
| **Total** | **33** | **125** | |

In the [three-seed evaluation](reports/planner_results_all_variants.md), the
planners solved **344 of 375 scenes**. All 33 families had at least one
success. Of the 125 variants, 109 passed all three seeds, nine passed one
or two seeds, and seven had no successes. Twelve scenes reached the
420-second limit and 19 reached the 7,000-action limit. No scene raised an
evaluation error.

| Family | Variants with no successes on seeds 0–2 | Limit reached |
| --- | --- | --- |
| [LimbRepositioning3D](benchmarks/LimbRepositioning3D/README.md) | Bed right arm and wheelchair left leg | Actions |
| [ScoopPour3D](benchmarks/ScoopPour3D/README.md) | 40, 50 and 100 cubes | Time |
| [SortClutteredBlocks3D](benchmarks/SortClutteredBlocks3D/README.md) | 12 objects into the cupboard and 20 cubes into bowls | Actions |

The earlier [300-seed report](planner_results_big.md) evaluated 33 selected
variants and recorded 3,000 OSMesa errors. Its averages exclude those errors.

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

On headless Ubuntu, MuJoCo needs `libosmesa6`. The CLI and its workers use the
system library when available. They also detect the copy unpacked under
`$VIRTUAL_ENV/osmesa/usr/lib/<architecture>-linux-gnu/` in this checkout.
For standalone scripts that import KinDER directly, you can also set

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
under `benchmarks/`. It skips random-only folders and runs each planner
on **every registered variant** of its family. The first table counts how
many variants each planner solved on at least one seed and on every seed.
The second shows each variant separately.
A planner's `benchmark_env_id` is still useful as a default for
standalone tests, but it no longer limits suite coverage.

To reproduce the three-seed evaluation or schedule the full 37,500 scenes
with the earlier 300-seed budget, use separate report files.

```bash
kinder-bench --all-planners --num-seeds 3 --workers 30 \
    --max-steps 7000 --timeout 420 --output reports/planner_results_all_variants.md

kinder-bench --all-planners --num-seeds 300 --workers 30 \
    --max-steps 7000 --timeout 600 --output reports/planner_results_300.md
```

The defaults are 10 seeds starting at 0, one worker and a limit of 1,000
actions per episode. Workers share one queue across all benchmarks. Each
job runs one seed. Jobs are grouped by environment so workers can reuse
it, and a free worker can start the next benchmark while other workers
finish slower scenes. The pool size is limited by the total number of
episodes across the suite.

For [SweepSimple3D](benchmarks/SweepSimple3D/README.md), use
`--max-steps 7000` to give the robot enough actions to move all 50 cubes.
This setting applies to every scene, including the expensive 100-cube
ScoopPour3D task.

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
and `seed`. A planner that needs the public task ID to distinguish goals
can declare an additional `env_id` keyword parameter in its constructor, as
in [Rearrange3D](benchmarks/Rearrange3D/planner_agent.py).
The evaluator checks each action against the environment's action
space. Larger agents can use a `<name>_agent/` package exporting `Agent` from
`__init__.py`, as in [the planner](benchmarks/ClutteredRetrieval2D/planner_agent/).

## Kinematic3D, Vega and Dynamic2D planners

The [cylinder shelf planner](benchmarks/KinematicCylinderShelf3D/README.md)
uses side grasps for one to three cylinders. Each benchmark has its own
`planner` agent. Select a specific variant by its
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

| Planner | Tested scenes | Result | Action limit |
| --- | --- | --- | ---: |
| [DynPushT2D](benchmarks/DynPushT2D/README.md) | Seeds 0–9 | 10/10 solved | 2,000 |
| [DynScoopPour2D](benchmarks/DynScoopPour2D/README.md) | Seeds 0, 1, 10, 14 | 2/4 solved. Wall-adjacent hooks timed out. | 2,500 |

```bash
source .venv/bin/activate
kinder-bench --env kinder/DynPushT2D-t1-v0 --agent planner --render --episodes 1 --max-steps 2000 --fps 60
kinder-bench --env kinder/DynScoopPour2D-o30-v0 --agent planner --render --episodes 1 --max-steps 2500 --fps 60
kinder-bench --env kinder/BalanceBeam3D-o3-v0 --agent planner --render --episodes 1 --max-steps 1500 --fps 60
```

Omit `--render` for evaluation. DynScoopPour2D checks the previous
observation, so its benchmark folder also documents a settling check.

### Dynamic3D planners

The table shows selected local runs. For the current evaluation of all 63
Dynamic3D variants, see the [full report](reports/planner_results_all_variants.md).
Each name links to its implementation notes, run command and tests. The
success counts link to saved KinDER reports. Those runs used seeds 0–2, except for
BalanceBeam3D, which used seeds 0–9. Averages include unsuccessful runs.

| Planner | Task | Solved | Mean actions | Action limit |
| --- | --- | ---: | ---: | ---: |
| [BalanceBeam3D](benchmarks/BalanceBeam3D/README.md) | Balance three cubes on the beam. | [10/10](benchmarks/BalanceBeam3D/results/planner/BalanceBeam3D-o3-v0.json) | 644.4 | 1,000 |
| [ConstrainedCupboard3D](benchmarks/ConstrainedCupboard3D/README.md) | Insert the rod into the bottom shelf. | [3/3](benchmarks/ConstrainedCupboard3D/results/planner/ConstrainedCupboard3D-o1-v0.json) | 388.3 | 1,000 |
| [Dynamo3D](benchmarks/Dynamo3D/README.md) | Drive around three chairs into the target square. | [3/3](benchmarks/Dynamo3D/results/planner/Dynamo3D-o3-v0.json) | 90.3 | 1,000 |
| [FrankaPickPlace3D](benchmarks/FrankaPickPlace3D/README.md) | Move a cube across the desk with the FR3 arm. | [3/3](benchmarks/FrankaPickPlace3D/results/planner/FrankaPickPlace3D-o1-v0.json) | 69.3 | 1,000 |
| [LimbRepositioning3D](benchmarks/LimbRepositioning3D/README.md) | Guide the seated model’s left arm to the target joint angles. | [3/3](benchmarks/LimbRepositioning3D/results/planner/LimbRepositioning3D-wheelchair-left-arm-v0.json) | 291.3 | 1,000 |
| [PickPlace3D](benchmarks/PickPlace3D/README.md) | Move the floor cube into the target square. | [3/3](benchmarks/PickPlace3D/results/planner/PickPlace3D-o1-v0.json) | 221.0 | 1,000 |
| [Rearrange3D](benchmarks/Rearrange3D/README.md) | Place the boxed drink and can on opposite sides of the bowl. | [3/3](benchmarks/Rearrange3D/results/planner/Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0.json) | 421.0 | 1,000 |
| [ScoopPour3D](benchmarks/ScoopPour3D/README.md) | Transfer all 100 cubes to the green bin. | [0/3](benchmarks/ScoopPour3D/results/planner/ScoopPour3D-o100-v0.json) | 400.0 | 400 |
| [Shelf3D](benchmarks/Shelf3D/README.md) | Place two cubes on the third shelf. | [3/3](benchmarks/Shelf3D/results/planner/Shelf3D-o2-v0-current.json) | 251.3 | 1,000 |
| [SortClutteredBlocks3D](benchmarks/SortClutteredBlocks3D/README.md) | Sort four cubes into their matching color bins. | [3/3](benchmarks/SortClutteredBlocks3D/results/planner/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0.json) | 441.7 | 1,000 |
| [SweepIntoDrawer3D](benchmarks/SweepIntoDrawer3D/README.md) | Open the drawer and sweep five cubes into it. | [3/3](benchmarks/SweepIntoDrawer3D/results/planner/SweepIntoDrawer3D-o5-v0.json) | 564.0 | 1,000 |
| [SweepSimple3D](benchmarks/SweepSimple3D/README.md) | Move all 50 cubes to the right side of the island. | [3/3](benchmarks/SweepSimple3D/results/planner/SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0.json) | 4,876.3 | 7,000 |
| [Tossing3D](benchmarks/Tossing3D/README.md) | Toss a cube into the bin beyond the barrier. | [3/3](benchmarks/Tossing3D/results/planner/Tossing3D-o1-v0.json) | 369.7 | 1,000 |

To check additional seeds on an individual benchmark, replace
`--episodes 3` or `--episodes 10` with `--seeds 103 211 302` and omit `--save`.

**SweepSimple3D needs a longer action budget.** The robot carries cubes
around the island with its gripper. The default 1,000 actions cover about
a fifth of the task. To allow 7,000 actions per scene across the suite,
run the following command. Both SweepSimple3D and ScoopPour3D can take
several minutes per seed. A short `--timeout` may stop them early.

```bash
kinder-bench --all-planners --num-seeds 3 --workers 3 --max-steps 7000 \
    --output reports/planners-long.md
```

**ScoopPour3D remains unsolved at 100 cubes.** The planner moves small
groups with the gripper. It solved the [10-cube variant](benchmarks/ScoopPour3D/results/planner/ScoopPour3D-o10-v0.json)
on all three seeds. The suite evaluates all six pile sizes.

KinDER can signal success before objects come to rest. In a separate
[BalanceBeam3D settling check](benchmarks/BalanceBeam3D/results/planner/settled-validation.json),
all three cubes remained in contact with the beam on seeds 0–10.
[SweepSimple3D](benchmarks/SweepSimple3D/README.md) also has a validation
command that continues through release and checks the final cube speeds.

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

### Save solution videos

Install the optional encoder dependencies with `python -m pip install -e '.[video]'`.
Record one episode to MP4 without opening a viewer:

```bash
kinder-bench --env kinder/ScoopPour3D-o100-v0 --agent planner --seed 0 \
  --episodes 1 --max-steps 1000 --fps 60 \
  --video vidoes/ScoopPour3D-o100-v0_planner_seed-0.mp4
```

Add `--render` to watch while recording. On a headless machine with EGL support,
set `MUJOCO_GL=egl`. Video output requires one episode, one worker and no
`--timeout`. Existing MP4 files are preserved; choose a new filename to rerun.
The video includes the initial state, every action, and a final outcome caption.
Playback uses `--fps` actions per second, omits planning delays, and adds one
second at the start and two seconds at the end. Episode scoring is unchanged.
For TidyBot scenes, recording draws only the selected camera and disables
shadows and reflections to keep software rendering practical.

Record seed 0 for every implemented planner's documented variant, beginning
with ScoopPour3D, and create a local video gallery:

```bash
python -m kinder_benchmark.record_solutions --directory vidoes --seed 0 --fps 60 --jobs 2
```

This uses documented action budgets (including 7,000 for SweepSimple3D), includes
both the requested 100-cube ScoopPour3D attempt and its solved 10-cube variant,
and resumes recordings that already have an MP4 and matching JSON report.
Open [vidoes/index.html](vidoes/index.html) to browse the videos. Incomplete
attempts are labelled in the gallery and [recording index](vidoes/README.md).

## Run baselines

Every run prints the problem's goal and selected variant details from KinDER's
metadata before the first action. This also applies to `--render`, parallel
runs, and each variant in a batch.

The checked-in random baselines use seeds 0–9 and a **100-action limit** per episode.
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
