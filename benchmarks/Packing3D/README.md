# Packing3D

Run the [planner](planner_agent.py) from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/Packing3D-p2-v0 --agent planner --seeds 4 --render --fps 5
kinder-bench --env Packing3D --agent planner --episodes 3 --workers 3 --max-steps 1000
python -m unittest benchmarks.Packing3D.test_planner
```

The planner reads part centroids from observations to locate grasp pegs.
It places a single triangle at the center of the rack. For two parts, it
assigns one slot to each end of the rack. For three, it places the square
at one end and staggers the triangles diagonally in the remaining space.
The offsets account for the different peg positions on right and equilateral
triangles.

The arm takes the part farthest along positive X first to give the arm
room to lift. The mobile base positions the gripper over each peg and slot.
Closed-form inverse kinematics for three arm joints keeps the gripper pointing
down during the lift and descent. Each part is released 2.5 mm above the
rack floor, within KinDER's 5 mm support tolerance.

The geometry assumes the 18 × 28 cm horizontal rack cavity, the default
TidyBot-mounted Gen3 arm, and the standard v0 part sizes. The planner tracks
each waypoint using the observed robot pose. It does not search for new
grasps after an unexpected collision or missed pick.

## KinDER 0.2.5 results

Seeds 0–2, 1,000 actions per episode.

| Parts | Solved | Mean actions |
| --- | ---: | ---: |
| [1](results/planner/Packing3D-p1-v0.json) | 3/3 | 11.0 |
| 2 | 3/3 | 19.3 |
| [3](results/planner/Packing3D-p3-v0.json) | 3/3 | 27.0 |

The three-part planner also solved seeds 0–14 with a 50-action limit.
The original two-part runs below used a 100-action limit.

| Policy | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/Packing3D-p2-v0.json) | 0–9 | 0/10 | 100 | -100 |
| [Planner](results/planner/Packing3D-p2-v0.json) | 0–9 | 10/10 | 19.1 | -19.1 |
| Planner, additional scenes | 10–109 | 100/100 | 19.24 | -19.24 |

To repeat the additional scenes, run

```bash
kinder-bench --env kinder/Packing3D-p2-v0 --agent planner --seed 10 --episodes 100 --max-steps 100
```
