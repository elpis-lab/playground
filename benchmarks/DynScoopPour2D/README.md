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
When the hook starts too close to the right wall, physical contact between the
robot base and the horizontal hook bar drags the tool left. After a stroke,
the policy checks the hook’s observed movement. If it moved left by less than
0.02 units, a hook still next to the wall receives an angled grasp supported by
the wall. The robot places it in open space and releases/regrasps it in the normal
carrying pose. The wall approach references the fixed wall and floor and starts
closing during the final approach, preventing contact from repeatedly moving its
own target. Other stalled contacts use a different offset and height; useful
contacts are retained. This avoids repeating a failed contact or forcing the
tool through the floor. The robot then
moves to an overhead waypoint with x ≤ 2.6 before completing the grasp approach.
This leaves room for the extended arm and gripper to turn downward. Previously,
the robot tried this turn at the hook's x coordinate and jammed against the wall.
The actual robot also completes any accumulated turn into the canonical angle
range before descending to grasp; a waypoint timeout cannot skip that turn.

The observed attachment flag controls entry into the scoop cycle. Losing the
hook returns the policy to its grasp routine. A shallow forward tilt makes the
hook a ramp during gathering. Raising the open lip retains particles while the
hook lifts and travels slowly over the divider. It then turns to pour on the
right. The floor sweep also extends far enough for its lip to reach x = 0.02, collecting
particles that the previous sweep left against the left boundary. Floor sweeps
move slowly to avoid large impulses through dense piles. Before each pass, the
planner locates the leftmost remaining particle and adjusts where it lifts the
scoop. This avoids empty trips when particles remain near the divider. Close to
that wall, it lifts vertically before tilting for transport. Larger variants
can require several scoop cycles. Target robot positions
are recalculated from the observed hook-to-robot transform on every action.
Once enough particles are on the right below y = 0.75, the robot holds still
while gravity and damping settle them.

The policy uses observations and action-space bounds. It does not access the
evaluated environment, change physical state, or use the seed to choose actions.
The waypoints use the standard room and tool dimensions. Waypoints use bounded retries, and the evaluator also bounds any required
full rotation and the whole episode.

## Validation

The current full-suite evaluation is documented in
[the 300-seed report](../../reports/dyn_scoop_pour_300_after.md), with
[per-episode results](../../reports/dyn_scoop_pour_300_after.json) and planner
provenance. It runs seeds 0–299 in every variant with 7,000 actions and a
600-second scene deadline. The retained planner solves 298/300 o10 scenes and
300/300 in each other variant. All 566 historical failures recovered, but o10
seeds 79 and 194 are new failures at the 7,000-action limit. Those regressions
are recorded in the report. The
[original 300-seed report](../../reports/planner_results_300.md) is preserved.
The older four-seed, 2,500-action o30 report under `results/planner/` is historical.

```bash
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest benchmarks.DynScoopPour2D.test_planner -v
```

Tests cover lost-attachment recovery, grasp retries, the settling hold, a full
physical scoop/pour episode, dense-pile sweeps, adaptive pickup near the divider, adaptive recovery from stalled contact, and wall-adjacent tool recovery for the same
formerly failing seed in all four variants. They check action bounds, unchanged
observations, real hook attachment, and actual environment termination.

KinDER computes its terminal flag from the previous observation before
refreshing the current physics observation. The physical regressions therefore
continue for 100 actions after termination and independently check that enough
particles have settled on the right inside the room. Those extra verification
actions are excluded from ordinary benchmark rewards and episode lengths.
