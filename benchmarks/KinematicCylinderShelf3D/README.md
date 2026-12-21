# KinematicCylinderShelf3D

The [planner](planner_agent.py) uses the observed cylinder positions to select a
side grasp. It tries approaches in 15° increments, keeping neighboring cylinders
clear of the open fingers. A planar inverse kinematics solution keeps the wrist
horizontal as the arm lifts each cylinder and the mobile base turns toward the
shelf. The planner slides the cylinder onto the top board, releases it within
2.5 mm of the nominal surface and backs away before the next trip.

The planner assumes the v0 TidyBot geometry, upright cylinders, and an
axis-aligned four-board shelf with room for three slots 18 cm apart. It tracks
waypoints using observed joint and base positions. It has no recovery procedure
if a collision blocks a waypoint.

Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env KinematicCylinderShelf3D --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.KinematicCylinderShelf3D.test_planner
```

## Results

KinDER 0.2.5, seeds 0–2, 1,000 actions per episode.

| Cylinders | Solved | Mean steps |
| --- | ---: | ---: |
| [1](results/planner/KinematicCylinderShelf3D-o1-v0.json) | 3/3 | 39.3 |
| [2](results/planner/KinematicCylinderShelf3D-o2-v0.json) | 3/3 | 80.7 |
| [3](results/planner/KinematicCylinderShelf3D-o3-v0.json) | 3/3 | 119.3 |

The three-cylinder planner also solved seeds 0–99 with a 175-action limit.
The [test](test_planner.py) checks that every cylinder is grasped, released and
supported on the top board, including a scene with two close neighbors.
