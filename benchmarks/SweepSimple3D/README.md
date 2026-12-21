# SweepSimple3D

The planner clears the floor by picking up each cube with the TidyBot gripper
and carrying it around the kitchen island. KinDER checks the final positions
of 1, 5, 10 or 50 cubes. The planner leaves the wiper in place.
In preliminary trials, the wiper tilted and slipped over cubes under load.

The public variant ID selects the left or right side of the island or the
right side of the counter. The planner mirrors the approach and drop grid
for left-side goals and translates the grid for the counter. When two close
cubes block repeated grasps, it tries to lift the pair together.

## Run all six variants or just the right-side island variant

With the KinDER dependencies, MimicLabs assets and MuJoCo backend available,
run these commands from the repository root.

```bash
.venv/bin/kinder-bench --env SweepSimple3D --agent planner --episodes 3 --workers 3 --max-steps 7000
.venv/bin/kinder-bench --env kinder/SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0 --agent planner --episodes 3 --workers 3 --max-steps 7000 --save
.venv/bin/python -m unittest benchmarks.SweepSimple3D.test_planner
.venv/bin/python -m benchmarks.SweepSimple3D.validate --seed 0
.venv/bin/python -m benchmarks.SweepSimple3D.validate --env kinder/SweepSimple3D-o1-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0 --seed 0
```

## Motion and limitations

The controller reads observed robot and cube poses. It scores two jaw
orientations per cube, penalizing obstructions, repeated attempts and long
rotations. Analytic inverse kinematics keeps the fingers pointing down.
Base waypoints provide clearance around the island. After closing the
gripper, the controller checks the observed height for a successful lift.
It selects an unoccupied release slot and revisits any remaining cubes on
later passes. The route assumes the standard island and counter layout.
Crowded grasps and slips during transport can require extra attempts.

KinDER accepts cube centers up to 10 cm above the floor. The controller
carries the last load above that height so the robot reaches its release
slot before the task ends. It checks for a second cube caught between
the fingers when lifting the last pair.

## Results

The [saved run](results/planner/SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0.json)
uses KinDER's first success flag. Separate rollouts continued for 81 actions
after that flag to check the final positions and velocities.

| Seed | Cubes in rectangle at step 1,000 | First success | Settled in rectangle |
| ---: | ---: | ---: | ---: |
| 0 | 11 | 4,980 | 50/50 |
| 1 | 11 | 4,967 | 50/50 |
| 2 | 10 | 4,682 | 50/50 |

The planner also solved seeds 103, 211 and 302 in 4,880, 4,973 and 4,817
actions respectively.

The validation command checks that the center of every cube is within
2 mm of its resting height of 1 cm and its speed is below 1 cm/s.
