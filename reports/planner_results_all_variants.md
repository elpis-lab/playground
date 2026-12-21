# KinDER planner benchmark

**344 successes in 375 completed runs** · 0 errors

33 planner families · 125 scheduled variants · 375 scheduled runs · 125/125 rows finished

KinDER 0.2.5 · Seeds 0–2 · Step limit 7000 · Worker limit 30 · Scene timeout 420 s

Planners solved at least one seed in 118 of 125 variants and all three seeds in 109 variants. Of the 31 unsuccessful scenes, 12 reached the time limit and 19 reached the action limit.

After planner updates, all seeds were rerun for LimbRepositioning3D and SortClutteredBlocks3D with 14 workers, and for Obstruction2D and DynPushPullHook2D with 12 workers. These results replace the original runs for those four families.

Success requires KinDER termination. Average steps include timeouts. Errors are excluded from the run count and averages.

## Results by family

| Family | Registered variants | Solved on ≥1 seed | Solved on all seeds |
| --- | ---: | ---: | ---: |
| BalanceBeam3D | 1 | 1 | 1 |
| BaseMotion3D | 1 | 1 | 1 |
| ClutteredRetrieval2D | 3 | 3 | 3 |
| ClutteredStorage2D | 4 | 4 | 4 |
| ConstrainedCupboard3D | 6 | 6 | 6 |
| DynObstruction2D | 4 | 4 | 4 |
| DynPushPullHook2D | 3 | 3 | 3 |
| DynPushT2D | 1 | 1 | 1 |
| DynScoopPour2D | 4 | 4 | 0 |
| Dynamo3D | 3 | 3 | 3 |
| FrankaPickPlace3D | 1 | 1 | 1 |
| KinematicCylinderShelf3D | 3 | 3 | 3 |
| KinematicShelf3D | 5 | 5 | 5 |
| LimbRepositioning3D | 16 | 14 | 12 |
| Motion2D | 6 | 6 | 6 |
| Obstruction2D | 5 | 5 | 5 |
| Obstruction3D | 5 | 5 | 5 |
| Packing3D | 3 | 3 | 3 |
| PickPlace3D | 1 | 1 | 1 |
| PrplLab3D | 2 | 2 | 2 |
| PushPullHook2D | 1 | 1 | 1 |
| Rearrange3D | 10 | 10 | 10 |
| ScoopPour3D | 6 | 3 | 1 |
| Shelf3D | 6 | 6 | 6 |
| SortClutteredBlocks3D | 4 | 2 | 2 |
| StickButton2D | 5 | 5 | 5 |
| SweepIntoDrawer3D | 1 | 1 | 1 |
| SweepSimple3D | 6 | 6 | 5 |
| Table3D | 3 | 3 | 3 |
| Tossing3D | 2 | 2 | 2 |
| Transport3D | 2 | 2 | 2 |
| VegaMotion3D | 1 | 1 | 1 |
| VegaPickPlace3D | 1 | 1 | 1 |
| **Total** | **125** | **118** | **109** |

## Results by variant

| Benchmark | Runs | Successes | Success rate | Average steps | Scene timeouts | Errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [BalanceBeam3D-o3-v0](#balancebeam3d-o3-v0) | 3 | 3 | 100.0% | 636.33 | 0 | 0 |
| [BaseMotion3D-v0](#basemotion3d-v0) | 3 | 3 | 100.0% | 3.67 | 0 | 0 |
| [ClutteredRetrieval2D-o1-v0](#clutteredretrieval2d-o1-v0) | 3 | 3 | 100.0% | 31.00 | 0 | 0 |
| [ClutteredRetrieval2D-o10-v0](#clutteredretrieval2d-o10-v0) | 3 | 3 | 100.0% | 49.00 | 0 | 0 |
| [ClutteredRetrieval2D-o25-v0](#clutteredretrieval2d-o25-v0) | 3 | 3 | 100.0% | 202.33 | 0 | 0 |
| [ClutteredStorage2D-b1-v0](#clutteredstorage2d-b1-v0) | 3 | 3 | 100.0% | 52.33 | 0 | 0 |
| [ClutteredStorage2D-b15-v0](#clutteredstorage2d-b15-v0) | 3 | 3 | 100.0% | 604.67 | 0 | 0 |
| [ClutteredStorage2D-b3-v0](#clutteredstorage2d-b3-v0) | 3 | 3 | 100.0% | 185.33 | 0 | 0 |
| [ClutteredStorage2D-b7-v0](#clutteredstorage2d-b7-v0) | 3 | 3 | 100.0% | 386.33 | 0 | 0 |
| [ConstrainedCupboard3D-o1-v0](#constrainedcupboard3d-o1-v0) | 3 | 3 | 100.0% | 388.33 | 0 | 0 |
| [ConstrainedCupboard3D-o2-v0](#constrainedcupboard3d-o2-v0) | 3 | 3 | 100.0% | 323.00 | 0 | 0 |
| [ConstrainedCupboard3D-o3-v0](#constrainedcupboard3d-o3-v0) | 3 | 3 | 100.0% | 437.33 | 0 | 0 |
| [ConstrainedCupboard3D-o4-v0](#constrainedcupboard3d-o4-v0) | 3 | 3 | 100.0% | 586.00 | 0 | 0 |
| [ConstrainedCupboard3D-o5-v0](#constrainedcupboard3d-o5-v0) | 3 | 3 | 100.0% | 759.00 | 0 | 0 |
| [ConstrainedCupboard3D-o6-v0](#constrainedcupboard3d-o6-v0) | 3 | 3 | 100.0% | 907.67 | 0 | 0 |
| [DynObstruction2D-o0-v0](#dynobstruction2d-o0-v0) | 3 | 3 | 100.0% | 88.33 | 0 | 0 |
| [DynObstruction2D-o1-v0](#dynobstruction2d-o1-v0) | 3 | 3 | 100.0% | 52.67 | 0 | 0 |
| [DynObstruction2D-o2-v0](#dynobstruction2d-o2-v0) | 3 | 3 | 100.0% | 51.00 | 0 | 0 |
| [DynObstruction2D-o3-v0](#dynobstruction2d-o3-v0) | 3 | 3 | 100.0% | 70.67 | 0 | 0 |
| [DynPushPullHook2D-o0-v0](#dynpushpullhook2d-o0-v0) | 3 | 3 | 100.0% | 67.00 | 0 | 0 |
| [DynPushPullHook2D-o1-v0](#dynpushpullhook2d-o1-v0) | 3 | 3 | 100.0% | 70.00 | 0 | 0 |
| [DynPushPullHook2D-o5-v0](#dynpushpullhook2d-o5-v0) | 3 | 3 | 100.0% | 158.00 | 0 | 0 |
| [DynPushT2D-t1-v0](#dynpusht2d-t1-v0) | 3 | 3 | 100.0% | 306.67 | 0 | 0 |
| [DynScoopPour2D-o10-v0](#dynscooppour2d-o10-v0) | 3 | 2 | 66.7% | 2960.33 | 0 | 0 |
| [DynScoopPour2D-o20-v0](#dynscooppour2d-o20-v0) | 3 | 2 | 66.7% | 3150.33 | 0 | 0 |
| [DynScoopPour2D-o30-v0](#dynscooppour2d-o30-v0) | 3 | 2 | 66.7% | 3153.00 | 0 | 0 |
| [DynScoopPour2D-o50-v0](#dynscooppour2d-o50-v0) | 3 | 2 | 66.7% | 3348.00 | 0 | 0 |
| [Dynamo3D-o1-v0](#dynamo3d-o1-v0) | 3 | 3 | 100.0% | 52.67 | 0 | 0 |
| [Dynamo3D-o12-v0](#dynamo3d-o12-v0) | 3 | 3 | 100.0% | 131.00 | 0 | 0 |
| [Dynamo3D-o3-v0](#dynamo3d-o3-v0) | 3 | 3 | 100.0% | 90.33 | 0 | 0 |
| [FrankaPickPlace3D-o1-v0](#frankapickplace3d-o1-v0) | 3 | 3 | 100.0% | 69.33 | 0 | 0 |
| [KinematicCylinderShelf3D-o1-v0](#kinematiccylindershelf3d-o1-v0) | 3 | 3 | 100.0% | 39.33 | 0 | 0 |
| [KinematicCylinderShelf3D-o2-v0](#kinematiccylindershelf3d-o2-v0) | 3 | 3 | 100.0% | 80.67 | 0 | 0 |
| [KinematicCylinderShelf3D-o3-v0](#kinematiccylindershelf3d-o3-v0) | 3 | 3 | 100.0% | 119.33 | 0 | 0 |
| [KinematicShelf3D-o1-v0](#kinematicshelf3d-o1-v0) | 3 | 3 | 100.0% | 22.00 | 0 | 0 |
| [KinematicShelf3D-o10-v0](#kinematicshelf3d-o10-v0) | 3 | 3 | 100.0% | 239.33 | 0 | 0 |
| [KinematicShelf3D-o2-v0](#kinematicshelf3d-o2-v0) | 3 | 3 | 100.0% | 47.00 | 0 | 0 |
| [KinematicShelf3D-o3-v0](#kinematicshelf3d-o3-v0) | 3 | 3 | 100.0% | 71.33 | 0 | 0 |
| [KinematicShelf3D-o5-v0](#kinematicshelf3d-o5-v0) | 3 | 3 | 100.0% | 118.67 | 0 | 0 |
| [LimbRepositioning3D-bed-left-arm-v0](#limbrepositioning3d-bed-left-arm-v0) | 3 | 3 | 100.0% | 301.00 | 0 | 0 |
| [LimbRepositioning3D-bed-left-leg-v0](#limbrepositioning3d-bed-left-leg-v0) | 3 | 3 | 100.0% | 520.00 | 0 | 0 |
| [LimbRepositioning3D-bed-right-arm-v0](#limbrepositioning3d-bed-right-arm-v0) | 3 | 0 | 0.0% | 7000.00 | 0 | 0 |
| [LimbRepositioning3D-bed-right-leg-v0](#limbrepositioning3d-bed-right-leg-v0) | 3 | 3 | 100.0% | 503.33 | 0 | 0 |
| [LimbRepositioning3D-human-left-arm-v0](#limbrepositioning3d-human-left-arm-v0) | 3 | 3 | 100.0% | 240.33 | 0 | 0 |
| [LimbRepositioning3D-human-left-leg-v0](#limbrepositioning3d-human-left-leg-v0) | 3 | 1 | 33.3% | 4878.00 | 0 | 0 |
| [LimbRepositioning3D-human-right-arm-v0](#limbrepositioning3d-human-right-arm-v0) | 3 | 3 | 100.0% | 303.67 | 0 | 0 |
| [LimbRepositioning3D-human-right-leg-v0](#limbrepositioning3d-human-right-leg-v0) | 3 | 3 | 100.0% | 323.33 | 0 | 0 |
| [LimbRepositioning3D-isolated-left-arm-v0](#limbrepositioning3d-isolated-left-arm-v0) | 3 | 2 | 66.7% | 2601.67 | 0 | 0 |
| [LimbRepositioning3D-isolated-left-leg-v0](#limbrepositioning3d-isolated-left-leg-v0) | 3 | 3 | 100.0% | 1625.33 | 0 | 0 |
| [LimbRepositioning3D-isolated-right-arm-v0](#limbrepositioning3d-isolated-right-arm-v0) | 3 | 3 | 100.0% | 478.67 | 0 | 0 |
| [LimbRepositioning3D-isolated-right-leg-v0](#limbrepositioning3d-isolated-right-leg-v0) | 3 | 3 | 100.0% | 326.00 | 0 | 0 |
| [LimbRepositioning3D-wheelchair-left-arm-v0](#limbrepositioning3d-wheelchair-left-arm-v0) | 3 | 3 | 100.0% | 291.33 | 0 | 0 |
| [LimbRepositioning3D-wheelchair-left-leg-v0](#limbrepositioning3d-wheelchair-left-leg-v0) | 3 | 0 | 0.0% | 7000.00 | 0 | 0 |
| [LimbRepositioning3D-wheelchair-right-arm-v0](#limbrepositioning3d-wheelchair-right-arm-v0) | 3 | 3 | 100.0% | 491.67 | 0 | 0 |
| [LimbRepositioning3D-wheelchair-right-leg-v0](#limbrepositioning3d-wheelchair-right-leg-v0) | 3 | 3 | 100.0% | 923.67 | 0 | 0 |
| [Motion2D-p0-v0](#motion2d-p0-v0) | 3 | 3 | 100.0% | 52.00 | 0 | 0 |
| [Motion2D-p1-v0](#motion2d-p1-v0) | 3 | 3 | 100.0% | 57.00 | 0 | 0 |
| [Motion2D-p2-v0](#motion2d-p2-v0) | 3 | 3 | 100.0% | 62.00 | 0 | 0 |
| [Motion2D-p3-v0](#motion2d-p3-v0) | 3 | 3 | 100.0% | 62.67 | 0 | 0 |
| [Motion2D-p4-v0](#motion2d-p4-v0) | 3 | 3 | 100.0% | 67.00 | 0 | 0 |
| [Motion2D-p5-v0](#motion2d-p5-v0) | 3 | 3 | 100.0% | 72.00 | 0 | 0 |
| [Obstruction2D-o0-v0](#obstruction2d-o0-v0) | 3 | 3 | 100.0% | 32.33 | 0 | 0 |
| [Obstruction2D-o1-v0](#obstruction2d-o1-v0) | 3 | 3 | 100.0% | 65.67 | 0 | 0 |
| [Obstruction2D-o2-v0](#obstruction2d-o2-v0) | 3 | 3 | 100.0% | 78.67 | 0 | 0 |
| [Obstruction2D-o3-v0](#obstruction2d-o3-v0) | 3 | 3 | 100.0% | 83.67 | 0 | 0 |
| [Obstruction2D-o4-v0](#obstruction2d-o4-v0) | 3 | 3 | 100.0% | 86.00 | 0 | 0 |
| [Obstruction3D-o0-v0](#obstruction3d-o0-v0) | 3 | 3 | 100.0% | 16.00 | 0 | 0 |
| [Obstruction3D-o1-v0](#obstruction3d-o1-v0) | 3 | 3 | 100.0% | 26.33 | 0 | 0 |
| [Obstruction3D-o2-v0](#obstruction3d-o2-v0) | 3 | 3 | 100.0% | 43.00 | 0 | 0 |
| [Obstruction3D-o3-v0](#obstruction3d-o3-v0) | 3 | 3 | 100.0% | 46.33 | 0 | 0 |
| [Obstruction3D-o4-v0](#obstruction3d-o4-v0) | 3 | 3 | 100.0% | 57.00 | 0 | 0 |
| [Packing3D-p1-v0](#packing3d-p1-v0) | 3 | 3 | 100.0% | 11.00 | 0 | 0 |
| [Packing3D-p2-v0](#packing3d-p2-v0) | 3 | 3 | 100.0% | 19.33 | 0 | 0 |
| [Packing3D-p3-v0](#packing3d-p3-v0) | 3 | 3 | 100.0% | 27.00 | 0 | 0 |
| [PickPlace3D-o1-v0](#pickplace3d-o1-v0) | 3 | 3 | 100.0% | 221.00 | 0 | 0 |
| [PrplLab3D-o1-v0](#prpllab3d-o1-v0) | 3 | 3 | 100.0% | 15.00 | 0 | 0 |
| [PrplLab3D-o2-v0](#prpllab3d-o2-v0) | 3 | 3 | 100.0% | 34.67 | 0 | 0 |
| [PushPullHook2D-v0](#pushpullhook2d-v0) | 3 | 3 | 100.0% | 33.33 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_behind_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_behind_the_bowl-v0) | 3 | 3 | 100.0% | 226.67 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_in_front_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_in_front_of_the_bowl-v0) | 3 | 3 | 100.0% | 235.67 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_next_to_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_next_to_the_bowl-v0) | 3 | 3 | 100.0% | 234.00 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0) | 3 | 3 | 100.0% | 234.00 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_on_the_right_side_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_on_the_right_side_of_the_bowl-v0) | 3 | 3 | 100.0% | 223.00 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_and_the_can_next_to_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_and_the_can_next_to_the_bowl-v0) | 3 | 3 | 100.0% | 421.00 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0) | 3 | 3 | 100.0% | 487.67 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0) | 3 | 3 | 100.0% | 421.00 | 0 | 0 |
| [Rearrange3D-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0](#rearrange3d-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0) | 3 | 3 | 100.0% | 491.00 | 0 | 0 |
| [Rearrange3D-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0](#rearrange3d-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0) | 3 | 3 | 100.0% | 400.33 | 0 | 0 |
| [ScoopPour3D-o10-v0](#scooppour3d-o10-v0) | 3 | 3 | 100.0% | 443.00 | 0 | 0 |
| [ScoopPour3D-o100-v0](#scooppour3d-o100-v0) | 3 | 0 | 0.0% | 995.67 | 3 | 0 |
| [ScoopPour3D-o20-v0](#scooppour3d-o20-v0) | 3 | 2 | 66.7% | 2154.67 | 1 | 0 |
| [ScoopPour3D-o30-v0](#scooppour3d-o30-v0) | 3 | 2 | 66.7% | 1610.67 | 1 | 0 |
| [ScoopPour3D-o40-v0](#scooppour3d-o40-v0) | 3 | 0 | 0.0% | 1844.33 | 3 | 0 |
| [ScoopPour3D-o50-v0](#scooppour3d-o50-v0) | 3 | 0 | 0.0% | 1673.00 | 3 | 0 |
| [Shelf3D-o1-v0](#shelf3d-o1-v0) | 3 | 3 | 100.0% | 148.00 | 0 | 0 |
| [Shelf3D-o2-v0](#shelf3d-o2-v0) | 3 | 3 | 100.0% | 251.33 | 0 | 0 |
| [Shelf3D-o3-v0](#shelf3d-o3-v0) | 3 | 3 | 100.0% | 357.00 | 0 | 0 |
| [Shelf3D-o4-v0](#shelf3d-o4-v0) | 3 | 3 | 100.0% | 467.33 | 0 | 0 |
| [Shelf3D-o6-v0](#shelf3d-o6-v0) | 3 | 3 | 100.0% | 677.00 | 0 | 0 |
| [Shelf3D-o8-v0](#shelf3d-o8-v0) | 3 | 3 | 100.0% | 887.67 | 0 | 0 |
| [SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0](#sortclutteredblocks3d-o12-sort_the_blocks_into_the_cupboard-v0) | 3 | 0 | 0.0% | 7000.00 | 0 | 0 |
| [SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bins-v0](#sortclutteredblocks3d-o20-sort_the_cluttered_blocks_into_bins-v0) | 3 | 3 | 100.0% | 4085.33 | 0 | 0 |
| [SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0](#sortclutteredblocks3d-o20-sort_the_cluttered_blocks_into_bowls-v0) | 3 | 0 | 0.0% | 7000.00 | 0 | 0 |
| [SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0](#sortclutteredblocks3d-o4-sort_the_cluttered_blocks_into_bins-v0) | 3 | 3 | 100.0% | 441.67 | 0 | 0 |
| [StickButton2D-b1-v0](#stickbutton2d-b1-v0) | 3 | 3 | 100.0% | 29.67 | 0 | 0 |
| [StickButton2D-b10-v0](#stickbutton2d-b10-v0) | 3 | 3 | 100.0% | 146.33 | 0 | 0 |
| [StickButton2D-b2-v0](#stickbutton2d-b2-v0) | 3 | 3 | 100.0% | 42.33 | 0 | 0 |
| [StickButton2D-b3-v0](#stickbutton2d-b3-v0) | 3 | 3 | 100.0% | 72.33 | 0 | 0 |
| [StickButton2D-b5-v0](#stickbutton2d-b5-v0) | 3 | 3 | 100.0% | 90.33 | 0 | 0 |
| [SweepIntoDrawer3D-o5-v0](#sweepintodrawer3d-o5-v0) | 3 | 3 | 100.0% | 564.00 | 0 | 0 |
| [SweepSimple3D-o1-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0](#sweepsimple3d-o1-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0) | 3 | 3 | 100.0% | 151.33 | 0 | 0 |
| [SweepSimple3D-o10-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0](#sweepsimple3d-o10-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0) | 3 | 3 | 100.0% | 2313.00 | 0 | 0 |
| [SweepSimple3D-o5-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0](#sweepsimple3d-o5-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0) | 3 | 3 | 100.0% | 478.67 | 0 | 0 |
| [SweepSimple3D-o50-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0](#sweepsimple3d-o50-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0) | 3 | 3 | 100.0% | 4812.33 | 0 | 0 |
| [SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0](#sweepsimple3d-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0) | 3 | 2 | 66.7% | 5041.00 | 1 | 0 |
| [SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0](#sweepsimple3d-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0) | 3 | 3 | 100.0% | 4876.33 | 0 | 0 |
| [Table3D-o1-v0](#table3d-o1-v0) | 3 | 3 | 100.0% | 6.00 | 0 | 0 |
| [Table3D-o2-v0](#table3d-o2-v0) | 3 | 3 | 100.0% | 6.00 | 0 | 0 |
| [Table3D-o3-v0](#table3d-o3-v0) | 3 | 3 | 100.0% | 6.00 | 0 | 0 |
| [Tossing3D-o1-v0](#tossing3d-o1-v0) | 3 | 3 | 100.0% | 369.67 | 0 | 0 |
| [Tossing3D-o2-v0](#tossing3d-o2-v0) | 3 | 3 | 100.0% | 719.33 | 0 | 0 |
| [Transport3D-o1-v0](#transport3d-o1-v0) | 3 | 3 | 100.0% | 47.67 | 0 | 0 |
| [Transport3D-o2-v0](#transport3d-o2-v0) | 3 | 3 | 100.0% | 68.33 | 0 | 0 |
| [VegaMotion3D-v0](#vegamotion3d-v0) | 3 | 3 | 100.0% | 3.33 | 0 | 0 |
| [VegaPickPlace3D-v0](#vegapickplace3d-v0) | 3 | 3 | 100.0% | 26.00 | 0 | 0 |

## Tasks and spaces

### BalanceBeam3D-o3-v0

A 3D task where the robot must balance multiple objects onto a balance beam. Place three cubes onto a seesaw without tipping it past the balance threshold.

#### Observation space · `(86,)` · `float32`

- **large_block, seesaw_1, small_block_1, small_block_2** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### BaseMotion3D-v0

A simple 3D environment where the goal is to navigate to a target region.

#### Observation space · `(22,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target** — x, y, z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### ClutteredRetrieval2D-o1-v0

A 2D environment where the goal is to retrieve a target block and place it inside a target region. This variant has 1 obstruction.

#### Observation space · `(39,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_block, target_region, obstruction0** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredRetrieval2D-o10-v0

A 2D environment where the goal is to retrieve a target block and place it inside a target region. This variant has 10 obstructions.

#### Observation space · `(129,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_block, target_region, obstruction0, obstruction1, obstruction2, obstruction3, obstruction4, obstruction5, obstruction6, obstruction7, obstruction8, obstruction9** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredRetrieval2D-o25-v0

A 2D environment where the goal is to retrieve a target block and place it inside a target region. This variant has 25 obstructions.

#### Observation space · `(279,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_block, target_region, obstruction0, obstruction1, obstruction10, obstruction11, obstruction12, obstruction13, obstruction14, obstruction15, obstruction16, obstruction17, obstruction18, obstruction19, obstruction2, obstruction20, obstruction21, obstruction22, obstruction23, obstruction24, obstruction3, obstruction4, obstruction5, obstruction6, obstruction7, obstruction8, obstruction9** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredStorage2D-b1-v0

A 2D environment where the goal is to put all blocks inside a shelf. This variant has 1 block to store.

#### Observation space · `(38,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **shelf** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height, x1, y1, theta1, width1, height1, z_order1, color_r1, color_g1, color_b1
- **block0** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredStorage2D-b15-v0

A 2D environment where the goal is to put all blocks inside a shelf. This variant has 15 blocks (7 initially in the shelf, 8 initially outside).

#### Observation space · `(178,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **shelf** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height, x1, y1, theta1, width1, height1, z_order1, color_r1, color_g1, color_b1
- **block0, block1, block10, block11, block12, block13, block14, block2, block3, block4, block5, block6, block7, block8, block9** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredStorage2D-b3-v0

A 2D environment where the goal is to put all blocks inside a shelf. This variant has 3 blocks (1 initially in the shelf, 2 initially outside).

#### Observation space · `(58,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **shelf** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height, x1, y1, theta1, width1, height1, z_order1, color_r1, color_g1, color_b1
- **block0, block1, block2** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ClutteredStorage2D-b7-v0

A 2D environment where the goal is to put all blocks inside a shelf. This variant has 7 blocks (3 initially in the shelf, 4 initially outside).

#### Observation space · `(98,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **shelf** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height, x1, y1, theta1, width1, height1, z_order1, color_r1, color_g1, color_b1
- **block0, block1, block2, block3, block4, block5, block6** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### ConstrainedCupboard3D-o1-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place one rod onto an open shelf across three small cupboards with varying shelf heights.

#### Observation space · `(59,)` · `float32`

- **cuboid_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ConstrainedCupboard3D-o2-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place two rods onto open shelves across three small cupboards with varying shelf heights.

#### Observation space · `(75,)` · `float32`

- **cuboid_0, cuboid_1** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ConstrainedCupboard3D-o3-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place three rods onto open shelves across an intermediate six-cupboard fixture.

#### Observation space · `(112,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2, cupboard_3, cupboard_4, cupboard_5** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ConstrainedCupboard3D-o4-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place four rods onto open shelves across an intermediate six-cupboard fixture.

#### Observation space · `(128,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2, cupboard_3, cupboard_4, cupboard_5** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ConstrainedCupboard3D-o5-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place five rods onto open shelves across the wide eleven-cupboard fixture.

#### Observation space · `(179,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3, cuboid_4** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_10, cupboard_2, cupboard_3, cupboard_4, cupboard_5, cupboard_6, cupboard_7, cupboard_8, cupboard_9** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ConstrainedCupboard3D-o6-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place six rods onto open shelves across eleven small cupboards with varying shelf configurations.

#### Observation space · `(195,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3, cuboid_4, cuboid_5** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_10, cupboard_2, cupboard_3, cupboard_4, cupboard_5, cupboard_6, cupboard_7, cupboard_8, cupboard_9** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### DynObstruction2D-o0-v0

A 2D physics-based environment where the goal is to place a target block onto a target surface using a two-fingered robot with PyMunk physics simulation. The block must be completely on the surface. The target surface may be initially obstructed. This variant has no obstructions.

#### Observation space · `(53,)` · `float32`

- **target_surface** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height
- **target_block** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass
- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynObstruction2D-o1-v0

A 2D physics-based environment where the goal is to place a target block onto a target surface using a two-fingered robot with PyMunk physics simulation. The block must be completely on the surface. The target surface may be initially obstructed. This variant has 1 obstruction.

#### Observation space · `(68,)` · `float32`

- **target_surface** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height
- **target_block, obstruction0** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass
- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynObstruction2D-o2-v0

A 2D physics-based environment where the goal is to place a target block onto a target surface using a two-fingered robot with PyMunk physics simulation. The block must be completely on the surface. The target surface may be initially obstructed. This variant has 2 obstructions.

#### Observation space · `(83,)` · `float32`

- **target_surface** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height
- **target_block, obstruction0, obstruction1** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass
- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynObstruction2D-o3-v0

A 2D physics-based environment where the goal is to place a target block onto a target surface using a two-fingered robot with PyMunk physics simulation. The block must be completely on the surface. The target surface may be initially obstructed. This variant has 3 obstructions.

#### Observation space · `(98,)` · `float32`

- **target_surface** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height
- **target_block, obstruction0, obstruction1, obstruction2** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass
- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynPushPullHook2D-o0-v0

A 2D physics-based environment where the goal is for the target block to reach a middle wall (the goal surface). The target block is positioned in the upper region of the world, while the middle wall is located at the center. This variant has no obstructions.

#### Observation space · `(55,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **target_block** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.065 | 0.065 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynPushPullHook2D-o1-v0

A 2D physics-based environment where the goal is for the target block to reach a middle wall (the goal surface). The target block is positioned in the upper region of the world, while the middle wall is located at the center. This variant has 1 obstruction.

#### Observation space · `(70,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **target_block, obstruction0** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.065 | 0.065 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynPushPullHook2D-o5-v0

A 2D physics-based environment where the goal is for the target block to reach a middle wall (the goal surface). The target block is positioned in the upper region of the world, while the middle wall is located at the center. This variant has 5 obstructions.

#### Observation space · `(130,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **target_block, obstruction0, obstruction1, obstruction2, obstruction3, obstruction4** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, height, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.065 | 0.065 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.020 | 0.020 |

### DynPushT2D-t1-v0

A 2D physics-based environment where the goal is to push a T-shaped block to match a goal pose using a simple dot robot (kinematic circle) with PyMunk physics simulation. This variant has a T-shaped block to push to a goal pose.

#### Observation space · `(45,)` · `float64`

- **tblock, goal_tblock** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_horizontal, length_vertical, mass
- **robot** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, radius

#### Action space · `(2,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Delta x position for robot (positive is right) | -0.050 | 0.050 |
| 1 | dy | Delta y position for robot (positive is up) | -0.050 | 0.050 |

### DynScoopPour2D-o10-v0

A 2D physics-based environment where the goal is to move small objects from the left side of a middle wall to the right side. The middle wall is half the height of the world. This variant has 10 small objects (5 circles, 5 squares).

#### Observation space · `(180,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **small_circle0, small_circle1, small_circle2, small_circle3, small_circle4** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, radius, mass
- **small_square0, small_square1, small_square2, small_square3, small_square4** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, size, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.030 | 0.030 |
| 1 | dy | Change in robot y position (positive is up) | -0.030 | 0.030 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.098 | 0.098 |
| 3 | darm | Change in robot arm length (positive is out) | -0.080 | 0.080 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.015 | 0.015 |

**Unsolved seeds** 1

### DynScoopPour2D-o20-v0

A 2D physics-based environment where the goal is to move small objects from the left side of a middle wall to the right side. The middle wall is half the height of the world. This variant has 20 small objects (10 circles, 10 squares).

#### Observation space · `(320,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **small_circle0, small_circle1, small_circle2, small_circle3, small_circle4, small_circle5, small_circle6, small_circle7, small_circle8, small_circle9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, radius, mass
- **small_square0, small_square1, small_square2, small_square3, small_square4, small_square5, small_square6, small_square7, small_square8, small_square9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, size, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.030 | 0.030 |
| 1 | dy | Change in robot y position (positive is up) | -0.030 | 0.030 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.098 | 0.098 |
| 3 | darm | Change in robot arm length (positive is out) | -0.080 | 0.080 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.015 | 0.015 |

**Unsolved seeds** 1

### DynScoopPour2D-o30-v0

A 2D physics-based environment where the goal is to move small objects from the left side of a middle wall to the right side. The middle wall is half the height of the world. This variant has 30 small objects (15 circles, 15 squares).

#### Observation space · `(460,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **small_circle0, small_circle1, small_circle10, small_circle11, small_circle12, small_circle13, small_circle14, small_circle2, small_circle3, small_circle4, small_circle5, small_circle6, small_circle7, small_circle8, small_circle9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, radius, mass
- **small_square0, small_square1, small_square10, small_square11, small_square12, small_square13, small_square14, small_square2, small_square3, small_square4, small_square5, small_square6, small_square7, small_square8, small_square9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, size, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.030 | 0.030 |
| 1 | dy | Change in robot y position (positive is up) | -0.030 | 0.030 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.098 | 0.098 |
| 3 | darm | Change in robot arm length (positive is out) | -0.080 | 0.080 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.015 | 0.015 |

**Unsolved seeds** 1

### DynScoopPour2D-o50-v0

A 2D physics-based environment where the goal is to move small objects from the left side of a middle wall to the right side. The middle wall is half the height of the world. This variant has 50 small objects (25 circles, 25 squares).

#### Observation space · `(740,)` · `float32`

- **robot** — x, y, theta, vx_base, vy_base, omega_base, vx_arm, vy_arm, omega_arm, vx_gripper_l, vy_gripper_l, omega_gripper_l, vx_gripper_r, vy_gripper_r, omega_gripper_r, static, base_radius, arm_joint, arm_length, gripper_base_width, gripper_base_height, finger_gap, finger_height, finger_width
- **hook** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, width, length_side1, length_side2, mass
- **small_circle0, small_circle1, small_circle10, small_circle11, small_circle12, small_circle13, small_circle14, small_circle15, small_circle16, small_circle17, small_circle18, small_circle19, small_circle2, small_circle20, small_circle21, small_circle22, small_circle23, small_circle24, small_circle3, small_circle4, small_circle5, small_circle6, small_circle7, small_circle8, small_circle9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, radius, mass
- **small_square0, small_square1, small_square10, small_square11, small_square12, small_square13, small_square14, small_square15, small_square16, small_square17, small_square18, small_square19, small_square2, small_square20, small_square21, small_square22, small_square23, small_square24, small_square3, small_square4, small_square5, small_square6, small_square7, small_square8, small_square9** — x, y, theta, vx, vy, omega, static, held, color_r, color_g, color_b, z_order, size, mass

#### Action space · `(5,)` · `float64`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.030 | 0.030 |
| 1 | dy | Change in robot y position (positive is up) | -0.030 | 0.030 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.098 | 0.098 |
| 3 | darm | Change in robot arm length (positive is out) | -0.080 | 0.080 |
| 4 | dgripper | Change in gripper gap (positive is open) | -0.015 | 0.015 |

**Unsolved seeds** 1

### Dynamo3D-o1-v0

A 3D navigation-among-movable-objects task where the robot must reach a goal region on the floor while several chair obstacles are placed in the workspace. Navigate to a goal region on the floor while avoiding one chair obstacle.

#### Observation space · `(38,)` · `float32`

- **obstacle_chair** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Dynamo3D-o12-v0

A 3D navigation-among-movable-objects task where the robot must reach a goal region on the floor while several chair obstacles are placed in the workspace. Navigate to a goal region while avoiding twelve chair obstacles of varying styles.

#### Observation space · `(198,)` · `float32`

- **obstacle_chair_1, obstacle_chair_10, obstacle_chair_11, obstacle_chair_2, obstacle_chair_3, obstacle_chair_4, obstacle_chair_5, obstacle_chair_6, obstacle_chair_7, obstacle_chair_8, obstacle_chair_9** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Dynamo3D-o3-v0

A 3D navigation-among-movable-objects task where the robot must reach a goal region on the floor while several chair obstacles are placed in the workspace. Navigate to a goal region while avoiding three chair obstacles of varying styles.

#### Observation space · `(70,)` · `float32`

- **obstacle_chair_1, obstacle_chair_2, obstacle_chair_3** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### FrankaPickPlace3D-o1-v0

A 3D tabletop task where a desk-mounted Franka FR3 arm must pick up objects and place them at target locations on the desk. Pick up one cube from the desk and place it in the goal region on the desk.

#### Observation space · `(42,)` · `float32`

- **cube1** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **desk_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(8,)` · `float32`

Actions: arm joints (7), gripper pos (1)

### KinematicCylinderShelf3D-o1-v0

A 3D environment where the goal is to pick up tall cylinders from the ground and place them onto a shelf. The cylinders are tall enough that they must be grasped from the side rather than from the top. This variant has 1 cylinder to place on the shelf.

#### Observation space · `(38,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cylinder0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicCylinderShelf3D-o2-v0

A 3D environment where the goal is to pick up tall cylinders from the ground and place them onto a shelf. The cylinders are tall enough that they must be grasped from the side rather than from the top. This variant has 2 cylinders of different heights to place on the shelf.

#### Observation space · `(50,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cylinder0, cylinder1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicCylinderShelf3D-o3-v0

A 3D environment where the goal is to pick up tall cylinders from the ground and place them onto a shelf. The cylinders are tall enough that they must be grasped from the side rather than from the top. This variant has 3 cylinders of different heights to place on the shelf.

#### Observation space · `(62,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cylinder0, cylinder1, cylinder2** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicShelf3D-o1-v0

A 3D environment where the goal is to pick up objects from the ground and place them onto a shelf. This variant has 1 object to place on the shelf.

#### Observation space · `(38,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicShelf3D-o10-v0

A 3D environment where the goal is to pick up objects from the ground and place them onto a shelf. This variant has 10 objects to place on the shelf.

#### Observation space · `(146,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0, cube1, cube2, cube3, cube4, cube5, cube6, cube7, cube8, cube9** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicShelf3D-o2-v0

A 3D environment where the goal is to pick up objects from the ground and place them onto a shelf. This variant has 2 objects to place on the shelf.

#### Observation space · `(50,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0, cube1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicShelf3D-o3-v0

A 3D environment where the goal is to pick up objects from the ground and place them onto a shelf. This variant has 3 objects to place on the shelf.

#### Observation space · `(62,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0, cube1, cube2** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### KinematicShelf3D-o5-v0

A 3D environment where the goal is to pick up objects from the ground and place them onto a shelf. This variant has 5 objects to place on the shelf.

#### Observation space · `(86,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **shelf** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0, cube1, cube2, cube3, cube4** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### LimbRepositioning3D-bed-left-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left arm of a human lying on a hospital bed.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-bed-left-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left leg of a human lying on a hospital bed.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-bed-right-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right arm of a human lying on a hospital bed.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

**Unsolved seeds** 0, 1, 2

### LimbRepositioning3D-bed-right-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right leg of a human lying on a hospital bed.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-human-left-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left arm of a human torso with all four limbs attached.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-human-left-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left leg of a human torso with all four limbs attached.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

**Unsolved seeds** 1, 2

### LimbRepositioning3D-human-right-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right arm of a human torso with all four limbs attached.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-human-right-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right leg of a human torso with all four limbs attached.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-isolated-left-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left arm on its own in an empty world.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

**Unsolved seeds** 1

### LimbRepositioning3D-isolated-left-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left leg on its own in an empty world.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-isolated-right-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right arm on its own in an empty world.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-isolated-right-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right leg on its own in an empty world.

#### Observation space · `(35,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-wheelchair-left-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left arm of a human seated in a wheelchair.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-wheelchair-left-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the left leg of a human seated in a wheelchair.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

**Unsolved seeds** 0, 1, 2

### LimbRepositioning3D-wheelchair-right-arm-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right arm of a human seated in a wheelchair.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### LimbRepositioning3D-wheelchair-right-leg-v0

A 3D task where the robot must reposition a passive human limb, as an assistive robot would when helping someone move an arm or a leg. Reposition the right leg of a human seated in a wheelchair.

#### Observation space · `(42,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, joint_vel_7
- **limb** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_vel_1, joint_vel_2, joint_vel_3, joint_vel_4, joint_vel_5, joint_vel_6, goal_joint_1, goal_joint_2, goal_joint_3, goal_joint_4, goal_joint_5, goal_joint_6
- **fixture** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw

#### Action space · `(7,)` · `float32`

An action space for a torque-controlled 7 DOF robot arm.

Actions are torques on each arm joint, clipped to the environment's torque limits. The base does not move, so it is not part of the action.

| **Index** | **Description** |
| --- | --- |
| 0 | torque applied to robot joint 1 |
| 1 | torque applied to robot joint 2 |
| 2 | torque applied to robot joint 3 |
| 3 | torque applied to robot joint 4 |
| 4 | torque applied to robot joint 5 |
| 5 | torque applied to robot joint 6 |
| 6 | torque applied to robot joint 7 |

### Motion2D-p0-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has no narrow passages (open space).

#### Observation space · `(19,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Motion2D-p1-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has 1 narrow passage.

#### Observation space · `(39,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region, obstacle0, obstacle1** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Motion2D-p2-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has 2 narrow passages.

#### Observation space · `(59,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region, obstacle0, obstacle1, obstacle2, obstacle3** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Motion2D-p3-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has 3 narrow passages.

#### Observation space · `(79,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region, obstacle0, obstacle1, obstacle2, obstacle3, obstacle4, obstacle5** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Motion2D-p4-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has 4 narrow passages.

#### Observation space · `(99,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region, obstacle0, obstacle1, obstacle2, obstacle3, obstacle4, obstacle5, obstacle6, obstacle7** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Motion2D-p5-v0

A 2D environment where the goal is to reach a target region while avoiding static obstacles. This variant has 5 narrow passages.

#### Observation space · `(119,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_region, obstacle0, obstacle1, obstacle2, obstacle3, obstacle4, obstacle5, obstacle6, obstacle7, obstacle8, obstacle9** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction2D-o0-v0

A 2D environment where the goal is to place a target block onto a target surface. The block must be completely contained within the surface boundaries. This variant has no obstructions.

#### Observation space · `(29,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_surface, target_block** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction2D-o1-v0

A 2D environment where the goal is to place a target block onto a target surface. The block must be completely contained within the surface boundaries. This variant has 1 obstruction.

#### Observation space · `(39,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_surface, target_block, obstruction0** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction2D-o2-v0

A 2D environment where the goal is to place a target block onto a target surface. The block must be completely contained within the surface boundaries. This variant has 2 obstructions.

#### Observation space · `(49,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_surface, target_block, obstruction0, obstruction1** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction2D-o3-v0

A 2D environment where the goal is to place a target block onto a target surface. The block must be completely contained within the surface boundaries. This variant has 3 obstructions.

#### Observation space · `(59,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_surface, target_block, obstruction0, obstruction1, obstruction2** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction2D-o4-v0

A 2D environment where the goal is to place a target block onto a target surface. The block must be completely contained within the surface boundaries. This variant has 4 obstructions.

#### Observation space · `(69,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **target_surface, target_block, obstruction0, obstruction1, obstruction2, obstruction3** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Obstruction3D-o0-v0

A 3D obstruction clearance environment where the goal is to place a target block on a designated target region, which may be initially obstructed. This variant has no obstructions.

#### Observation space · `(43,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target_region, target_block** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Obstruction3D-o1-v0

A 3D obstruction clearance environment where the goal is to place a target block on a designated target region, which may be initially obstructed. This variant has 1 obstruction.

#### Observation space · `(55,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target_region, target_block, obstruction0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Obstruction3D-o2-v0

A 3D obstruction clearance environment where the goal is to place a target block on a designated target region, which may be initially obstructed. This variant has 2 obstructions.

#### Observation space · `(67,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target_region, target_block, obstruction0, obstruction1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Obstruction3D-o3-v0

A 3D obstruction clearance environment where the goal is to place a target block on a designated target region, which may be initially obstructed. This variant has 3 obstructions.

#### Observation space · `(79,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target_region, target_block, obstruction0, obstruction1, obstruction2** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Obstruction3D-o4-v0

A 3D obstruction clearance environment where the goal is to place a target block on a designated target region, which may be initially obstructed. This variant has 4 obstructions.

#### Observation space · `(91,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **target_region, target_block, obstruction0, obstruction1, obstruction2, obstruction3** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Packing3D-p1-v0

A 3D packing environment where the goal is to place a set of parts into a rack without collisions. This variant has 1 part to pack into the rack.

#### Observation space · `(43,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **rack** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z
- **part0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, triangle_type, side_a, side_b, depth

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Packing3D-p2-v0

A 3D packing environment where the goal is to place a set of parts into a rack without collisions. This variant has 2 parts to pack into the rack.

#### Observation space · `(55,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **rack, part0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z
- **part1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, triangle_type, side_a, side_b, depth

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Packing3D-p3-v0

A 3D packing environment where the goal is to place a set of parts into a rack without collisions. This variant has 3 parts to pack into the rack.

#### Observation space · `(67,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **rack, part0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z
- **part1, part2** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, triangle_type, side_a, side_b, depth

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### PickPlace3D-o1-v0

A 3D task where the robot must pick up objects from the ground and place them at target locations. Pick up one cube from the floor and place it in the goal region on the ground.

#### Observation space · `(38,)` · `float32`

- **cube1** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### PrplLab3D-o1-v0

A 3D environment loaded from the PRPL lab URDF. The robot picks cubes from the floor and places them on the countertop. This variant has 1 cube to place on the counter.

#### Observation space · `(38,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **prpl_lab** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### PrplLab3D-o2-v0

A 3D environment loaded from the PRPL lab URDF. The robot picks cubes from the floor and places them on the countertop. This variant has 2 cubes to place on the counter.

#### Observation space · `(50,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **prpl_lab** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw
- **cube0, cube1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### PushPullHook2D-v0

A 2D environment with a robot, a hook (L-shape), a movable button, and a target button. The goal is to move the movable button onto the target button. The robot has a movable circular base and a retractable arm with a rectangular vacuum end effector. Objects can be grasped and ungrasped when the end effector makes contact. This variant has one hook, one movable button, and one target button.

#### Observation space · `(38,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **hook** — x, y, theta, static, color_r, color_g, color_b, z_order, width, length_side1, length_side2
- **movable_button, target_button** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### Rearrange3D-o1-put_the_boxed_drink_behind_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink behind the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o1-put_the_boxed_drink_in_front_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink in front of the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o1-put_the_boxed_drink_next_to_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink next to the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink on the left side of the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o1-put_the_boxed_drink_on_the_right_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink on the right side of the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o2-put_the_boxed_drink_and_the_can_next_to_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place both the boxed drink and the can next to the bowl on the kitchen counter.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink in front of the bowl and the can behind it.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink on the left side of the bowl and the can on the right side.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the can in front of the bowl and the boxed drink behind it.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Rearrange3D-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the can on the left side of the bowl and the boxed drink on the right side.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ScoopPour3D-o10-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 10 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(275,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_2, cube_3, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### ScoopPour3D-o100-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 100 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(1715,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_50, cube_51, cube_52, cube_53, cube_54, cube_55, cube_56, cube_57, cube_58, cube_59, cube_6, cube_60, cube_61, cube_62, cube_63, cube_64, cube_65, cube_66, cube_67, cube_68, cube_69, cube_7, cube_70, cube_71, cube_72, cube_73, cube_74, cube_75, cube_76, cube_77, cube_78, cube_79, cube_8, cube_80, cube_81, cube_82, cube_83, cube_84, cube_85, cube_86, cube_87, cube_88, cube_89, cube_9, cube_90, cube_91, cube_92, cube_93, cube_94, cube_95, cube_96, cube_97, cube_98, cube_99, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2

**Scene timeout seeds** 0, 1, 2

### ScoopPour3D-o20-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 20 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(435,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_3, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 2

**Scene timeout seeds** 2

### ScoopPour3D-o30-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 30 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(595,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 1

**Scene timeout seeds** 1

### ScoopPour3D-o40-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 40 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(755,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2

**Scene timeout seeds** 0, 1, 2

### ScoopPour3D-o50-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 50 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(915,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2

**Scene timeout seeds** 0, 1, 2

### Shelf3D-o1-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up one cube from the floor and place it on a target spot on a single-cupboard shelf.

#### Observation space · `(45,)` · `float32`

- **cube1** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Shelf3D-o2-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up two cubes from the floor and place them onto a space-constrained cupboard shelf.

#### Observation space · `(61,)` · `float32`

- **cube1, cube2** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Shelf3D-o3-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up three cubes from the floor and place them onto a space-constrained cupboard shelf.

#### Observation space · `(77,)` · `float32`

- **cube1, cube2, cube3** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Shelf3D-o4-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up four cubes from the floor and place them onto a space-constrained cupboard shelf.

#### Observation space · `(93,)` · `float32`

- **cube1, cube2, cube3, cube4** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Shelf3D-o6-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up six cubes from the floor and place them onto a space-constrained cupboard shelf.

#### Observation space · `(125,)` · `float32`

- **cube1, cube2, cube3, cube4, cube5, cube6** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Shelf3D-o8-v0

A 3D task where the robot must pick up objects from the ground and place them onto a space-constrained shelf in a cupboard with three layers. Pick up eight cubes from the floor and place them onto a space-constrained cupboard shelf.

#### Observation space · `(157,)` · `float32`

- **cube1, cube2, cube3, cube4, cube5, cube6, cube7, cube8** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_1** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0

A 3D task where the robot must sort a pile of objects into different receptacles based on their color. The objects may be initially in contact with each other. Sort 9 cubes and 3 cuboids by color into the matching shelves of a single cupboard.

#### Observation space · `(221,)` · `float32`

- **blue_cube1, blue_cube2, blue_cube3, blue_cuboid1, green_cube1, green_cube2, green_cube3, green_cuboid1, red_cube1, red_cube2, red_cube3, red_cuboid1** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2

### SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bins-v0

A 3D task where the robot must sort a pile of objects into different receptacles based on their color. The objects may be initially in contact with each other. Sort 20 cubes by color into 4 colored bins on a table.

#### Observation space · `(413,)` · `float32`

- **bin_blue, bin_green, bin_red, bin_yellow, cube1, cube10, cube11, cube12, cube13, cube14, cube15, cube16, cube17, cube18, cube19, cube2, cube20, cube3, cube4, cube5, cube6, cube7, cube8, cube9** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper
- **table_1** — x, y, z, qw, qx, qy, qz

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SortClutteredBlocks3D-o20-sort_the_cluttered_blocks_into_bowls-v0

A 3D task where the robot must sort a pile of objects into different receptacles based on their color. The objects may be initially in contact with each other. Sort 20 cubes by color into 4 colored bowls on a table.

#### Observation space · `(413,)` · `float32`

- **bowl_blue, bowl_green, bowl_red, bowl_yellow, cube1, cube10, cube11, cube12, cube13, cube14, cube15, cube16, cube17, cube18, cube19, cube2, cube20, cube3, cube4, cube5, cube6, cube7, cube8, cube9** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper
- **table_1** — x, y, z, qw, qx, qy, qz

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2

### SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0

A 3D task where the robot must sort a pile of objects into different receptacles based on their color. The objects may be initially in contact with each other. Sort 4 cubes by color into 4 colored bins on a table.

#### Observation space · `(157,)` · `float32`

- **bin_blue, bin_green, bin_red, bin_yellow, cube1, cube2, cube3, cube4** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper
- **table_1** — x, y, z, qw, qx, qy, qz

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### StickButton2D-b1-v0

A 2D environment where the goal is to touch all buttons. This variant has 1 button to press.

#### Observation space · `(28,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **stick** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height
- **button0** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### StickButton2D-b10-v0

A 2D environment where the goal is to touch all buttons. This variant has 10 buttons to press.

#### Observation space · `(109,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **stick** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height
- **button0, button1, button2, button3, button4, button5, button6, button7, button8, button9** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### StickButton2D-b2-v0

A 2D environment where the goal is to touch all buttons. This variant has 2 buttons to press.

#### Observation space · `(37,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **stick** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height
- **button0, button1** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### StickButton2D-b3-v0

A 2D environment where the goal is to touch all buttons. This variant has 3 buttons to press.

#### Observation space · `(46,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **stick** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height
- **button0, button1, button2** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### StickButton2D-b5-v0

A 2D environment where the goal is to touch all buttons. This variant has 5 buttons to press.

#### Observation space · `(64,)` · `float32`

- **robot** — x, y, theta, base_radius, arm_joint, arm_length, vacuum, gripper_height, gripper_width
- **stick** — x, y, theta, static, color_r, color_g, color_b, z_order, width, height
- **button0, button1, button2, button3, button4** — x, y, theta, static, color_r, color_g, color_b, z_order, radius

#### Action space · `(5,)` · `float32`

| **Index** | **Feature** | **Description** | **Min** | **Max** |
| --- | --- | --- | --- | --- |
| 0 | dx | Change in robot x position (positive is right) | -0.050 | 0.050 |
| 1 | dy | Change in robot y position (positive is up) | -0.050 | 0.050 |
| 2 | dtheta | Change in robot angle in radians (positive is ccw) | -0.196 | 0.196 |
| 3 | darm | Change in robot arm length (positive is out) | -0.100 | 0.100 |
| 4 | vac | Directly sets the vacuum (0.0 is off, 1.0 is on) | 0.000 | 1.000 |

### SweepIntoDrawer3D-o5-v0

A 3D task where the robot must open a drawer and sweep a pile of objects into the drawer. Open a kitchen-island drawer and sweep five cubes into it.

#### Observation space · `(163,)` · `float32`

- **cube_0, cube_1, cube_2, cube_3, cube_4, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SweepSimple3D-o1-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep one cube to the left side of the kitchen island.

#### Observation space · `(99,)` · `float32`

- **cube_0, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SweepSimple3D-o10-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep ten cubes to the left side of the kitchen island.

#### Observation space · `(243,)` · `float32`

- **cube_0, cube_1, cube_2, cube_3, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SweepSimple3D-o5-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep five cubes to the left side of the kitchen island.

#### Observation space · `(163,)` · `float32`

- **cube_0, cube_1, cube_2, cube_3, cube_4, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SweepSimple3D-o50-sweep_the_blocks_to_the_left_side_of_the_kitchen_island-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep fifty cubes to the left side of the kitchen island.

#### Observation space · `(883,)` · `float32`

- **cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_6, cube_7, cube_8, cube_9, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_counter-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep fifty cubes to the right side of the kitchen counter.

#### Observation space · `(883,)` · `float32`

- **cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_6, cube_7, cube_8, cube_9, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0

**Scene timeout seeds** 0

### SweepSimple3D-o50-sweep_the_blocks_to_the_right_side_of_the_kitchen_island-v0

A 3D task where the robot must sweep objects that are spread out on the floor into different regions around fixtures in the room. Sweep fifty cubes to the right side of the kitchen island.

#### Observation space · `(883,)` · `float32`

- **cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_6, cube_7, cube_8, cube_9, wiper_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Table3D-o1-v0

A 3D environment where the goal is to pick up a cube from the table. The goal is reached once a cube is grasped and lifted more than 0.1m above the table surface. This variant has 1 cube on the table.

#### Observation space · `(43,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **table, cube0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Table3D-o2-v0

A 3D environment where the goal is to pick up a cube from the table. The goal is reached once a cube is grasped and lifted more than 0.1m above the table surface. This variant has 2 cubes on the table.

#### Observation space · `(55,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **table, cube0, cube1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Table3D-o3-v0

A 3D environment where the goal is to pick up a cube from the table. The goal is reached once a cube is grasped and lifted more than 0.1m above the table surface. This variant has 3 cubes on the table.

#### Observation space · `(67,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **table, cube0, cube1, cube2** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Tossing3D-o1-v0

A 3D task where an object that is initially on the floor must be transferred to the bin. Get one cube into the bin.

#### Observation space · `(70,)` · `float32`

- **bin_0, cube_0, cuboid_barrier** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Tossing3D-o2-v0

A 3D task where an object that is initially on the floor must be transferred to the bin. Get two cubes into the bin.

#### Observation space · `(86,)` · `float32`

- **bin_0, cube_0, cube_1, cuboid_barrier** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

### Transport3D-o1-v0

A 3D environment where the goal is to place all objects, including one or more solid cubes and a box, on a table. This variant has 1 cube and 1 box to transport onto the table.

#### Observation space · `(55,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **table, box0, cube0** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### Transport3D-o2-v0

A 3D environment where the goal is to place all objects, including one or more solid cubes and a box, on a table. This variant has 2 cubes and 1 box to transport onto the table.

#### Observation space · `(67,)` · `float32`

- **robot** — pos_base_x, pos_base_y, pos_base_rot, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, finger_state, grasp_active, grasp_tf_x, grasp_tf_y, grasp_tf_z, grasp_tf_qx, grasp_tf_qy, grasp_tf_qz, grasp_tf_qw
- **table, box0, cube0, cube1** — pose_x, pose_y, pose_z, pose_qx, pose_qy, pose_qz, pose_qw, grasp_active, object_type, half_extent_x, half_extent_y, half_extent_z

#### Action space · `(11,)` · `float32`

An action space for mobile manipulation with a 7 DOF robot that can open and close its gripper.

Actions are bounded relative base position, rotation, and joint positions, and open / close.

| **Index** | **Description** |
| --- | --- |
| 0 | delta base x |
| 1 | delta base y |
| 2 | delta base rotation |
| 3 | delta joint 1 |
| 4 | delta joint 2 |
| 5 | delta joint 3 |
| 6 | delta joint 4 |
| 7 | delta joint 5 |
| 8 | delta joint 6 |
| 9 | delta joint 7 |
| 10 | gripper open/close |

The gripper closes below −0.5 and opens above 0.5. Other values leave it unchanged.

### VegaMotion3D-v0

A 3D environment where the goal is to reach a target sphere.

#### Observation space · `(10,)` · `float32`

- **robot** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7
- **target** — x, y, z

#### Action space · `(7,)` · `float32`

An action space for an arm with 7 actuated joints.

Actions are bounded relative joint positions, in radians.

| **Index** | **Description** |
| --- | --- |
| 0 | delta joint 1 |
| 1 | delta joint 2 |
| 2 | delta joint 3 |
| 3 | delta joint 4 |
| 4 | delta joint 5 |
| 5 | delta joint 6 |
| 6 | delta joint 7 |

Deltas are clipped to the configured maximum magnitude and the resulting joint positions
are clipped to the robot's joint limits. A motion that would put the robot in
self-collision is rejected and the arm stays where it was.

### VegaPickPlace3D-v0

A 3D environment where a cube on a table must be moved onto a target surface.

#### Observation space · `(22,)` · `float32`

- **left_arm, right_arm** — joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, grasping
- **cube, target** — x, y, z

#### Action space · `(16,)` · `float32`

An action space for two arms with 7 actuated joints
each.

The first 14 entries are bounded relative joint positions, in radians.
The last two entries control each arm’s grasp. Positive values request a hold and other values request release. A grasp only succeeds while the arm's end effector
is close to the cube.

| **Index** | **Description** |
| --- | --- |
| 0 | delta left joint 1 |
| 1 | delta left joint 2 |
| 2 | delta left joint 3 |
| 3 | delta left joint 4 |
| 4 | delta left joint 5 |
| 5 | delta left joint 6 |
| 6 | delta left joint 7 |
| 7 | delta right joint 1 |
| 8 | delta right joint 2 |
| 9 | delta right joint 3 |
| 10 | delta right joint 4 |
| 11 | delta right joint 5 |
| 12 | delta right joint 6 |
| 13 | delta right joint 7 |
| 14 | left grasp command |
| 15 | right grasp command |

Joint deltas are clipped to the configured maximum magnitude and the resulting joint
positions are clipped to the robot's joint limits. A motion that would put an arm in
collision is rejected and that arm stays where it was.
