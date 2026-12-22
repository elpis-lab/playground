# SweepIntoDrawer3D

The [planner](planner_agent.py) targets `kinder/SweepIntoDrawer3D-o5-v0`.
It angles the closed fingertips behind the upper middle drawer handle,
backs up to open the drawer about 16 cm, and lifts away. It then extends
the arm so the mobile base clears the open drawer during each sweep.

The planner reads cube positions again after every push. It selects the
cube farthest from the front edge so the fingertips can descend behind
it without landing on another cube. The robot sweeps slowly past the edge
and lifts before returning for the next cube. It uses the closed gripper
directly and leaves the wiper on the counter.

The controller uses analytic inverse kinematics and tracks each target
from observed base and joint positions. It assumes the standard island
geometry and a closed drawer at reset. It cannot retrieve cubes that miss
the drawer and fall to the floor.

## Reproduce

Follow the [repository setup](../../README.md#setup) for headless MuJoCo.

```bash
source .venv/bin/activate
kinder-bench --env kinder/SweepIntoDrawer3D-o5-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.SweepIntoDrawer3D.test_planner -v
```

The [saved run](results/planner/SweepIntoDrawer3D-o5-v0.json) solved seeds
0, 1 and 2 in 561, 585 and 546 actions respectively. The integration test
continues after the goal first becomes true on seed 0 to check that the
drawer stays open and all five cubes come to rest on its floor.
