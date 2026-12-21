# Table3D

The goal in `kinder/Table3D-o2-v0` is to grasp either cube and lift its center
more than 10 cm above the tabletop. Run from the repository root after
[setup](../../README.md#setup).

```bash
kinder-bench --env kinder/Table3D-o2-v0 --agent planner --seeds 0 91 238 --render --fps 3
kinder-bench --env kinder/Table3D-o2-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.Table3D.test_planner
```

The [planner](planner_agent.py) chooses the cube closest to the near edge
of the table. If the second cube is close enough to obstruct the fingers,
the planner uses the larger separation axis to orient the wrist. Seeds 91
and 238 show the two wrist orientations on closely spaced cubes.

The mobile base positions the shoulder for a fixed horizontal reach. A
planar inverse kinematics calculation keeps the gripper pointing down
through approach, grasp and lift. The controller uses observed joint
angles and base pose to bound each movement. It assumes the v0 robot
geometry and axis-aligned 5 cm cubes. It does not retry missed grasps.

## Results

KinDER 0.2.5, seeds 0–9, 100 actions per episode.

| Policy | Solved | Mean actions | Mean return |
| --- | ---: | ---: | ---: |
| [Random](results/random/Table3D-o2-v0.json) | 0/10 | 100 | -100 |
| [Planner](results/planner/Table3D-o2-v0.json) | 10/10 | 6 | -6 |

The planner also solved all 100 scenes on seeds 300–399 in six actions each.
To repeat this run, replace `--save` above with
`--seed 300 --episodes 100 --workers 6`.
