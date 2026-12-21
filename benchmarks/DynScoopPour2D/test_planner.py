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
