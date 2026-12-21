"""Approach the target from above and push it along the table."""

from math import cos, pi, sin, sqrt

import numpy as np


WORLD_WIDTH = 1 + sqrt(5)
BASE_RADIUS = 0.24
TRAVEL_HEIGHT = 1.1
GAP = 0.12
ROBOT_FEATURES = ("x", "y", "theta", "arm_joint", "finger_gap")


class Agent:
    """Use the closed fingers as a pusher, tracking the moving block."""

    benchmark_env_id = "kinder/DynObstruction2D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed: int):
        self.observation_space = observation_space
        self.action_space = action_space
        self.phase = "start"

    def _plan(self, x, width, goal):
        self.direction = np.sign(goal - x)
        rear_space = (x if self.direction > 0 else WORLD_WIDTH - x) - width / 2
        # When the base cannot fit behind the block, tilt the fingers back
        # towards the wall. Otherwise angle them slightly into the push.
        tilt, self.arm = (0.14, 0.34) if rear_space < BASE_RADIUS else (-0.1, 0.39)
        self.heading = -pi / 2 - self.direction * tilt

        # Project the wrist and the leading finger edge onto the table.
        # Leave 0.12 extra clearance while lowering the gripper.
        edge = (GAP / 2 + 0.03) * cos(tilt) - self.arm * sin(tilt)
        self.offset = width / 2 + (0.12 + edge)
        # Table height + tip clearance + arm extension + finger length.
        self.push_height = 0.12 + self.arm + 0.2
        self.phase = "approach"

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        objects = {obj.name: obj for obj in state}
        block = objects["target_block"]
        x = state.get(block, "x")
        goal = state.get(objects["target_surface"], "x")
        robot = np.array([state.get(objects["robot"], f) for f in ROBOT_FEATURES])
        if self.phase == "start":
            self._plan(x, state.get(block, "width"), goal)

        rx, ry, angle = robot[:3]
        approach = x - self.direction * self.offset
        if self.phase == "approach":
            # Retract and lift before swinging the arm over the obstructions.
            tx = np.clip(approach, 0.26, 2.98)
            target = [tx, TRAVEL_HEIGHT, self.heading, BASE_RADIUS, GAP]
            if ry < 0.83:
                # Leave room to rotate when starting against a side wall.
                margin = BASE_RADIUS + 0.05
                lift_x = np.clip(rx, margin, WORLD_WIDTH - margin)
                target = [lift_x, TRAVEL_HEIGHT, 0, BASE_RADIUS, GAP]
            elif max(abs(rx - tx), abs(ry - TRAVEL_HEIGHT), abs(angle - self.heading)) < 0.01:
                self.phase = "lower"

        if self.phase == "lower":
            tx = np.clip(approach, 0.241, 2.995)
            target = [tx, self.push_height, self.heading, self.arm, GAP]
            if abs(ry - self.push_height) < 0.01:
                self.phase = "push"

        if self.phase == "push":
            # Reduce travel as the block nears the goal to limit overshoot.
            remaining = self.direction * (goal - x)
            # Back off at the goal so a tilted block can settle flat.
            travel = -0.02 if remaining < 0.001 else min(0.05, remaining)
            tx = rx + self.direction * travel
            target = [tx, self.push_height, self.heading, self.arm, GAP]

        return np.clip(target - robot, self.action_space.low, self.action_space.high)
