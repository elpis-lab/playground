"""Carry upright drinks to the task's bowl-relative goal regions."""

import numpy as np


OFFSET = 0.107  # Leaves clearance for the bowl rim and both finger pads.


def pose(x, y, z):
    """TidyBot top-down inverse kinematics at constant horizontal reach."""
    reach = 0.74
    upper, lower = 0.42076, 0.31436
    dx, dz = reach - 0.1199, z + 0.287455 - 0.67961
    bend = np.arccos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = np.arctan2(dx, dz) - np.arctan2(
        lower * np.sin(bend), upper + lower * np.cos(bend)
    )
    return np.array([
        x - reach, y - 0.00135, 0, 0, shoulder, np.pi, -bend, 0,
        shoulder + bend - np.pi, np.pi / 2,
    ])


class Agent:
    """Choose an order, then lower and release each drink from its measured pose."""

    benchmark_env_id = (
        "kinder/Rearrange3D-o2-put_the_boxed_drink_on_the_left_and_the_can"
        "_on_the_right_side_of_the_bowl-v0"
    )

    def __init__(self, *, observation_space, action_space, seed, env_id=benchmark_env_id):
        self.observation_space = observation_space
        self.action_space = action_space
        # Offsets in the bowl frame. Either side works for "next to".
        if "_in_front_of_" in env_id:
            axis = np.array([1.0, 0.0])
        elif "_behind_" in env_id:
            axis = np.array([-1.0, 0.0])
        elif "_right_side_" in env_id and "-o1-" in env_id:
            axis = np.array([0.0, 1.0])
        else:
            axis = np.array([0.0, -1.0])
        self.carton_offset = axis * (-OFFSET if "-put_the_can_" in env_id else OFFSET)
        self.plan = self._plan()

    def _move(self, xy, z, grip, steps, speed=0.1, tolerance=0):
        goal = pose(*xy, z)
        for _ in range(steps):
            delta = goal - self.objects["robot"][:10]
            delta[2:] = (delta[2:] + np.pi) % (2 * np.pi) - np.pi
            if np.max(np.abs(delta)) < tolerance:
                break
            # Scale arm joints together to keep the fingers over the grasp.
            delta[3:] *= min(1.7, speed / max(1e-6, np.max(np.abs(delta[3:]))))
            yield np.r_[np.clip(delta, -speed, speed), grip]

    def _plan(self):
        high = 0.69
        yield from self._move([0.05, 0], high, 0, 110, tolerance=0.005)
        bowl = self.objects["bowl_0"][:2]
        if self.carton_offset[0] != 0 and bowl[0] < 0.285:
            # The bowl can start too close to the island edge to support
            # a drink behind it. Slide the bowl inward with closed fingers.
            x, y = bowl
            yield from self._move([x - 0.1, y], high, 1, 24, tolerance=.002)
            yield from self._move([x - 0.1, y], 0.508, 1, 42, speed=.05, tolerance=.002)
            yield from self._move([0.235, y], 0.508, 1, 42, speed=.005, tolerance=.002)
            yield from self._move([0.18, y], 0.508, 1, 15, speed=.01, tolerance=.002)
            yield from self._move([0.18, y], high, 1, 40, speed=.05, tolerance=.002)
            bowl = self.objects["bowl_0"][:2]
        order = [("boxed_drink_0", self.carton_offset)]
        if "can_0" in self.objects:
            order.append(("can_0", -self.carton_offset))
            # Avoid blocking the second grasp with the first placement.
            if np.linalg.norm(self.objects["can_0"][:2] - (bowl + self.carton_offset)) < 0.11:
                order.reverse()
        for name, offset in order:
            xy = self.objects[name][:2].copy()
            rest = self.objects[name][2]
            # The fingers extend about 43 mm below the pinch marker.
            z = rest + 0.042
            yield from self._move(xy, high, 0, 30, tolerance=0.001)
            yield from self._move(xy, z, 0, 36, speed=0.055, tolerance=0.001)
            yield from self._move(xy, z, 1, 12)
            yield from self._move(xy, high, 1, 47, speed=0.04, tolerance=0.003)
            target = self.objects["bowl_0"][:2] + offset
            # Correct for any horizontal shift in the grasp during the lift.
            target = target - self.objects[name][:2] + xy
            yield from self._move(target, high, 1, 50, speed=0.017, tolerance=0.002)
            # Watch the drink height to account for slip between the pads.
            for action in self._move(target, z, 1, 50, speed=0.036):
                if self.objects[name][2] - rest < 0.014:
                    break
                yield action
            yield from self._move(target, z + 0.012, 0, 10)
            yield from self._move(target, high, 0, 40, speed=0.055, tolerance=0.002)

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        self.objects = {obj.name: state[obj] for obj in state}
        action = next(self.plan, np.zeros(self.action_space.shape))
        return action.astype(self.action_space.dtype)
