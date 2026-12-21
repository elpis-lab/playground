# Shelf3D

The planner targets `kinder/Shelf3D-o2-v0`. It reads the positions of both
cubes and the cupboard from the initial observation. A planar inverse
kinematics calculation sets the arm joints and base position for each
waypoint. The controller uses observed joint and base positions to compute
bounded actions.

The robot grasps each cube from above and pitches its wrist forward while
lifting the cube toward the cupboard. This gives the wrist room to pass
under the roof. It releases the cubes 24 cm apart on the third board and
backs out with open fingers. The planner assumes the standard axis-aligned
floor cubes and cupboard geometry. It cannot recover a dropped cube.

## Reproduce

Follow the [repository setup](../../README.md#setup) for KinDER and headless
MuJoCo, then run from the repository root.

```bash
source .venv/bin/activate
kinder-bench --env kinder/Shelf3D-o2-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.Shelf3D.test_planner -v
```

The [saved run](results/planner/Shelf3D-o2-v0.json) solved seeds 0, 1 and 2
in 591, 601 and 636 actions. KinDER reports success during the second
release. The integration test continues seed 2 through withdrawal and checks
that both cubes rest inside the shelf edges at the expected height with
speeds below 1 cm/s.
