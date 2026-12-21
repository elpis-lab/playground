# Obstruction2D planner

The `planner` agent clears movable obstructions from the target surface and
places the purple target block on it. It receives only the current observation,
action/observation spaces, and a random seed; it never accesses the evaluated
environment or uses stored per-seed solutions.

```bash
source .venv/bin/activate
kinder-bench --env kinder/Obstruction2D-o2-v0 --agent planner --render --episodes 1 --max-steps 200
kinder-bench --env kinder/Obstruction2D-o2-v0 --agent planner --episodes 10 --max-steps 200 --workers 2 --save
```

Use `--seed 10` for another scene, or `--paused --fps 10` to inspect playback.
Space pauses/resumes, N single-steps, and Esc quits.

## Method and limits

The agent reconstructs oriented block geometry from observations and adds the
benchmark's fixed table and golden-ratio-by-1 room bounds. It samples top grasps
and first attempts to place the target directly. If blocked, it moves a tall
obstruction to a free table location away from the goal and tries again.
Transfers use collision-checked straight paths or an overhead route; a bounded
RRT is available for difficult approaches. Candidate actions respect the robot
limits and suction engages on the following transition, matching KinDER.

The placement keeps the target upright, horizontally inside the target surface,
with its bottom 0.001 above the tabletop. This satisfies KinDER's `is_on` goal
predicate without touching the table. Robot, gripper, arm, carried object, other
blocks, and room boundaries are included in collision checks. Unexpected robot
motion invalidates the remaining commands and triggers replanning.

The strategy assumes the standard task's initially axis-aligned blocks and
fixed room/table geometry. It is a finite-search heuristic, not a proof of
completeness or minimum action count. If no transfer is found it retries on
later actions, so difficult scenes can time out.

## Validation

KinDER 0.2.5, variant `kinder/Obstruction2D-o2-v0`:

- With a 200-action limit, the planner solved all 20 tested scenes (seeds 0–19),
  averaging 79.6 actions, with a range of 26–119 actions.
- With the original 100-action limit, it solved 8/10 scenes (seeds 0–9), with
  mean return -83.4. The checked-in random baseline solved 0/10 with that same
  100-action limit and mean return -100.

Reports are in [results/planner](results/planner/). The 200-action reports for
seeds 0–9 and 10–19 are split from one actual 20-scene evaluation. The original
random reports are unchanged.

Tests verify suction attaches only the requested block, the table and room
boundaries are respected, input observations remain unchanged, actions are
valid, and a complete scene reaches KinDER's actual goal predicate:

```bash
python -m unittest benchmarks.Obstruction2D.test_planner -v
```
