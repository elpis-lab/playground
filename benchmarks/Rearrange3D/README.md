# Rearrange3D

The [planner](planner_agent.py) reads the requested arrangement from the
public variant ID. Five variants place the carton alone. The other five
place both the carton and the can. Left corresponds to decreasing world y,
and front to increasing world x. The planner uses opposite sides for
the two-drink “next to” task.

Each target is 10.7 cm from the observed bowl center. When a front/back
task starts too close to the edge to support a drink behind the bowl, the
robot slides the bowl toward the center of the island before placing the
drinks. It reads the new bowl position from the observation.

The robot normally moves the carton first. If that placement would leave
less than 11 cm between its center and the can, the robot moves the can
first to preserve clearance for the fingers.

The controller uses planar inverse kinematics to approach each drink from
above. The mobile base carries it horizontally, correcting for the measured
offset after the lift. During descent the controller watches the drink's
height and opens the gripper within 14 mm of its original resting height.
It uses the variant ID and observations, and ignores the seed.

This planner assumes the upright, aligned starting poses of these variants.
It makes one attempt per drink and cannot recover a dropped or tipped drink.

## Results

The [saved benchmark](results/planner/Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0.json)
completed **3 of 3** episodes within 1,000 actions. Seeds 0, 1 and 2 took
423, 422 and 418 actions respectively, averaging 421.

## Reproduce

Run from the repository root after the [headless setup](../../README.md#setup).

```bash
source .venv/bin/activate
kinder-bench --env Rearrange3D --agent planner --episodes 3 --workers 3 --max-steps 1000
kinder-bench --env kinder/Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest -v benchmarks.Rearrange3D.test_planner
```

The test checks action bounds, observation immutability, successful termination,
an open gripper command, the original bowl position and both drinks' final
locations, heights and upright orientations.
