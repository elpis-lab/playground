"""Feedback-controlled hook scooping and pouring of loose particles."""

import numpy as np


def rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


class Agent:
    """Grasp the scoop, gather a batch, retain it while carrying, then pour."""

    WAYPOINT_TIMEOUT = 500
    CARRY_PHASE = 6
    SWEEP_STEP = 0.008
    CARRY_STEP = 0.024
    FREE_ROTATION_STEP = 0.08
    SETTLE_WAIT = 100
    ROTATION_STEP = 0.025
    PREPARATION_CONTACTS = ((.3, .22), (.4, .21), (.35, .21), (.3, .215))
    REGRASP_POSES = ((2.8, .15, -np.pi / 2), (2.8, .03, -np.pi / 2))

    # Hook-corner poses. Tilting the floor upward toward the open lip retains
    # particles during transport. The low forward tilt acts as a scoop ramp.
    CYCLE = (
        (2.5, 1.7, -np.pi / 2),
        (1.6, 1.7, -np.pi / 2),
        (1.6, .10, -1.4),
        # The 0.5-long lip reaches x=0.02, including particles at the wall.
        # A shorter sweep leaves them outside every subsequent scoop cycle.
        (.52, .10, -1.4),
        (.52, .03, -np.pi / 2),
        (.52, 1.65, -1.85),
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
        self.prep_last_hook_x = None
        self.prep_contact_index = 0
        self.wall_grasp = False
        self.wall_grasp_attempted = False
        self.regrasp_stage = None
        self.sweep_left = .52
        self.prep_best_x = float("inf")
        self.prep_stall = 0
        self.settle_ticks = 0

    def _prepare(self, hook):
        """Move the tool away from the wall, recovering a stalled contact."""
        hook_x = float(hook[0])
        if hook_x > 3.4 and self.prep_last_hook_x is None and not self.wall_grasp_attempted:
            self.wall_grasp = True
            self.wall_grasp_attempted = True
            self.preparation = []
            self.phase, self.ticks = 0, 0
            return
        # Repeating a stalled contact can leave the tool against the wall
        # indefinitely. Change the contact location only when the previous
        # stroke did not move the observed hook sufficiently far left.
        if (self.prep_last_hook_x is not None
                and self.prep_last_hook_x - hook_x < .02):
            if hook_x > 3.4 and not self.wall_grasp_attempted:
                # The wall supports an angled grasp when dragging makes no
                # progress. Move the grasped hook into open space and regrasp
                # it normally before using the standard scoop trajectory.
                self.wall_grasp = True
                self.wall_grasp_attempted = True
                self.preparation = []
                self.phase, self.ticks = 0, 0
                return
            self.prep_contact_index = (self.prep_contact_index + 1) % len(
                self.PREPARATION_CONTACTS)
        self.prep_last_hook_x = hook_x
        offset, height = self.PREPARATION_CONTACTS[self.prep_contact_index]
        x = hook_x - offset
        self.preparation = [
            np.array([x, 2.2, np.pi / 2, .2, .08]),
            np.array([x, height, np.pi / 2, .2, .08]),
            np.array([x - .65, height, np.pi / 2, .2, .08]),
            np.array([x - .65, 2.2, np.pi / 2, .2, .08]),
        ]
        self.prep_index = 0
        self.ticks = 0
        self.prep_best_x = hook_x
        self.prep_stall = 0

    def act(self, observation, info):
        """Advance one feedback waypoint and return a bounded relative action."""
        state = self.observation_space.devectorize(observation)
        particles = [obj for obj in state if obj.name.startswith("small_")]
        transferred = [obj for obj in particles
                       if state.get(obj, "x") > 1.75 and state.get(obj, "y") < .75]
        required = (len(particles) + 1) // 2
        if particles and len(transferred) >= required:
            settled = sum(state.get(obj, "vx") ** 2 + state.get(obj, "vy") ** 2 < 1e-4
                          for obj in transferred)
            self.settle_ticks += 1
            # Let a dropped batch settle, but resume pouring if a particle
            # stays supported or moving on the tool instead of settling.
            if settled >= required or self.settle_ticks <= self.SETTLE_WAIT:
                return np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        else:
            self.settle_ticks = 0
        robot = state.get_object_from_name('robot')
        hook = state.get_object_from_name('hook')
        q = np.array([state.get(robot, f) for f in
                      ('x', 'y', 'theta', 'arm_joint', 'finger_gap')])
        pose = np.array([state.get(hook, f) for f in ('x', 'y', 'theta')])
        held = state.get(hook, 'held') > .5
        if held and self.attached_angle is None:
            self.attached_angle = pose[2] - q[2]
            self.regrasp_stage = 0 if self.wall_grasp else None
            self.phase, self.ticks = 0, 0
            self.preparation = []
            self.prep_last_hook_x = None
            self.prep_contact_index = 0
        elif not held and self.attached_angle is not None:
            self.wall_grasp = False
            self.wall_grasp_attempted = False
            self.regrasp_stage = None
            self.attached_angle = None
            self.phase, self.ticks = 0, 0

        if not held:
            if (not self.preparation and not self.wall_grasp
                    and self.phase == 0 and pose[0] > 3.25):
                self._prepare(pose)
            if self.preparation:
                goal = self.preparation[self.prep_index]
            else:
                # Approach the upright bar's upper endpoint without hitting it
                # with the back of the gripper.
                point = pose[:2] + rotation(pose[2]) @ np.array([-.47, -.025])
                heading = (pose[2] + np.pi) % (2 * np.pi) - np.pi
                base = point - rotation(heading) @ np.array([.46, 0.0])
                if self.wall_grasp:
                    # Reference the fixed wall and floor, rather than chasing
                    # small tool deflections caused by gripper contact. The
                    # slight tilt keeps the base inside the right room edge.
                    heading = -np.pi / 2 + .09
                    base = np.array([3.295, .945])
                goals = (
                    # Rotate where the extended gripper clears the right wall.
                    # After dragging, the robot faces upward; turning at the
                    # hook's x coordinate sweeps its arm into that wall.
                    np.array([min(base[0], 2.6), 2.3, heading, .4, .25]),
                    np.array([*base, heading, .4, .25]),
                    np.array([*base, heading, .4, .08]),
                )
                goal = goals[self.phase]
                if (self.wall_grasp and self.phase == 1
                        and np.max(np.abs(goal[:2] - q[:2])) < 0.08
                        and abs((goal[2] - q[2] + np.pi) % (2 * np.pi) - np.pi) < .04):
                    # Close during the final approach, before an open finger
                    # can press the supported tool into the wall.
                    self.phase, self.ticks = 2, 0
                    goal[4] = .08
        elif self.regrasp_stage == 2:
            # Open only after placing the tool near the floor in open space.
            # The observed loss of attachment resets the normal grasp routine.
            goal = q.copy()
            goal[4] = .25
        else:
            target = np.array(self.CYCLE[self.phase] if self.regrasp_stage is None
                              else self.REGRASP_POSES[self.regrasp_stage])
            if self.regrasp_stage is None:
                if self.phase == 1:
                    remaining_x = [float(state.get(obj, "x")) for obj in particles
                                   if state.get(obj, "x") < 1.75 and state.get(obj, "y") > 0]
                    # A batch left beside the divider is outside the far-left
                    # pickup. Lift beneath it instead of repeating empty trips.
                    self.sweep_left = (max(.52, min(1.6, min(remaining_x) + .15))
                                       if remaining_x else .52)
                if self.phase in (3, 4, 5):
                    target[0] = self.sweep_left
                    if self.phase == 5 and self.sweep_left > 1.2:
                        target[2] = -np.pi / 2
            heading = target[2] - self.attached_angle
            offset = rotation(heading - q[2]) @ (pose[:2] - q[:2])
            goal = np.array([*(target[:2] - offset), heading, .4, .08])

        delta = goal - q
        delta[2] = (delta[2] + np.pi) % (2 * np.pi) - np.pi
        canonical_approach = not held and not self.preparation and self.phase == 0
        if canonical_approach:
            # Turn the actual body into the canonical angle range in the
            # clear overhead region. Merely wrapping the error leaves the
            # body's accumulated turns unchanged, which the grasp contact
            # checker cannot reliably handle.
            delta[2] = goal[2] - q[2]
        self.ticks += 1
        reached = (np.max(np.abs(delta[:2])) < .015 and abs(delta[2]) < .03
                   and abs(delta[4]) < .012)
        if self.wall_grasp and not held and self.phase == 2:
            # Closed fingers alone do not establish attachment. Keep the
            # finite timeout, and wait for the environment's actual held flag.
            reached = False
        slow_carry = (held and self.phase == self.CARRY_PHASE
                      and self.regrasp_stage is None)
        waypoint_timed_out = self.ticks > self.WAYPOINT_TIMEOUT
        if self.preparation and self.prep_index == 2:
            if pose[0] < self.prep_best_x - .002:
                self.prep_best_x = float(pose[0])
                self.prep_stall = 0
            else:
                self.prep_stall += 1
            # End an unproductive drag, or retreat once a normal grasp fits.
            waypoint_timed_out |= self.prep_stall >= 40 or pose[0] < 3.23
        if canonical_approach and abs(delta[2]) >= .03:
            # Never descend before the physical turn is complete. The total
            # episode action budget still bounds an obstructed approach.
            waypoint_timed_out = False
        if reached or waypoint_timed_out:
            self.ticks = 0
            if self.preparation:
                self.prep_index += 1
                if self.prep_index == len(self.preparation):
                    self.preparation = []
            elif held:
                if self.regrasp_stage is None:
                    self.phase = (self.phase + 1) % len(self.CYCLE)
                else:
                    self.regrasp_stage = min(2, self.regrasp_stage + 1)
            else:
                if self.wall_grasp and self.phase == 2:
                    self.wall_grasp = False
                self.phase = (self.phase + 1) % 3
        if slow_carry:
            delta[:2] = np.clip(delta[:2], -self.CARRY_STEP, self.CARRY_STEP)
        elif held and self.regrasp_stage is None and self.phase == 3:
            delta[:2] = np.clip(delta[:2], -self.SWEEP_STEP, self.SWEEP_STEP)
        free_turn = not held and not self.wall_grasp and q[1] > 2.1 and q[0] < 2.65
        turn_step = self.FREE_ROTATION_STEP if free_turn else self.ROTATION_STEP
        delta[2] = np.clip(delta[2], -turn_step, turn_step)
        return np.clip(
            delta, self.action_space.low, self.action_space.high
        ).astype(self.action_space.dtype)
