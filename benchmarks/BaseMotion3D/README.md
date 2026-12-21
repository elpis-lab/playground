# BaseMotion3D

Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/BaseMotion3D-v0 --agent planner --max-steps 100 --save
kinder-bench --env kinder/BaseMotion3D-v0 --agent planner --seeds 0 1 56 --render --fps 2
python -m unittest benchmarks.BaseMotion3D.test_planner
```

The [planner](planner_agent.py) reads the base and target coordinates at each
step. It clips the remaining displacement independently along each axis, so
it can translate diagonally and stop within the 5 cm goal disk. The arm and
gripper stay fixed.

The default v0 room has a wall near the negative-y boundary. Below y = -1.9 m,
the planner aims for the near edge of the disk. If the base fails to move,
it turns the base and tries other points around the disk. This heuristic assumes the default
room layout. It cannot solve goals where all attempted positions collide.

## Results

KinDER 0.2.5, 100 actions per episode. Each action costs one reward point.

| Agent | Seeds | Solved | Mean return |
| --- | --- | ---: | ---: |
| [Random](results/random/BaseMotion3D-v0.json) | 0–9 | 0/10 | -100.0 |
| [Planner](results/planner/BaseMotion3D-v0.json) | 0–9 | 10/10 | -3.9 |
| Planner, additional scenes | 10–1009 | 996/1000 | -4.02 |

Seeds 560, 630, 779, and 837 timed out near the wall. Reproduce
the larger run with the following command.

```bash
kinder-bench --env kinder/BaseMotion3D-v0 --agent planner --seed 10 --episodes 1000 --max-steps 100
```
