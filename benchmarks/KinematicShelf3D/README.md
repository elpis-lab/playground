# KinematicShelf3D

The [planner](planner_agent.py) picks up each book, carries it above the front
edge of the shelf and releases it on the top board. Run from the repository root
after [setup](../../README.md#setup).

```bash
kinder-bench --env KinematicShelf3D --agent planner --episodes 3 --workers 3 --max-steps 1000
kinder-bench --env kinder/KinematicShelf3D-o3-v0 --agent planner --seeds 98 --render
python -m unittest benchmarks.KinematicShelf3D.test_planner
```

## Method

The policy reads book positions, shelf position and robot joint values from
observations. It assigns books from left to right, filling the far row first for
ten books. The one-, two- and three-book tasks use a single row with slots
18 cm apart. A full row fits five books with centers 11.5 cm apart.

The planner uses three fixed-height inverse kinematics solutions for the
TidyBot-Kinova arm. A rotation and translation of the base align the tool
with each requested position. Interpolating the joints and base together
keeps the tool vertical while obeying the 0.2 action limits.

The top board is 82.645 cm above the floor. Each released book has a
2.5 mm gap above the board, within KinDER's 5 mm support tolerance.
The [integration test](test_planner.py) checks that all books were
grasped and released, fit on the shelf, and occupy distinct slots.

This policy assumes the v0 robot geometry, axis-aligned books and shelf, and
a fixed shelf height. It relies on KinDER's collision checks and does not
plan detours for unexpected obstacles.

## Results

KinDER 0.2.5, seeds 0–2, 1,000 actions per episode.

| Books | Solved | Mean steps |
| --- | ---: | ---: |
| [1](results/planner/KinematicShelf3D-o1-v0.json) | 3/3 | 22.0 |
| [2](results/planner/KinematicShelf3D-o2-v0.json) | 3/3 | 47.0 |
| 3 | 3/3 | 71.3 |
| [5](results/planner/KinematicShelf3D-o5-v0.json) | 3/3 | 118.7 |
| [10](results/planner/KinematicShelf3D-o10-v0.json) | 3/3 | 239.3 |

The ten-book planner also solved seeds 0–11 with a 400-action limit.
The original three-book results below used a limit of 100 actions.

| Agent | Seeds | Solved | Mean return |
| --- | --- | ---: | ---: |
| [Random](results/random/KinematicShelf3D-o3-v0.json) | 0–9 | 0/10 | -100.00 |
| [Planner](results/planner/KinematicShelf3D-o3-v0.json) | 0–9 | 10/10 | -70.70 |
| Planner, additional scenes | 10–109 | 100/100 | -70.51 |
