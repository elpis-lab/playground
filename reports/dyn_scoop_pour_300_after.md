# DynScoopPour2D: 300-seed evaluation after the planner fix

**1198/1,200 successful episodes** across all four registered variants. Fixed **566/566** failures from the preserved original report; **2 new failures**.

Each variant ran seeds **0–299**, with **7,000 actions** and a **600-second scene deadline**, using process workers (worker counts and resume metadata are recorded in JSON). Episodes stopped only on actual environment termination, truncation, the action budget, or the deadline. Every action was checked against the action space. The environment and benchmark success condition were unchanged. The deadline starts before reset and excludes environment creation.

| Variant | Original success | After success | Mean actions | Max actions | Errors | Timeouts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DynScoopPour2D-o10-v0 | 154/300 | 298/300 | 1700.52 | 7000 | 0 | 0 |
| DynScoopPour2D-o20-v0 | 155/300 | 300/300 | 1822.67 | 4335 | 0 | 0 |
| DynScoopPour2D-o30-v0 | 162/300 | 300/300 | 2179.43 | 4347 | 0 | 0 |
| DynScoopPour2D-o50-v0 | 163/300 | 300/300 | 2733.71 | 5027 | 0 | 0 |

## Strategy, failure, and correction

All four variants use the same observation-based controller. It grasps the upper end of the L-shaped hook, gathers a batch at floor level, tilts the lip upward, carries it slowly over the divider, and pours on the right. The o10/o20/o30/o50 variants require at least 5/10/15/25 settled particles; larger variants may need additional scoop cycles.

For an initially wall-adjacent tool, the robot first drags the horizontal bar left through physical contact. Some preparation contacts repeated without moving the tool away from the wall. The old grasp approach then tried to turn the extended arm downward at the hook’s x position. That rotation swept the arm into the right wall and repeatedly stalled before grasping. The correction performs that overhead turn at x ≤ 2.6, leaving clearance for the entire arm and gripper, then approaches the observed hook endpoint. That overhead turn also brings the actual robot angle into the canonical range used by the grasp contact check; a waypoint timeout cannot skip it.

A stalled wall-adjacent tool is grasped at a slight angle with wall support, placed in open space, and regrasped in the normal carrying pose. The wall grasp uses a fixed wall/floor reference and starts closing during the final approach so tool deflections cannot move the approach target. This avoids repeatedly forcing the tool into the floor. A preparation stroke that makes less than 0.02 units of leftward tool progress changes its contact offset and height; productive contacts are retained. This recovers friction stalls without a seed-specific rule.

The floor sweep is also extended so its lip reaches x = 0.02, collecting particles that the old path left against the left boundary and avoiding repeated empty cycles. Attachment checks, bounded actions, repeated scooping, and the settling hold are preserved. The policy neither reads the seed nor modifies the environment.

## Evidence and reproduction

[Complete per-episode results](dyn_scoop_pour_300_after.json) include actual termination/truncation flags, action counts, rewards, timing, diagnostics, the evaluated planner SHA-256, and original failure seeds. [The original 300-seed report](planner_results_300.md) remains unchanged. New successful videos replay the same seed 1 as each preserved historical failure.

```bash
source .venv/bin/activate
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 kinder-bench --env DynScoopPour2D --agent planner --episodes 300 --workers 20 --max-steps 7000 --timeout 600
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest benchmarks.DynScoopPour2D.test_planner -v
```

The regression suite also verifies real tool attachment and physical settling after 100 extra actions for the formerly failing seed in every variant. These continuation actions are excluded from benchmark episode lengths and account for KinDER’s one-observation delay in its termination check.

Evaluated planner SHA-256: `b2c0c9c2ee09eac266bd5ebbac81aea64b9e8123172107c2d715ac7fc6db07f2`.

The final controller also slows the floor sweep to 0.008 units per action to avoid large impulses through a dense pile. At the start of each scoop it observes the leftmost remaining particle, places the pickup endpoint just beyond it, and lifts vertically near the divider before tilting for transport. This recovers batches that the fixed left-wall trajectory repeatedly missed.

Remaining failures, kinder/DynScoopPour2D-o10-v0: [79, 194].

These results do not establish success on every scene: o10 seeds 79 and 194 were successful in the original report and now reach the action limit. All 13 focused physical regression tests passed. Standard-evaluator cross-checks and the successful comparison recordings confirm outcomes; exact action counts can vary with Pymunk contact ordering.

In both remaining failures the tool is retained but jams beside the divider, with only four of the required five particles settled on the right.
