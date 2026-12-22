# Latest planner failure audit

**344 of 375 scenes succeeded. The 31 failures affect 16 of 125 variants across five families: 19 action limits, 12 scene timeouts, and no runtime errors.**

The source is [the latest comprehensive evaluation](planner_results_all_variants.md), committed in `d3cd6db` on December 21, 2026 at 09:01:38 −05:00. It covers seeds 0–2 with a 7,000-action limit and 420-second scene timeout. Its updated reruns for LimbRepositioning3D, SortClutteredBlocks3D, Obstruction2D and DynPushPullHook2D are included.

The newer `.venv/setup-smoke.md` is an installation check with a one-action limit; its intentionally incomplete episodes are not benchmark failures. Checkout file modification times are not evaluation timestamps.

## Failed variants and seeds

“Action limit” means 7,000 actions without the goal flag. “Scene timeout” means the 420-second budget expired. The report establishes these stopping conditions, not a more specific planner or physics diagnosis.

| Variant | Failed seeds | Stopping condition | Successful seeds in latest run |
| --- | --- | --- | --- |
| [DynScoopPour2D-o10-v0](planner_results_all_variants.md#dynscooppour2d-o10-v0) | 1 | Action limit (7,000) | 0, 2 |
| [DynScoopPour2D-o20-v0](planner_results_all_variants.md#dynscooppour2d-o20-v0) | 1 | Action limit (7,000) | 0, 2 |
| [DynScoopPour2D-o30-v0](planner_results_all_variants.md#dynscooppour2d-o30-v0) | 1 | Action limit (7,000) | 0, 2 |
| [DynScoopPour2D-o50-v0](planner_results_all_variants.md#dynscooppour2d-o50-v0) | 1 | Action limit (7,000) | 0, 2 |
| [LimbRepositioning3D-bed-right-arm-v0](planner_results_all_variants.md#limbrepositioning3d-bed-right-arm-v0) | 0, 1, 2 | Action limit (7,000) | None |
| [LimbRepositioning3D-human-left-leg-v0](planner_results_all_variants.md#limbrepositioning3d-human-left-leg-v0) | 1, 2 | Action limit (7,000) | 0 |
| [LimbRepositioning3D-isolated-left-arm-v0](planner_results_all_variants.md#limbrepositioning3d-isolated-left-arm-v0) | 1 | Action limit (7,000) | 0, 2 |
| [LimbRepositioning3D-wheelchair-left-leg-v0](planner_results_all_variants.md#limbrepositioning3d-wheelchair-left-leg-v0) | 0, 1, 2 | Action limit (7,000) | None |
| [ScoopPour3D-o100-v0](planner_results_all_variants.md#scooppour3d-o100-v0) | 0, 1, 2 | Scene timeout (420 s) | None |
| [ScoopPour3D-o20-v0](planner_results_all_variants.md#scooppour3d-o20-v0) | 2 | Scene timeout (420 s) | 0, 1 |
| [ScoopPour3D-o30-v0](planner_results_all_variants.md#scooppour3d-o30-v0) | 1 | Scene timeout (420 s) | 0, 2 |
| [ScoopPour3D-o40-v0](planner_results_all_variants.md#scooppour3d-o40-v0) | 0, 1, 2 | Scene timeout (420 s) | None |
| [ScoopPour3D-o50-v0](planner_results_all_variants.md#scooppour3d-o50-v0) | 0, 1, 2 | Scene timeout (420 s) | None |
| [SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0](planner_results_all_variants.md#sortclutteredblocks3d-o12-sort_the_blocks_into_the_cupboard-v0) | 0, 1, 2 | Action limit (7,000) | None |
| [SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0](planner_results_all_variants.md#sortclutteredblocks3d-o20-sort_the_cluttered_blocks_into_bowls-v0) | 0, 1, 2 | Action limit (7,000) | None |
| [SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0](planner_results_all_variants.md#sweepsimple3d-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0) | 0 | Scene timeout (420 s) | 1, 2 |

## Failures by family

| Family | Affected variants | Failed scenes | Action limits | Scene timeouts |
| --- | ---: | ---: | ---: | ---: |
| DynScoopPour2D | 4 | 4 | 4 | 0 |
| LimbRepositioning3D | 4 | 9 | 9 | 0 |
| ScoopPour3D | 5 | 11 | 0 | 11 |
| SortClutteredBlocks3D | 2 | 6 | 6 | 0 |
| SweepSimple3D | 1 | 1 | 0 | 1 |

## Success video availability before this request

At the initial audit, 118 variants had at least one successful seed in the latest stored evaluation. The following seven variants were the initial success-video gaps: no stored planner success was found in the older evaluation reports, benchmark planner JSON reports, or video sidecars. The current replay update below records the successes and remaining gaps found during this request.

- `LimbRepositioning3D-bed-right-arm-v0`
- `LimbRepositioning3D-wheelchair-left-leg-v0`
- `ScoopPour3D-o100-v0`
- `ScoopPour3D-o40-v0`
- `ScoopPour3D-o50-v0`
- `SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0`
- `SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0`

## Historical failures and data limits

The [earlier 300-seed report](../planner_results_big.md) includes 3,000 OSMesa initialization errors. Those are historical setup failures; the latest comprehensive evaluation has zero runtime errors. The [seven-family report](../planner_results.md) and raw JSON files also include older failed seeds outside 0–2 or with different action budgets. They are retained as historical candidates in the [machine-readable audit](latest_failure_audit.json), separate from the latest failed seeds.

The latest Markdown report preserves exact success/failure seed classification and average actions per variant, but not actions for each individual scene. The JSON therefore uses `null` for unknown per-seed action counts; action-limit failures have an inferred count of 7,000. No per-seed timing or action count was invented.

<!-- current-replay:start -->

## Current replay update

**Updated 2026-12-21T17:17:09+00:00.** This dated section is a current artifact snapshot. The stored full-suite results above remain unchanged: 31 failures across 16 variants.

The gallery currently has **120/125 success videos** and **13/16 failure videos**, with all **30 original complete clips reused**. See the [generation summary](video_generation_summary.md) for pending work, exact searched seeds, and budgets.

- **LimbRepositioning3D-human-left-leg-v0:** seed 1 now succeeds in 672 actions; seed 2 now succeeds in 712 actions. Current successful seeds: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; current failed seeds: None. No successful replay is labelled as a failure.
- **LimbRepositioning3D-isolated-left-arm-v0:** seed 1 now succeeds in 301 actions. Current successful seeds: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; current failed seeds: None. No successful replay is labelled as a failure.
- **SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0:** seed 0 now succeeds in 5,297 actions. Current successful seeds: 0, 1, 3, 4, 5; current failed seeds: None. No successful replay is labelled as a failure.

**5 variants still lack a verified success video** in this snapshot: `LimbRepositioning3D-bed-right-arm-v0`, `LimbRepositioning3D-wheelchair-left-leg-v0`, `ScoopPour3D-o100-v0`, `ScoopPour3D-o50-v0`, `SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0`.

The new seed searches and video replays are separate from the stored comprehensive evaluation. In particular, new computation timeouts exclude rendering and encoding, and the reused ScoopPour100 failure retains its original 1,000-action budget.

<!-- current-replay:end -->
