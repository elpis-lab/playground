# PrplLab3D

The [planner](planner_agent.py) picks up two blocks from the floor and places
them side by side on the lab countertop. Run from the repository root after
[setup](../../README.md#setup).

```bash
kinder-bench --env kinder/PrplLab3D-o2-v0 --agent planner --seeds 0 2363 --render --fps 8
kinder-bench --env kinder/PrplLab3D-o2-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.PrplLab3D.test_planner
```

## Approach

The mobile base handles horizontal translation. A two-link inverse kinematics
calculation sets the shoulder, elbow and wrist so the gripper points down.
The controller uses observed joint and base positions to divide each motion
into bounded actions. It aims for a centered grasp unless the other block
would obstruct the fingers. In that case it turns the wrist to pinch the
exposed corner and compensates for the offset during placement.

KinDER checks that each released block reaches a minimum height. The
[integration test](test_planner.py) also verifies that both blocks were
grasped, finish upright, have separate footprints inside the countertop
bounds, and have less than 3 mm of clearance above the surface. The planner
targets a 2 mm gap because the kinematic simulator rejects penetration and
does not settle objects under gravity.

The planner assumes v0's fixed lab geometry, axis-aligned blocks and TidyBot
arm dimensions. It uses the simulator's discrete collision checks and has no
general obstacle avoidance or recovery for a rejected grasp.

## Results

KinDER 0.2.5, up to 100 actions per scene.

| Policy | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/PrplLab3D-o2-v0.json) | 0–9 | 0/10 | 100 | -100 |
| [Planner](results/planner/PrplLab3D-o2-v0.json) | 0–9 | 10/10 | 34.2 | -34.2 |
| Planner | 10–109 | 100/100 | 34.0 | -34.0 |

Reproduce the additional scenes with the following command.

```bash
kinder-bench --env kinder/PrplLab3D-o2-v0 --agent planner --seed 10 --episodes 100 --max-steps 100
```
