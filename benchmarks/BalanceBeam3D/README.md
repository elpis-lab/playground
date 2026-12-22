# BalanceBeam3D controller

The `planner` controls the dynamic TidyBot to grasp the three cubes and release
the large cube over the pivot and the two smaller cubes at symmetric positions
along the beam. It reads robot joint/base positions and cube/beam poses from
the observation; it never accesses the evaluated simulator.

```bash
source .venv/bin/activate
kinder-bench --env kinder/BalanceBeam3D-o3-v0 --agent planner --render --episodes 1 --max-steps 1500 --fps 60
```

For headless simulation on an EGL-equipped machine, use:

```bash
DISPLAY=:0 MUJOCO_GL=egl PYOPENGL_PLATFORM=egl kinder-bench --env kinder/BalanceBeam3D-o3-v0 --agent planner --episodes 1 --max-steps 1500
```

The first run requires KinDER's MimicLabs scene assets. They have been installed
in this checkout's virtual environment using the official downloader.

## Controller and limits

Analytic inverse kinematics uses the standard TidyBot/Gen3 geometry. The
controller tracks bounded joint/base deltas with observation feedback and
waits for convergence before changing motion phases. Joint angles use the
shortest wrapped difference. Gripper closing/opening uses a timed dwell at an
already-reached pose, since contact can prevent exact joint convergence. It
opens the physical gripper, descends to a cube, closes, and lifts; failed lifts
trigger up to two retries using updated object poses. During transport, the
controller limits lateral base commands to 0.03 per step and watches for a
cube falling back to the floor. A motion that does not
converge within 300 steps stops with a recorded failure reason.
The policy assumes the standard beam yaw, cube sizes/masses, and obstacle-free
floor arrangement. It does not implement general collision-free arm planning.

The beam has a spring-loaded hinge. The policy releases from above the beam,
with the large cube over the pivot and equal small cubes at opposite offsets.
Its transport/release height is above the task's goal-region ceiling, so a
carried object cannot satisfy the final on-beam condition during transport.
It does not modify the simulator, rewards, or goal rules.

## Physical verification

KinDER's goal checks that cube centers are inside a broad region above the beam
and its tilt is within five degrees. It can report success before objects have
settled. The normal CLI stops on that first flag. Therefore the separate
validation harness continues the same episode through controller completion
and 100 additional settling steps, then checks the task predicate, beam angle,
cube velocities, and actual cube/beam contacts. Only that stronger check is
called `stable_success`.

```bash
python -m benchmarks.BalanceBeam3D.validate --seeds {0..10} --output benchmarks/BalanceBeam3D/results/planner/settled-validation.json
DISPLAY=:0 MUJOCO_GL=egl PYOPENGL_PLATFORM=egl python -m unittest benchmarks.BalanceBeam3D.test_planner -v
```

The validation harness may inspect simulator diagnostics; the agent does not.
Reports preserve first task-success timing separately from physical settling.
This is an experimental controller with a limited validation set, not a
guarantee of every scene or minimum action count.

## Measured results

The controller passed physical validation on seeds 0–10 with a 1,500-step
budget. Each cube had beam contact after release and 100 additional settling
steps. All cube speeds were below 0.01 m/s and final tilt stayed below 0.35°
in magnitude. The following examples include seed 2, where faster lateral
motion previously caused a dropped cube.

| Seed | First task-success step | Complete and settled step | Final beam tilt | Stable success |
| --- | ---: | ---: | ---: | --- |
| 0 | 683 | 825 | −0.151° | Yes |
| 1 | 604 | 746 | −0.045° | Yes |
| 2 | 622 | 764 | −0.271° | Yes |
| 10 | 653 | 795 | −0.313° | Yes |

The [physical report](results/planner/settled-validation.json) includes final
cube positions, velocities, contacts and controller status. The
[standard CLI report](results/planner/BalanceBeam3D-o3-v0.json) uses normal
first-termination evaluation on seeds 0–9, solving all ten in an average of
644.4 actions. Six regression tests cover action validity,
observation immutability, grasp recovery, contact-induced closing error,
bounded motion timeouts, and release height through independent forward
kinematics.

Reproduce the standard evaluation with:

```bash
kinder-bench --env kinder/BalanceBeam3D-o3-v0 --agent planner --episodes 10 --max-steps 1000 --workers 5 --save
```

The `results/planner/development/` report retains an earlier calibration run
whose exact joint convergence check stalled after gripper contact. It does not
describe the final controller. Existing random-agent reports are preserved.
