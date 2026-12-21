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

## Kinematic3D planners

Each of these benchmarks has its own `planner` agent. Use the full environment
ID to select the variant the planner was designed for. To run all five on
the same ten scenes per variant as the random baselines, use

```bash
for variant in BaseMotion3D-v0 KinematicShelf3D-o3-v0 Obstruction3D-o2-v0 Packing3D-p2-v0 PrplLab3D-o2-v0
do
    kinder-bench --env "kinder/$variant" --agent planner --max-steps 100
done
```

See the benchmark folders for the algorithms, test commands, and limits of
each planner.

| Benchmark | Task | Results by seed |
| --- | --- | --- |
| [BaseMotion3D](benchmarks/BaseMotion3D/) | Navigate the mobile base to the target disk. | [Planner](benchmarks/BaseMotion3D/results/planner/BaseMotion3D-v0.json) · [Random](benchmarks/BaseMotion3D/results/random/BaseMotion3D-v0.json) |
| [KinematicShelf3D](benchmarks/KinematicShelf3D/) | Place three books on the shelf. | [Planner](benchmarks/KinematicShelf3D/results/planner/KinematicShelf3D-o3-v0.json) · [Random](benchmarks/KinematicShelf3D/results/random/KinematicShelf3D-o3-v0.json) |
| [Obstruction3D](benchmarks/Obstruction3D/) | Clear the target area and place the block inside it. | [Planner](benchmarks/Obstruction3D/results/planner/Obstruction3D-o2-v0.json) · [Random](benchmarks/Obstruction3D/results/random/Obstruction3D-o2-v0.json) |
| [Packing3D](benchmarks/Packing3D/) | Fit both parts into the rack. | [Planner](benchmarks/Packing3D/results/planner/Packing3D-p2-v0.json) · [Random](benchmarks/Packing3D/results/random/Packing3D-p2-v0.json) |
| [PrplLab3D](benchmarks/PrplLab3D/) | Move two cubes from the floor to the countertop. | [Planner](benchmarks/PrplLab3D/results/planner/PrplLab3D-o2-v0.json) · [Random](benchmarks/PrplLab3D/results/random/PrplLab3D-o2-v0.json) |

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
