# Dynamic PushT planner

The `planner` agent pushes the T-shaped block to its observed goal pose using
contact sampling and short-horizon physics prediction.

```bash
source .venv/bin/activate
kinder-bench --env kinder/DynPushT2D-t1-v0 --agent planner --render --episodes 1 --max-steps 2000 --fps 60
kinder-bench --env kinder/DynPushT2D-t1-v0 --agent planner --episodes 10 --max-steps 2000 --workers 2 --save
```

Add `--seed 10` for another scene. Planning pauses between pushes while candidate
contacts are evaluated. Space pauses playback, N advances one action, and Esc quits.

## Method

The policy reconstructs the T geometry from observed dimensions and pose. It
samples contact points on exposed edges and predicts several short pushes in
an independent Pymunk world. That world uses the benchmark's published friction,
damping, and dot-robot PD control parameters. It does not access or modify the
evaluated environment. The predicted objective is the mean squared displacement
of T vertices from their desired positions, plus angular error. A branch-mismatch
penalty encourages crossing ±π when KinDER requires the raw angle to match.

A visibility graph routes the robot around the inflated T silhouette to the
selected contact. After three push actions, the controller backs away and
replans from the next observation. Push amplitudes shrink near the goal; half/double-amplitude retries are tested
when the first search finds no improving contact.
Contact searches are bounded per episode. An unchanged pose with no
improving candidate is cached; exhausted searches produce zero actions until
the episode limit. All commands are bounded two-dimensional robot displacement targets. The policy
does not contain seed-specific trajectories and does not alter object states.

The predictor omits walls and rejects predicted T poses outside a conservative
room margin. Its predictions also omit solver contact-cache history. Actual
feedback corrects those approximations. The standard 5-by-5 room and controller
parameters are assumed. Finite contact sampling is a heuristic, so success is
not guaranteed on every scene, and action counts are not claimed optimal.

## Validation

The final policy solved **10/10 scenes (seeds 0–9)** in KinDER 0.2.5, with a
**2,000-action limit**. Mean episode length was **260.5 actions**, mean return
**−260.5**, and the observed range was **124–383 actions**. The actual report is
[results/planner/DynPushT2D-t1-v0.json](results/planner/DynPushT2D-t1-v0.json).
The final policy has not yet been evaluated on a separate held-out seed batch.
This budget is larger than the existing 100-action random baseline, which is
preserved. Earlier development runs are not included in these final results.
Success is the environment's physical pose criterion: each position coordinate
within 0.03 and the raw angular difference below 8 degrees. Four regression tests check the actual final observed pose, valid actions,
unchanged input observations, direction-preserving navigation commands, and
that an intermediate waypoint cannot prematurely start a push.

```bash
python -m unittest benchmarks.DynPushT2D.test_planner -v
```
