"""Validate observation-only prediction and actual PushT goal attainment."""
import unittest
import kinder
import numpy as np
from .planner_agent import Agent

class PushPlannerTests(unittest.TestCase):

    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make('kinder/DynPushT2D-t1-v0', max_episode_steps=2000)
        self.addCleanup(self.env.close)
        self.obs, self.info = self.env.reset(seed=0)
        self.agent = Agent(observation_space=self.env.observation_space, action_space=self.env.action_space, seed=0)

    def test_prediction_does_not_modify_observation_or_environment(self):
        before = self.obs.copy()
        self.agent.read(self.obs)
        value = self.agent.predict(self.agent.robot, np.zeros(2))
        self.assertTrue(np.isfinite(value))
        np.testing.assert_array_equal(before, self.obs)
        second = Agent(observation_space=self.env.observation_space, action_space=self.env.action_space, seed=0)
        np.testing.assert_array_equal(self.agent.act(self.obs, {}), second.act(self.obs, {}))

    def test_waypoint_actions_preserve_visibility_edge_direction(self):
        self.agent.read(self.obs)
        displacement = np.array([1.0, 0.2])
        action = self.agent.move(self.agent.robot + displacement)
        np.testing.assert_allclose(action, [0.045, 0.009])
        self.assertTrue(self.env.action_space.contains(action))

    def test_reached_intermediate_waypoint_does_not_start_push(self):
        self.agent.read(self.obs)
        self.agent.waypoints = [self.agent.robot.copy(), self.agent.robot + [1., 0.]]
        self.agent.push = np.array([0., -.04])
        self.agent.remaining = 3
        action = self.agent.act(self.obs, {})
        np.testing.assert_allclose(action, [.045, 0.])
        self.assertEqual(self.agent.remaining, 3)
        self.assertEqual(len(self.agent.waypoints), 1)

    def test_solves_scene_with_real_pose_thresholds(self):
        obs, info = (self.obs, self.info)
        for _ in range(2000):
            before = obs.copy()
            action = self.agent.act(obs, info)
            self.assertTrue(self.env.action_space.contains(action))
            np.testing.assert_array_equal(obs, before)
            obs, _, terminated, truncated, info = self.env.step(action)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        self.agent.read(obs)
        self.assertTrue(np.all(np.abs(self.agent.pose[:2] - self.agent.goal[:2]) < 0.03))
        self.assertLess(abs(self.agent.pose[2] - self.agent.goal[2]), np.deg2rad(8))
