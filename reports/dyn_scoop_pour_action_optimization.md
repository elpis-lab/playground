# DynScoopPour2D: reducing average actions

**2,109.08 → 1,322.41 mean actions (37.3% fewer)** across the same 1,200 scenes. Success changes from **1198/1,200 to 1200/1,200**.

The comparison starts from the preceding fixed planner (`c5b017f`), not the much older original report. Every variant runs seeds 0–299 with the unchanged 7,000-action budget and 600-second scene deadline. The mean includes every episode, including failed episodes at their full consumed budget. No early-failure shortcut or altered success condition is used.

| Variant | Before success | After success | Before mean actions | After mean actions | Reduction |
| --- | ---: | ---: | ---: | ---: | ---: |
| DynScoopPour2D-o10-v0 | 298/300 | 300/300 | 1700.52 | 902.26 | 46.9% |
| DynScoopPour2D-o20-v0 | 300/300 | 300/300 | 1822.67 | 1156.22 | 36.6% |
| DynScoopPour2D-o30-v0 | 300/300 | 300/300 | 2179.43 | 1344.47 | 38.3% |
| DynScoopPour2D-o50-v0 | 300/300 | 300/300 | 2733.71 | 1886.69 | 31.0% |

Across paired scenes: 1038 use fewer actions, 0 use the same number, and 162 use more. Success-only means are 2100.92 before and 1322.41 after. The full-population median changes from 2198.5 to 1211.5, and the nearest-rank 95th percentile from 3597 to 2328 actions.

## Why it was slow and what changed

- A stalled preparation drag could spend 500 actions against the wall. The planner now tracks actual hook progress and retreats after 40 unproductive actions or as soon as a normal grasp fits. Productive strokes continue.
- A tool immediately beside the wall now receives the existing wall-supported grasp directly. The planner retains the placement and regrasp in open space, which proved necessary for reliable scooping.
- Free overhead turns use up to 0.08 radians per action. Wall-supported grasps and loaded turns retain the gentler 0.025-radian limit.
- Loaded travel uses 0.024 units per action, up from 0.008. The floor sweep stays at 0.008 to avoid disturbing dense piles. Adaptive pickup and the vertical lift beside the divider remain.
- A position-only settling hold could freeze with one particle still moving against the hook. It now waits up to 100 actions and resumes pouring if the required particles have not actually settled. Once they meet the velocity condition, it keeps holding.

The same observation-based policy handles all four variants. It never branches on seed, edits the environment, or substitutes its own success flag. All returned actions are checked against the action space.

## Candidate screening

Completed screens below use the same 44 scenes: all four variants × seeds 0, 1, 14, 51, 62, 70, 75, 79, 194, 196, 293. These targeted screens guide development; the final decision uses all 1,200 scenes.

| Candidate | Success | Mean actions |
| --- | ---: | ---: |
| Previous fixed planner | 42/44 | 2438.34 |
| End stalled preparation strokes | 43/44 | 1815.91 |
| Preparation cutoff + direct wall grasp | 43/44 | 1725.93 |
| Preparation cutoff + safe fast turns + carry 0.016 | 43/44 | 1668.30 |
| Preparation cutoff + safe fast turns + carry 0.024 | 44/44 | 1602.52 |
| Carry 0.024 + slower initial lift | 43/44 | 1661.34 |
| Direct wall grasp + carry 0.024 | 44/44 | 1439.34 |
| Carry 0.03 + faster floor sweep | 42/44 | 1534.68 |
| Carry 0.03 with original gentle sweep | 43/44 | 1475.11 |

The direct-grasp, 0.024-carry candidate passed its screen, but the broader run exposed indefinite settling holds at o30 seed 137 and o20 seed 176. The final version adds the bounded settling recovery and is evaluated afresh. Shortening the carry path, skipping the regrasp, and accelerating loaded/contact turns were also explored and rejected after failures; partial-run averages are not compared here.

## Validation and reproduction

All 15 focused regression tests pass. They verify bounded actions, unchanged observations, real hook attachment, actual termination, and physical settling after 100 continuation actions. These continuation actions do not count toward benchmark episode lengths. The tests include o10 seeds 79 and 194, the o30 seed 137 settling stall, and a 2,500-action performance bound for wall-adjacent seed 1 in every variant.

Standard-evaluator cross-checks cover o10 seeds 79 and 194, o20 seed 176, o30 seed 137, and o50 seed 1. Outcome matches: 5/5; exact action-count matches: 1/5. Per-episode flags, counts, diagnostics, phase counts, paired baseline counts, versions, and source hashes are in [the JSON report](dyn_scoop_pour_action_optimization.json).

```bash
source .venv/bin/activate
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 kinder-bench --env DynScoopPour2D --agent planner --episodes 300 --workers 20 --max-steps 7000 --timeout 600
env -u DISPLAY OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest benchmarks.DynScoopPour2D.test_planner -v
```

Evaluated planner SHA-256: `b91280610aebd25a4f96fb0ae83507120d8054864e870b9eacd814e1cea67051`.

Failure seeds after optimization:

- DynScoopPour2D-o10-v0: none; recovered from the preceding fix: [79, 194]; new failures: none.
- DynScoopPour2D-o20-v0: none; recovered from the preceding fix: none; new failures: none.
- DynScoopPour2D-o30-v0: none; recovered from the preceding fix: none; new failures: none.
- DynScoopPour2D-o50-v0: none; recovered from the preceding fix: none; new failures: none.

This is the best validated candidate in this search, not a proof of the minimum possible average. Seeds 0–299 were used during development; unseen seeds are not established by this report. Physics contact ordering can affect individual trajectories. The original report, preceding fix report, and all existing videos are preserved. Gallery comparison videos show the preceding fix rather than this optimized version.
