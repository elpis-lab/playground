# PickPlace3D

The only registered variant, `kinder/PickPlace3D-o1-v0`, asks TidyBot to
move a 4 cm cube from the floor to a 20 cm square. The task definition
fixes the center at (1.1, 0.5) metres. The observation contains the robot
and cube poses and omits the square.

The planner solves for a vertical grasp at a fixed horizontal reach.
It tracks the observed base and arm joints, checks the cube height after
lifting, then adjusts the destination for any slip in the grasp. It opens
the gripper above the goal so the cube falls onto the floor. A failed
lift triggers a fresh approach from the observed cube position.

The [saved report](results/planner/PickPlace3D-o1-v0.json) records **3/3
successes** on seeds 0–2 with a mean of 221 actions. KinDER can report
success before landing. The regression test uses seed 103, checks the
lift and release, then simulates 30 more steps to verify the cube rests
in the square.

Run from the repository root with the virtual environment active.

```bash
kinder-bench --env PickPlace3D --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.PickPlace3D.test_planner -v
```
