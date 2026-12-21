# DynScoopPour2D hook controller

The `planner` agent uses the L-shaped hook to scoop batches of loose objects,
carry them over the dividing wall, and pour them on the right. This is a
feedback controller for the standard `kinder/DynScoopPour2D-o30-v0` layout.

```bash
source .venv/bin/activate
kinder-bench --env kinder/DynScoopPour2D-o30-v0 --agent planner --render --episodes 1 --seed 0 --max-steps 2500 --fps 60
kinder-bench --env kinder/DynScoopPour2D-o30-v0 --agent planner --seeds 0 1 10 14 --max-steps 2500 --workers 2
```

The action budget is much larger than the original 100-action random baseline.
A scoop cycle includes approach, grasp, gather, lift, slow transport, and pour;
multiple cycles may be needed. Space pauses/resumes the viewer and N steps once.

## Task and method

The benchmark contains 15 circles and 15 squares. Success requires at least
15 particles to have x > 1.75, y < 0.75, and squared linear speed < 0.0001.
Merely throwing particles across the wall does not satisfy this condition.

The controller approaches the hook's upper endpoint and closes the fingers.
For hooks too close to the right wall, it first uses physical friction between
the robot base and the horizontal hook bar to drag the tool left. It checks the
observed attachment flag before entering its scoop cycle, and returns to the
grasp routine if attachment is lost.

A shallow forward tilt makes the hook a ramp during gathering. Tilting the
open edge upward during lift and transport retains particles. Rightward carry
is deliberately slower than the maximum action rate; an ordinary maximum-speed
translation spills much of the load. The hook then tilts over the right side to
pour. Target robot positions are recalculated from the observed hook-to-robot
transform every action. Once at least 15 particles are below y = 0.75 on the
right, the controller holds still so gravity and damping can settle them.

The policy only uses observations and action-space bounds. It does not access
the evaluated environment, modify physical state, or store scene-specific paths.
The waypoints use the standard room, wall, and tool dimensions. They are not a
general motion planner, and friction-sensitive initial tool poses can still
cause a timeout. Each waypoint has a finite retry budget, and the evaluator
bounds the total episode length. Successful episodes need not move all 30 objects.

## Validation

The measured final-policy report is
[results/planner/DynScoopPour2D-o30-v0.json](results/planner/DynScoopPour2D-o30-v0.json).
It uses seeds 0, 1, 10, 14 and a 2,500-action limit. Original random reports are
preserved; their 100-action budget is not directly comparable.

The final controller succeeded on **2 of 4 scenes (50%)**. Seeds 0 and 10
finished in 1,204 and 1,175 actions. Seeds 1 and 14 reached the 2,500-action
limit; both start with the hook close to the right wall. The preparation
maneuver is not yet reliable enough for those initial placements. The mean
episode length is 1,844.75 actions, including the two timeouts. This is a small
validation sample, not a general success-rate estimate.

KinDER 0.2.5 computes this environment's terminal flag from the previous
observation before refreshing the current physics observation. A terminal flag
can therefore accompany fewer than 15 currently settled particles. The saved
report separately records physical counts after 100 additional policy actions
following each successful episode, including the minimum count over the last
20 continuation frames. These extra verification actions are excluded from
the ordinary episode reward and length.

After continuation, seed 0 has 17 settled particles and seed 10 has 16, all
inside the room. These counts also hold throughout the last 20 continuation
frames. Both unsuccessful scenes have zero transferred particles at timeout.

Tests check lost-attachment recovery, failed-grasp retries, the settling hold,
and a complete physical scoop/pour episode:
actions stay within bounds, observations are unchanged, the hook is actually
grasped, and at least 15 particles finish settled on the right inside the room
after 100 continuation actions. The test requires both benchmark termination
and independently verified physical completion.

```bash
python -m unittest benchmarks.DynScoopPour2D.test_planner -v
python -m benchmarks.DynScoopPour2D.validate_planner
```
