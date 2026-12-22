# Motion2D passage planner

The `planner` agent navigates `kinder/Motion2D-p3-v0` from the left side of the
room into the target region on the right.

```bash
source .venv/bin/activate
kinder-bench --env kinder/Motion2D-p3-v0 --agent planner --render --episodes 1 --max-steps 200
kinder-bench --env kinder/Motion2D-p3-v0 --agent planner --episodes 10 --max-steps 200 --workers 2 --save
```

Add `--seed 10` to select another scene, or `--paused --fps 10` to inspect the
viewer. Space pauses/resumes, N advances one action, and Esc quits.

The planner retracts the arm and turns to face right in the clear starting
corridor. It inflates each observed obstacle by a conservative rectangular
footprint containing the base, arm, and gripper, including a small numerical
clearance. A visibility graph connects the free corners of these inflated
obstacles and candidate entry points in the target region. Dijkstra's algorithm
selects a route using the maximum normalized x/y displacement as each edge's
cost. The route is interpolated into valid actions with suction disabled.
Unexpected robot motion discards the queued route and triggers replanning.
If the extra clearance blocks a physically valid narrow passage, the planner
reduces that margin while retaining the full robot footprint.

Only observation geometry and action limits are used. The policy is deterministic
and does not use the scene seed to select stored solutions. The model assumes
Motion2D's standard axis-aligned obstacles, fixed 2.5-by-2.5 room, and initially
retracted robot in the clear left corridor. It does not claim globally minimal
action counts: the footprint is conservative, the heading is fixed after the
initial turn, and graph edge costs are rounded up when converted into actions.

## Measured results

The latest 300-seed evaluation and remaining failures are recorded in the
[combined planner report](../../planner_results.md). The smaller runs below
are historical results from the original planner.

KinDER 0.2.5:

| Agent | Seeds | Action limit | Success | Average actions | Average return |
| --- | --- | --- | --- | --- | --- |
| Planner | 0–9 | 100 | 7/10 | 79.9 | -79.9 |
| Planner | 0–9 | 200 | 10/10 | 80.8 | -80.8 |
| Planner | 10–19 | 200 | 10/10 | 77.9 | -77.9 |

All 20 scenes succeeded with the recommended 200-action budget, using 51–107
actions. The 100-action failures are timeouts; those scenes succeed in 101,
107, and 101 actions with the larger budget. Actual JSON reports are saved in
[results/planner](results/planner/). Existing random baseline reports are preserved.

The regression tests include the narrow boundary passage at seed 159. They check action
bounds, unchanged input observations, successful goals, actual motion feedback,
and KinDER's collision checks at intermediate points of every action—including
the initial turn and arm retraction.

```bash
python -m unittest benchmarks.Motion2D.test_planner -v
```
