# KinDER planner benchmark

**2020 successes in 2099 completed runs** · 7/17 planners checked

KinDER 0.2.5 · Seeds 0–299 · Step limit 1000 · Worker limit 30

Success requires KinDER termination. Average steps include timeouts. Errors are excluded from the run count and averages.

| Benchmark | Runs | Successes | Success rate | Average steps | Errors |
| --- | ---: | ---: | ---: | ---: | ---: |
| [BaseMotion3D-v0](#basemotion3d-v0) | 300 | 300 | 100.0% | 3.67 | 0 |
| [ClutteredRetrieval2D-o10-v0](#clutteredretrieval2d-o10-v0) | 300 | 300 | 100.0% | 59.28 | 0 |
| [ClutteredStorage2D-b7-v0](#clutteredstorage2d-b7-v0) | 300 | 298 | 99.3% | 285.14 | 0 |
| [DynObstruction2D-o2-v0](#dynobstruction2d-o2-v0) | 300 | 255 | 85.0% | 205.05 | 0 |
| [DynPushPullHook2D-o1-v0](#dynpushpullhook2d-o1-v0) | 300 | 268 | 89.3% | 175.59 | 0 |
| [KinematicShelf3D-o3-v0](#kinematicshelf3d-o3-v0) | 300 | 300 | 100.0% | 70.60 | 0 |
| [Motion2D-p3-v0](#motion2d-p3-v0) | 299 | 299 | 100.0% | 79.36 | 1 |

## Tasks and spaces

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

**Unsolved seeds** 26, 153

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

**Unsolved seeds** 10, 14, 28, 46, 48, 50, 51, 58, 69, 90, 112, 113, 114, 123, 125, 126, 140, 145, 148, 156, 157, 162, 164, 168, 171, 178, 179, 184, 195, 198, 217, 218, 221, 228, 232, 235, 237, 238, 242, 251, 261, 271, 280, 283, 288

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

**Unsolved seeds** 17, 19, 24, 30, 35, 54, 57, 58, 65, 92, 97, 100, 108, 113, 114, 124, 126, 150, 153, 160, 167, 180, 191, 192, 197, 207, 217, 221, 236, 285, 291, 295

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

#### Errors

- Seed 159 — RuntimeError No collision-free route through the observed passages
