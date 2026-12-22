# VegaMotion3D

Guide Vega's right end effector inside the 10 cm target sphere. Install the
[Vega backend](../../README.md#setup) with `python -m pip install -e '.[all]'`.
From the repository root, watch a reach, reproduce the standard report or run
the integration test.

```bash
kinder-bench --env kinder/VegaMotion3D-v0 --agent planner --seeds 1 --render --fps 2
kinder-bench --env kinder/VegaMotion3D-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.VegaMotion3D.test_planner
```

The [planner](planner_agent.py) reads the seven arm angles and target position
on each step. It uses a local Vega model to estimate how a small change in
each joint moves the end effector. A bounded least-squares solve chooses the
joint changes that reduce the predicted distance to the target, with a small
penalty on motion. The bounds enforce both joint limits and the 0.1 radian
action limit.

This local controller assumes the other joints remain at home. It has no
collision search and may repeat a rejected move if the arm gets stuck.

## Results

KinDER 0.2.5, seeds 0–9, 100 actions per episode.

| Policy | Solved | Mean actions | Mean return |
| --- | ---: | ---: | ---: |
| [Random](results/random/VegaMotion3D-v0.json) | 2/10 | 83.0 | -83.0 |
| [Planner](results/planner/VegaMotion3D-v0.json) | 10/10 | 2.5 | -2.5 |

On seeds 300–399 the planner reached 100/100 targets in 2.79 actions on
average. To repeat this run, replace `--save` above with
`--seed 300 --episodes 100 --workers 6`.
