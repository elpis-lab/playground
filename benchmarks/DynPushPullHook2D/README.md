# DynPushPullHook2D

The robot must bring the target block into contact with the divider. The
`o0`, `o1` and `o5` variants place zero, one and five movable obstructions
near the block, respectively.

Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --max-steps 100 --save
kinder-bench --env kinder/DynPushPullHook2D-o5-v0 --agent planner --seeds 0 1 2 --max-steps 1000
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --seeds 0 1 3 --render --fps 10
python -m unittest benchmarks.DynPushPullHook2D.test_planner
```

The [planner](planner_agent.py) finds the handle tip from the observed hook
pose. When there is too little space for the gripper, the robot first nudges
the handle away from the left wall with a closed finger. It then aligns with
the shaft, advances and closes the gripper.

After grasping, the robot usually sweeps the block down and left. Near the
right wall, where there is less room to swing, it lifts the hook over the
block and pulls down. In crowded scenes (`o5`), the robot slows its sweep
near the left wall. For targets farther right, it rotates the hook low and
lifts it beside the cluster before reaching over the block. This reduces
the chance of pushing the target up against the top wall.

The controller tracks the block at each step. It uses the v0 dimensions
and counts observed obstructions without predicting individual collisions.
A deflection can spoil the grasp or leave the block beyond the hook's reach.
The controller tilts the hook to reach targets near the left wall. If the
target stops moving during dragging or pulling, it retries the approach
above the observed target position.

## Results

The latest 300-seed evaluation and remaining failures are recorded in the
[combined planner report](../../planner_results.md). The smaller runs below
are historical results from the original planner.

KinDER 0.2.5 charges one reward point per step. We used seeds 0–99 during
development. Pymunk contacts can vary slightly between runs. For example,
seed 6 took 83 actions in the saved report and 85 in a repeat run.

| Agent | Seeds | Step limit | Solved | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/DynPushPullHook2D-o1-v0.json) | 0–9 | 100 | 0/10 | -100.00 |
| [Planner](results/planner/DynPushPullHook2D-o1-v0.json) | 0–9 | 100 | 10/10 | -73.00 |
| Planner | 10–99 | 100 | 66/90 | -78.06 |
| Planner | 10–99 | 160 | 79/90 | -87.14 |
| Planner | 300–399 | 100 | 74/100 | -78.07 |
| Planner | 300–399 | 160 | 89/100 | -87.11 |

Repositioning the hook can take much of the episode. An extra 60 actions
allowed the planner to solve 15 more scenes on seeds 300–399.
To repeat those runs, replace `--seed 10 --episodes 90` below with
`--seed 300 --episodes 100`.

```bash
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --seed 10 --episodes 90 --max-steps 100 --workers 6
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --seed 10 --episodes 90 --max-steps 160 --workers 6
```
