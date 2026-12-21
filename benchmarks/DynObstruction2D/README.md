# DynObstruction2D

The robot must place the entire purple block on the purple target surface.
In `kinder/DynObstruction2D-o2-v0`, two movable red blocks can get in the way.
To watch the planner push left from near the right wall, run this after
[setup](../../README.md#setup).

```bash
kinder-bench --env kinder/DynObstruction2D-o2-v0 --agent planner --seeds 5 --render --fps 10
```

The [planner](planner_agent.py) uses the observed block dimensions, position and
target position to choose a side to push from. It lifts and retracts the arm,
leaving space to turn near the walls, then lowers the fingers behind the block.
If the wall leaves too little room for the base, the wrist tilts toward it.
As the block nears the target, the controller shortens each push using the
latest observation.
It backs off at the goal to let the block settle flat.
When the block stalls, the robot re-approaches using its current position and rotated
footprint; near the goal it can approach from the opposite side to unjam it.

This strategy pushes obstructions ahead of the block. It can fail if the
blocks jam against a wall, tip over or slide past the target. Recovery does
not resolve every pile or jam. Pymunk contacts can vary between runs.

For the unobstructed `o0` variant, the
[clear-surface controller](clear_surface.py) adds two geometry-based transfers.
It grasps narrow blocks from above, carries them upright, and releases them
over the goal. This avoids tipping a tall block onto a side that is too wide
for the target. For wider blocks near a wall, short contacts with the circular
base create room for the fingers. The subsequent push accounts for the full
wrist crossbar, which remains wide even with closed fingers. Tall blocks switch
to a lower push once there is enough space, and the robot releases contact at
the goal so the block can settle. Rotations happen with clearance from the wall;
angles are normalized when returning from a mirrored wall approach.
These transfers use public observations and actions.

For `o1`, `o2` and `o3`, the
[obstruction controller](obstructed_surface.py) can clear an occupied goal
before transferring the target. It carries graspable obstacles above the other
blocks, chooses a parking position outside the target's path, and withdraws
before selecting the next move. A nearby narrow target can be parked first so
that the wrist's approach to a broad obstruction does not knock it over.
Narrow targets are carried upright after the goal is clear. Tall wide blocks
near a wall use shallow base contacts until there is room for the lower push.

The planner retains ordinary pushes for crowded approaches where the fingers
cannot fit safely between blocks. It can switch to clearing after a push
fails to finish. These rules use observed dimensions, positions and held flags;
they do not use seed-specific decisions or modify the environment. Packed
wide blocks, wall-pinned narrow blockers, tipping and unstable contacts remain
limitations. The complete seed lists and any regressions are reported in the
[evaluation of the remaining variants](../../reports/dyn_obstruction_remaining_300_after.md).

The [evaluation after the o0 fix](../../reports/dyn_obstruction_o0_300_after.md)
records the full 300-seed rerun and the 32 previously failing seeds. The
[video comparison](../../vidoes/outcomes.html#dynobstruction2d-o0-v0) preserves
the old seed-7 failure beside the new success for the same seed.

```bash
kinder-bench --env kinder/DynObstruction2D-o0-v0 --agent planner --seed 0 --episodes 300 --max-steps 7000 --timeout 600 --workers 6 --output reports/dyn_obstruction_o0_300_after.json
```

## Results

The [original combined planner report](../../reports/planner_results_300.md)
is the baseline. The [remaining-variant evaluation](../../reports/dyn_obstruction_remaining_300_after.md)
records the new 7000-action, 600-second runs, including an o0 preservation check.
The smaller runs below are historical results from the original planner and
their 100-action limit does not cover the new multistage transfers.

KinDER 0.2.5 with a 100-action limit. The standard scenes were used during
development. The additional run checks a separate set of scenes.

| Agent | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/DynObstruction2D-o2-v0.json) | 0–9 | 0/10 | 100.0 | -100.0 |
| [Planner](results/planner/DynObstruction2D-o2-v0.json) | 0–9 | 10/10 | 54.7 | -54.7 |
| Planner, additional scenes | 300–399 | 79/100 | 67.33 | -67.33 |

Run a current 300-seed evaluation and the local tests from the repository root.

```bash
kinder-bench --env kinder/DynObstruction2D-o2-v0 --agent planner --max-steps 7000 --timeout 600 --seed 0 --episodes 300 --workers 6
python -m unittest benchmarks.DynObstruction2D.test_planner
```
