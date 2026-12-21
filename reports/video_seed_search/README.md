# Original seven-variant search: seeds 3–5

Searched seeds 3–5 for the seven variants with no saved planner successes. Each trial uses the unchanged planner, a 7,000-action limit, and a 420-second scene timeout. Searches stop at the first success per variant. These new trials are separate from the prior 125-variant evaluation. This report summarizes only the original seven-variant seeds 3–5 search in `index.json`; it excludes the extended seeds 6–12 search and other replay probes written into this directory.

Within this original search, completed 21 trials across 7/7 finished variant searches; found 2 successful seeds and 0 runtime errors.

| Variant | Tested seeds | Successful seeds | Result |
| --- | --- | --- | --- |
| LimbRepositioning3D-bed-right-arm-v0 | 3, 4, 5 | — | No success found within these seeds and limits |
| LimbRepositioning3D-wheelchair-left-leg-v0 | 3, 4, 5 | — | No success found within these seeds and limits |
| SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 | 3, 4, 5 | — | No success found within these seeds and limits |
| SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0 | 3, 4, 5 | 5 | Success found |
| ScoopPour3D-o40-v0 | 3, 4, 5 | 5 | Success found |
| ScoopPour3D-o50-v0 | 3, 4, 5 | — | No success found within these seeds and limits |
| ScoopPour3D-o100-v0 | 3, 4, 5 | — | No success found within these seeds and limits |

## Per-seed evidence

| Variant | Seed | Outcome | Actions | Wall seconds | Evidence |
| --- | ---: | --- | ---: | ---: | --- |
| LimbRepositioning3D-bed-right-arm-v0 | 3 | Action limit | 7000 | 20.96 | [JSON](LimbRepositioning3D-bed-right-arm-v0_planner_seed-3.json) |
| LimbRepositioning3D-bed-right-arm-v0 | 4 | Action limit | 7000 | 20.20 | [JSON](LimbRepositioning3D-bed-right-arm-v0_planner_seed-4.json) |
| LimbRepositioning3D-bed-right-arm-v0 | 5 | Action limit | 7000 | 20.05 | [JSON](LimbRepositioning3D-bed-right-arm-v0_planner_seed-5.json) |
| LimbRepositioning3D-wheelchair-left-leg-v0 | 3 | Action limit | 7000 | 21.26 | [JSON](LimbRepositioning3D-wheelchair-left-leg-v0_planner_seed-3.json) |
| LimbRepositioning3D-wheelchair-left-leg-v0 | 4 | Action limit | 7000 | 22.76 | [JSON](LimbRepositioning3D-wheelchair-left-leg-v0_planner_seed-4.json) |
| LimbRepositioning3D-wheelchair-left-leg-v0 | 5 | Action limit | 7000 | 21.26 | [JSON](LimbRepositioning3D-wheelchair-left-leg-v0_planner_seed-5.json) |
| SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 | 3 | Action limit | 7000 | 106.86 | [JSON](SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0_planner_seed-3.json) |
| SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 | 4 | Action limit | 7000 | 109.53 | [JSON](SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0_planner_seed-4.json) |
| SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0 | 5 | Action limit | 7000 | 109.67 | [JSON](SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0_planner_seed-5.json) |
| SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0 | 3 | Action limit | 7000 | 224.18 | [JSON](SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0_planner_seed-3.json) |
| SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0 | 4 | Action limit | 7000 | 221.38 | [JSON](SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0_planner_seed-4.json) |
| SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0 | 5 | Success | 6182 | 189.92 | [JSON](SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0_planner_seed-5.json) |
| ScoopPour3D-o40-v0 | 3 | Scene timeout | 4076 | 423.17 | [JSON](ScoopPour3D-o40-v0_planner_seed-3.json) |
| ScoopPour3D-o40-v0 | 4 | Scene timeout | 3830 | 423.62 | [JSON](ScoopPour3D-o40-v0_planner_seed-4.json) |
| ScoopPour3D-o40-v0 | 5 | Success | 1577 | 173.79 | [JSON](ScoopPour3D-o40-v0_planner_seed-5.json) |
| ScoopPour3D-o50-v0 | 3 | Scene timeout | 2740 | 423.69 | [JSON](ScoopPour3D-o50-v0_planner_seed-3.json) |
| ScoopPour3D-o50-v0 | 4 | Scene timeout | 2993 | 424.45 | [JSON](ScoopPour3D-o50-v0_planner_seed-4.json) |
| ScoopPour3D-o50-v0 | 5 | Scene timeout | 3091 | 423.85 | [JSON](ScoopPour3D-o50-v0_planner_seed-5.json) |
| ScoopPour3D-o100-v0 | 3 | Scene timeout | 1997 | 426.70 | [JSON](ScoopPour3D-o100-v0_planner_seed-3.json) |
| ScoopPour3D-o100-v0 | 4 | Scene timeout | 1989 | 427.42 | [JSON](ScoopPour3D-o100-v0_planner_seed-4.json) |
| ScoopPour3D-o100-v0 | 5 | Scene timeout | 2183 | 428.19 | [JSON](ScoopPour3D-o100-v0_planner_seed-5.json) |

A missing success here does not prove the task is unsolvable; it describes only the tested seeds and budgets.
