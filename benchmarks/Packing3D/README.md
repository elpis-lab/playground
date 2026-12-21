# Packing3D, two parts

Run the [planner](planner_agent.py) from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/Packing3D-p2-v0 --agent planner --seeds 4 --render --fps 5
kinder-bench --env kinder/Packing3D-p2-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.Packing3D.test_planner
```

The planner reads the observed centroids of the cuboid and triangular prism
to locate their grasp pegs. It assigns each part to a slot along the rack's
long axis, taking the part farthest along positive X first to give the arm
room to lift. The mobile base positions the gripper over each peg and slot.
Closed-form inverse kinematics for three arm joints keeps the gripper pointing
down during the lift and descent. Each part is released 2.5 mm above the
rack floor, within KinDER's 5 mm support tolerance.

The geometry assumes the two-part v0 scene, its horizontal rack, the default
TidyBot-mounted Gen3 arm, and the standard part thickness. The planner tracks
each waypoint using the observed robot pose. It does not search for new
grasps after an unexpected collision or missed pick.

## KinDER 0.2.5 results

All runs used a 100-action limit. Each action costs one reward point.

| Policy | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/Packing3D-p2-v0.json) | 0–9 | 0/10 | 100 | -100 |
| [Planner](results/planner/Packing3D-p2-v0.json) | 0–9 | 10/10 | 19.1 | -19.1 |
| Planner, additional scenes | 10–109 | 100/100 | 19.24 | -19.24 |

To repeat the additional scenes, run

```bash
kinder-bench --env kinder/Packing3D-p2-v0 --agent planner --seed 10 --episodes 100 --max-steps 100
```
