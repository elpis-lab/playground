# LimbRepositioning3D

The planner accepts all 16 registered variants. The environment ID selects
the scene (isolated, human, wheelchair or bed), side and limb for a separate
PyBullet model. The default is the wheelchair left arm.

The robot starts attached to a passive human arm or leg. Each action supplies
seven joint torques bounded by ±1 N·m. KinDER ends the episode when the sum
of the six absolute joint errors, wrapped to the shortest angle, falls below
0.1 radians. It does not require holding the pose.

The planner reads robot positions and velocities from `observation[3:17]`,
limb positions and velocities from `observation[17:29]`, and the target
from `observation[29:35]`. It builds the grasp constraint from the initial
observed poses. On each step it uses eight one-step predictions from the
measured state, one at zero torque and one per actuated joint at unit
torque. If the robot starts an arm task with its elbow below the lower
joint limit, the planner uses negative unit probes to estimate the response
on the constrained side. Otherwise it uses positive unit probes.

A damped feedback law sets the desired limb acceleration. A regularized
least-squares solve tracks that acceleration while discouraging excess robot
motion. As the robot elbow straightens and loses leverage, the planner
increases the penalty on robot motion. It scales the torque vector to fit
the action limits.

## Run and verify

Follow the [setup instructions](../../README.md#setup) for PyBullet's
IKFast dependency. Run from the repository root.

```bash
source .venv/bin/activate
kinder-bench --env kinder/LimbRepositioning3D-wheelchair-left-arm-v0 --agent planner --episodes 3 --max-steps 1000 --save
kinder-bench --env kinder/LimbRepositioning3D-bed-right-leg-v0 --agent planner --episodes 3 --max-steps 1500
python -m unittest benchmarks.LimbRepositioning3D.test_planner
```

The [wheelchair left arm report](results/planner/LimbRepositioning3D-wheelchair-left-arm-v0.json)
records successes in 265, 320 and 289 actions on seeds 0, 1 and 2, respectively.
The integration test checks variant selection, valid torques, unchanged
observations and actual joint error at termination.

## Limitations

On seeds 0–2 with a 1,500-action limit, the planner reached the goal in
38 of 48 trials across 14 of 16 variants. It missed all three trials for
the wheelchair left leg and the bed right arm. In those trials the estimated
wrist position at the exact target lay beyond the robot's reach with the
initial grasp fixed.
The controller can also stall at robot joint limits on some initial poses.

Local predictions assume default gravity and muscle tone. They use KinDER
0.2.5's internal weld and torque methods on the private model.
