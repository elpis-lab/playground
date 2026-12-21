# DynScoopPour2D hook controller

The `planner` agent uses the L-shaped hook to gather particles, carry them over
the dividing wall, and pour them on the right. It supports all four registered
variants: `o10`, `o20`, `o30`, and `o50`.

```bash
source .venv/bin/activate
kinder-bench --env kinder/DynScoopPour2D-o30-v0 --agent planner --render --episodes 1 --seed 1 --max-steps 7000 --fps 60
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 kinder-bench --env DynScoopPour2D --agent planner --episodes 300 --workers 20 --max-steps 7000 --timeout 600
```

## Task and method

Each variant contains equal numbers of circles and squares. Success requires
at least half of the particles to have x > 1.75, y < 0.75, and squared linear
speed < 0.0001. The targets are respectively 5, 10, 15, and 25 settled particles.

The controller approaches the hook's upper endpoint and closes the fingers.
A hook immediately beside the right wall receives an angled, wall-supported
grasp first, avoiding redundant preparation strokes. The robot places it in
open space and releases/regrasps it in the normal carrying pose. The wall
approach references the fixed wall and floor and starts closing during the final
approach, preventing contact from repeatedly moving its own target.

Other wall-adjacent positions use physical contact to drag the hook left. During
a stroke, the controller tracks actual leftward hook progress: it retreats once
a normal grasp fits, or after 40 actions without at least 0.002 units of further
progress. Productive strokes continue. An unsuccessful stroke changes the
contact offset and height. Previously, stalled strokes could consume the full
500-action waypoint timeout before trying another contact.

The robot turns at an overhead waypoint with x ≤ 2.6, leaving clearance for its
extended arm and gripper. Free overhead turns use up to 0.08 radians per action;
wall-supported grasps and loaded turns retain the gentle 0.025-radian limit.
The actual robot completes any accumulated turn into the canonical angle range
before descending to grasp; a waypoint timeout cannot skip that turn.

The observed attachment flag controls entry into the scoop cycle. Losing the
hook returns the policy to its grasp routine. A shallow forward tilt makes the
hook a ramp during gathering. Raising the open lip retains particles while the
hook lifts and travels over the divider. Loaded travel permits 0.024 units per
action, three times the previous limit; floor sweeps retain the gentle
0.008-unit limit. It then turns to pour on the right. The floor sweep extends far
enough for its lip to reach x = 0.02, collecting particles that the previous sweep
left against the left boundary. Gentle floor sweeps avoid large impulses through
dense piles. Before each pass, the
planner locates the leftmost remaining particle and adjusts where it lifts the
scoop. This avoids empty trips when particles remain near the divider. Close to
that wall, it lifts vertically before tilting for transport. Larger variants
can require several scoop cycles. Target robot positions
are recalculated from the observed hook-to-robot transform on every action.
Once enough particles are on the right below y = 0.75, the robot holds still
for up to 100 actions while gravity and damping settle them. If the velocity
condition remains unmet, it resumes pouring instead of holding indefinitely
with a particle still moving against the hook. Once enough particles meet the
actual settling condition, it continues holding.

The policy uses observations and action-space bounds. It does not access the
evaluated environment, change physical state, or use the seed to choose actions.
The waypoints use the standard room and tool dimensions and bounded retries.
The evaluator also bounds any required full rotation and the whole episode.

## Validation

The current action-count comparison is documented in
[the optimization report](../../reports/dyn_scoop_pour_action_optimization.md),
with [per-episode results](../../reports/dyn_scoop_pour_action_optimization.json).
It compares all 300 seeds (0–299) in every variant, keeping the same 7,000-action
budget and 600-second scene deadline. Failed episodes remain in the action
average. The controller does not use seed-specific decisions.

The [previous fix report](../../reports/dyn_scoop_pour_300_after.md) and
[original report](../../reports/planner_results_300.md) remain historical records.
Existing gallery comparison clips show the previous fix; their action counts
are not recordings of this optimized planner. The older four-seed,
2,500-action o30 report under `results/planner/` is also historical.

```bash
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest benchmarks.DynScoopPour2D.test_planner -v
```

Tests cover lost-attachment recovery, grasp retries, the settling hold, a full
physical scoop/pour episode, dense-pile sweeps, adaptive pickup near the divider,
adaptive recovery from stalled contact, and wall-adjacent tool recovery for the
same formerly failing seed in all four variants. Additional regressions cover the
two previously remaining divider jams and a partial pour that needs to resume
after settling stalls. The wall-adjacent seed must finish within 2,500 actions in
all four variants. Tests check action bounds, unchanged observations, real hook
attachment, and actual environment termination.

KinDER computes its terminal flag from the previous observation before
refreshing the current physics observation. The physical regressions therefore
continue for 100 actions after termination and independently check that enough
particles have settled on the right inside the room. Those extra verification
actions are excluded from ordinary benchmark rewards and episode lengths.
