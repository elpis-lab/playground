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

## Results

The latest 300-seed evaluation and remaining failures are recorded in the
[combined planner report](../../planner_results.md). The smaller runs below
are historical results from the original planner.

KinDER 0.2.5 with a 100-action limit. The standard scenes were used during
development. The additional run checks a separate set of scenes.

| Agent | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/DynObstruction2D-o2-v0.json) | 0–9 | 0/10 | 100.0 | -100.0 |
| [Planner](results/planner/DynObstruction2D-o2-v0.json) | 0–9 | 10/10 | 54.7 | -54.7 |
| Planner, additional scenes | 300–399 | 79/100 | 67.33 | -67.33 |

Reproduce both planner runs and run the local tests from the repository root.

```bash
kinder-bench --env kinder/DynObstruction2D-o2-v0 --agent planner --max-steps 100 --save
kinder-bench --env kinder/DynObstruction2D-o2-v0 --agent planner --max-steps 100 --seed 300 --episodes 100 --workers 6
python -m unittest benchmarks.DynObstruction2D.test_planner
```
