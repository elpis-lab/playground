"""Top-down pick-and-place sorting for the four-cube TidyBot task."""

import numpy as np


# The task assigns these colors to cube1 through cube4, in order.
COLORS = ("red", "green", "blue", "yellow")


def pose(x, y, z, angle):
    """Place the pinch marker above the table, with pads parallel to angle."""
    # Solve in the vertical plane of the arm with a constant horizontal
    # reach. The base faces -x and translates to supply all horizontal motion.
    reach = 0.74
    upper, lower = 0.42076, 0.31436
    dx, dz = reach - 0.1199, z + 0.287455 - 0.67961
    bend = np.arccos((dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower))
    shoulder = np.arctan2(dx, dz) - np.arctan2(
        lower * np.sin(bend), upper + lower * np.cos(bend)
    )
    return np.array([
        x + reach, y + 0.00135, np.pi, 0, shoulder, np.pi, -bend, 0,
        shoulder + bend - np.pi, np.pi / 2 + angle,
    ])


def select(cubes, bins, current):
    """Choose a cube and a grasp with clearance for the descending fingers."""
    best_score = -np.inf
    best = None
    for i, (x, y, z, w, a, b, c) in enumerate(cubes):
        offset = np.array([x, y, z]) - bins[i]
        if np.all(np.abs(offset[:2]) < 0.030) and 0.015 < offset[2] < 0.090:
            continue
        # A reset can leave two cubes stacked. Grasp only the top cube
        # and stop the fingers above the one supporting it.
        neighbors = np.delete(cubes[:, :3], i, axis=0)
        above = neighbors[:, 2] > z + 0.012
        if np.any(np.linalg.norm(neighbors[above, :2] - [x, y], axis=1) < 0.021):
            continue
        others = neighbors[neighbors[:, 2] >= z - 0.012, :2]
        yaw = np.arctan2(2 * (w * c + a * b), 1 - 2 * (b * b + c * c))
        for angle in (yaw, yaw + np.pi / 2):
            # Either finger can approach either side of the cube.
            angle = current + (angle - current + np.pi / 2) % np.pi - np.pi / 2
            edge = np.array([np.cos(angle), np.sin(angle)])
            closing = np.array([-edge[1], edge[0]])
            for shift in (0, 0.003, -0.003, 0.006, -0.006):
                xy = np.array([x, y]) + shift * edge
                offsets = others - xy
                # Expand the half-width of each pad (11 mm) and the outer
                # reach of a partially open finger (26 mm) by half a cube.
                dx = np.abs(offsets @ edge) - 0.021
                dy = np.abs(offsets @ closing) - 0.036
                clearance = np.maximum(dx, dy).min(initial=np.inf)
                # Beyond 8 mm, favor centered grasps and short wrist turns.
                score = min(clearance, 0.008) - abs(shift) * 0.6
                score -= abs(angle - current) * 0.002
                if score > best_score:
                    best_score = score
                    best = i, angle, xy
    return best


class Agent:
    """Replan from observed poses after every release or failed lift."""

    benchmark_env_id = "kinder/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.plan = self._plan()

    def _move(self, x, y, z, angle, grip, steps, tolerance=0, speed=0.1):
        goal = pose(x, y, z, angle)
        for _ in range(steps):
            delta = goal - self.joints
            delta[2:] = (delta[2:] + np.pi) % (2 * np.pi) - np.pi
            if np.max(np.abs(delta)) < tolerance:
                break
            # Scale arm joints together. Independently clipping them sweeps
            # the fingers sideways on descent and can displace a neighbor.
            delta[3:] *= min(1.7, speed / max(1e-6, np.max(np.abs(delta[3:]))))
            yield np.r_[np.clip(delta, -speed, speed), grip]

    def _plan(self):
        height = 0.575
        yield from self._move(0.14, 0, height, 0, 0.6, 105, 0.008)
        while True:
            choice = select(self.cubes, self.bins, self.joints[-1] - np.pi / 2)
            if choice is None:
                return
            i, angle, xy = choice
            yield from self._move(*xy, height, angle, 0.6, 85, 0.002)
            # The fingertips extend 43 mm below the marker at closure.
            z = max(0.443, self.cubes[i, 2] + 0.033)
            yield from self._move(*xy, z, angle, 0.6, 24, 0.002)
            yield from self._move(*xy, z, angle, 1, 12)
            yield from self._move(*xy, height, angle, 1, 20, 0.003, 0.06)
            if self.cubes[i, 2] < 0.48:
                yield from self._move(*xy, height, angle, 0, 10)
                continue

            # Account for off-center grasps using the cube's measured pose.
            target = self.bins[i, :2] - self.cubes[i, :2] + xy
            yield from self._move(*target, height, angle, 1, 18, 0.002, 0.028)
            yield from self._move(*target, height, angle, 1, 3)
            yield from self._move(*target, height, angle, 0, 10)

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        objects = {obj.name: state[obj] for obj in state}
        self.joints = objects["robot"][:10]
        self.cubes = np.array([objects[f"cube{i}"][:7] for i in range(1, 5)])
        self.bins = np.array([objects[f"bin_{color}"][:3] for color in COLORS])
        action = next(self.plan, np.zeros(self.action_space.shape))
        return action.astype(self.action_space.dtype)
