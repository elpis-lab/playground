# ClutteredStorage2D planner

The `planner` agent solves the seven-block shelf-storage task using geometry
from its observations. Run it from the repository root:

```bash
source .venv/bin/activate

# Watch one scene. Space pauses, N single-steps, and Esc quits.
kinder-bench --env kinder/ClutteredStorage2D-b7-v0 --agent planner --render --episodes 1 --max-steps 1000

# Evaluate scenes 0–9 and save a report.
kinder-bench --env kinder/ClutteredStorage2D-b7-v0 --agent planner --episodes 10 --max-steps 1000 --workers 4 --save
```

Add `--seed 10` for another scene, or `--paused --fps 10` to inspect the viewer
at a slower pace. Path planning can pause the viewer between transfers.

## How it works

The initial shelf contains three nearly horizontal blocks; four more blocks
start outside. The planner moves the shelf blocks into a horizontal back row,
then inserts the outside blocks vertically in a front row. Slot positions come
from the observed shelf and block dimensions. Blocks are approached with a broad
face grasp for the back row and an end grasp for the upright front row.

The planner models the shelf as two solid bookends around a free opening and
checks robot, arm, gripper, and carried-block collisions. It reuses the retrieval
planner's rectangle collision tests and bidirectional RRT, extended to accept
the storage task's 5-by-3 room. Commands respect the action limits, and suction
timing matches KinDER's dynamics. Unexpected robot motion clears the queued
path so the agent can replan from feedback.
While carrying a block, paths also keep the active suction zone clear of other
blocks so it cannot accidentally pick up a second block during transport.

The agent only receives observations, action/observation spaces, and a random
seed. It does not access the evaluation environment or store per-scene solutions.
Its room model and packing strategy target the standard ClutteredStorage2D
geometry; the measured variant is `b7`. This is a finite-budget heuristic,
without a guarantee for every scene or of minimum action count.

## Measured results

The latest 300-seed evaluation and remaining failures are recorded in the
[combined planner report](../../planner_results.md). The smaller runs below
are historical results from the original planner.

KinDER 0.2.5, with a **1,000-action limit** for every run below:

| Agent | Scene seeds | Success | Average actions | Average return |
| --- | --- | --- | --- | --- |
| Random | 0–9 | 0/10 | 1000.0 | -1000.0 |
| Planner | 0–9 | 10/10 | 305.4 | -305.4 |
| Planner, additional scenes | 10–19 | 10/10 | 304.0 | -304.0 |

The planner used 206–523 actions across these 20 scenes. Use the 1,000-action
limit in the commands above; the repository's original 100-action random
baseline uses a different budget.

Reports are in [results/planner](results/planner/) and
[results/random/ClutteredStorage2D-b7-v0-1000steps.json](results/random/ClutteredStorage2D-b7-v0-1000steps.json).
The original random baseline is preserved.

The tests check packing against KinDER's containment and collision rules,
grasp attachment, carried-object collision geometry, and complete successful
episodes with valid actions, including previously failing seeds 26 and 153:

```bash
python -m unittest benchmarks.ClutteredStorage2D.test_planner -v
```
