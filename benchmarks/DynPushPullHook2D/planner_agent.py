"""Feedback controller for DynPushPullHook2D, using the v0 hook geometry."""

import numpy as np

from kinder.envs.dynamic2d.dyn_pushpullhook2d import DynPushPullHook2DEnvConfig


# Positions are complex numbers (x + iy), so multiplying by a unit vector
# rotates offsets from a body frame into the world frame.
_THICKNESS, _SHAFT, _ = DynPushPullHook2DEnvConfig.hook_shape
_FINGER_CORNER = 0.44 - 0.09j  # retracted arm, closed gripper, outer right edge


def _direction(angle):
    return np.exp(1j * angle)


class Agent:
    """Line up with the handle, grasp it, and bring the block to the divider."""

    benchmark_env_id = "kinder/DynPushPullHook2D-o1-v0"

    def __init__(self, *, observation_space, action_space, seed: int):
        self.observation_space = observation_space
        self.action_space = action_space
        self.phase = "start"
        self.crowded = False
        self.previous_target = None
        self.stationary_steps = 0

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)

        def read(name, *features):
            obj = state.get_object_from_name(name)
            return np.array([state.get(obj, field) for field in features], dtype=float)

        robot = read("robot", "x", "y", "theta", "arm_joint", "finger_gap")
        x, y, angle, held = read("hook", "x", "y", "theta", "held")
        elbow = complex(x, y)
        if held:
            tx, ty, width = read("target_block", "x", "y", "width")
            target = np.array([tx, ty])
            if (self.phase in {"drag", "pull"} and self.previous_target is not None
                    and np.linalg.norm(target - self.previous_target) < .002):
                self.stationary_steps += 1
            else:
                self.stationary_steps = 0
            self.previous_target = target
            if self.stationary_steps >= 60:
                # A sweep can miss after the block slides along a wall or an
                # obstruction. Approach above its newly observed position.
                self.phase = "rotate"
                self.stationary_steps = 0
            goal = self._transport(robot, elbow, angle, tx, ty, width)
        else:
            if self.phase == "start":
                self.crowded = sum(
                    obj.name.startswith("obstruction") for obj in state
                ) > 1
            tip = elbow - complex(_SHAFT, _THICKNESS / 2) * _direction(angle)
            goal = self._grasp(robot, tip, angle)

        base, heading, length, gap = goal
        delta = np.array([base.real, base.imag, heading, length, gap]) - robot
        delta[2] = (delta[2] + np.pi) % (2 * np.pi) - np.pi
        if self.phase == "sweep" and self.crowded:
            # Slow the swing to limit impulses through clusters near the wall.
            delta[2] = min(0.04, delta[2])
        return np.clip(delta, self.action_space.low, self.action_space.high)

    def _grasp(self, robot, tip, angle):
        x, y, heading, length, gap = robot
        if self.phase == "start":
            self.phase = "align"
            if tip.real < 0.73:
                # The base and fingers won't fit to the left of the handle.
                # Aim the corner of a closed finger just left of the tip.
                self.phase = "nudge"
                cosine = (tip.real - 0.31) / abs(_FINGER_CORNER)
                if tip.real >= 0.16:
                    cosine = max(0.0, cosine)
                self.push_angle = np.arccos(np.clip(cosine, -1, 1)) - np.angle(
                    _FINGER_CORNER
                )

        if self.phase == "nudge":
            offset = _FINGER_CORNER * _direction(self.push_angle)
            height = tip.imag - offset.imag - 0.015
            turning = heading < self.push_angle - 0.026
            if turning or y < height - 0.008:
                # Leave space to rotate before moving up to make contact.
                base = complex(0.25, max(0.255, height - 0.13 * turning))
                return base, self.push_angle, 0.24, 0.12
            self.phase = "straighten"

        if self.phase == "straighten":
            if heading > 0.1:
                # Move right in an arc, keeping the fingertip on the handle.
                offset = _FINGER_CORNER * _direction(heading - 0.065)
                height = np.clip(tip.imag - offset.imag - 0.04, 0.255, 1.47)
                return complex(0.365, height), 0.0, 0.24, 0.12
            self.phase = "align"

        base = complex(x, y)
        shaft = _direction(angle)
        grip = base + _direction(heading) * length
        error = (tip - grip) / shaft

        def approach(distance):
            # Offset the handle towards the finger that initiates a grasp.
            point = tip - complex(distance, 0.03) * shaft
            return complex(max(0.25, point.real), min(1.465, point.imag))

        if self.phase == "align":
            stage = approach(0.50)
            aligned = abs(error.imag) < 0.05 or abs(base - stage) < 0.01
            if not aligned or gap <= 0.18 or abs(angle - heading) >= 0.07:
                return stage, angle, 0.24, 0.32
            self.phase = "grasp"
        return approach(0.30), angle, 0.24, 0.32 if error.real > 0.11 else 0.12

    def _transport(self, robot, elbow, angle, tx, ty, width):
        x, y, heading, length, gap = robot

        def move_hook(point, tilt, extension):
            # Invert the measured base-to-elbow transform at the new angle.
            # The gripper must stay closed. Keep the base clear of the walls.
            turn = tilt - angle
            offset = (elbow - complex(x, y)) * _direction(turn)
            offset += (extension - length) * _direction(heading + turn)
            base = point - offset
            base = complex(
                np.clip(base.real, 0.26, 3.24), np.clip(base.imag, 0.26, 1.47)
            )
            return base, heading + turn, extension, gap

        if self.phase == "grasp":
            # A leftward sweep needs room on the right for the extended arm.
            self.phase = "raise" if tx < 2.25 else "rotate"
            if self.crowded and tx >= 1.5:
                self.phase = "rotate_low"

        # If there is room left of the cluster, rotate near the floor and
        # lift beside it. Raising directly under it can launch the target.
        if self.phase == "rotate_low":
            if angle < 1.74 or y > 0.35:
                return complex(0.44, 0.3), heading + 1.79 - angle, 0.24, gap
            self.phase = "overhead"
        if self.phase == "overhead":
            left = max(0.03, tx - 1.1)
            if (elbow.imag < 3.36 and y < 1.45) or abs(elbow.real - left) > 0.08:
                return move_hook(complex(left, 3.38), 1.79, 0.48)
            self.phase = "reach"

        if self.phase == "raise":
            if angle < 1.53:
                return move_hook(complex(tx + 0.35, 3.41), 1.59, 0.48)
            self.phase = "sweep"
        if self.phase == "sweep":
            if elbow.real > 0.04 or elbow.imag > 2.45 or angle < 2.32:
                return move_hook(complex(max(0.02, tx - 0.89), 2.44), 2.33, 0.48)
            self.phase = "drag"
        if self.phase == "drag":
            return move_hook(complex(max(-0.06, tx - 0.45), 1.82), 2.33, 0.48)

        # Near the right wall, lift the short arm to clear the block before
        # moving over it. Track the block as it slides against the obstruction.
        tilt = np.pi / 2 + 0.22
        pull_tilt = tilt if tx < .5 else np.pi / 2
        height = min(3.36, ty + width * 0.71 + 0.19)
        left = max(0.03, tx - 0.62 - width * 0.7)
        if self.phase == "rotate":
            if angle < tilt - 0.03 or abs(elbow.real - left) > 0.11:
                return move_hook(complex(left, 2.79), tilt, 0.24)
            self.phase = "lift"
        if self.phase == "lift":
            if elbow.imag < height - 0.02 and y < 1.45:
                return move_hook(complex(left, height), tilt, 0.48)
            self.phase = "reach"
        if self.phase == "reach":
            if elbow.real < tx - 0.39 or abs(angle - pull_tilt) > 0.05:
                return move_hook(complex(tx - 0.365, height), pull_tilt, 0.48)
            self.phase = "pull"
        return move_hook(complex(tx - 0.365, 1.75), pull_tilt, 0.24)
