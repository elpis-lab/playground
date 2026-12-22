# DynObstruction2D: remaining variants after planner improvements

Seeds 0–299 were evaluated with 7,000 actions and a 600-second deadline per episode. **93 of 125 historical failures in o1–o3 recovered, with no regressions. 32 failures remain.** The o0 preservation check remains 300/300.

| Variant | Before | After | Recovered | Remaining |
| --- | ---: | ---: | ---: | ---: |
| DynObstruction2D-o0-v0 | 268/300 | 300/300 | 32/32 | 0 |
| DynObstruction2D-o1-v0 | 272/300 | 299/300 | 27/28 | 1 |
| DynObstruction2D-o2-v0 | 260/300 | 291/300 | 31/40 | 9 |
| DynObstruction2D-o3-v0 | 243/300 | 278/300 | 35/57 | 22 |

## Strategy and limitations

Clear an occupied goal and, when needed, park the narrow target safely before moving nearby obstructions. Carry narrow blocks upright; make room beside wall-adjacent wide blocks with shallow base contacts, then push toward the goal. Retain ordinary pushes for stable or crowded layouts.

Pushing every scene directly could tip narrow targets, jam a block against an occupied goal, or knock nearby blocks over during the wrist approach.

Added obstacle relocation and temporary target parking, upright carrying, geometry-based choice of transfer, and progress-aware retries for tall wide targets. Packed wide blocks and wall-pinned blockers remain limitations.

These are improvements, not a complete solution of the remaining failure set. All decisions use observations and normal actions; environment code and the original report are unchanged.

## DynObstruction2D-o1-v0

299/300 seeds solved; 27/28 historical failures recovered; no new failures, errors, or timeouts. Remaining failing seeds: 98.

## DynObstruction2D-o2-v0

291/300 seeds solved; 31/40 historical failures recovered; no new failures, errors, or timeouts. Remaining failing seeds: 114, 126, 145, 171, 228, 235, 237, 271, 288.

## DynObstruction2D-o3-v0

278/300 seeds solved; 35/57 historical failures recovered; no new failures, errors, or timeouts. Remaining failing seeds: 10, 26, 36, 45, 50, 57, 71, 73, 80, 88, 89, 96, 117, 192, 214, 234, 242, 247, 253, 254, 268, 290.

## Reproduction

```bash
python -m kinder_benchmark --env kinder/DynObstruction2D-o1-v0 --agent planner --seed 0 --episodes 300 --max-steps 7000 --timeout 600 --workers 6
python -m unittest benchmarks.DynObstruction2D.test_planner
```

Repeat with o2/o3, or o0 for the preservation check. Per-seed outcomes and evaluated source hashes are in the [JSON report](dyn_obstruction_remaining_300_after.json). Successful comparison videos use the exact seeds of the preserved failures: o1 seed 7, o2 seed 10, and o3 seed 7.
