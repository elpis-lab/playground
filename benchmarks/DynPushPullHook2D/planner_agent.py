"""Acquire the hook and clear a downward path to the divider through clutter."""

import numpy as np

from kinder.envs.dynamic2d.dyn_pushpullhook2d import DynPushPullHook2DEnvConfig


# Positions are complex numbers (x + iy), so multiplying by a unit vector
# rotates offsets from a body frame into the world frame.
_THICKNESS, _SHAFT, _SHORT = DynPushPullHook2DEnvConfig.hook_shape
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
        self.previous_target = None
        self.stationary_steps = 0
        self.aligned_rotation = False
        self.work_object = None
        self.cleared_obstructions = set()
        self.right_reach = False

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)

        def read(name, *features):
            obj = state.get_object_from_name(name)
            return np.array([state.get(obj, field) for field in features], dtype=float)

        robot = read("robot", "x", "y", "theta", "arm_joint", "finger_gap")
        x, y, angle, held = read("hook", "x", "y", "theta", "held")
        elbow = complex(x, y)
        if held:
            tx, ty = self._select_target(state)
            target = np.array([tx, ty])
            if (self.phase == "pull" and self.previous_target is not None
                    and np.linalg.norm(target - self.previous_target) < .002):
                self.stationary_steps += 1
            else:
                self.stationary_steps = 0
            self.previous_target = target
            if self.stationary_steps >= 60:
                # A pull can miss after the block slides along a wall or an
                # obstruction. Approach above its newly observed position.
                self.phase = "rotate_low"
                self.stationary_steps = 0
            goal = self._transport(robot, elbow, angle, tx)
        else:
            tip = elbow - complex(_SHAFT, _THICKNESS / 2) * _direction(angle)
            goal = self._grasp(robot, tip, angle)

        base, heading, length, gap = goal
        delta = np.array([base.real, base.imag, heading, length, gap]) - robot
        delta[2] = (delta[2] + np.pi) % (2 * np.pi) - np.pi
        if held:
            # Limit contact impulses while moving the long lever through clutter.
            delta[:2] = np.clip(delta[:2], -.02, .02)
            delta[2] = np.clip(delta[2], -.025, .025)
            delta[3] = np.clip(delta[3], -.04, .04)
            # Rotation and extension amplify motion at the end of the long
            # hook. Bound their combined effect, rather than each joint alone.
            turn = _direction(delta[2]) - 1
            elbow_motion = (
                complex(*delta[:2]) + (elbow - complex(*robot[:2])) * turn
                + delta[3] * _direction(robot[2] + delta[2])
            )
            tip_motion = elbow_motion - 1j * _SHORT * _direction(angle) * turn
            scale = max(1., abs(elbow_motion) / .02, abs(tip_motion) / .02)
            delta[:4] /= scale
        return np.clip(delta, self.action_space.low, self.action_space.high)

    def _select_target(self, state):
        # Pull the leftmost obstruction down before crossing its column with
        # the long shaft. Otherwise the shaft can drive a cluster into a wall.
        goal = state.get_object_from_name("target_block")
        target_angle = float(state.get(goal, "theta"))
        target_top = float(state.get(goal, "y")) + (
            abs(np.sin(target_angle)) * float(state.get(goal, "width"))
            + abs(np.cos(target_angle)) * float(state.get(goal, "height"))) / 2
        target_right = float(state.get(goal, "x")) + (
            abs(np.cos(target_angle)) * float(state.get(goal, "width"))
            + abs(np.sin(target_angle)) * float(state.get(goal, "height"))) / 2
        blocks = []
        for obj in state:
            if obj.name != "target_block" and not obj.name.startswith("obstruction"):
                continue
            x, y, theta, width, height = [
                float(state.get(obj, key))
                for key in ("x", "y", "theta", "width", "height")
            ]
            rx = (abs(np.cos(theta)) * width + abs(np.sin(theta)) * height) / 2
            ry = (abs(np.sin(theta)) * width + abs(np.cos(theta)) * height) / 2
            # Cleared obstacles need not be retrieved again after a later
            # contact moves them. Leave overhead objects above the pull route.
            if obj.name != "target_block" and y - ry <= 1.82:
                self.cleared_obstructions.add(obj.name)
            if obj.name == "target_block" or (
                obj.name not in self.cleared_obstructions and y - ry <= target_top + .18
                and x - rx <= target_right + .18
            ):
                blocks.append((x - rx, obj.name, x, y, y + ry, rx, ry))
        # Keep the hook's short arm left of every remaining block while lifting.
        # A larger lean provides the extra clearance needed near the left wall.
        self.lift_left = max(-.55, min(entry[0] for entry in blocks) - .65)
        self.lift_tilt = 2.02 if self.lift_left < .03 else 1.79
        active = next((entry for entry in blocks if entry[1] == self.work_object), None)
        if active is None:
            active = min(blocks)
            if self.work_object is not None:
                self.phase = "rotate_low"
                self.previous_target = None
                self.stationary_steps = 0
            self.work_object = active[1]
        # Keep the entire shaft outside the rotated block, not just its center
        # line. A left-wall lean needs more clearance over the block's height.
        self.pull_tilt = np.pi / 2
        self.pull_offset = active[5] + _THICKNESS + .04
        if active[2] - self.pull_offset < .2:
            self.pull_tilt += .22
            self.pull_offset += np.tan(.22) * (2 * active[6] + .18)
        if self.phase in {"grasp", "rotate_low"}:
            self.right_reach = False
            # Hold the approach height fixed during reaching: descending while
            # crossing the block can push it sideways through the boundary.
            self.lift_height = min(3.38, active[4] + .18)
        # An observed reach at the right base limit needs a rightward lean.
        # Its short arm slopes down, so raise the approach before pulling.
        if self.right_reach:
            self.pull_tilt -= .22
            if self.phase == "reach":
                self.lift_height = max(self.lift_height, min(3.38, active[4] + .32))
        return active[2:4]

    def _grasp(self, robot, tip, angle):
        x, y, heading, length, gap = robot
        if self.phase == "start":
            self.phase = "align"
            if tip.real < 0.73:
                # The base and fingers won't fit to the left of the handle.
                # Aim the corner of a closed finger just left of the tip.
                self.phase = "nudge"
                self.aligned_rotation = True
                # A nearly horizontal handle beside the wall needs translation,
                # not a long turning stroke that would tip its end upward.
                self.slide_handle = angle > -.15 and tip.real < .15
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
                base = complex(0.25, 0.26 if turning else max(0.26, height))
                return base, self.push_angle, 0.24, 0.12
            self.phase = "push_handle" if self.slide_handle else "straighten"

        if self.phase == "push_handle":
            if tip.real < .82:
                offset = _FINGER_CORNER * _direction(self.push_angle)
                height = np.clip(tip.imag - offset.imag - .015, .26, 1.45)
                return complex(x + .02, height), self.push_angle, .24, .12
            self.backoff = complex(x, max(.26, y - .35))
            self.phase = "backoff"
        if self.phase == "backoff":
            if abs(complex(x, y) - self.backoff) > .01:
                return self.backoff, self.push_angle, .24, .12
            self.phase = "align"
            self.aligned_rotation = tip.imag > 1.5

        if self.phase == "straighten":
            if heading > 0.1:
                # Move right in an arc, keeping the fingertip on the handle.
                offset = _FINGER_CORNER * _direction(heading - 0.065)
                height = np.clip(tip.imag - offset.imag - 0.04, 0.255, 1.47)
                return complex(0.365, height), 0.0, 0.24, 0.12
            self.phase = "align"

        # A high handle needs a slightly flatter approach to keep the base below
        # the divider. Limit the offset so the shaft stays within the open hand.
        minimum_angle = np.arcsin(np.clip((tip.imag - 1.465 - .03) / .44, -1., 1.))
        angle = max(angle, min(angle + .16, minimum_angle))
        base = complex(x, y)
        shaft = _direction(angle)
        grip = base + _direction(heading) * length
        error = (tip - grip) / shaft

        def approach(distance):
            # Offset the handle towards the finger that initiates a grasp.
            point = tip - complex(distance, 0.03) * shaft
            return complex(
                np.clip(point.real, 0.26, 3.24), np.clip(point.imag, 0.26, 1.465)
            )

        if self.phase == "align":
            stage = approach(0.44)
            if not self.aligned_rotation:
                # Turn in clear space before approaching the handle. Move to
                # the approach height first so an open finger cannot hit its end.
                park = complex(.26, .30)
                if abs(complex(x, y) - park) > .02:
                    return park, heading, .24, .32
                if abs((angle - heading + np.pi) % (2 * np.pi) - np.pi) > .03:
                    return park, angle, .24, .32
                self.aligned_rotation = True
            if abs(y - stage.imag) > .01:
                return complex(x, stage.imag), angle, .24, .32
            aligned = abs(error.imag) < 0.05 or abs(base - stage) < 0.01
            angle_error = (angle - heading + np.pi) % (2 * np.pi) - np.pi
            if not aligned or gap <= 0.18 or abs(angle_error) >= 0.07:
                return stage, angle, 0.24, 0.32
            self.phase = "grasp"
        return approach(0.30), angle, 0.24, 0.32 if error.real > 0.11 else 0.12

    def _transport(self, robot, elbow, angle, tx):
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
            # Turn below the blocks, then lift along the left side of the cluster.
            self.phase = "rotate_low"

        # If there is room left of the cluster, rotate near the floor and
        # lift beside it. Raising directly under it can launch the target.
        if self.phase == "rotate_low":
            # Complete the retreat before lifting through the next column.
            if angle < self.lift_tilt - .05 or y > 0.35 or abs(x - .44) > .02:
                return complex(0.44, 0.3), heading + self.lift_tilt - angle, 0.24, gap
            self.phase = "overhead"
        if self.phase == "overhead":
            left = self.lift_left
            if (elbow.imag < self.lift_height - .02 and y < 1.45) or abs(elbow.real - left) > 0.08:
                return move_hook(complex(left, self.lift_height), self.lift_tilt, 0.48)
            self.phase = "reach"

        pull_tilt = self.pull_tilt
        if self.phase == "reach":
            if (x >= 3.23 and abs(angle - pull_tilt) < .05
                    and elbow.real < tx - self.pull_offset - .025):
                self.right_reach = True
            # Keep the short arm high throughout the horizontal approach. A
            # diagonal descent can push a blocked target through a side wall.
            if elbow.real < tx - self.pull_offset - .025 or abs(angle - pull_tilt) > 0.05:
                return move_hook(complex(tx - self.pull_offset, self.lift_height), pull_tilt, 0.48)
            self.phase = "pull"
        return move_hook(complex(tx - self.pull_offset, 1.75), pull_tilt, 0.24)
