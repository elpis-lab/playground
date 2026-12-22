"""Top-down pick and place for KinDER's KinematicShelf3D task."""

from collections import deque
from dataclasses import dataclass

import numpy as np


# The TidyBot shoulder is 119.9 mm forward of the chassis center.
SHOULDER_X = 0.1199
SHELF_YAW = 1.07
PICK_YAW = -1.1


@dataclass(frozen=True)
class Posture:
    """Downward-facing Kinova arm with a known tool offset from the base.

    With joints 3 and 5 at -pi and 0, joint 6 can cancel the shoulder and
    elbow pitch. This leaves the tool vertical throughout interpolation.
    """

    shoulder: float
    elbow: float
    forward: float
    lateral: float

    def at(self, x, y, *, pickup=False):
        """Solve for base translation and joints at a desired tool center."""
        yaw = PICK_YAW if pickup else SHELF_YAW
        # Joint 1 turns opposite to base yaw. A half-turn at pickup preserves
        # the finger alignment with the book's narrow dimension at both ends.
        swivel = PICK_YAW - SHELF_YAW + np.pi if pickup else 0.0
        shoulder_to_tool = complex(self.forward - SHOULDER_X, self.lateral)
        offset = np.exp(1j * yaw) * (
            SHOULDER_X + np.exp(-1j * swivel) * shoulder_to_tool
        )
        wrist = self.shoulder - self.elbow - np.pi
        return np.array([
            x - offset.real, y - offset.imag, yaw,
            swivel, self.shoulder, -np.pi, self.elbow, 0.0, wrist, np.pi / 2 - SHELF_YAW,
        ])


# Fixed-height IK solutions for the v0 TidyBot-Kinova. Holding the elbow
# fixed, solve tool_z(shoulder) by bisection and read the x,y tool offsets
# from forward kinematics at zero base yaw and zero swivel.
# Pickup: tool z=0.082, with the closing fingertips just below the book top.
PICK = Posture(1.57781055, -1.35, 0.60734338, 0.00135598)
# Hover over the front edge, then lower the book onto the top board.
# Board top z=0.82645. Place the book bottom 0.0025 m above it, inside
# KinDER's 0.005 m support tolerance: tool z=0.082 + 0.82645 + 0.0025.
HOVER = Posture(0.26258303, -0.75, 0.49576017, 0.00134538)
PLACE = Posture(0.39368310, -0.75, 0.56741989, 0.00134606)


class Agent:
    """Servo to each pickup, shelf approach, release, and withdrawal in turn."""

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.waypoints = deque()

    def plan(self, state):
        def xy(obj):
            return state.get(obj, "pose_x"), state.get(obj, "pose_y")

        shelf_x, shelf_y = xy(state.get_object_from_name("shelf"))
        books = sorted(xy(obj) for obj in state if obj.name.startswith("cube"))
        # Fill the far row first so the arm can always withdraw toward the
        # front of the shelf. The 10 x 5 cm books fit five across each row.
        columns = min(len(books), 5)
        pitch = min(0.18, 0.46 / max(1, columns - 1))
        for i, (x, y) in enumerate(books):
            row, column = divmod(i, columns)
            slot_x = shelf_x + (column - (columns - 1) / 2) * pitch
            slot_y = shelf_y + (0.075 if len(books) > 5 and row == 0 else -0.08)
            hover = HOVER.at(slot_x, shelf_y - 0.18)
            self.waypoints.append((PICK.at(x, y, pickup=True), -1))
            self.waypoints.append((hover, 0))
            self.waypoints.append((PLACE.at(slot_x, slot_y), 1))
            if i + 1 < len(books):
                self.waypoints.append((hover, 0))

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        if not self.waypoints:
            self.plan(state)
        robot = state.get_object_from_name("robot")
        names = ["pos_base_x", "pos_base_y", "pos_base_rot"] + [
            f"joint_{i}" for i in range(1, 8)
        ]
        current = np.array([state.get(robot, key) for key in names])
        goal, grip = self.waypoints[0]
        delta = goal - current
        # Advance all axes together. Only actuate the gripper on arrival.
        steps = max(1, int(np.ceil(np.max(np.abs(delta) / self.action_space.high[:-1]))))
        action = np.zeros(11, dtype=self.action_space.dtype)
        action[:-1] = delta / steps
        if steps == 1:
            action[-1] = grip
            self.waypoints.popleft()
        return action
