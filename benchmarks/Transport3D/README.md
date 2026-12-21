# Transport3D, one or two cubes

Run the [planner](planner_agent.py) from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env Transport3D --agent planner --episodes 3 --max-steps 1000
kinder-bench --env kinder/Transport3D-o2-v0 --agent planner --seeds 10 --render --fps 5
kinder-bench --env kinder/Transport3D-o2-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.Transport3D.test_planner
```

The planner uses the observed cube, box and table poses to choose a side
of the table to approach. If a cube is too close to the box for a clear
grasp, the robot first moves the empty box aside. It checks the retreat path
for the other cube and can move the box sideways instead. It lowers each cube
into a separate slot in the box, grasps the rim and lifts the loaded box
onto the middle of the table. It then opens the gripper and withdraws.
The [integration test](test_planner.py) checks that the box rests upright
over the tabletop and both cubes sit inside its walls.

The planner counts cubes in the observation and assumes the v0 box geometry and the default TidyBot
with a Gen3 arm. It solves for a downward grasp with closed-form inverse
kinematics and tracks waypoints using the observed base and joints.
The clearance rules are heuristic. Unusually tight layouts can block a
grasp or a base motion, and the planner does not retry a failed grasp.

## KinDER 0.2.5 results

All runs used a 100-action limit. Each action costs one reward point.

| Policy | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/Transport3D-o2-v0.json) | 0–9 | 0/10 | 100 | -100 |
| [Planner](results/planner/Transport3D-o2-v0.json) | 0–9 | 10/10 | 68.1 | -68.1 |
| Planner, additional scenes | 10–109 | 100/100 | 70.28 | -70.28 |
| Planner, additional scenes | 300–399 | 100/100 | 69.12 | -69.12 |

The second set includes two scenes used to refine the empty box maneuver.
Repeat either run with the corresponding start seed.

```bash
kinder-bench --env kinder/Transport3D-o2-v0 --agent planner --seed 10 --episodes 100 --max-steps 100 --workers 6
kinder-bench --env kinder/Transport3D-o2-v0 --agent planner --seed 300 --episodes 100 --max-steps 100 --workers 6
```
