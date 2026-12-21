# PushPullHook2D

The robot must move the blue button into contact with the red target. Watch
the planner on a scene that requires going around the hook to pick it up.
Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/PushPullHook2D-v0 --agent planner --seeds 1 --render --fps 10
```

## How it works

The [planner](planner_agent.py) reads the robot, hook, and button poses from
the observation. It samples suction grasps on both sides of the long shaft.
For each possible contact face, it works backward from the desired button
motion to find an orientation and a straight push or pull that ends within
the target radius plus the movable button radius.

The planner tries straight paths first. When blocked, it uses bidirectional
RRT-Connect to find a detour for the robot or the carried hook. It keeps the
base off the table and checks for premature button contact during transport.
Once in position, the robot moves the hook a little less than one button
radius per step to keep contact. The scene seed initializes the search RNG.

The geometry and contact model target KinDER's v0 environment. The planner
uses a finite set of grasps and a bounded search, so it can miss a solution.

## Results

KinDER 0.2.5, 100 actions per scene. A successful last action costs zero,
and each earlier action costs one reward point.

| Agent | Seeds | Solved | Mean actions | Mean return |
| --- | --- | ---: | ---: | ---: |
| [Random](results/random/PushPullHook2D-v0.json) | 0–9 | 0/10 | 100.0 | -100.0 |
| [Planner](results/planner/PushPullHook2D-v0.json) | 0–9 | 10/10 | 35.6 | -34.6 |
| Planner, additional development scenes | 10–2499 | 2490/2490 | 33.7 | -32.7 |
| Planner, held-out scenes | 2500–3499 | 1000/1000 | 33.4 | -32.4 |

Reproduce the runs and execute the local tests with these commands.

```bash
kinder-bench --env PushPullHook2D --agent planner --max-steps 100 --save
kinder-bench --env PushPullHook2D --agent planner --max-steps 100 --seed 10 --episodes 2490 --workers 12
kinder-bench --env PushPullHook2D --agent planner --max-steps 100 --seed 2500 --episodes 1000 --workers 12
python -m unittest benchmarks.PushPullHook2D.test_planner
```
