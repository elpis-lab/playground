# FrankaPickPlace3D

The planner uses the observed mount, cube and desk positions to compute
top-down grasps and the center of the goal region. It solves the FR3 arm
geometry in a vertical plane and uses joint feedback to track each pose.
It assumes the axis-aligned cube, fixed mount height and unobstructed desk
of the single registered variant. It has no recovery for a dropped cube.

```bash
kinder-bench --env FrankaPickPlace3D --agent planner --episodes 3 --workers 3 --max-steps 1000 --save
python -m unittest benchmarks.FrankaPickPlace3D.test_planner -v
```

The [saved run](results/planner/FrankaPickPlace3D-o1-v0.json) solved seeds
0–2 in 67, 76 and 65 actions. KinDER can signal success as the held cube
enters the goal region. The test continues on seed 7 through release and
checks that the cube was lifted, then came to rest at desk height within
1 cm of the goal center on both horizontal axes.
