"""Clear occupied destinations before transferring the target block."""

from math import cos, sin, pi

import numpy as np

from benchmarks.DynObstruction2D.clear_surface import ClearSurfaceController, WORLD_WIDTH


class GoalView:
    """Redirect a controller's local goal without changing observed state."""

    def __init__(self, state, surface, goal):
        self.state, self.surface, self.goal = state, surface, goal

    def get(self, obj, field):
        if obj == self.surface and field == "x":
            return self.goal
        return self.state.get(obj, field)


def half_extent(state, obj):
    """Horizontal half-width of the observed, possibly tilted rectangle."""
    angle = state.get(obj, "theta")
    return (abs(cos(angle)) * state.get(obj, "width")
            + abs(sin(angle)) * state.get(obj, "height")) / 2


class BlockMover:
    """Reuse a transfer controller for one publicly observed block."""

    def __init__(self, state, objects, name, goal, owner):
        self.name, self.goal = name, goal
        self.owner = owner
        self.core = type(owner)(observation_space=owner.observation_space,
                                action_space=owner.action_space, seed=0)
        self.core.checked_scene = True
        self.core.subtask = True
        self.core.after_wall_transfer = True
        block = objects[name]
        x, width, angle = (state.get(block, f) for f in ("x", "width", "theta"))
        direction = 1 if goal >= x else -1
        rear = (x if direction > 0 else WORLD_WIDTH-x) - half_extent(state, block)
        upright = abs((angle + pi / 2) % pi - pi / 2) < 0.15
        outside_base = x < .24 or x > WORLD_WIDTH-.24
        mode = ("wall" if outside_base and upright
                else "carry" if width < .25 and upright
                else "wall" if rear < .36 and upright else None)
        self.long_wall = (mode == "wall" and width >= .25
                          and state.get(block, "height") > max(.4, 1.3 * width)
                          and abs(goal - x) > .6)
        self.clear = ClearSurfaceController(owner.action_space, mode, direction) if mode else None
        if self.clear is not None:
            self.clear.carry_height = 1.6
            self.clear.adapt_top_contact = width < .25
            if self.long_wall:
                # Keep the shallow base contact until a low finger approach
                # fits. A high finger push can topple tall wide blocks.
                self.clear.wall_stroke_rear = .50
        self.phase = "start"
        self.phase_age = 0
        self.last_phase = None

    def act(self, state, objects, robot, info):
        chosen = objects[self.name]
        self.phase_age = self.phase_age + 1 if self.last_phase == self.phase else 0
        self.last_phase = self.phase
        if self.clear is not None and self.clear.mode == "carry":
            if (self.phase == "carry_close" and self.phase_age > 30
                    and state.get(chosen, "held") < .5):
                self.clear.phase = "carry_lift"
            if (self.phase == "carry_transport" and self.phase_age > 15
                    and self.name == "target_block"):
                margin = (state.get(objects["target_surface"], "width")
                          - half_extent(state, chosen) * 2) / 2 - .008
                if abs(state.get(chosen, "x") - self.goal) < margin:
                    self.goal = state.get(chosen, "x")
        if (self.clear is not None and self.clear.mode == "wall"
                and state.get(chosen, "width") < .25
                and .26 < state.get(chosen, "x") < WORLD_WIDTH - .26
                and abs((state.get(chosen, "theta") + pi / 2) % pi - pi / 2) < .15):
            self.clear = ClearSurfaceController(
                self.owner.action_space, "carry",
                1 if self.goal >= state.get(chosen, "x") else -1,
            )
            self.clear.carry_height = 1.6
            self.clear.adapt_top_contact = True
        if self.clear is not None:
            view = GoalView(state, objects["target_surface"], self.goal)
            mapped = {**objects, "target_block": chosen}
            action = self.clear.act(view, mapped, robot)
            self.phase = self.clear.phase
            if action is not None:
                return action
            self.clear = None
            self.core.after_wall_transfer = True
        # Only this private observation copy is remapped for the low-level
        # controller. The environment and its physics are never modified.
        copied = state.copy()
        target = objects["target_block"]
        for field in ("x", "y", "theta", "vx", "vy", "omega", "width", "height", "held"):
            copied.set(target, field, state.get(chosen, field))
        copied.set(objects["target_surface"], "x", self.goal)
        action = self.core.act(self.owner.observation_space.vectorize(copied), info)
        self.phase = self.core.phase
        return action


class ObstructedSurfaceController:
    """Clear a goal or pushing corridor, then transfer the target into it."""

    def __init__(self, owner):
        self.owner = owner
        self.mover = None
        self.phase = "select"
        self.age = 0
        self.withdraw = False
        self.parked = False
        self.parking = False
        self.tried = {}
        self.stall_age = 0
        self.best_distance = float("inf")

    def _destination(self, state, objects, selected, left, right, goal, target_half):
        width = half_extent(state, selected)
        x = state.get(selected, "x")
        others = [obj for name, obj in objects.items()
                  if (name.startswith("obstruction") or name == "target_block") and obj != selected]
        candidates = []
        for point in np.linspace(max(.25, width + .03),
                                 min(WORLD_WIDTH - .25, WORLD_WIDTH - width - .03), 101):
            if point + width + .08 > left and point - width - .08 < right:
                continue
            overlap = sum(max(0, width + half_extent(state, obj) + .04
                              - abs(point - state.get(obj, "x"))) for obj in others)
            crossings = sum(min(x, point) < state.get(obj, "x") < max(x, point)
                            for obj in others)
            retried = sum(max(0., .3 - abs(point - old))
                          for old in self.tried.get(selected.name, []))
            candidates.append((
                20 * overlap + 4 * retried + abs(point - x)
                + (.2 * crossings if state.get(selected, "width") >= .25 else 0), point,
            ))
        if not candidates:
            return self._destination(state, objects, selected, goal - target_half,
                                     goal + target_half, goal, target_half)
        return min(candidates)[1]

    def act(self, state, objects, robot, info):
        target = objects["target_block"]
        goal = state.get(objects["target_surface"], "x")
        target_half = state.get(target,"width") / 2
        tx = state.get(target,"x")
        left, right = goal-target_half, goal+target_half
        path_left, path_right = min(goal,tx)-target_half, max(goal,tx)+target_half
        if self.withdraw:
            action = np.array([0., 1.2-robot[1], 0., .24-robot[3], .32-robot[4]])
            if abs(robot[1]-1.2)<.005 and robot[4]>.31:
                self.withdraw = False
                self.mover = None
            return np.clip(action, self.owner.action_space.low, self.owner.action_space.high)
        if self.mover is None:
            blockers = []
            for name, obj in objects.items():
                if not name.startswith("obstruction"):
                    continue
                l, r = ((path_left, path_right)
                        if state.get(target, "width") >= .25 and state.get(obj, "width") < .25
                        else (left, right))
                if (state.get(obj, "x") + half_extent(state, obj) + .04 > l
                        and state.get(obj, "x") - half_extent(state, obj) - .04 < r):
                    blockers.append(obj)
            if blockers:
                chosen = min(blockers, key=lambda obj: abs(state.get(obj,"x")-goal))
                if (not self.parked and state.get(target, "width") < .25
                        and state.get(chosen, "width") >= .25
                        and abs(state.get(target, "x") - state.get(chosen, "x")) < .9):
                    # Move a graspable target out of the wrist's approach
                    # before pushing a nearby broad obstruction.
                    other_blocks = [obj for name, obj in objects.items()
                                    if name.startswith("obstruction")]
                    choices = []
                    for point in np.linspace(.4, WORLD_WIDTH - .4, 101):
                        clearance = min(abs(point - state.get(obj, "x"))
                                        - half_extent(state, obj) - target_half
                                        for obj in other_blocks)
                        if clearance > .65:
                            choices.append((abs(point - tx), point))
                    if choices:
                        self.mover = BlockMover(state, objects, "target_block",
                                                min(choices)[1], self.owner)
                        self.parking = True
                        self.parked = True
                        self.age = 0
                l, r = ((path_left, path_right)
                        if state.get(target, "width") >= .25 and state.get(chosen, "width") < .25
                        else (left, right))
                destination = self._destination(state, objects, chosen, l, r, goal, target_half)
                self.clear_interval = (l,r)
            else:
                chosen, destination = target, goal
            if self.mover is None:
                self.mover = BlockMover(state, objects, chosen.name, destination, self.owner)
            self.age = 0
            self.stall_age = 0
            self.best_distance = float("inf")
        self.age += 1
        chosen = objects[self.mover.name]
        action = self.mover.act(state, objects, robot, info)
        self.phase = f"{self.mover.name}:{self.mover.phase}"
        distance = abs(state.get(chosen, "x") - self.mover.goal)
        if distance < self.best_distance - .002:
            self.best_distance = distance
            self.stall_age = 0
        else:
            self.stall_age += 1
        # Long shallow contacts for tall targets must not be restarted while
        # they are still making progress. Other transfers retain their bound.
        long_transfer = self.mover.name == "target_block" and self.mover.long_wall
        if ((self.stall_age if long_transfer else self.age) > 400
                and state.get(chosen, "held") < .5):
            self.tried.setdefault(self.mover.name, []).append(self.mover.goal)
            self.withdraw = True
        if (self.parking and self.mover.phase == "carry_release"
                and state.get(chosen, "held") < .5 and self.mover.phase_age > 5):
            self.parking = False
            self.withdraw = True
        elif (self.mover.name == "target_block" and self.mover.phase == "carry_release"
              and self.mover.phase_age > 30 and state.get(chosen, "held") < .5):
            self.withdraw = True
        if self.mover.name != "target_block":
            left,right = self.clear_interval
            clear = (state.get(chosen, "x") + half_extent(state, chosen) + .07 < left
                     or state.get(chosen, "x") - half_extent(state, chosen) - .07 > right)
            released = state.get(chosen,"held") < .5
            if clear and released and self.age>15:
                self.withdraw = True
        return action
