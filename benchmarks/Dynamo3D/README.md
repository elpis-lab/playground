# Dynamo3D

The [planner](planner_agent.py) uses the observed chair count to choose
between two layouts. In the one-chair variant the chair occupies the small
goal centered at (1, 0). The robot drives slowly toward it and pushes it
out of the way.

With three or twelve chairs the robot must reach a square spanning
3.45 to 4.20 metres on both
axes. A chair can overlap the square, so the planner aims near the
northeast corner.

The first observation gives the robot and chair positions. The planner
builds two routes around the chairs, one to the north and one to the east.
It offsets each outer leg by 95 cm from the outermost chair centre.
Since the base can move along both axes at once, it estimates each leg's
duration using the larger coordinate change. It follows the faster route,
scaling the observed waypoint error to fit the action limits. The final
short leg takes the base centre inside the marked square.

The planner assumes open floor around the chairs in the standard
scene. It plans once and does not account for moving obstacles or walls
in optional backgrounds.

## Reproduce

Follow the [repository setup](../../README.md#setup) for KinDER and headless
MuJoCo. Run these commands from the repository root.

```bash
source .venv/bin/activate
kinder-bench --env Dynamo3D --agent planner --episodes 3 --workers 3
kinder-bench --env kinder/Dynamo3D-o3-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.Dynamo3D.test_planner -v
```

The [saved run](results/planner/Dynamo3D-o3-v0.json) solved seeds 0, 1 and 2
in 86, 90 and 95 actions respectively. The integration test exercises both
approaches on seeds 0 and 1. It checks that the base finishes inside the
square and that each chair's position stays within 2 mm of its starting
value along each axis.
