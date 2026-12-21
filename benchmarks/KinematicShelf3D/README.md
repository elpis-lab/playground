# KinematicShelf3D with three books

The [planner](planner_agent.py) picks up each book, carries it above the front
edge of the shelf and releases it on the top board. Run from the repository root
after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/KinematicShelf3D-o3-v0 --agent planner --max-steps 100 --save
kinder-bench --env kinder/KinematicShelf3D-o3-v0 --agent planner --seeds 98 --render
python -m unittest benchmarks.KinematicShelf3D.test_planner
```

## Method

The policy reads book positions, shelf position and robot joint values from
observations. It assigns books from left to right to three slots spaced 18 cm
apart. It uses three fixed-height inverse kinematics solutions for the
TidyBot-Kinova arm. A rotation and translation of the base align the tool
with each requested position. Interpolating the joints and base together
keeps the tool vertical while obeying the 0.2 action limits.

The top board is 82.645 cm above the floor. Each released book has a
2.5 mm gap above the board, within KinDER's 5 mm support tolerance.
The [integration test](test_planner.py) checks that all three books were
grasped and released, fit on the shelf, and occupy distinct slots.

This policy assumes the v0 robot geometry, axis-aligned books and shelf, and
a fixed shelf height. It has room for at most three books. It relies on
KinDER's collision checks and does not plan detours for unexpected obstacles.

## Results

KinDER 0.2.5, 100 actions per episode.

| Agent | Seeds | Solved | Mean return |
| --- | --- | ---: | ---: |
| [Random](results/random/KinematicShelf3D-o3-v0.json) | 0–9 | 0/10 | -100.00 |
| [Planner](results/planner/KinematicShelf3D-o3-v0.json) | 0–9 | 10/10 | -70.70 |
| Planner, additional scenes | 10–109 | 100/100 | -70.51 |

To repeat the additional evaluation, append `--seed 10 --episodes 100`
to the evaluation command and omit `--save` to preserve the ten-scene report.
