# ConstrainedCupboard3D

The planner handles the six registered variants. It orders the rods by
their initial x position and reads each pose again before picking, since a
previous movement can displace nearby rods. The observed cupboard positions
determine where to insert each rod. Analytic inverse kinematics gives joint
targets for a downward grasp. The controller tracks them with bounded deltas
from the observed base and arm positions.

- For one rod, the robot grasps it 12 cm from its center and releases it
  across the shelf edge. It closes the fingers behind the trailing end and
  pushes the rod farther onto the shelf.
- For two rods, it stacks both on the bottom shelf of cupboard 1.
- For three to six rods, it inserts each rod into its matching cupboard.
  Rods 0–2 go on the second shelf. The others go on the bottom shelf.

For multiple rods, the robot grasps each rod 12.5 cm from its center,
rotates during the lift and slides the center past the shelf edge before
opening the fingers. Part of each rod still projects beyond the shelf.
A missed grasp or collision can spoil later placements. There is no retry.

## Reproduce

Use the [repository setup](../../README.md#setup) for KinDER and headless MuJoCo.

```bash
source .venv/bin/activate
kinder-bench --env ConstrainedCupboard3D --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.ConstrainedCupboard3D.test_planner -v
```

The [saved runs](results/planner/) solved all 18 episodes on seeds 0–2.
KinDER stops when all rod centers enter the designated shelf regions.
This can happen before release. The integration tests continue through
withdrawal and check the final positions and speeds for one rod on seed 1
and two stacked rods on seed 0.

| Rods | Mean actions |
| ---: | ---: |
| 1 | 388.3 |
| 2 | 323.0 |
| 3 | 437.3 |
| 4 | 586.0 |
| 5 | 759.0 |
| 6 | 907.7 |
