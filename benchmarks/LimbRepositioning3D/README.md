# LimbRepositioning3D wheelchair left arm

The robot starts attached to a passive human arm. Each action supplies seven
joint torques bounded by ±1 N·m. KinDER ends the episode when the sum of the
six absolute limb joint errors falls below 0.1 radians.

The planner reads robot positions and velocities from `observation[3:17]`,
limb positions and velocities from `observation[17:29]`, and the target
from `observation[29:35]`. It creates a separate PyBullet client and builds
the grasp constraint from the initial observed poses. On each step it uses
eight one-step predictions from the measured state, one at zero torque and
one per actuated joint at unit torque. Their differences estimate how the
joint accelerations respond to torque.

A damped feedback law sets the desired limb acceleration. A regularized
least-squares solve tracks that acceleration while discouraging excess robot
motion. The planner scales the torque vector to fit the action limits.

## Run and verify

Follow the [setup instructions](../../README.md#setup) for PyBullet's
IKFast dependency. Run from the repository root.

```bash
source .venv/bin/activate
kinder-bench --env kinder/LimbRepositioning3D-wheelchair-left-arm-v0 --agent planner --episodes 3 --max-steps 1000 --save
python -m unittest benchmarks.LimbRepositioning3D.test_planner
```

The [saved report](results/planner/LimbRepositioning3D-wheelchair-left-arm-v0.json)
records successes in 265, 320 and 289 actions on seeds 0, 1 and 2, respectively.
The integration test uses seed 7 and checks the actual joint error at termination.

This controller assumes the default wheelchair left-arm geometry, gravity and
muscle tone. Its local predictions use KinDER 0.2.5's internal weld and torque
methods on the private model. Other variants or changes to those methods may
require adaptation. The benchmark measures first arrival at the target and
does not require holding the pose.
