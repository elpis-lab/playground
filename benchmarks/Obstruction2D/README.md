# Obstruction2D planner

The `planner` agent handles all five variants, from `o0` to `o4`. It clears
movable obstructions from the target surface and places the purple target
block on it. It uses only observations, action and observation spaces, and
a random seed.

```bash
source .venv/bin/activate
kinder-bench --env kinder/Obstruction2D-o2-v0 --agent planner --render --episodes 1 --max-steps 200
kinder-bench --env kinder/Obstruction2D-o2-v0 --agent planner --episodes 10 --max-steps 200 --workers 2 --save
```

Use `--seed 10` for another scene, or `--paused --fps 10` to inspect playback.
Space pauses/resumes, N single-steps, and Esc quits.

## Method and limits

The agent reconstructs oriented block geometry from observations and adds the
benchmark's fixed table and golden-ratio-by-1 room bounds. It adjusts top
grasps near walls to keep the robot base inside the room. It tries placing
the target at the center and near either edge of the surface. If blocked, it
prioritizes obstructions overlapping those placements and checks a grid of
41 table locations for a free spot away from the goal.
Transfers use collision-checked straight paths or an overhead route. A bounded
RRT is available for difficult approaches. Candidate actions respect the robot
limits and suction engages on the following transition, matching KinDER.

The placement keeps the target upright, horizontally inside the target surface,
with its bottom 0.001 above the tabletop. This satisfies KinDER's `is_on` goal
predicate without touching the table. Robot, gripper, arm, carried object, other
blocks, and room boundaries are included in collision checks. Unexpected robot
motion invalidates the remaining commands and triggers replanning.

The strategy assumes the standard task's initially axis-aligned blocks and
fixed room and table geometry. Its finite search can miss valid placements
or longer routes. If no transfer is found it retries on later actions, so
difficult scenes can time out.

## Validation

With KinDER 0.2.5 and a 200-action limit, the updated planner solved all 15
scenes across `o0`–`o4` on seeds 0–2. It also solved all 24 additional
scenes tested on `o2` (seeds 3–19) and `o4` (seeds 3–9).

The earlier reports for `kinder/Obstruction2D-o2-v0` record these results.

- With a 200-action limit, the planner solved all 20 tested scenes (seeds 0–19),
  averaging 79.6 actions, with a range of 26–119 actions.
- With the original 100-action limit, it solved 8/10 scenes (seeds 0–9), with
  mean return -83.4. The checked-in random baseline solved 0/10 with that same
  100-action limit and mean return -100.

Reports are in [results/planner](results/planner/). The 200-action reports for
seeds 0–9 and 10–19 are split from one actual 20-scene evaluation. The original
random reports are unchanged.

Tests check single-block suction, table and room collisions, observation
integrity, action validity, and goal completion in regular and crowded scenes.

```bash
python -m unittest benchmarks.Obstruction2D.test_planner -v
```
