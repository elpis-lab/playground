# KinDER planner benchmark

**170 successes in 170 completed runs** · 17/17 planners checked

KinDER 0.2.5 · Seeds 0–9 · Step limit 1000 · Worker limit 4

Success requires KinDER termination. Average steps include timeouts. Errors are excluded from the run count and averages.

| Benchmark | Runs | Successes | Success rate | Average steps | Errors |
| --- | ---: | ---: | ---: | ---: | ---: |
| [BaseMotion3D-v0](#basemotion3d-v0) | 10 | 10 | 100.0% | 3.90 | 0 |
| [ClutteredRetrieval2D-o10-v0](#clutteredretrieval2d-o10-v0) | 10 | 10 | 100.0% | 55.30 | 0 |
| [ClutteredStorage2D-b7-v0](#clutteredstorage2d-b7-v0) | 10 | 10 | 100.0% | 305.40 | 0 |
| [DynObstruction2D-o2-v0](#dynobstruction2d-o2-v0) | 10 | 10 | 100.0% | 54.70 | 0 |
| [DynPushPullHook2D-o1-v0](#dynpushpullhook2d-o1-v0) | 10 | 10 | 100.0% | 73.00 | 0 |
| [KinematicShelf3D-o3-v0](#kinematicshelf3d-o3-v0) | 10 | 10 | 100.0% | 70.70 | 0 |
| [Motion2D-p3-v0](#motion2d-p3-v0) | 10 | 10 | 100.0% | 80.80 | 0 |
| [Obstruction2D-o2-v0](#obstruction2d-o2-v0) | 10 | 10 | 100.0% | 87.00 | 0 |
| [Obstruction3D-o2-v0](#obstruction3d-o2-v0) | 10 | 10 | 100.0% | 41.10 | 0 |
| [Packing3D-p2-v0](#packing3d-p2-v0) | 10 | 10 | 100.0% | 19.10 | 0 |
| [PrplLab3D-o2-v0](#prpllab3d-o2-v0) | 10 | 10 | 100.0% | 34.20 | 0 |
| [PushPullHook2D-v0](#pushpullhook2d-v0) | 10 | 10 | 100.0% | 35.60 | 0 |
| [StickButton2D-b3-v0](#stickbutton2d-b3-v0) | 10 | 10 | 100.0% | 66.60 | 0 |
| [Table3D-o2-v0](#table3d-o2-v0) | 10 | 10 | 100.0% | 6.00 | 0 |
| [Transport3D-o2-v0](#transport3d-o2-v0) | 10 | 10 | 100.0% | 68.10 | 0 |
| [VegaMotion3D-v0](#vegamotion3d-v0) | 10 | 10 | 100.0% | 2.50 | 0 |
| [VegaPickPlace3D-v0](#vegapickplace3d-v0) | 10 | 10 | 100.0% | 32.70 | 0 |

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
