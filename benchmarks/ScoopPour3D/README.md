# ScoopPour3D

The goal is to move every cube from the yellow bin into the green bin.
The [planner](planner_agent.py) uses the robot's fingers to pinch small
groups of cubes directly. It leaves the scoop on the island. KinDER checks
the positions of all cube centers simultaneously.

The robot unfolds away from the island, then approaches the pile from above.
The planner scores cube centers and pair midpoints by how many cubes line up
between the fingers and how many would obstruct the descending pads. It
tracks a vertical grasp with planar inverse kinematics, closes the fingers
near the bin floor, and checks observed cube heights after lifting. If the lift
works, the mobile base carries the grasp to the green bin. Otherwise the
planner selects another location. The agent uses only observations and action
bounds and does not use the seed.

## Results

| Variant | Seeds | Action limit | Solved | Mean actions |
| --- | --- | ---: | ---: | ---: |
| [100 cubes](results/planner/ScoopPour3D-o100-v0.json) | 0–2 | 400 | 0/3 | 400 |
| [10 cubes](results/planner/ScoopPour3D-o10-v0.json) | 0–2 | 1,000 | 3/3 | 443 |

The 100-cube task remains unsolved. In separate 400-action runs, the final
observations showed 5, 2 and 2 cubes in the target bin for seeds 0, 1 and 2,
respectively. With the limit raised to 1,000 actions, the counts were
10, 4 and 16. Crowded cubes often obstruct one or both
fingers, and the gripper can carry only a small group each trip. The planner
also has limited reach near the far edge of the tray and cannot recover
cubes lost outside the source bin.

## Reproduce

Run from the repository root after the [headless setup](../../README.md#setup).

```bash
source .venv/bin/activate
kinder-bench --env kinder/ScoopPour3D-o100-v0 --agent planner --episodes 3 --workers 3 --max-steps 400 --save
kinder-bench --env kinder/ScoopPour3D-o10-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m benchmarks.ScoopPour3D.validate --seed 0 --max-steps 1000
python -m benchmarks.ScoopPour3D.validate --cubes 20 --seed 0 --max-steps 1000
python -m unittest -v benchmarks.ScoopPour3D.test_planner
```

The [diagnostic](validate.py) counts cube centers in an upright box relative
to the observed target bin, including KinDER's 1 cm placement tolerance.
This approximation can differ from KinDER's rotated bounds if the bin tips.
The tests check grasp selection on a dense grid and a physical transfer
in the smaller scene.
