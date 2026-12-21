# Benchmark video generation summary

Updated **2026-12-21T17:17:09+00:00** from completed files. This report is rerunnable and describes a snapshot; unfinished jobs are listed below.

**120 of 125 variants have a verified success video. 13 of 16 documented/new failure slots have a verified failure video.**

All **30 original complete videos** are reused. The gallery currently selects **103 newly generated videos**, for 133 selected clips total.

[Interactive gallery](../vidoes/outcomes.html) · [All 125 variants and coverage gaps](../vidoes/OUTCOMES.md) · [Structured gallery](../vidoes/outcomes.json) · [Latest stored failure audit](latest_failures.md).

## Latest stored evaluation

The [stored full-suite evaluation](planner_results_all_variants.md) remains **344 successes and 31 failures in 375 scenes**, across 125 variants and 33 families. Its failures affect **16 variants**: **19 action limits**, **12 scene timeouts**, and **zero runtime errors**. It used seeds 0–2, 7,000 actions, and a 420-second scene timeout.

These figures have not been replaced by the new replay outcomes. The videos are selected demonstrations, not a newly balanced full-suite evaluation.

## Current recordings and replay outcomes

The selected new failure recordings contain 9 action-limit failures, 3 computation-timeout failures, and 0 other environment truncations. Success labels require `episode.terminated == true`.

New computation limits include reset, agent construction, planning, action validation and simulation, excluding rendering and encoding. The reused ScoopPour100 seed-0 failure clip keeps its original **1,000-action budget with no recorded timeout**; it is not relabelled as a replay of the latest 7,000-action/420-second evaluation.

### Historical failed seeds that succeeded on replay

- **LimbRepositioning3D-human-left-leg-v0:** seed 1 → success after 672 actions; seed 2 → success after 712 actions. Current successful seeds: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12. Current failed seeds: None.
  [Seed 1 episode](../vidoes/LimbRepositioning3D-human-left-leg-v0_planner_seed-1.json) · [Seed 2 episode](video_seed_search/LimbRepositioning3D-human-left-leg-v0_recorded-seed-2.json)
- **LimbRepositioning3D-isolated-left-arm-v0:** seed 1 → success after 301 actions. Current successful seeds: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12. Current failed seeds: None.
  [Seed 1 episode](../vidoes/LimbRepositioning3D-isolated-left-arm-v0_planner_seed-1.json)
- **SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0:** seed 0 → success after 5,297 actions. Current successful seeds: 0, 1, 3, 4, 5. Current failed seeds: None.
  [Seed 0 episode](video_seed_search/SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0_recorded-seed-0.json)

A successful rerun is never published or labelled as a failure. Supplementary episode reports also count as replay evidence when a duplicate success video stays in staging instead of being added to `vidoes`.

## Success-video gaps

| Variant | Stored failed seeds | Current failed seeds | Current successful seeds |
| --- | --- | --- | --- |
| LimbRepositioning3D-bed-right-arm-v0 | 0, 1, 2 | 0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 | None |
| LimbRepositioning3D-wheelchair-left-leg-v0 | 0, 1, 2 | 0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 | None |
| ScoopPour3D-o100-v0 | 0, 1, 2 | 3, 4, 5, 6, 7 | None |
| ScoopPour3D-o50-v0 | 0, 1, 2 | 0, 3, 4, 5, 6, 7 | None |
| SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 | 0, 1, 2 | 0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 | None |

No success was found for these variants in the completed trials. This does not establish that the tasks cannot be solved.

## Failure-video gaps

- **LimbRepositioning3D-human-left-leg-v0:** Seed 1 was expected to fail, but the recorded rerun reached the goal in 672 actions. The recording is a success video. Seed 2 was documented as a failure, but a supplementary rerun reached the goal in 712 actions. This successful replay is evidence, not a published failure video. Additional tested seeds: 0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12. All of these completed reruns succeeded. No failure reproduced across 13 distinct completed rerun seeds (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12). No completed failure recording is available. The historical failure count remains in the stored evaluation.
- **LimbRepositioning3D-isolated-left-arm-v0:** Seed 1 was expected to fail, but the recorded rerun reached the goal in 301 actions. The recording is a success video. Additional tested seeds: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12. All of these completed reruns succeeded. No failure reproduced across 13 distinct completed rerun seeds (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12). No completed failure recording is available. The historical failure count remains in the stored evaluation.
- **SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0:** Seed 0 was documented as a failure, but a supplementary rerun reached the goal in 5,297 actions. This successful replay is evidence, not a published failure video. Additional tested seeds: 0, 3, 4, 5. All of these completed reruns succeeded. No failure reproduced across 5 distinct completed rerun seeds (0, 1, 3, 4, 5). No completed failure recording is available. The historical failure count remains in the stored evaluation.

## Bounded additional seed searches

| Search | Completed episodes | Successful episodes | Finished variants | Pending variants |
| --- | ---: | ---: | ---: | --- |
| [Initial seven-variant search, seeds 3–5](video_seed_search/index.json) | 21 | 2 | 7 | None |
| [Bed right arm, wheelchair left leg and cupboard12, seeds 6–12](video_seed_search/extended_index.json) | 21 | 0 | 3 | None |
| [Final ScoopPour50/100 search, seeds 6–7 only](video_seed_search/scoop_extended_index.json) | 4 | 0 | 2 | None |

All three bounded searches use the unchanged current planner, a 7,000-action limit, and a 420-second timeout. Each variant stops when a success is found. The final ScoopPour extension ends at seed 7; no additional seeds are implied.

- **SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0**, seed 5: success after 6,182 actions ([episode](video_seed_search/SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0_planner_seed-5.json)).
- **ScoopPour3D-o40-v0**, seed 5: success after 1,577 actions ([episode](video_seed_search/ScoopPour3D-o40-v0_planner_seed-5.json)).

## Pending or incomplete artifacts

No recording lock, unfinished bounded search, or search log without a final episode report remains in this snapshot.

## Validation and preservation

**124/124 original SHA-256 hashes unchanged.** Original metadata unchanged: **True**. All selected MP4s pass decoded-frame-count validation against their episode reports; unchanged files reuse that validation only after their SHA-256 hashes match.

The original 30 complete videos, original README/index, video sidecars, logs, posters and the pre-existing partial clip are preserved. The partial clip is excluded from coverage. Planner code is unchanged.

To refresh this summary, the gallery, and the dated replay note:

```bash
.venv/bin/python -m kinder_benchmark.video_summary --posters
```
