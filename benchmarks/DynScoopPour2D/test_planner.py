"""Physical transfer and feedback regressions for the scoop controller."""
import unittest
from unittest.mock import patch
import kinder
import numpy as np
from .planner_agent import Agent


class ScoopPlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make('kinder/DynScoopPour2D-o30-v0', max_episode_steps=2500)
        self.addCleanup(self.env.close)
        self.obs, self.info = self.env.reset(seed=0)
        self.agent = Agent(observation_space=self.env.observation_space,
                           action_space=self.env.action_space, seed=0)

    def test_lost_attachment_returns_to_grasping(self):
        self.agent.attached_angle = .2
        self.agent.phase = 6
        state = self.env.observation_space.devectorize(self.obs)
        state.set(state.get_object_from_name('hook'), 'held', 0.0)
        with patch.object(self.agent.observation_space, 'devectorize', return_value=state):
            action = self.agent.act(self.obs, {})
        self.assertIsNone(self.agent.attached_angle)
        self.assertTrue(self.env.action_space.contains(action))

    def test_grasp_timeout_retries_without_claiming_attachment(self):
        self.agent.phase = 2
        self.agent.ticks = self.agent.WAYPOINT_TIMEOUT
        action = self.agent.act(self.obs, self.info)
        self.assertIsNone(self.agent.attached_angle)
        self.assertEqual(self.agent.phase, 0)
        self.assertTrue(self.env.action_space.contains(action))

    def test_transferred_particles_trigger_settling_hold(self):
        state = self.env.observation_space.devectorize(self.obs)
        particles = [obj for obj in state if obj.name.startswith('small_')]
        for obj in particles[:15]:
            state.set(obj, 'x', 2.5)
            state.set(obj, 'y', .5)
        with patch.object(self.agent.observation_space, 'devectorize', return_value=state):
            action = self.agent.act(self.obs, {})
        np.testing.assert_array_equal(action, np.zeros(5))

    def test_scoops_and_pours_settled_particles(self):
        observation, info = self.obs, self.info
        grasped = False
        for _ in range(2500):
            original = observation.copy()
            action = self.agent.act(observation, info)
            self.assertTrue(self.env.action_space.contains(action))
            np.testing.assert_array_equal(original, observation)
            observation, _, terminated, truncated, info = self.env.step(action)
            state = self.env.observation_space.devectorize(observation)
            grasped |= state.get(state.get_object_from_name('hook'), 'held') > .5
            if terminated or truncated:
                break
        particles = [obj for obj in state if obj.name.startswith('small_')]
        self.assertTrue(grasped)
        self.assertTrue(terminated)
        # KinDER computes termination before refreshing its physics observation.
        # Validate actual settling independently after the first terminal flag.
        for _ in range(100):
            action = self.agent.act(observation, info)
            self.assertTrue(self.env.action_space.contains(action))
            observation, _, _, _, info = self.env.step(action)
        state = self.env.observation_space.devectorize(observation)
        settled = [obj for obj in particles if state.get(obj, 'x') > 1.75
                   and state.get(obj, 'y') < .75
                   and state.get(obj, 'vx')**2 + state.get(obj, 'vy')**2 < 1e-4]
        self.assertGreaterEqual(len(settled), 15)
        self.assertTrue(all(-.1 < state.get(obj,'x') < 3.6 and -.1 < state.get(obj,'y') < 3.1
                            for obj in settled))

    def test_wall_adjacent_tool_is_recovered_in_every_variant(self):
        # This scene previously jammed the extended arm against the right wall
        # after the friction drag, before it could grasp the hook. The same
        # geometry occurs in all four particle-count variants.
        for count in (10, 20, 30, 50):
            with self.subTest(particles=count):
                self._check_seeded_physical_transfer(count, 1, max_steps=2500)

    def test_previous_divider_jams_complete_and_settle(self):
        for seed in (79, 194):
            with self.subTest(seed=seed):
                self._check_seeded_physical_transfer(10, seed)

    def test_partial_pour_resumes_when_particles_do_not_settle(self):
        # Positions meet the target while a particle keeps moving on the hook.
        # The former indefinite hold consumed the entire 7,000-action budget.
        self._check_seeded_physical_transfer(30, 137, max_steps=2500)

    def test_sweep_collects_particles_at_the_left_boundary(self):
        # The old sweep stopped with its lip at x=0.1. This scene transferred
        # only three of ten particles and repeated empty scoops for 7,000
        # actions; the longer sweep reaches the left-wall pile.
        self._check_seeded_physical_transfer(10, 62)

    def test_sweep_avoids_ejecting_a_dense_particle_pile(self):
        self._check_seeded_physical_transfer(20, 51)

    def test_pickup_follows_particles_left_near_the_divider(self):
        self._check_seeded_physical_transfer(10, 293)

    def test_preparation_changes_contact_after_no_observed_progress(self):
        self.agent._prepare(np.array([3.35, 0., -np.pi / 2]))
        first_contact = self.agent.preparation[1].copy()
        self.agent._prepare(np.array([3.35, 0., -np.pi / 2]))
        self.assertFalse(np.array_equal(first_contact, self.agent.preparation[1]))
        alternative = self.agent.prep_contact_index
        self.agent._prepare(np.array([3.27, 0., -np.pi / 2]))
        self.assertEqual(alternative, self.agent.prep_contact_index)

    def test_stalled_wall_contact_recovers_and_completes_transfer(self):
        self._check_seeded_physical_transfer(30, 70)

    def test_wall_supported_grasp_repositions_then_regrasps_the_hook(self):
        self._check_seeded_physical_transfer(50, 196, require_regrasp=True)

    def test_open_wall_grasp_does_not_push_the_tool_out_of_the_room(self):
        self._check_seeded_physical_transfer(20, 75)

    def test_actual_angle_is_corrected_before_a_timed_out_approach_advances(self):
        state = self.env.observation_space.devectorize(self.obs)
        robot = state.get_object_from_name('robot')
        for name, value in [('x', 2.6), ('y', 2.3), ('theta', -5 * np.pi / 2),
                            ('arm_joint', .4), ('finger_gap', .25)]:
            state.set(robot, name, value)
        self.agent.ticks = self.agent.WAYPOINT_TIMEOUT
        with patch.object(self.agent.observation_space, 'devectorize', return_value=state):
            action = self.agent.act(self.obs, {})
        self.assertGreater(action[2], 0.)
        self.assertEqual(self.agent.phase, 0)
        self.assertTrue(self.env.action_space.contains(action))

    def _check_seeded_physical_transfer(self, count, seed, *, require_regrasp=False, max_steps=7000):
        env = kinder.make(f'kinder/DynScoopPour2D-o{count}-v0',
                          max_episode_steps=max_steps)
        try:
            observation, info = env.reset(seed=seed)
            agent = Agent(observation_space=env.observation_space,
                          action_space=env.action_space, seed=seed)
            grasped = False
            previous_held = False
            grasp_count = 0
            repositioned = False
            for _ in range(max_steps):
                original = observation.copy()
                action = agent.act(observation, info)
                self.assertTrue(env.action_space.contains(action))
                np.testing.assert_array_equal(original, observation)
                observation, _, terminated, truncated, info = env.step(action)
                state = env.observation_space.devectorize(observation)
                hook = state.get_object_from_name('hook')
                held = state.get(hook, 'held') > .5
                grasped |= held
                grasp_count += int(held and not previous_held)
                previous_held = held
                repositioned |= agent.regrasp_stage is not None
                self.assertGreater(state.get(hook, 'y'), -.1)
                if terminated or truncated:
                    break
            self.assertTrue(grasped)
            self.assertTrue(terminated)
            self.assertFalse(truncated)
            if require_regrasp:
                self.assertTrue(repositioned)
                self.assertGreaterEqual(grasp_count, 2)
            # Check the actual settled state after the environment's
            # one-observation delay in computing its terminal flag.
            for _ in range(100):
                action = agent.act(observation, info)
                self.assertTrue(env.action_space.contains(action))
                observation, _, _, _, info = env.step(action)
            state = env.observation_space.devectorize(observation)
            settled = [obj for obj in state if obj.name.startswith('small_')
                       and state.get(obj, 'x') > 1.75
                       and state.get(obj, 'y') < .75
                       and state.get(obj, 'vx')**2 + state.get(obj, 'vy')**2 < 1e-4]
            self.assertGreaterEqual(len(settled), count // 2)
            self.assertTrue(all(-.1 < state.get(obj, 'x') < 3.6
                                and -.1 < state.get(obj, 'y') < 3.1
                                for obj in settled))
        finally:
            env.close()
