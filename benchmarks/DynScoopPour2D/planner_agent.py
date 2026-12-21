"""Feedback-controlled hook scooping and pouring of loose particles."""

import numpy as np


def rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


class Agent:
    """Grasp the scoop, gather a batch, retain it while carrying, then pour."""

    WAYPOINT_TIMEOUT = 500
    CARRY_PHASE = 6
    CARRY_STEP = 0.008
    ROTATION_STEP = 0.025

    # Hook-corner poses. Tilting the floor upward toward the open lip retains
    # particles during transport. The low forward tilt acts as a scoop ramp.
    CYCLE = (
        (2.5, 1.7, -np.pi / 2),
        (1.6, 1.7, -np.pi / 2),
        (1.6, .10, -1.4),
        (.6, .10, -1.4),
        (.6, .05, -np.pi / 2),
        (.6, 1.65, -1.85),
        (2.6, 1.65, -1.85),
        (2.75, 1.75, 0.0),
        (2.75, 1.75, -np.pi / 2),
    )

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.phase = 0
        self.ticks = 0
        self.attached_angle = None
        self.preparation = []
        self.prep_index = 0

    def _prepare(self, hook):
        """Drag a wall-adjacent hook left using friction on its bottom bar."""
        x = float(hook[0]) - .3
        self.preparation = [
            np.array([x, 2.2, np.pi / 2, .2, .08]),
            np.array([x, .22, np.pi / 2, .2, .08]),
            np.array([x - .65, .22, np.pi / 2, .2, .08]),
            np.array([x - .65, 2.2, np.pi / 2, .2, .08]),
        ]
        self.prep_index = 0
        self.ticks = 0

    def act(self, observation, info):
        """Advance one feedback waypoint and return a bounded relative action."""
        state = self.observation_space.devectorize(observation)
        particles = [obj for obj in state if obj.name.startswith("small_")]
        transferred = sum(
            state.get(obj, "x") > 1.75 and state.get(obj, "y") < .75
            for obj in particles
        )
        # Stop disturbing a completed transfer and let gravity/damping settle
        # it. This uses current particle positions, never the terminal flag.
        if particles and transferred >= (len(particles) + 1) // 2:
            return np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        robot = state.get_object_from_name('robot')
        hook = state.get_object_from_name('hook')
        q = np.array([state.get(robot, f) for f in
                      ('x', 'y', 'theta', 'arm_joint', 'finger_gap')])
        pose = np.array([state.get(hook, f) for f in ('x', 'y', 'theta')])
        held = state.get(hook, 'held') > .5
        if held and self.attached_angle is None:
            self.attached_angle = pose[2] - q[2]
            self.phase, self.ticks = 0, 0
            self.preparation = []
        elif not held and self.attached_angle is not None:
            self.attached_angle = None
            self.phase, self.ticks = 0, 0

        if not held:
            if not self.preparation and self.phase == 0 and pose[0] > 3.25:
                self._prepare(pose)
            if self.preparation:
                goal = self.preparation[self.prep_index]
            else:
                # Approach the upright bar's upper endpoint without hitting it
                # with the back of the gripper. Close only after approaching.
                point = pose[:2] + rotation(pose[2]) @ np.array([-.47, -.025])
                base = point - rotation(pose[2]) @ np.array([.46, 0.0])
                goals = (
                    np.array([base[0], 2.3, pose[2], .4, .25]),
                    np.array([*base, pose[2], .4, .25]),
                    np.array([*base, pose[2], .4, .08]),
                )
                goal = goals[self.phase]
        else:
            target = np.array(self.CYCLE[self.phase])
            heading = target[2] - self.attached_angle
            offset = rotation(heading - q[2]) @ (pose[:2] - q[:2])
            goal = np.array([*(target[:2] - offset), heading, .4, .08])

        delta = goal - q
        delta[2] = (delta[2] + np.pi) % (2 * np.pi) - np.pi
        self.ticks += 1
        reached = (np.max(np.abs(delta[:2])) < .015 and abs(delta[2]) < .03
                   and abs(delta[4]) < .012)
        slow_carry = held and self.phase == self.CARRY_PHASE
        if reached or self.ticks > self.WAYPOINT_TIMEOUT:
            self.ticks = 0
            if self.preparation:
                self.prep_index += 1
                if self.prep_index == len(self.preparation):
                    self.preparation = []
            elif held:
                self.phase = (self.phase + 1) % len(self.CYCLE)
            else:
                self.phase = (self.phase + 1) % 3
        if slow_carry:
            delta[:2] = np.clip(delta[:2], -self.CARRY_STEP, self.CARRY_STEP)
        delta[2] = np.clip(delta[2], -self.ROTATION_STEP, self.ROTATION_STEP)
        return np.clip(
            delta, self.action_space.low, self.action_space.high
        ).astype(self.action_space.dtype)
