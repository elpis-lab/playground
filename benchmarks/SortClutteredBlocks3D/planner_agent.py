"""Top-down pick-and-place sorting for TidyBot."""

import numpy as np


# Each color gets an equal-sized consecutive group of numbered cubes.
COLORS = ("red", "green", "blue", "yellow")


def pose(x, y, z, angle, cupboard=False, tilt=0):
    """Solve for a pinch point and pad direction, with optional wrist tilt."""
    # Solve in the vertical plane of the arm with a constant horizontal
    # reach. The base faces +x at the cupboard and -x at the table.
    reach = 0.54 if cupboard else 0.74
    upper, lower = 0.42076, 0.31436
    dx, dz = reach - 0.1199, z + 0.287455 * np.cos(tilt) - 0.67961
    cosine = (dx**2 + dz**2 - upper**2 - lower**2) / (2 * upper * lower)
    bend = np.arccos(np.clip(cosine, -1, 1))
    shoulder = np.arctan2(dx, dz) - np.arctan2(
        lower * np.sin(bend), upper + lower * np.cos(bend)
    )
    if cupboard:
        return np.array([
            x - reach - 0.287455 * np.sin(tilt), y - 0.00135, 0, 0, shoulder,
            np.pi, -bend, 0, shoulder + bend - np.pi + tilt, np.pi / 2 + angle,
        ])
    return np.array([
        x + reach, y + 0.00135, np.pi, 0, shoulder, np.pi, -bend, 0,
        shoulder + bend - np.pi, np.pi / 2 + angle,
    ])


def select(cubes, bins, current, attempts=None, bowls=False):
    """Choose a cube and a grasp with clearance for the descending fingers."""
    best_score = -np.inf
    best = None
    for i, (x, y, z, w, a, b, c) in enumerate(cubes):
        offset = np.array([x, y, z]) - bins[i]
        if bowls:
            if np.all(np.abs(offset[:2]) < 0.05) and 0 < offset[2] < 0.2:
                continue
        elif np.all(np.abs(offset[:2]) < 0.030) and 0.015 < offset[2] < 0.090:
            continue
        # A reset can leave two cubes stacked. Grasp only the top cube
        # and stop the fingers above the one supporting it.
        neighbors = np.delete(cubes[:, :3], i, axis=0)
        above = neighbors[:, 2] > z + 0.012
        if np.any(np.linalg.norm(neighbors[above, :2] - [x, y], axis=1) < 0.021):
            continue
        others = neighbors[neighbors[:, 2] >= z - 0.012, :2]
        yaw = np.arctan2(2 * (w * c + a * b), 1 - 2 * (b * b + c * c))
        # A cube can rest on any face. Use its local y axis if x is vertical.
        if abs(2 * (a * c - w * b)) > 0.7:
            yaw = np.arctan2(1 - 2 * (a * a + c * c), 2 * (a * b - w * c))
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
                if attempts is not None:
                    score -= attempts[i] * 0.01
                if score > best_score:
                    best_score = score
                    best = i, angle, xy
    return best


class Agent:
    """Track the robot and choose grasps using observed object poses."""

    benchmark_env_id = "kinder/SortClutteredBlocks3D-o4-sort_the_cluttered_blocks_into_bins-v0"

    def __init__(self, *, observation_space, action_space, seed, env_id=benchmark_env_id):
        self.observation_space = observation_space
        self.action_space = action_space
        self.bowls = "bowls" in env_id
        self.cupboard = "cupboard" in env_id
        if self.cupboard:
            self.names = [f"{c}_cube{i}" for c in COLORS[:3] for i in (1, 2, 3)]
            self.names.extend(f"{c}_cuboid1" for c in COLORS[:3])
            self.plan = self._shelve()
        else:
            count = 20 if "-o20-" in env_id else 4
            self.names = [f"cube{i + 1}" for i in range(count)]
            self.colors = [color for color in COLORS for _ in range(count // 4)]
            self.plan = self._plan()

    def _move(self, x, y, z, angle, grip, steps, tolerance=0, speed=0.1, tilt=0):
        goal = pose(x, y, z, angle, self.cupboard, tilt)
        for _ in range(steps):
            delta = goal - self.joints
            delta[2:] = (delta[2:] + np.pi) % (2 * np.pi) - np.pi
            if np.max(np.abs(delta)) < tolerance:
                break
            # Scale arm joints together. Independently clipping them sweeps
            # the fingers sideways on descent and can displace a neighbor.
            delta[3:] *= min(1.7, speed / max(1e-6, np.max(np.abs(delta[3:]))))
            yield np.r_[np.clip(delta, -speed, speed), grip]

    def _shelve(self):
        sx, sy, sz = self.shelf
        # The three colors use consecutive shelves. Fill each from left
        # to right. The rods go into the top partitions after the cubes.
        for i in range(12):
            x, y, z, w, a, b, c = self.cubes[i]
            yaw = np.arctan2(2 * (w * c + a * b), 1 - 2 * (b * b + c * c))
            rod = i >= 9
            if rod:
                # Long axis is local y. Point either end at the shelf.
                yaw = yaw % np.pi - np.pi / 2
            else:
                yaw = (yaw + np.pi / 4) % (np.pi / 2) - np.pi / 4
            yield from self._move(x, y, 0.2, yaw, 0, 125, 0.004)
            z = self.cubes[i, 2] + 0.021
            yield from self._move(x, y, z, yaw, 0, 45, 0.002, 0.05)
            yield from self._move(x, y, z, yaw, 1, 22)
            yield from self._move(x, y, 0.2, yaw, 1, 40, 0.003, 0.05)
            if self.cubes[i, 2] < 0.1:
                continue
            surface = sz + 0.02 + (i // 3) * 0.12
            if rod:
                # The rods are longer than the shelf depth. Pitch them
                # diagonally, aiming the leading end at the back wall.
                col = sy + (i % 3 - 1) * 0.15
                tilt = 0.93
                yield from self._move(sx - 0.66, col, 0.53, 0, 1, 130, 0.006, 0.065)
                approach = sx - 0.49, col, surface + 0.345
                drop = sx - 0.12, col, surface + 0.325
            else:
                # Pitch the wrist outside each 10 cm high shelf, then
                # slide only the fingers and cube through the opening.
                col = sy + (i % 3 - 1) * 0.12
                tilt = 1.28
                approach = sx - 0.4, col, surface + 0.066
                drop = sx - 0.116, col, surface + 0.066
            yield from self._move(*approach, 0, 1, 140, 0.006, 0.09, tilt)
            yield from self._move(*drop, 0, 1, 50, 0.003, 0.02, tilt)
            yield from self._move(*drop, 0, 0, 20, tilt=tilt)
            yield from self._move(*approach, 0, 0, 45, 0.005, 0.04, tilt)

    def _plan(self):
        height = 0.575
        yield from self._move(0.14, 0, height, 0, 0.6, 105, 0.008)
        attempts = np.zeros(len(self.names))
        while True:
            choice = select(
                self.cubes, self.bins, self.joints[-1] - np.pi / 2, attempts, self.bowls
            )
            if choice is None:
                return
            i, angle, xy = choice
            attempts[i] += 1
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
            center = self.bins[i, :2]
            if self.bowls:
                # The bowl can slide while the goal stays fixed on the table.
                # Bias the drop toward the bowl but leave room for sliding.
                center = center + np.clip(self.bowl_xy[i] - center, -0.014, 0.014)
            elif len(self.names) > 4:
                # Four corners and a central fifth slot. Re-evaluate
                # occupancy after every release since earlier cubes move.
                slots = center + np.array([
                    [-0.017, -0.017], [0.017, 0.017],
                    [-0.017, 0.017], [0.017, -0.017], [0, 0],
                ])
                distances = np.linalg.norm(slots[:, None] - self.cubes[:, :2], axis=2)
                center = slots[distances.min(axis=1).argmax()]
            target = center - self.cubes[i, :2] + xy
            yield from self._move(*target, height, angle, 1, 18, 0.002, 0.028)
            yield from self._move(*target, height, angle, 1, 3)
            yield from self._move(*target, height, angle, 0, 10)

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        objects = {obj.name: state[obj] for obj in state}
        self.joints = objects["robot"][:10]
        self.cubes = np.array([objects[name][:7] for name in self.names])
        if self.cupboard:
            self.shelf = objects["cupboard_0"][:3]
        elif self.bowls:
            self.bowl_xy = np.array([objects[f"bowl_{c}"][:2] for c in self.colors])
            # Goal centers in world axes after the table's fixed 90° turn.
            self.bins = objects["table_1"][:3] + np.repeat([
                [-0.10, -0.15, 0.4], [-0.10, 0.15, 0.4],
                [0.10, 0.15, 0.4], [0.10, -0.15, 0.4],
            ], 5, axis=0)
        else:
            self.bins = np.array([objects[f"bin_{c}"][:3] for c in self.colors])
        action = next(self.plan, np.zeros(self.action_space.shape))
        return action.astype(self.action_space.dtype)
