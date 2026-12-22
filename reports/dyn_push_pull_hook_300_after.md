# DynPushPullHook2D: 300-seed evaluation after planner improvements

**896/900 scenes succeeded. All 87 historical failures recovered, but four new o5 failures remain.** This is not a complete fix of all scenes.

| Variant | Before | After | Historical failures recovered | New failures | Mean actions |
| --- | ---: | ---: | ---: | ---: | ---: |
| DynPushPullHook2D-o0-v0 | 287/300 | 300/300 | 13/13 | 0 | 358.74 |
| DynPushPullHook2D-o1-v0 | 271/300 | 300/300 | 29/29 | 0 | 444.58 |
| DynPushPullHook2D-o5-v0 | 255/300 | 296/300 | 45/45 | 4 | 975.57 |

Seeds 0–299 ran with 7,000 actions and a 600-second deadline per scene. No scene timed out. Full per-seed outcomes, original failure lists and planner provenance are in the [JSON report](dyn_push_pull_hook_300_after.json). The [original report](planner_results_300.md) is unchanged.

## Strategy and changes

### DynPushPullHook2D-o0-v0

Reposition and align the handle, grasp the hook, lift outside the target's bounds, then pull vertically to the divider.

13 of 300 scenes failed. In the recorded seed 54, the approach requested an infeasible base height and never completed the grasp.

Bounded grasp waypoints, wrapped heading alignment, separate turning and approach motions, and clearance-aware lifting replace the unstable grasp and diagonal sweep.

300/300 seeds solved; 13/13 historical failures recovered; 0 new failures; no timeouts.

### DynPushPullHook2D-o1-v0

Clear the obstruction first when it blocks the hook's route, then approach above the target and pull it down to the divider.

29 of 300 scenes failed. In recorded seed 19, the diagonal sweep drove the target past the left wall; acquisition failures also affected this variant.

The planner clears a blocking obstruction, accounts for the rotated block width and shaft thickness, holds its approach height while reaching, completes each retreat before lifting, limits combined motion at both hook tips, and leans toward a right-wall block only when the vertical reach stalls.

300/300 seeds solved; 29/29 historical failures recovered; 0 new failures; no timeouts.

### DynPushPullHook2D-o5-v0

Clear relevant obstructions from left to right, lift outside the remaining blocks, and pull the target down through the cleared route.

45 of 300 scenes failed. In recorded seed 13, the sweep expelled the target past the left wall. Clutter could also deflect the hook or trap later pulls.

The planner clears blocking objects once, leaves objects above or right of the target's route alone, accounts for rotated block bounds and shaft thickness, completes its retreat before each lift, limits combined translation, rotation, and extension at the hook tips, and recovers an infeasible right-wall reach with a clearance-aware lean.

296/300 seeds solved; 45/45 historical failures recovered; 4 new failures; no timeouts. Remaining failures: 202, 211, 218, 268. These four formerly successful scenes remain unresolved.

## Remaining limitation

o5 seeds **202, 211, 218 and 268** can drive a block past the right wall while reaching or pulling through clutter, leaving the goal unreachable. Attempts to slow, freeze, or redirect those contacts recovered individual cases but introduced more regressions, so those candidates were not retained. These failures are explicitly included in the 296/300 result.

## Reproduce

```bash
python -m kinder_benchmark --env kinder/DynPushPullHook2D-o5-v0 --agent planner --seed 0 --episodes 300 --max-steps 7000 --timeout 600 --workers 6
python -m unittest benchmarks.DynPushPullHook2D.test_planner
```

Repeat with o0 or o1 for the other variants. New videos replay the exact old failure seeds: o0 seed 54, o1 seed 19, o5 seed 13.

Planner SHA-256: `0320c0bf917deeb1c9ac4692c27125d00d9845b8a481d9dc4bffac58c99e0355`.

All five focused regression tests passed for the evaluated planner.
