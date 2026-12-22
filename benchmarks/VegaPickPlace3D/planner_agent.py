"""Numerical inverse kinematics for VegaPickPlace3D with a tabletop handoff."""

from functools import lru_cache

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


@lru_cache(maxsize=1)
def robot_tree():
    # Keep the optional Vega backend out of imports for other benchmarks.
    from prpl_kinematics.loading import load_urdf
    from prpl_kinematics.utils import get_assets_path

    path = get_assets_path() / "urdf" / "vega" / "vega_1u_gripper.urdf"
    return load_urdf(str(path))


class Arm:
    """Plan one arm's trajectory with the torso and gripper joints at home."""

    def __init__(self, index, home, action_space):
        self.index = index
        self.home = np.asarray(home, dtype=float)
        self.q = self.home.copy()
        self.action_space = action_space
        self.indices = slice(index * 7, index * 7 + 7)

        chain = robot_tree().path_from_root(("L_ee", "R_ee")[index])
        # Three transforms to the shoulder, seven actuated joints, then
        # the fixed transforms from wrist to fingertip in Vega's URDF.
        self.shoulder = np.linalg.multi_dot([e.joint.origin.A for e in chain[:3]])
        self.tool = np.linalg.multi_dot([e.joint.origin.A for e in chain[10:]])
        joints = [e.joint for e in chain[3:10]]
        self.origins = [joint.origin.A for joint in joints]
        self.axes = np.array([joint.axis for joint in joints])
        self.bounds = np.array([(joint.lower, joint.upper) for joint in joints]).T

    def forward(self, q):
        """World transform of this arm's end effector."""
        transform = self.shoulder
        rotations = Rotation.from_rotvec(self.axes * q[:, None]).as_matrix()
        for origin, rotation in zip(self.origins, rotations):
            transform = transform @ origin
            transform[:3, :3] = transform[:3, :3] @ rotation
        return transform @ self.tool

    def solve(self, point, offset=(0, 0, 0)):
        """Place a point fixed in the tool frame at the desired world position."""
        def residual(q):
            tool = self.forward(q)
            error = tool[:3, 3] + tool[:3, :3] @ offset - point
            # A soft tilt constraint keeps the lower finger off the table.
            # Prefer small changes to the redundant arm joints.
            return np.r_[error, 0.08 * (tool[2, 0] + 0.56), 0.028 * (q - self.q)]

        return least_squares(residual, self.q, bounds=self.bounds, max_nfev=50).x

    def move(self, goal, holding=False, close_on_arrival=False):
        delta = goal - self.q
        limits = self.action_space.high[self.indices]
        count = max(1, int(np.ceil(np.max(np.abs(delta) / limits))))
        self.q = goal.copy()
        for step in range(count):
            action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
            action[self.indices] = delta / count
            action[14 + self.index] = close_on_arrival if step + 1 == count else holding
            yield action

    def transfer(self, cube, destination):
        """Approach, grasp within 10 cm, lift, carry and release near the table."""
        yield from self.move(self.solve(cube + [0, 0, 0.182]))
        grasp = self.solve(cube + [0, 0, 0.092])
        tool = self.forward(grasp)
        offset = tool[:3, :3].T @ (cube - tool[:3, 3])
        yield from self.move(grasp, close_on_arrival=True)

        # Track the cube center as the wrist rotates. Short Cartesian segments
        # keep the joint interpolation from sagging into the table.
        lift = self.solve(cube + [0, 0, 0.10], offset)
        yield from self.move(lift, holding=True, close_on_arrival=True)
        segments = int(np.ceil(np.linalg.norm(destination - cube) / 0.20))
        for point in np.linspace(cube, destination, segments + 1)[1:]:
            carry = self.solve(point + [0, 0, 0.112], offset)
            yield from self.move(carry, holding=True, close_on_arrival=True)
        lower = self.solve(destination + [0, 0, 0.058], offset)
        yield from self.move(lower, holding=True)


class Agent:
    """Use the near arm on each half of the table, staging at center if needed."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.actions = None

    def plan(self, state):
        arms = [
            Arm(i, state.arm_joint_positions(side), self.action_space)
            for i, side in enumerate(("left", "right"))
        ]
        cube = np.array(state.cube_position)
        target = np.array([*state.target_position[:2], cube[2]])
        pickup, delivery = arms[int(cube[1] < 0)], arms[int(target[1] < 0)]
        if pickup is not delivery:
            center = np.array([0.58, 0.0, cube[2]])
            yield from pickup.transfer(cube, center)
            yield from pickup.move(pickup.home)
            cube = center
        yield from delivery.transfer(cube, target)

    def act(self, observation, info):
        if self.actions is None:
            self.actions = self.plan(self.observation_space.devectorize(observation))
        return next(self.actions, np.zeros(self.action_space.shape, dtype=self.action_space.dtype))
