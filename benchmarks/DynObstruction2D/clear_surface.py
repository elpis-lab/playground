"""Observation-only transfers for narrow blocks and wall-side starts."""

from math import cos, pi, sin, sqrt

import numpy as np


WORLD_WIDTH = 1 + sqrt(5)
RADIUS = 0.24
TRAVEL_Y = 1.2
GAP = 0.12


class ClearSurfaceController:
    """Keep narrow blocks upright and make room behind wider wall-side blocks."""

    def __init__(self, action_space, mode, direction):
        self.action_space = action_space
        self.mode = mode
        self.direction = direction
        self.phase = "start"

    @classmethod
    def create(cls, state, objects, action_space):
        if any(name.startswith("obstruction") for name in objects):
            return None
        block = objects["target_block"]
        x = state.get(block, "x")
        width = state.get(block, "width")
        goal = state.get(objects["target_surface"], "x")
        direction = 1 if goal >= x else -1
        # Finger centers open to .32 apart; their .06 thickness leaves .26
        # clear space. Keep another .01 for a contact-free approach.
        robot = objects["robot"]
        opening = state.get(robot, "gripper_base_height") - state.get(robot, "finger_height")
        if width < opening - 0.01:
            return cls(action_space, "carry", direction)
        rear = (x if direction > 0 else WORLD_WIDTH - x) - width / 2
        if rear < RADIUS + 0.12:
            return cls(action_space, "wall", direction)
        return None

    def act(self, state, objects, robot):
        block = objects["target_block"]
        x, y, width, height = [state.get(block, f) for f in ("x", "y", "width", "height")]
        goal = state.get(objects["target_surface"], "x")
        if self.mode == "carry":
            target = self._carry(robot, x, y, height, goal, state.get(block, "held") > 0.5)
            action = np.asarray(target) - robot
        else:
            # Use one wall maneuver for both directions. Reflection changes
            # the signs of dx and dtheta, leaving extension and gap unchanged.
            canonical = robot.copy()
            if self.direction < 0:
                x, goal = WORLD_WIDTH - x, WORLD_WIDTH - goal
                canonical[0] = WORLD_WIDTH - canonical[0]
                canonical[2] = pi - canonical[2]
            target = self._leave_wall(canonical, x, y, width, height, goal)
            if target is None:
                return None
            action = np.asarray(target) - canonical
            if self.direction < 0:
                action[[0, 2]] *= -1
        return np.clip(action, self.action_space.low, self.action_space.high)

    def _carry(self, robot, x, y, height, goal, held):
        """Grasp from above, carry level, then release above the goal to settle."""
        rx, ry, angle, arm, gap = robot
        pickup_x = (np.clip(x, .251, WORLD_WIDTH - .251)
                    if getattr(self, "adapt_top_contact", False) else x)
        if self.phase == "start":
            self.phase = "carry_lift"
        target = robot.copy()
        if self.phase == "carry_lift":
            target = [rx, TRAVEL_Y, angle, RADIUS, gap]
            if abs(ry - TRAVEL_Y) < 0.005:
                self.phase = "carry_clear_wall"
        elif self.phase == "carry_clear_wall":
            tx = np.clip(rx, 0.6, WORLD_WIDTH - 0.6)
            target = [tx, TRAVEL_Y, angle, RADIUS, 0.32]
            if abs(rx - tx) < 0.005 and abs(gap - 0.32) < 0.005:
                self.phase = "carry_turn"
        elif self.phase == "carry_turn":
            target = [rx, TRAVEL_Y, -pi / 2, RADIUS, 0.32]
            if abs(angle + pi / 2) < 0.005:
                self.phase = "carry_approach"
        elif self.phase == "carry_approach":
            target = [pickup_x, TRAVEL_Y, -pi / 2, 0.39, 0.32]
            if abs(rx - pickup_x) < 0.005 and abs(arm - 0.39) < 0.005:
                self.phase = "carry_lower"
        elif self.phase == "carry_lower":
            target = [pickup_x, y + height / 2 + 0.43, -pi / 2, 0.39, 0.32]
            if abs(ry - target[1]) < 0.003:
                self.phase = "carry_close"
        elif self.phase == "carry_close":
            target = [rx, ry, angle, arm, GAP]
            if held:
                self.phase = "carry_raise_block"
                target[-1] = gap
                self.holding_gap = gap
        elif self.phase == "carry_raise_block":
            carry_y = getattr(self, "carry_height", TRAVEL_Y)
            target = [rx, carry_y, -pi / 2, 0.39, self.holding_gap]
            if abs(ry - carry_y) < 0.005:
                self.phase = "carry_transport"
        elif self.phase == "carry_transport":
            target = [rx + goal - x, getattr(self, "carry_height", TRAVEL_Y),
                      -pi / 2, 0.39, self.holding_gap]
            if abs(goal - x) < 0.003:
                self.phase = "carry_place"
        elif self.phase == "carry_place":
            target = [rx + goal - x, ry + 0.15 + height / 2 - y,
                      -pi / 2, 0.39, self.holding_gap]
            if abs(y - height / 2 - 0.15) < 0.003:
                self.phase = "carry_release"
        elif self.phase == "carry_release":
            target = [rx, ry, angle, arm, 0.32]
        return target

    def _leave_wall(self, robot, x, y, width, height, goal):
        """Move a wide block out with shallow base contacts before pushing it."""
        rx, ry, angle, arm, gap = robot
        if self.phase == "start":
            self.drag_y = y + height / 2 + RADIUS - 0.001
            if getattr(self, "adapt_top_contact", False):
                overhang = max(0., .241 - x - width / 2)
                self.drag_y = (y + height / 2
                               + sqrt(max(.001, RADIUS**2 - overhang**2)) - .002)
            self.phase = "wall_raise"
        target = robot.copy()
        if self.phase == "wall_raise":
            target = [rx, TRAVEL_Y, angle, RADIUS, GAP]
            if abs(ry - TRAVEL_Y) < 0.005:
                self.phase = "wall_clear"
        elif self.phase == "wall_clear":
            target = [np.clip(rx, 0.6, WORLD_WIDTH - 0.6), TRAVEL_Y, angle, RADIUS, GAP]
            if abs(rx - target[0]) < 0.005:
                self.phase = "wall_turn"
        elif self.phase == "wall_turn":
            target = [rx, TRAVEL_Y, pi / 2, RADIUS, GAP]
            if abs(angle - pi / 2) < 0.005:
                self.phase = "wall_align"
        elif self.phase == "wall_align":
            target = [max(0.241, x - 0.03), TRAVEL_Y, pi / 2, 0.48, GAP]
            if abs(rx - target[0]) < 0.005:
                self.phase = "wall_lower"
        elif self.phase == "wall_lower":
            if getattr(self, "adapt_top_contact", False):
                overhang = max(0., .241 - x - width / 2)
                self.drag_y = (y + height / 2
                               + sqrt(max(.001, RADIUS**2 - overhang**2)) - .004)
            target = [max(0.241, x - 0.03), self.drag_y, pi / 2, 0.48, GAP]
            if abs(ry - self.drag_y) < 0.002:
                self.phase = "wall_stroke"
        elif self.phase == "wall_stroke":
            # Fully extend the upward arm: retracting it leaves its fixed
            # collision rectangle protruding below the circular base.
            target = [rx + min(0.005, abs(goal - x)), self.drag_y, pi / 2, 0.48, GAP]
            if x - width / 2 > getattr(self, "wall_stroke_rear", .245):
                self.phase = "wall_push_raise"
            elif goal - x < 0.005:
                self.phase = "wall_release"
            elif rx > (max(x + .05, .291) if getattr(self, "adapt_top_contact", False)
                       else x + .05):
                self.phase = "wall_stroke_raise"
        elif self.phase == "wall_stroke_raise":
            target = [rx, self.drag_y + 0.06, pi / 2, 0.48, GAP]
            if abs(ry - target[1]) < 0.003:
                self.phase = "wall_stroke_align"
        elif self.phase == "wall_stroke_align":
            target = [max(0.241, x - 0.03), self.drag_y + 0.06, pi / 2, 0.48, GAP]
            if abs(rx - target[0]) < 0.003:
                self.phase = "wall_lower"
        elif self.phase == "wall_push_raise":
            target = [rx, TRAVEL_Y, pi / 2, 0.48, GAP]
            if abs(ry - TRAVEL_Y) < 0.005:
                self.phase = "wall_push_clear"
        elif self.phase == "wall_push_clear":
            target = [max(0.6, rx), TRAVEL_Y, pi / 2, 0.34, GAP]
            if abs(rx - target[0]) < 0.005:
                self.phase = "wall_push_turn"
        elif self.phase == "wall_push_turn":
            target = [rx, TRAVEL_Y, -pi / 2 - 0.25, 0.34, GAP]
            if abs(angle - target[2]) < 0.005:
                self.phase = "wall_push_align"
        elif self.phase in ("wall_push_align", "wall_push_lower"):
            edge = 0.09 * cos(0.25) - 0.34 * sin(0.25)
            # Account for the .32-wide wrist crossbar, including when the
            # fingers are closed: clear the wall and stay above the block.
            push_y = 0.1 + height + 0.08 + 0.34 * cos(0.25)
            target_y = TRAVEL_Y if self.phase == "wall_push_align" else push_y
            target = [max(0.26, x - width / 2 - edge - 0.02), target_y,
                      -pi / 2 - 0.25, 0.34, GAP]
            if self.phase == "wall_push_align" and abs(rx - target[0]) < 0.005:
                self.phase = "wall_push_lower"
            elif self.phase == "wall_push_lower" and abs(ry - push_y) < 0.003:
                self.phase = "wall_push"
        elif self.phase == "wall_push":
            # A long push near the top can tip a tall block. Once the whole
            # ordinary wrist fits behind it, switch to its lower contact.
            if x - width / 2 > 0.50 and height > 0.40 and goal - x > 0.30:
                return None
            push_y = 0.1 + height + 0.08 + 0.34 * cos(0.25)
            target = [rx + min(0.015, goal - x), push_y, -pi / 2 - 0.25, 0.34, GAP]
            if goal - x < 0.005:
                # Remove contact at the goal so a leaning block can settle.
                target[0] = rx - 0.02
                self.phase = "wall_release"
        elif self.phase == "wall_release":
            target = [rx, TRAVEL_Y, angle, arm, GAP]
            if abs(ry - TRAVEL_Y) < 0.005:
                return None
        return target
