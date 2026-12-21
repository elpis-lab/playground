# Obstruction3D

The [planner](planner_agent.py) moves the purple block fully onto the purple
target region and releases it. It targets `kinder/Obstruction3D-o2-v0`.

Run from the repository root after [setup](../../README.md#setup).

```bash
kinder-bench --env kinder/Obstruction3D-o2-v0 --agent planner --seeds 2 --render --fps 10
kinder-bench --env kinder/Obstruction3D-o2-v0 --agent planner --max-steps 100 --save
python -m unittest benchmarks.Obstruction3D.test_planner
```

## Approach

1. Read block and region poses and sizes from the observation. Move nearby
   obstructions in descending order of top height, choosing a clear table
   location for each.
2. Align the gripper so its fingers close parallel to the nearest neighboring
   face. Offset the grasp away from that neighbor. For very small gaps,
   move outward as the lift begins to avoid clipping the neighbor.
3. Solve the downward-facing arm configuration analytically. Lift, carry with
   the mobile base, and lower to within 2.5 mm of the supporting surface.
4. Place the target block at the region center. KinDER checks that it is
   released, at the correct height and within the region footprint.

The solver assumes the v0 table, Kinova arm geometry, and axis-aligned blocks.
It tracks waypoints using observed joint and base positions. Its fixed clearances
and grasp choices can fail in tight arrangements.

## Results

KinDER 0.2.5 with a 100-action limit and seeds 0–9 gave the following results.

| Agent | Solved | Mean steps | Mean return |
| --- | ---: | ---: | ---: |
| [Random](results/random/Obstruction3D-o2-v0.json) | 0/10 | 100.0 | -100.0 |
| [Planner](results/planner/Obstruction3D-o2-v0.json) | 10/10 | 41.1 | -41.1 |

On seeds 10–249, the planner also solved 240/240 scenes in a mean of 38.17
steps. Rerun that check without replacing the ten-scene report with
`kinder-bench --env kinder/Obstruction3D-o2-v0 --agent planner --seed 10 --episodes 240 --max-steps 100`.
