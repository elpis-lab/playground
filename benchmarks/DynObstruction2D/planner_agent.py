"""Carry narrow blocks or approach from above and push along the table."""

from math import cos, pi, sin, sqrt

import numpy as np

from benchmarks.DynObstruction2D.clear_surface import ClearSurfaceController
from benchmarks.DynObstruction2D.obstructed_surface import ObstructedSurfaceController


WORLD_WIDTH = 1 + sqrt(5)
BASE_RADIUS = 0.24
TRAVEL_HEIGHT = 1.1
GAP = 0.12
ROBOT_FEATURES = ("x", "y", "theta", "arm_joint", "finger_gap")


class Agent:
    """Choose a clear-table transfer or track pushes through obstructions."""

    benchmark_env_id = "kinder/DynObstruction2D-o2-v0"

    def __init__(self, *, observation_space, action_space, seed: int):
        self.observation_space = observation_space
        self.action_space = action_space
        self.phase = "start"
        self.steps = 0
        self.previous_x = None
        self.stationary_steps = 0
        self.recovering = False
        self.checked_scene = False
        self.clear_controller = None
        self.after_wall_transfer = False
        self.obstructed_controller = None
        self.recovery_after = 1500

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
        if not self.checked_scene:
            self.checked_scene = True
            if any(name.startswith("obstruction") for name in objects):
                obstacles = [obj for name, obj in objects.items()
                             if name.startswith("obstruction")]
                # One blocker can be retried quickly; larger piles need time
                # for the original push and settling recovery to finish.
                self.recovery_after = 300 if len(obstacles) == 1 else 1500
                width = state.get(block, "width")
                direction = 1 if goal >= x else -1
                rear = (x if direction > 0 else WORLD_WIDTH - x) - width / 2
                blockers = [
                    obj for obj in obstacles
                    if abs(state.get(obj, "x") - goal)
                    < (width + state.get(obj, "width")) / 2 + .04
                ]
                pinned = any(
                    state.get(obj, "width") < .25
                    and (state.get(obj, "x") < .24
                         or state.get(obj, "x") > WORLD_WIDTH - .24)
                    for obj in blockers
                )
                pinned_wide = any(
                    state.get(obj, "width") >= .25
                    and state.get(obj, "height") > state.get(block, "height") + .08
                    and (state.get(obj, "x") < .24
                         or state.get(obj, "x") > WORLD_WIDTH - .24)
                    for obj in blockers
                )
                pinned = pinned or any(
                    state.get(obj, "width") >= .25
                    and state.get(obj, "height") <= state.get(block, "height") + .08
                    and (state.get(obj, "x") < .24
                         or state.get(obj, "x") > WORLD_WIDTH - .24)
                    for obj in blockers
                )
                # A .06-thick finger needs room between adjacent blocks.
                # Retain the push when an eager grasp would hit a neighbor.
                all_blocks = [block, *obstacles]
                crowded = any(
                    abs(state.get(a, "x") - state.get(b, "x"))
                    - (state.get(a, "width") + state.get(b, "width")) / 2 < .06
                    and (abs(goal - x) < .9
                         or (min(goal, x) <= state.get(a, "x") <= max(goal, x)
                             and min(goal, x) <= state.get(b, "x") <= max(goal, x)))
                    for i, a in enumerate(all_blocks) for b in all_blocks[i + 1:]
                )
                available_corridor = (
                    min(goal, x) - width / 2 > .55
                    or max(goal, x) + width / 2 < WORLD_WIDTH - .55
                )
                forward_clearance = min([
                    abs(state.get(obj, "x") - x)
                    - (width + state.get(obj, "width")) / 2
                    for obj in obstacles if direction * (state.get(obj, "x") - x) > 0
                ] or [WORLD_WIDTH])
                eager_clear = (
                    width < .25 or (rear < .36 and forward_clearance > .2)
                    or any(state.get(obj, "width") < .25 for obj in blockers)
                )
                # A low, broad target is stable under a push; a crowded
                # grasp approach offers little benefit unless a taller
                # wall-pinned obstruction explicitly requires clearing.
                stable_push = state.get(block, "height") < .7 * width and any(
                    abs(state.get(a, "x") - state.get(b, "x"))
                    - (state.get(a, "width") + state.get(b, "width")) / 2 < .06
                    for i, a in enumerate(all_blocks) for b in all_blocks[i + 1:]
                )
                eager_clear = (eager_clear and not crowded and not stable_push
                               and (width < .25 or available_corridor))
                # Finish a nearly complete placement with a small push;
                # clearing the surrounding scene is unnecessary here.
                near_finish = (abs(goal - x)
                               < (state.get(objects["target_surface"], "width") - width) / 2 + .05)
                if not pinned and not near_finish and (eager_clear or pinned_wide):
                    self.obstructed_controller = ObstructedSurfaceController(self)
            else:
                self.clear_controller = ClearSurfaceController.create(state, objects, self.action_space)
        if self.obstructed_controller is not None:
            action = self.obstructed_controller.act(state, objects, robot, info)
            self.phase = self.obstructed_controller.phase
            return action
        if self.clear_controller is not None:
            action = self.clear_controller.act(state, objects, robot)
            self.phase = self.clear_controller.phase
            if action is not None:
                return action
            # The wall maneuver has made room for the ordinary side approach.
            self.clear_controller = None
            self.phase = "start"
            self.after_wall_transfer = True
        if self.after_wall_transfer:
            # Reflected wall approaches can leave an equivalent angle above
            # pi. Avoid an unnecessary full turn while returning to the side.
            robot[2] = (robot[2] + pi) % (2 * pi) - pi
        self.steps += 1
        if (self.steps == self.recovery_after and not getattr(self, "subtask", False)
                and any(name.startswith("obstruction") for name in objects)):
            self.obstructed_controller = ObstructedSurfaceController(self)
            return self.obstructed_controller.act(state, objects, robot, info)
        if self.previous_x is not None and abs(x - self.previous_x) < .002:
            self.stationary_steps += 1
        else:
            self.stationary_steps = 0
        self.previous_x = x
        if self.phase == "start":
            self._plan(x, state.get(block, "width"), goal)
        elif self.phase == "push" and self.steps > 100 and self.stationary_steps >= 25:
            old_direction = self.direction
            angle = state.get(block, "theta")
            extent = abs(cos(angle)) * state.get(block, "width")
            extent += abs(sin(angle)) * state.get(block, "height")
            # Re-approach after an overshoot or a jam. A tilted block needs
            # clearance for its observed footprint, rather than nominal width.
            recovery_goal = goal
            if abs(goal - x) < .015:
                recovery_goal = x - old_direction * .02
            self._plan(x, extent, recovery_goal)
            self.stationary_steps = 0
            self.recovering = True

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
                target = [lift_x, TRAVEL_HEIGHT, angle if self.recovering else 0, BASE_RADIUS, GAP]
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
            speed = .05
            travel = -0.02 if remaining < 0.001 else min(speed, remaining)
            tx = rx + self.direction * travel
            target = [tx, self.push_height, self.heading, self.arm, GAP]

        return np.clip(target - robot, self.action_space.low, self.action_space.high)
