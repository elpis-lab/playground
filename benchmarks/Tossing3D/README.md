# Tossing3D

The planner handles one or two throws using observed cube, bin,
base and arm poses. It aligns the fingers to the cube's yaw and computes
a top-down grasp with two-link inverse kinematics. After lifting, the robot
extends its arm high over the barrier while moving the base into line with
the bin. The base stays on the starting side.

For one cube, the arm lowers to a nearly horizontal pose about 21 cm short
of the bin center. With two cubes the robot picks the nearer one first,
launches from 48 cm short to keep the base clear of the other cube, and
aims the two throws at separate halves of the bin. The planner uses the remaining distance and free-fall time to
estimate the horizontal launch speed. It opens the fingers while commanding
a single forward base movement. The conversion from base displacement to
cube speed was measured for this grasp and the default 10 Hz controller.

## Reproduce

Follow the [repository setup](../../README.md#setup) for headless MuJoCo.

```bash
source .venv/bin/activate
kinder-bench --env Tossing3D --agent planner --episodes 3 --workers 3
kinder-bench --env kinder/Tossing3D-o1-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.Tossing3D.test_planner -v
```

The [saved run](results/planner/Tossing3D-o1-v0.json) solved seeds 0, 1
and 2 in 375, 368 and 366 actions. The integration test uses seed 3. It
checks the cube's velocity after release, the barrier position and the
cube's resting pose in the bin ten steps after first success.

The planner assumes upright cubes on the floor, a clear approach
and the standard bin dimensions. It has no recovery for a missed grasp
or throw.
