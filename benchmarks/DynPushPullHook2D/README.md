# DynPushPullHook2D

The robot must bring the target block into contact with the divider. The
`o0`, `o1` and `o5` variants place zero, one and five movable obstructions
near the block, respectively.

Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --max-steps 7000 --save
kinder-bench --env kinder/DynPushPullHook2D-o5-v0 --agent planner --seeds 0 1 2 --max-steps 7000
kinder-bench --env kinder/DynPushPullHook2D-o1-v0 --agent planner --seeds 0 1 3 --render --fps 10
python -m unittest benchmarks.DynPushPullHook2D.test_planner
```

The [planner](planner_agent.py) finds the handle tip from the observed hook
pose. When there is too little space for the gripper, the robot first nudges
the handle away from the left wall with a closed finger. Turning and
approaching happen separately, with bounded base positions and wrapped
heading errors, before the gripper closes on the shaft.

After grasping, the robot clears relevant obstructions from left to right.
It leaves obstacles above or right of the target's route alone and remembers
obstacles already brought to the divider. Each attempt finishes its retreat before
lifting outside the observed block bounds, reaches at a fixed height, and
pulls downward. The shaft's offset accounts for the block's rotated width
and for the hook's lean near the left wall. If a vertical reach stalls at the right wall, it leans
the hook toward the block and raises the approach for the sloping short arm.

The controller limits the combined translation, rotation, and extension at
both hook tips to two centimeters per action to reduce contact impulses. If the current block stops
moving, it approaches again using the updated observation. All choices use
observed geometry and progress; there are no seed-specific rules. These
controlled motions can take more actions than the original diagonal sweep.

## Results

The [validation after the fix](../../reports/dyn_push_pull_hook_300_after.md)
covers seeds 0–299 of all three variants with 7000 actions and 600 seconds
per scene. Results are 300/300 for o0, 300/300 for o1, and 296/300 for o5.
All 87 original failures recovered, but o5 seeds 202, 211, 218 and 268 are new
failures where clutter contacts can force a block through the right wall.
These unresolved regressions are included in the report. The [original report](../../reports/planner_results_300.md) and
the smaller runs below are historical results from the earlier planner.

KinDER 0.2.5 charges one reward point per step. Pymunk contacts can vary
slightly between runs, so exact trajectory lengths may differ.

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
