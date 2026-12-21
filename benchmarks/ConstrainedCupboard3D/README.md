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

For multiple rods, the robot chooses a clear grasp point 12.5 cm from the
rod's center. It uses the full observed quaternion and endpoint height,
including when a rod is tilted or resting on another rod. It lifts clear of
the remaining rods, aligns outside the cupboard, and inserts the center
past the shelf edge before opening the fingers.

After each pass, it checks the designated shelf regions and retries missed
placements from fresh observations, up to six additional attempts per rod.
When a rod is partly inserted, it first pulls straight out at the current
grasp height before lifting; otherwise an upper shelf can trap the rod.
The planner uses no seed-specific actions and keeps the evaluation's action
and time limits unchanged.

## Reproduce

Use the [repository setup](../../README.md#setup) for KinDER and headless MuJoCo.

```bash
source .venv/bin/activate
kinder-bench --env ConstrainedCupboard3D --agent planner --episodes 300 --workers 24 --max-steps 7000 --timeout 600
python -m unittest benchmarks.ConstrainedCupboard3D.test_planner -v
```

The [300-seed re-evaluation](../../reports/constrained_cupboard_300_after.md)
solves all **1,800/1,800 scenes**: 300/300 for each of the six variants. It
fixes all 132 failures in the original report with no new failures, runtime
errors, or timeouts, using the same 7,000-action and 600-second limits.
The longest successful run takes 2,647 actions. All seven planner tests pass.

KinDER stops when all rod centers enter the designated shelf regions.
This can happen before release. The integration tests continue through
withdrawal and check the final positions and speeds for one rod on seed 1
and two stacked rods on seed 0. Additional tests cover previously failing
seeds, tilted grasp geometry, clear-end selection, and shelf-region bounds.

The historical [saved runs](results/planner/) on seeds 0–2 remain available.
The new report includes every seed's result and the evaluated planner hash.
