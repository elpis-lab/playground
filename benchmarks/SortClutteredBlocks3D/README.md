# SortClutteredBlocks3D

The [planner](planner_agent.py) uses the environment ID to select the public
task goals and reads the robot and object poses from each observation.
It covers all four variants. The two bin tasks have completed episodes.
The bowls and cupboard have partial results.

## How it works

**Bins and bowls.** The four colors are red, green, blue and yellow. Each
gets one numbered cube in the four-cube task or five consecutive cubes in
the larger tasks. The planner scores grasps on both pairs of exposed faces,
including shifts of up to 6 mm to clear neighboring cubes. It picks the top
cube of a stack first. After a failed lift, it lowers the priority of that
cube so it can clear nearby objects before retrying.

The arm approaches from above and the mobile base supplies horizontal
motion. The planner checks the lift and compensates for the measured
offset between the cube and the gripper. For five cubes per bin, it picks
the least crowded of four corner positions and the center. Bin goals
move with their receptacles. Bowl goals are fixed 10 cm squares on the
table, so the planner aims near each square's center and adjusts the drop
toward the observed bowl. Cubes can bounce off the bowls and move them.

**Cupboard.** The planner handles nine 4 cm cubes and three 70 cm rods
on the floor. It fills the lower three shelves in color order, pitching
the wrist forward to insert each cube through a 10 cm opening. It then
aligns each rod with the corresponding top partition and attempts a
diagonal insertion. The shelf is only 30 cm deep. The rods fell back out
in testing. The cupboard routine makes one pass through the objects.

## Local MuJoCo checks

| Task | Seed | Actions | Outcome |
| --- | ---: | ---: | --- |
| 4 cubes, bins | 0 | 426 | Success |
| 20 cubes, bins | 1 | 3,731 | Success |
| 20 cubes, bins | 0 | 3,000 | 19 of 20 in goal |
| 20 cubes, bowls | 0 | 3,000 | 8 of 20 in goal |
| 12 objects, cupboard | 0 | 4,000 | 9 of 12 in goal |

Partial counts use the last observed positions. Only a full set of goals
counts as a successful episode. The [earlier saved four-cube benchmark](results/planner/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0.json)
covers seeds 0 through 2.

## Reproduce

Run from the repository root after the [headless setup](../../README.md#setup).
The larger tasks need more than the default 1,000 actions.

```bash
source .venv/bin/activate
python -m unittest -v benchmarks.SortClutteredBlocks3D.test_planner
kinder-bench --env kinder/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0 --agent planner --seeds 0
kinder-bench --env kinder/SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bins-v0 --agent planner --seeds 1 --max-steps 4000
kinder-bench --env kinder/SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bins-v0 --agent planner --seeds 0 --max-steps 3000
kinder-bench --env kinder/SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0 --agent planner --seeds 0 --max-steps 3000
kinder-bench --env kinder/SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 --agent planner --seeds 0 --max-steps 4000
```

The tests check grasp geometry, action validity, observation immutability,
the full four-cube episode and initial placements in the larger tasks.
