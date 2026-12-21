# DynObstruction2D-o0: evaluation after the planner fix

**300/300 solved (100.0%). All 32 reported failures resolved; all 268 previously successful seeds still pass.**

Tested seeds 0–299 with 7,000 actions and a 600-second scene timeout, using the standard environment and its actual goal flag. No timeouts or runtime errors occurred. The original combined report and historical videos are preserved.

| Evaluation | Solved | Failed | Mean actions | Scene timeouts |
| --- | ---: | ---: | ---: | ---: |
| [Original report](planner_results_300.md#dynobstruction2d-o0-v0) | 268/300 (89.3%) | 32 | 803.50 | 0 |
| [After fix](dyn_obstruction_o0_300_after.json) | 300/300 (100.0%) | 0 | 91.79 | 0 |

## What failed and what changed

- **Tipping:** the old angled push toppled tall, narrow blocks. Seed 7 ended sideways at the target, with a roughly 0.437-wide footprint on a 0.230-wide surface. Repeated side approaches could not make that orientation fit. Narrow blocks now use a top grasp, upright transport, and release over the target.
- **Wall collisions:** rotation near a wall could stop the whole robot. Clipping the base position also let the fingers or wrist descend into a wide block; some old replays pressed it through the table. The new wall maneuver first lifts and turns with clearance, then uses short base contacts to move the block outward. Its side approach accounts for the full 0.32-wide wrist crossbar even when the fingers are closed.
- **Contact and recovery:** sustained high pushes can tip taller blocks or hold them leaning at the goal. Long pushes switch to a lower contact once there is space, and goal contact is released to let the block settle. Angles are normalized when handing a mirrored wall maneuver back to the ordinary pusher.

The added controller selects behavior from public object geometry and observations, without seed-specific rules or environment changes. Obstructed variants keep their original controller; this report makes no new success claim for o1–o3.

## Same-seed video comparison

[Open the third-column comparison in the gallery](../vidoes/outcomes.html#dynobstruction2d-o0-v0). The old seed-7 failure is preserved; the new seed-7 success is recorded after the fix, under the same 7,000-action / 600-second computation budget.

## Previously failing seeds

All 32 were reproduced with the saved old planner: each exhausted 7,000 actions. The table below shows their new goal-reaching results.

| Seed | Old actions / outcome | New actions / outcome |
| ---: | --- | --- |
| 7 | 7,000 / step limit | 92 / success |
| 10 | 7,000 / step limit | 143 / success |
| 17 | 7,000 / step limit | 78 / success |
| 35 | 7,000 / step limit | 158 / success |
| 50 | 7,000 / step limit | 132 / success |
| 53 | 7,000 / step limit | 109 / success |
| 54 | 7,000 / step limit | 137 / success |
| 59 | 7,000 / step limit | 75 / success |
| 64 | 7,000 / step limit | 147 / success |
| 74 | 7,000 / step limit | 100 / success |
| 75 | 7,000 / step limit | 179 / success |
| 97 | 7,000 / step limit | 152 / success |
| 112 | 7,000 / step limit | 201 / success |
| 137 | 7,000 / step limit | 117 / success |
| 151 | 7,000 / step limit | 109 / success |
| 156 | 7,000 / step limit | 118 / success |
| 157 | 7,000 / step limit | 157 / success |
| 185 | 7,000 / step limit | 97 / success |
| 196 | 7,000 / step limit | 155 / success |
| 197 | 7,000 / step limit | 119 / success |
| 219 | 7,000 / step limit | 134 / success |
| 228 | 7,000 / step limit | 122 / success |
| 229 | 7,000 / step limit | 268 / success |
| 242 | 7,000 / step limit | 100 / success |
| 249 | 7,000 / step limit | 74 / success |
| 250 | 7,000 / step limit | 91 / success |
| 269 | 7,000 / step limit | 73 / success |
| 274 | 7,000 / step limit | 119 / success |
| 279 | 7,000 / step limit | 221 / success |
| 283 | 7,000 / step limit | 118 / success |
| 296 | 7,000 / step limit | 186 / success |
| 298 | 7,000 / step limit | 125 / success |

## Validation and reproduction

- Full evaluation: 300 distinct seeds; 300 environment successes; 0 truncations; 0 timeouts.
- Regression tests: all 32 old failures, 12 previously successful scenes, and the existing 11 obstructed-variant scenes. Gallery tests validate same-seed pairing, historical-media preservation, responsive columns, and poster selection. Nine test methods passed.
- Package versions: kindergarden 0.2.5, pymunk 7.1.0, numpy 1.26.4.
- Planner and source-report hashes, per-seed outcomes, and baseline replay measurements are in the linked JSON report.

```bash
kinder-bench --env kinder/DynObstruction2D-o0-v0 --agent planner --seed 0 --episodes 300 --max-steps 7000 --timeout 600 --workers 6 --output reports/dyn_obstruction_o0_300_after.json
python -m unittest benchmarks.DynObstruction2D.test_planner tests.test_outcome_gallery
```

These results cover the tested seeds and installed simulator version; they do not establish success on every possible randomly generated scene.
