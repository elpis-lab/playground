# Shelf3D

The planner handles the six registered variants. It reads the observed
cupboard position and refreshes the next cube's position after each
placement. This matters when the gripper bumps a nearby cube during pickup.

The robot grasps from above and pitches its wrist forward to reach under
the cupboard roof. A planar inverse kinematics calculation uses a wrist
reach of 48 cm for pickup and 72 cm for insertion. This reduces the joint
motion between the two poses. The controller uses the observed joints and
base pose to compute bounded actions.

Up to four cubes fit in one row with room for the fingers to open. With
six or eight cubes, the robot fills a back row first, then a front row.
The planner assumes the standard axis-aligned floor cubes and cupboard
geometry. It cannot recover a dropped cube.

## Reproduce

Follow the [repository setup](../../README.md#setup) for KinDER and headless
MuJoCo, then run from the repository root.

```bash
source .venv/bin/activate
kinder-bench --env Shelf3D --agent planner --episodes 3 --workers 3 --max-steps 1000
python -m unittest benchmarks.Shelf3D.test_planner -v
```

Each variant solved all three seeds (0–2) within 1,000 actions. KinDER
reports success during release. The integration tests continue through
withdrawal for two cubes on seed 2 and eight cubes on seed 21, checking
that the cubes rest inside the shelf edges at the expected height with
speeds below 1 cm/s.

| Cubes | Mean actions |
| ---: | ---: |
| [1](results/planner/Shelf3D-o1-v0.json) | 148.0 |
| [2](results/planner/Shelf3D-o2-v0-current.json) | 251.3 |
| [3](results/planner/Shelf3D-o3-v0.json) | 357.0 |
| [4](results/planner/Shelf3D-o4-v0.json) | 467.3 |
| [6](results/planner/Shelf3D-o6-v0.json) | 677.0 |
| [8](results/planner/Shelf3D-o8-v0.json) | 887.7 |

The [original two-cube run](results/planner/Shelf3D-o2-v0.json) used the
earlier controller with a fixed wrist reach and longer dwell times.
