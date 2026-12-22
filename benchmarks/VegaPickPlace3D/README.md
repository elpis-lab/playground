# VegaPickPlace3D

Install the [optional Vega backend](../../README.md#setup) with
`python -m pip install -e '.[all]'` from the repository root. Seed 0 shows
a direct transfer and seed 1 uses both arms.

```bash
kinder-bench --env kinder/VegaPickPlace3D-v0 --agent planner --seeds 0 1 --render --fps 10
kinder-bench --env kinder/VegaPickPlace3D-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.VegaPickPlace3D.test_planner
```

## Method

The [planner](planner_agent.py) reads the initial arm angles, cube position
and target from the observation. It assigns the left arm to positive y and
the right arm to negative y. For a cross-table transfer, the pickup arm sets
the cube down near the center and retracts before the delivery arm picks it up.

The policy reads the Vega URDF for forward kinematics and joint limits. It
solves a bounded least-squares problem for each waypoint, favoring small joint
changes and a wrist tilt that leaves clearance for the fingers. At pickup it
calculates the cube offset in the tool frame. It tracks that offset through
the lift and carry, then lowers the cube to about 5.8 cm above its resting
height before releasing it. KinDER settles the cube onto the table.

This approach assumes the standard v0 table and robot geometry. It follows
the planned motion open-loop and has no general recovery for a rejected
motion or missed grasp.

## Results

KinDER 0.2.5, seeds 0–9, 100 actions per episode.

| Policy | Solved | Mean actions | Mean return |
| --- | ---: | ---: | ---: |
| [Random](results/random/VegaPickPlace3D-v0.json) | 0/10 | 100 | -100 |
| [Planner](results/planner/VegaPickPlace3D-v0.json) | 10/10 | 32.7 | -32.7 |

On seeds 300–399 the planner completed 100/100 transfers in 31.2 actions
on average. To repeat this run, replace `--save` above with
`--seed 300 --episodes 100 --workers 6`.
