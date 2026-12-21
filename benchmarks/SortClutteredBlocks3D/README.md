# SortClutteredBlocks3D

The [planner](planner_agent.py) sorts four 2 cm cubes into the matching
red, green, blue and yellow bins. It uses the task's fixed color assignment
for cubes 1 through 4 and reads all poses from the observation. The seed
does not affect the controller.

For each unsorted cube, the planner evaluates both pairs of opposite faces.
It estimates how much clearance the open fingers have from nearby cubes,
including grasps shifted up to 6 mm along a face. It favors a centered grasp
and a short wrist turn when there is enough room.
When cubes start stacked, it selects the upper cube first and raises
the grasp to avoid closing the fingers around both cubes.

The robot approaches from above using planar inverse kinematics. Scaling
the joint commands together limits sideways motion during descent. After
closing and lifting, the planner checks the selected cube's observed height.
It retries a missed grasp or carries the cube over its bin using the mobile
base, correcting for the measured offset between the cube and the gripper.
It releases the cube and chooses the next grasp from the new observation.

This planner targets the four-cube bin variant. It assumes upright cubes on
the 40 cm table and may fail if a cube falls off the table, tips over, or
lands inside the wrong bin.

## Results

The [saved benchmark](results/planner/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0.json)
completed **3 of 3** episodes within 1,000 actions. Seeds 0, 1 and 2 took
426, 479 and 420 actions respectively, averaging 441.7.
Additional runs on seeds 103, 211 and 302 took 480, 355 and 481 actions.
The first two of those scenes started with one cube on top of another.

## Reproduce

Run from the repository root after the [headless setup](../../README.md#setup).

```bash
source .venv/bin/activate
kinder-bench --env kinder/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0 --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest -v benchmarks.SortClutteredBlocks3D.test_planner
```

The tests check grasp direction for closely spaced cubes, action validity,
observation immutability, episode termination and all four final placements.
