# KinDER planner benchmark

**24363 successes in 26816 completed runs** · 16 errors

33 planner families · 125 scheduled variants · 37500 scheduled runs · 89/125 rows finished

KinDER 0.2.5 · Seeds 0–299 · Step limit 7000 · Worker limit 30 · Scene timeout 600 s

Success requires KinDER termination. Average steps include timeouts. Errors are excluded from the run count and averages.

## Results by family

| Family | Registered variants | Solved on ≥1 seed | Solved on all seeds |
| --- | ---: | ---: | ---: |
| BalanceBeam3D | 1 | 1 | 0 |
| BaseMotion3D | 1 | 1 | 1 |
| ClutteredRetrieval2D | 3 | 3 | 2 |
| ClutteredStorage2D | 4 | 4 | 4 |
| ConstrainedCupboard3D | 6 | 6 | 1 |
| DynObstruction2D | 4 | 4 | 0 |
| DynPushPullHook2D | 3 | 3 | 0 |
| DynPushT2D | 1 | 1 | 0 |
| DynScoopPour2D | 4 | 4 | 0 |
| Dynamo3D | 3 | 3 | 3 |
| FrankaPickPlace3D | 1 | 1 | 1 |
| KinematicCylinderShelf3D | 3 | 3 | 2 |
| KinematicShelf3D | 5 | 5 | 3 |
| LimbRepositioning3D | 16 | 14 | 4 |
| Motion2D | 6 | 6 | 6 |
| Obstruction2D | 5 | 5 | 0 |
| Obstruction3D | 5 | 5 | 2 |
| Packing3D | 3 | 3 | 2 |
| PickPlace3D | 1 | 1 | 1 |
| PrplLab3D | 2 | 2 | 0 |
| PushPullHook2D | 1 | 1 | 1 |
| Rearrange3D | 10 | 10 | 1 |
| ScoopPour3D | 6 | 1 | 0 |
| Shelf3D | 6 | 0 | 0 |
| SortClutteredBlocks3D | 4 | 0 | 0 |
| StickButton2D | 5 | 0 | 0 |
| SweepIntoDrawer3D | 1 | 0 | 0 |
| SweepSimple3D | 6 | 0 | 0 |
| Table3D | 3 | 0 | 0 |
| Tossing3D | 2 | 0 | 0 |
| Transport3D | 2 | 0 | 0 |
| VegaMotion3D | 1 | 0 | 0 |
| VegaPickPlace3D | 1 | 0 | 0 |
| **Total** | **125** | **87** | **34** |

## Results by variant

| Benchmark | Runs | Successes | Success rate | Average steps | Scene timeouts | Errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [BalanceBeam3D-o3-v0](#balancebeam3d-o3-v0) | 300 | 299 | 99.7% | 661.18 | 0 | 0 |
| [BaseMotion3D-v0](#basemotion3d-v0) | 300 | 300 | 100.0% | 3.67 | 0 | 0 |
| [ClutteredRetrieval2D-o1-v0](#clutteredretrieval2d-o1-v0) | 300 | 300 | 100.0% | 30.36 | 0 | 0 |
| [ClutteredRetrieval2D-o10-v0](#clutteredretrieval2d-o10-v0) | 300 | 300 | 100.0% | 59.28 | 0 | 0 |
| [ClutteredRetrieval2D-o25-v0](#clutteredretrieval2d-o25-v0) | 300 | 286 | 95.3% | 224.17 | 14 | 0 |
| [ClutteredStorage2D-b1-v0](#clutteredstorage2d-b1-v0) | 300 | 300 | 100.0% | 50.47 | 0 | 0 |
| [ClutteredStorage2D-b15-v0](#clutteredstorage2d-b15-v0) | 300 | 300 | 100.0% | 514.95 | 0 | 0 |
| [ClutteredStorage2D-b3-v0](#clutteredstorage2d-b3-v0) | 300 | 300 | 100.0% | 144.95 | 0 | 0 |
| [ClutteredStorage2D-b7-v0](#clutteredstorage2d-b7-v0) | 300 | 300 | 100.0% | 280.74 | 0 | 0 |
| [ConstrainedCupboard3D-o1-v0](#constrainedcupboard3d-o1-v0) | 300 | 300 | 100.0% | 369.79 | 0 | 0 |
| [ConstrainedCupboard3D-o2-v0](#constrainedcupboard3d-o2-v0) | 300 | 297 | 99.0% | 377.04 | 0 | 0 |
| [ConstrainedCupboard3D-o3-v0](#constrainedcupboard3d-o3-v0) | 300 | 285 | 95.0% | 785.61 | 0 | 0 |
| [ConstrainedCupboard3D-o4-v0](#constrainedcupboard3d-o4-v0) | 300 | 276 | 92.0% | 1114.00 | 0 | 0 |
| [ConstrainedCupboard3D-o5-v0](#constrainedcupboard3d-o5-v0) | 300 | 262 | 87.3% | 1539.42 | 0 | 0 |
| [ConstrainedCupboard3D-o6-v0](#constrainedcupboard3d-o6-v0) | 300 | 248 | 82.7% | 1948.81 | 0 | 0 |
| [DynObstruction2D-o0-v0](#dynobstruction2d-o0-v0) | 300 | 268 | 89.3% | 803.50 | 0 | 0 |
| [DynObstruction2D-o1-v0](#dynobstruction2d-o1-v0) | 300 | 272 | 90.7% | 730.22 | 0 | 0 |
| [DynObstruction2D-o2-v0](#dynobstruction2d-o2-v0) | 300 | 260 | 86.7% | 991.47 | 0 | 0 |
| [DynObstruction2D-o3-v0](#dynobstruction2d-o3-v0) | 300 | 243 | 81.0% | 1402.62 | 0 | 0 |
| [DynPushPullHook2D-o0-v0](#dynpushpullhook2d-o0-v0) | 300 | 287 | 95.7% | 377.36 | 0 | 0 |
| [DynPushPullHook2D-o1-v0](#dynpushpullhook2d-o1-v0) | 300 | 271 | 90.3% | 747.75 | 0 | 0 |
| [DynPushPullHook2D-o5-v0](#dynpushpullhook2d-o5-v0) | 300 | 255 | 85.0% | 1151.60 | 0 | 0 |
| [DynPushT2D-t1-v0](#dynpusht2d-t1-v0) | 300 | 269 | 89.7% | 950.72 | 0 | 0 |
| [DynScoopPour2D-o10-v0](#dynscooppour2d-o10-v0) | 300 | 154 | 51.3% | 4068.84 | 0 | 0 |
| [DynScoopPour2D-o20-v0](#dynscooppour2d-o20-v0) | 300 | 155 | 51.7% | 4090.10 | 0 | 0 |
| [DynScoopPour2D-o30-v0](#dynscooppour2d-o30-v0) | 300 | 162 | 54.0% | 4062.05 | 0 | 0 |
| [DynScoopPour2D-o50-v0](#dynscooppour2d-o50-v0) | 300 | 163 | 54.3% | 4309.93 | 0 | 0 |
| [Dynamo3D-o1-v0](#dynamo3d-o1-v0) | 300 | 300 | 100.0% | 49.93 | 0 | 0 |
| [Dynamo3D-o12-v0](#dynamo3d-o12-v0) | 300 | 300 | 100.0% | 125.70 | 0 | 0 |
| [Dynamo3D-o3-v0](#dynamo3d-o3-v0) | 300 | 300 | 100.0% | 92.96 | 0 | 0 |
| [FrankaPickPlace3D-o1-v0](#frankapickplace3d-o1-v0) | 300 | 300 | 100.0% | 69.84 | 0 | 0 |
| [KinematicCylinderShelf3D-o1-v0](#kinematiccylindershelf3d-o1-v0) | 300 | 300 | 100.0% | 39.31 | 0 | 0 |
| [KinematicCylinderShelf3D-o2-v0](#kinematiccylindershelf3d-o2-v0) | 300 | 300 | 100.0% | 77.50 | 0 | 0 |
| [KinematicCylinderShelf3D-o3-v0](#kinematiccylindershelf3d-o3-v0) | 300 | 299 | 99.7% | 138.77 | 0 | 0 |
| [KinematicShelf3D-o1-v0](#kinematicshelf3d-o1-v0) | 300 | 300 | 100.0% | 22.30 | 0 | 0 |
| [KinematicShelf3D-o10-v0](#kinematicshelf3d-o10-v0) | 300 | 292 | 97.3% | 421.70 | 0 | 0 |
| [KinematicShelf3D-o2-v0](#kinematicshelf3d-o2-v0) | 300 | 300 | 100.0% | 46.55 | 0 | 0 |
| [KinematicShelf3D-o3-v0](#kinematicshelf3d-o3-v0) | 300 | 300 | 100.0% | 70.60 | 0 | 0 |
| [KinematicShelf3D-o5-v0](#kinematicshelf3d-o5-v0) | 300 | 299 | 99.7% | 141.91 | 0 | 0 |
| [LimbRepositioning3D-bed-left-arm-v0](#limbrepositioning3d-bed-left-arm-v0) | 300 | 300 | 100.0% | 279.75 | 0 | 0 |
| [LimbRepositioning3D-bed-left-leg-v0](#limbrepositioning3d-bed-left-leg-v0) | 300 | 300 | 100.0% | 517.24 | 0 | 0 |
| [LimbRepositioning3D-bed-right-arm-v0](#limbrepositioning3d-bed-right-arm-v0) | 300 | 0 | 0.0% | 7000.00 | 0 | 0 |
| [LimbRepositioning3D-bed-right-leg-v0](#limbrepositioning3d-bed-right-leg-v0) | 300 | 300 | 100.0% | 502.23 | 0 | 0 |
| [LimbRepositioning3D-human-left-arm-v0](#limbrepositioning3d-human-left-arm-v0) | 300 | 240 | 80.0% | 1685.41 | 0 | 0 |
| [LimbRepositioning3D-human-left-leg-v0](#limbrepositioning3d-human-left-leg-v0) | 300 | 42 | 14.0% | 6383.45 | 0 | 0 |
| [LimbRepositioning3D-human-right-arm-v0](#limbrepositioning3d-human-right-arm-v0) | 300 | 300 | 100.0% | 314.81 | 0 | 0 |
| [LimbRepositioning3D-human-right-leg-v0](#limbrepositioning3d-human-right-leg-v0) | 300 | 299 | 99.7% | 343.10 | 0 | 0 |
| [LimbRepositioning3D-isolated-left-arm-v0](#limbrepositioning3d-isolated-left-arm-v0) | 300 | 188 | 62.7% | 3521.73 | 0 | 0 |
| [LimbRepositioning3D-isolated-left-leg-v0](#limbrepositioning3d-isolated-left-leg-v0) | 300 | 294 | 98.0% | 1054.90 | 0 | 0 |
| [LimbRepositioning3D-isolated-right-arm-v0](#limbrepositioning3d-isolated-right-arm-v0) | 299 | 299 | 100.0% | 383.33 | 0 | 1 |
| [LimbRepositioning3D-isolated-right-leg-v0](#limbrepositioning3d-isolated-right-leg-v0) | 299 | 299 | 100.0% | 406.48 | 0 | 1 |
| [LimbRepositioning3D-wheelchair-left-arm-v0](#limbrepositioning3d-wheelchair-left-arm-v0) | 297 | 297 | 100.0% | 361.03 | 0 | 3 |
| [LimbRepositioning3D-wheelchair-left-leg-v0](#limbrepositioning3d-wheelchair-left-leg-v0) | 299 | 0 | 0.0% | 7000.00 | 0 | 1 |
| [LimbRepositioning3D-wheelchair-right-arm-v0](#limbrepositioning3d-wheelchair-right-arm-v0) | 298 | 298 | 100.0% | 515.39 | 0 | 2 |
| [LimbRepositioning3D-wheelchair-right-leg-v0](#limbrepositioning3d-wheelchair-right-leg-v0) | 299 | 299 | 100.0% | 968.03 | 0 | 1 |
| [Motion2D-p0-v0](#motion2d-p0-v0) | 300 | 300 | 100.0% | 48.20 | 0 | 0 |
| [Motion2D-p1-v0](#motion2d-p1-v0) | 300 | 300 | 100.0% | 59.59 | 0 | 0 |
| [Motion2D-p2-v0](#motion2d-p2-v0) | 300 | 300 | 100.0% | 69.17 | 0 | 0 |
| [Motion2D-p3-v0](#motion2d-p3-v0) | 300 | 300 | 100.0% | 79.49 | 0 | 0 |
| [Motion2D-p4-v0](#motion2d-p4-v0) | 300 | 300 | 100.0% | 93.55 | 0 | 0 |
| [Motion2D-p5-v0](#motion2d-p5-v0) | 300 | 300 | 100.0% | 109.49 | 0 | 0 |
| [Obstruction2D-o0-v0](#obstruction2d-o0-v0) | 300 | 299 | 99.7% | 53.66 | 0 | 0 |
| [Obstruction2D-o1-v0](#obstruction2d-o1-v0) | 300 | 297 | 99.0% | 99.58 | 1 | 0 |
| [Obstruction2D-o2-v0](#obstruction2d-o2-v0) | 300 | 298 | 99.3% | 70.73 | 2 | 0 |
| [Obstruction2D-o3-v0](#obstruction2d-o3-v0) | 300 | 296 | 98.7% | 105.59 | 4 | 0 |
| [Obstruction2D-o4-v0](#obstruction2d-o4-v0) | 300 | 296 | 98.7% | 171.47 | 1 | 0 |
| [Obstruction3D-o0-v0](#obstruction3d-o0-v0) | 300 | 300 | 100.0% | 15.89 | 0 | 0 |
| [Obstruction3D-o1-v0](#obstruction3d-o1-v0) | 300 | 300 | 100.0% | 26.16 | 0 | 0 |
| [Obstruction3D-o2-v0](#obstruction3d-o2-v0) | 299 | 299 | 100.0% | 38.16 | 0 | 1 |
| [Obstruction3D-o3-v0](#obstruction3d-o3-v0) | 299 | 295 | 98.7% | 143.81 | 0 | 1 |
| [Obstruction3D-o4-v0](#obstruction3d-o4-v0) | 298 | 281 | 94.3% | 457.66 | 0 | 2 |
| [Packing3D-p1-v0](#packing3d-p1-v0) | 300 | 300 | 100.0% | 11.00 | 0 | 0 |
| [Packing3D-p2-v0](#packing3d-p2-v0) | 299 | 299 | 100.0% | 19.21 | 0 | 1 |
| [Packing3D-p3-v0](#packing3d-p3-v0) | 300 | 300 | 100.0% | 27.56 | 0 | 0 |
| [PickPlace3D-o1-v0](#pickplace3d-o1-v0) | 300 | 300 | 100.0% | 220.78 | 0 | 0 |
| [PrplLab3D-o1-v0](#prpllab3d-o1-v0) | 299 | 299 | 100.0% | 15.28 | 0 | 1 |
| [PrplLab3D-o2-v0](#prpllab3d-o2-v0) | 299 | 299 | 100.0% | 34.02 | 0 | 1 |
| [PushPullHook2D-v0](#pushpullhook2d-v0) | 300 | 300 | 100.0% | 33.64 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_behind_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_behind_the_bowl-v0) | 300 | 273 | 91.0% | 841.33 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_in_front_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_in_front_of_the_bowl-v0) | 300 | 273 | 91.0% | 842.62 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_next_to_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_next_to_the_bowl-v0) | 300 | 273 | 91.0% | 847.89 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0) | 300 | 273 | 91.0% | 847.89 | 0 | 0 |
| [Rearrange3D-o1-put_the_boxed_drink_on_the_right_side_of_the_bowl-v0](#rearrange3d-o1-put_the_boxed_drink_on_the_right_side_of_the_bowl-v0) | 300 | 300 | 100.0% | 224.92 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_and_the_can_next_to_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_and_the_can_next_to_the_bowl-v0) | 300 | 274 | 91.3% | 997.39 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0) | 300 | 274 | 91.3% | 1053.39 | 0 | 0 |
| [Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0](#rearrange3d-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0) | 300 | 273 | 91.0% | 1018.05 | 0 | 0 |
| [Rearrange3D-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0](#rearrange3d-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0) | 300 | 273 | 91.0% | 1053.83 | 0 | 0 |
| [Rearrange3D-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0](#rearrange3d-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0) | 300 | 273 | 91.0% | 995.54 | 0 | 0 |
| [ScoopPour3D-o10-v0](#scooppour3d-o10-v0) | 300 | 289 | 96.3% | 733.38 | 0 | 0 |
| [ScoopPour3D-o100-v0](#scooppour3d-o100-v0) | 132 | 0 | 0.0% | 1810.84 | 132 | 0 |

## Tasks and spaces

### BalanceBeam3D-o3-v0

A 3D task where the robot must balance multiple objects onto a balance beam. Place three cubes onto a seesaw without tipping it past the balance threshold.

#### Observation space · `(86,)` · `float32`

- **large_block, seesaw_1, small_block_1, small_block_2** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 227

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

**Unsolved seeds** 47, 75, 79, 93, 131, 172, 181, 187, 195, 214, 246, 248, 261, 273

**Scene timeout seeds** 47, 75, 79, 93, 131, 172, 181, 187, 195, 214, 246, 248, 261, 273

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

**Unsolved seeds** 86, 160, 201

### ConstrainedCupboard3D-o3-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place three rods onto open shelves across an intermediate six-cupboard fixture.

#### Observation space · `(112,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2, cupboard_3, cupboard_4, cupboard_5** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 7, 13, 34, 53, 62, 87, 92, 96, 97, 158, 163, 197, 213, 255, 256

### ConstrainedCupboard3D-o4-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place four rods onto open shelves across an intermediate six-cupboard fixture.

#### Observation space · `(128,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_2, cupboard_3, cupboard_4, cupboard_5** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 7, 14, 34, 39, 44, 62, 81, 87, 92, 96, 97, 102, 136, 142, 158, 213, 228, 241, 250, 252, 255, 256, 272, 297

### ConstrainedCupboard3D-o5-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place five rods onto open shelves across the wide eleven-cupboard fixture.

#### Observation space · `(179,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3, cuboid_4** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_10, cupboard_2, cupboard_3, cupboard_4, cupboard_5, cupboard_6, cupboard_7, cupboard_8, cupboard_9** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 4, 43, 51, 56, 59, 62, 67, 79, 86, 87, 96, 97, 106, 109, 110, 135, 136, 145, 157, 164, 167, 168, 177, 183, 186, 205, 210, 217, 220, 224, 226, 246, 261, 264, 271, 277, 278, 290

### ConstrainedCupboard3D-o6-v0

A 3D task where the robot is supposed to fit multiple long rods into constrained spaces in a cupboard. The cupboard has varying numbers and sizes of rows and columns. Place six rods onto open shelves across eleven small cupboards with varying shelf configurations.

#### Observation space · `(195,)` · `float32`

- **cuboid_0, cuboid_1, cuboid_2, cuboid_3, cuboid_4, cuboid_5** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **cupboard_0, cupboard_1, cupboard_10, cupboard_2, cupboard_3, cupboard_4, cupboard_5, cupboard_6, cupboard_7, cupboard_8, cupboard_9** — x, y, z, qw, qx, qy, qz
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 4, 7, 23, 25, 29, 34, 43, 51, 55, 56, 59, 62, 67, 70, 79, 86, 87, 96, 97, 103, 106, 110, 127, 134, 135, 145, 153, 157, 174, 177, 183, 184, 193, 205, 210, 216, 217, 220, 224, 226, 227, 231, 236, 246, 261, 264, 271, 273, 277, 278, 284, 290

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

**Unsolved seeds** 7, 10, 17, 35, 50, 53, 54, 59, 64, 74, 75, 97, 112, 137, 151, 156, 157, 185, 196, 197, 219, 228, 229, 242, 249, 250, 269, 274, 279, 283, 296, 298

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

**Unsolved seeds** 7, 8, 35, 47, 50, 51, 74, 90, 92, 93, 97, 98, 99, 112, 116, 132, 136, 217, 219, 226, 240, 252, 255, 270, 272, 285, 298, 299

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

**Unsolved seeds** 10, 14, 28, 46, 48, 50, 51, 69, 90, 112, 113, 114, 123, 126, 140, 145, 148, 156, 157, 164, 168, 171, 178, 184, 195, 198, 217, 218, 221, 228, 232, 235, 237, 238, 242, 251, 261, 271, 283, 288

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

**Unsolved seeds** 7, 10, 13, 26, 31, 33, 36, 38, 45, 50, 57, 61, 71, 73, 74, 76, 80, 85, 88, 89, 90, 96, 101, 117, 120, 122, 125, 130, 139, 142, 144, 153, 157, 158, 167, 189, 192, 201, 202, 208, 213, 214, 215, 220, 223, 231, 234, 242, 247, 253, 254, 261, 264, 268, 276, 284, 290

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

**Unsolved seeds** 54, 58, 65, 92, 97, 113, 120, 150, 153, 197, 217, 236, 291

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

**Unsolved seeds** 19, 24, 30, 35, 54, 57, 58, 65, 92, 97, 100, 108, 113, 124, 126, 150, 153, 167, 180, 192, 197, 207, 217, 221, 236, 239, 285, 291, 295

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

**Unsolved seeds** 13, 17, 21, 28, 33, 39, 40, 54, 58, 65, 91, 92, 94, 97, 108, 109, 112, 131, 137, 139, 140, 144, 150, 153, 156, 159, 161, 167, 171, 175, 176, 190, 192, 197, 206, 217, 221, 261, 266, 275, 282, 286, 291, 296, 297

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

**Unsolved seeds** 14, 16, 20, 22, 44, 59, 68, 84, 96, 103, 112, 127, 132, 138, 154, 162, 165, 172, 174, 177, 198, 230, 248, 256, 264, 267, 276, 287, 288, 290, 294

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

**Unsolved seeds** 1, 6, 8, 9, 14, 20, 22, 24, 25, 26, 30, 34, 35, 36, 38, 41, 42, 44, 48, 49, 50, 54, 57, 59, 60, 61, 62, 63, 69, 70, 73, 74, 75, 76, 77, 78, 82, 86, 88, 90, 92, 93, 95, 99, 103, 105, 106, 107, 110, 111, 113, 115, 116, 117, 123, 124, 126, 127, 128, 129, 130, 132, 134, 135, 136, 137, 138, 143, 147, 148, 149, 150, 151, 153, 155, 158, 160, 162, 163, 165, 168, 169, 170, 176, 177, 181, 184, 185, 186, 188, 189, 190, 191, 196, 197, 198, 200, 202, 207, 208, 210, 211, 212, 213, 214, 215, 217, 218, 219, 220, 221, 222, 229, 230, 233, 237, 238, 239, 241, 243, 244, 246, 247, 248, 252, 255, 256, 257, 259, 262, 263, 265, 268, 271, 273, 276, 280, 281, 282, 284, 287, 288, 292, 295, 298, 299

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

**Unsolved seeds** 1, 3, 6, 8, 9, 14, 20, 22, 24, 25, 26, 30, 31, 34, 35, 36, 38, 41, 42, 44, 48, 49, 50, 54, 57, 60, 61, 63, 69, 70, 71, 73, 74, 75, 76, 77, 78, 82, 86, 88, 90, 92, 93, 95, 99, 103, 106, 107, 108, 110, 111, 113, 115, 116, 117, 124, 126, 127, 128, 129, 130, 132, 135, 136, 137, 138, 142, 143, 147, 148, 149, 150, 151, 152, 153, 155, 158, 160, 162, 163, 165, 168, 169, 170, 173, 176, 177, 181, 184, 185, 186, 188, 189, 190, 191, 197, 198, 202, 207, 208, 210, 211, 213, 214, 215, 217, 218, 219, 220, 221, 222, 230, 233, 237, 238, 239, 241, 243, 244, 246, 247, 248, 252, 253, 255, 256, 257, 259, 262, 263, 265, 268, 269, 272, 273, 276, 280, 281, 282, 284, 288, 292, 295, 298, 299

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

**Unsolved seeds** 1, 3, 6, 8, 9, 14, 20, 22, 24, 25, 26, 30, 34, 35, 36, 38, 41, 42, 44, 48, 49, 50, 54, 57, 60, 63, 69, 70, 71, 73, 74, 75, 76, 77, 78, 82, 86, 90, 92, 93, 95, 97, 99, 103, 106, 107, 108, 110, 111, 113, 115, 117, 124, 126, 127, 128, 130, 132, 133, 135, 136, 137, 138, 142, 143, 147, 148, 149, 150, 151, 152, 153, 155, 158, 160, 162, 165, 168, 169, 170, 173, 177, 181, 184, 186, 188, 189, 190, 191, 197, 198, 202, 207, 208, 210, 211, 213, 214, 215, 217, 218, 219, 220, 221, 222, 230, 233, 237, 238, 239, 243, 244, 246, 247, 248, 252, 253, 255, 256, 257, 259, 262, 263, 265, 268, 269, 272, 273, 276, 280, 281, 282, 284, 288, 292, 295, 298, 299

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

**Unsolved seeds** 1, 3, 6, 8, 9, 14, 20, 22, 24, 25, 26, 30, 34, 36, 38, 41, 42, 44, 49, 50, 53, 54, 57, 61, 63, 69, 70, 71, 73, 74, 75, 77, 78, 81, 86, 88, 90, 93, 95, 97, 99, 101, 106, 107, 110, 111, 113, 116, 117, 124, 127, 128, 130, 132, 133, 134, 136, 137, 138, 142, 143, 146, 147, 148, 149, 150, 151, 152, 153, 155, 158, 160, 162, 163, 165, 168, 169, 170, 177, 178, 181, 184, 185, 186, 188, 189, 190, 191, 196, 197, 198, 202, 207, 208, 211, 213, 214, 215, 217, 218, 219, 220, 221, 222, 230, 233, 237, 238, 239, 240, 243, 244, 247, 248, 252, 253, 255, 256, 257, 259, 262, 263, 265, 268, 269, 272, 273, 276, 280, 281, 282, 284, 288, 292, 295, 298, 299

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

**Unsolved seeds** 263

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

**Unsolved seeds** 80, 102, 112, 121, 142, 183, 254, 287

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

**Unsolved seeds** 183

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

**Unsolved seeds** 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299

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

**Unsolved seeds** 7, 17, 19, 20, 28, 31, 35, 42, 47, 56, 57, 62, 64, 66, 69, 73, 75, 89, 94, 97, 98, 99, 104, 106, 115, 116, 128, 134, 135, 137, 142, 146, 147, 149, 151, 152, 154, 155, 158, 161, 168, 171, 172, 174, 177, 182, 186, 187, 190, 193, 197, 207, 217, 226, 233, 244, 247, 265, 285, 295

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

**Unsolved seeds** 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 35, 36, 37, 38, 39, 42, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 58, 59, 60, 62, 63, 64, 65, 66, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 92, 93, 94, 95, 96, 97, 98, 100, 101, 103, 104, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 126, 127, 128, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 168, 169, 170, 171, 172, 173, 175, 176, 178, 179, 180, 181, 182, 183, 184, 186, 187, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 214, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 227, 228, 229, 231, 232, 233, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 251, 252, 253, 256, 257, 258, 259, 261, 262, 263, 264, 265, 266, 267, 268, 269, 272, 273, 274, 275, 277, 279, 280, 281, 282, 283, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 297, 298, 299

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

**Unsolved seeds** 265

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

**Unsolved seeds** 1, 3, 5, 7, 8, 13, 14, 17, 21, 25, 30, 31, 37, 38, 40, 44, 47, 48, 49, 53, 55, 56, 57, 62, 66, 67, 68, 69, 72, 73, 76, 77, 78, 80, 83, 86, 87, 92, 99, 106, 113, 114, 115, 118, 119, 122, 127, 131, 134, 135, 138, 141, 142, 143, 145, 146, 149, 152, 154, 159, 164, 166, 170, 172, 174, 178, 179, 180, 181, 182, 184, 186, 187, 195, 196, 203, 206, 207, 211, 213, 215, 216, 217, 218, 219, 221, 222, 226, 230, 232, 237, 244, 245, 247, 253, 254, 255, 258, 260, 261, 262, 264, 265, 266, 272, 274, 275, 276, 282, 286, 293, 294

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

**Unsolved seeds** 16, 156, 169, 181, 185, 188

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

#### Errors

- Seed 0 — Scene worker exited unexpectedly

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

#### Errors

- Seed 9 — Scene worker exited unexpectedly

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

#### Errors

- Seed 2 — Scene worker exited unexpectedly
- Seed 42 — Scene worker exited unexpectedly
- Seed 6 — Scene worker exited unexpectedly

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

**Unsolved seeds** 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299

#### Errors

- Seed 0 — Scene worker exited unexpectedly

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

#### Errors

- Seed 84 — Scene worker exited unexpectedly
- Seed 9 — Scene worker exited unexpectedly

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

#### Errors

- Seed 5 — Scene worker exited unexpectedly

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

**Unsolved seeds** 299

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

**Unsolved seeds** 29, 148, 299

**Scene timeout seeds** 29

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

**Unsolved seeds** 21, 48

**Scene timeout seeds** 21, 48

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

**Unsolved seeds** 21, 50, 180, 271

**Scene timeout seeds** 21, 50, 180, 271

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

**Unsolved seeds** 57, 183, 195, 283

**Scene timeout seeds** 195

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

#### Errors

- Seed 1 — Scene worker exited unexpectedly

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

**Unsolved seeds** 36, 90, 167, 233

#### Errors

- Seed 14 — Scene worker exited unexpectedly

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

**Unsolved seeds** 33, 36, 75, 85, 90, 103, 130, 131, 167, 176, 186, 190, 193, 224, 233, 265, 296

#### Errors

- Seed 17 — ValueError min() arg is an empty sequence
- Seed 93 — ValueError min() arg is an empty sequence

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

#### Errors

- Seed 6 — Scene worker exited unexpectedly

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

#### Errors

- Seed 2 — Scene worker exited unexpectedly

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

#### Errors

- Seed 1 — Scene worker exited unexpectedly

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

**Unsolved seeds** 27, 32, 36, 46, 49, 53, 55, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 235, 257, 273, 278, 279, 283

### Rearrange3D-o1-put_the_boxed_drink_in_front_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink in front of the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 53, 55, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 235, 257, 273, 278, 279, 283

### Rearrange3D-o1-put_the_boxed_drink_next_to_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink next to the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 53, 55, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 235, 257, 273, 278, 279, 283

### Rearrange3D-o1-put_the_boxed_drink_on_the_left_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink on the left side of the bowl on the kitchen counter.

#### Observation space · `(99,)` · `float32`

- **bowl_0, boxed_drink_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 53, 55, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 235, 257, 273, 278, 279, 283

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

**Unsolved seeds** 27, 32, 36, 46, 49, 51, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 214, 235, 268, 278, 279, 283

### Rearrange3D-o2-put_the_boxed_drink_in_front_of_and_the_can_behind_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink in front of the bowl and the can behind it.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 51, 53, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 214, 235, 268, 278, 279, 283

### Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can_on_the_right_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the boxed drink on the left side of the bowl and the can on the right side.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 51, 53, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 214, 235, 268, 278, 279, 283

### Rearrange3D-o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the can in front of the bowl and the boxed drink behind it.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 51, 53, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 214, 235, 268, 278, 279, 283

### Rearrange3D-o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl-v0

A 3D task where the robot must rearrange objects into different spatial arrangements with respect to other objects. Place the can on the left side of the bowl and the boxed drink on the right side.

#### Observation space · `(115,)` · `float32`

- **bowl_0, boxed_drink_0, can_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 27, 32, 36, 46, 49, 51, 53, 60, 88, 96, 101, 125, 138, 142, 146, 151, 152, 160, 167, 174, 180, 214, 235, 268, 278, 279, 283

### ScoopPour3D-o10-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 10 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(275,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_2, cube_3, cube_4, cube_5, cube_6, cube_7, cube_8, cube_9, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 55, 68, 81, 101, 103, 106, 152, 208, 236, 267, 295

### ScoopPour3D-o100-v0

A 3D task where the robot must transfer a pile of objects from one bin to another. Transfer 100 cubes from a source bin to a target bin on the kitchen island.

#### Observation space · `(1715,)` · `float32`

- **bin_green_0, bin_yellow_0, cube_0, cube_1, cube_10, cube_11, cube_12, cube_13, cube_14, cube_15, cube_16, cube_17, cube_18, cube_19, cube_2, cube_20, cube_21, cube_22, cube_23, cube_24, cube_25, cube_26, cube_27, cube_28, cube_29, cube_3, cube_30, cube_31, cube_32, cube_33, cube_34, cube_35, cube_36, cube_37, cube_38, cube_39, cube_4, cube_40, cube_41, cube_42, cube_43, cube_44, cube_45, cube_46, cube_47, cube_48, cube_49, cube_5, cube_50, cube_51, cube_52, cube_53, cube_54, cube_55, cube_56, cube_57, cube_58, cube_59, cube_6, cube_60, cube_61, cube_62, cube_63, cube_64, cube_65, cube_66, cube_67, cube_68, cube_69, cube_7, cube_70, cube_71, cube_72, cube_73, cube_74, cube_75, cube_76, cube_77, cube_78, cube_79, cube_8, cube_80, cube_81, cube_82, cube_83, cube_84, cube_85, cube_86, cube_87, cube_88, cube_89, cube_9, cube_90, cube_91, cube_92, cube_93, cube_94, cube_95, cube_96, cube_97, cube_98, cube_99, scoop_0** — x, y, z, qw, qx, qy, qz, vx, vy, vz, wx, wy, wz, bb_x, bb_y, bb_z
- **kitchen_cooking_area, kitchen_cooking_area_upper, kitchen_island, kitchen_left_corner, kitchen_left_side** — x, y, z, qw, qx, qy, qz
- **kitchen_cooking_area_drawer_s0c1, kitchen_cooking_area_drawer_s1c1, kitchen_island_drawer_s0c0, kitchen_island_drawer_s0c1, kitchen_island_drawer_s0c2, kitchen_island_drawer_s1c0, kitchen_island_drawer_s1c1, kitchen_island_drawer_s1c2, kitchen_left_side_drawer_s0c1, kitchen_left_side_drawer_s1c1** — pos
- **robot** — pos_base_x, pos_base_y, pos_base_rot, pos_arm_joint1, pos_arm_joint2, pos_arm_joint3, pos_arm_joint4, pos_arm_joint5, pos_arm_joint6, pos_arm_joint7, pos_gripper, vel_base_x, vel_base_y, vel_base_rot, vel_arm_joint1, vel_arm_joint2, vel_arm_joint3, vel_arm_joint4, vel_arm_joint5, vel_arm_joint6, vel_arm_joint7, vel_gripper

#### Action space · `(11,)` · `float32`

Actions: base pos and yaw (3), arm joints (7), gripper pos (1)

**Unsolved seeds** 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 134

**Scene timeout seeds** 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 134
