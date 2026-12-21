# ConstrainedCupboard3D

The planner targets `kinder/ConstrainedCupboard3D-o1-v0`. It reads the rod
pose and the location of `cupboard_1` from the observation. The cupboard
order changes between episodes.

The robot grasps the rod 12 cm from its centre, lifts it and rotates the
long axis to face the shelf. It lowers the leading end into the opening and
releases the rod across the shelf edge. The wrist is too wide to enter the
opening, so the robot closes the fingers behind the trailing end and pushes
the rod in. Analytic inverse kinematics gives joint targets for a downward
grasp. The controller tracks them with bounded deltas from the observed
base and arm positions.

## Reproduce

Use the [repository setup](../../README.md#setup) for KinDER and headless MuJoCo.

```bash
source .venv/bin/activate
kinder-bench --env kinder/ConstrainedCupboard3D-o1-v0 --agent planner --episodes 3 --max-steps 1000 --save
python -m unittest benchmarks.ConstrainedCupboard3D.test_planner -v
```

The [saved run](results/planner/ConstrainedCupboard3D-o1-v0.json) solved
seeds 0, 1 and 2 in 332, 416 and 417 actions respectively. KinDER ends the
episode when the rod centre enters the shelf region during the push. The
integration test on seed 1 continues through withdrawal and checks the
rod's final position and speed. Part of the rod projects past the shelf edge.

This controller assumes a single horizontal rod on the floor and a clear
approach to the standard bottom shelf. It does not replan after a dropped
grasp or handle the multi-rod variants.
