"""Validate the navigation policy against the real collision and goal rules."""

import unittest

import kinder
import numpy as np
from relational_structs.utils import create_state_from_dict
from kinder.envs.kinematic2d.object_types import Kinematic2DRobotEnvTypeFeatures
from kinder.envs.kinematic2d.utils import create_walls_from_world_boundaries
from kinder.envs.utils import state_2d_has_collision

from .planner_agent import Agent, difference


class MotionPlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make('kinder/Motion2D-p3-v0', max_episode_steps=200)
        self.addCleanup(self.env.close)

    def test_complete_routes_are_safe_and_reach_the_goal(self):
        walls = create_state_from_dict(
            create_walls_from_world_boundaries(0, 0, 2.5, 2.5, -.05, -.05, .05, .05),
            Kinematic2DRobotEnvTypeFeatures,
        )
        for seed in (0, 6, 9, 17, 159):
            with self.subTest(seed=seed):
                observation, info = self.env.reset(seed=seed)
                agent = Agent(observation_space=self.env.observation_space,
                              action_space=self.env.action_space, seed=seed)
                terminated = False
                for _ in range(200):
                    before = observation.copy()
                    state = self.env.observation_space.devectorize(observation)
                    objects = {obj.name: obj for obj in state}
                    robot = objects['robot']
                    action = agent.act(observation, info)
                    np.testing.assert_array_equal(before, observation)
                    self.assertTrue(self.env.action_space.contains(action))
                    self.assertEqual(action[4], 0)
                    # Intermediate poses must not cut through thin walls.
                    full = state.copy()
                    full.data.update(walls.data)
                    for fraction in (.25, .5, .75, 1.0):
                        for feature, delta in zip(('x', 'y', 'theta', 'arm_joint'), action[:4]):
                            full.set(robot, feature, state.get(robot, feature) + fraction * delta)
                        self.assertFalse(state_2d_has_collision(full, {robot}, set(full) - {robot}, {}))
                    observation, _, terminated, truncated, info = self.env.step(action)
                    new_state = self.env.observation_space.devectorize(observation)
                    actual = np.array([new_state.get(robot, f) for f in ('x', 'y', 'theta', 'arm_joint')])
                    self.assertLess(np.max(np.abs(difference(agent.expected, actual))), .002)
                    if terminated or truncated:
                        break
                self.assertTrue(terminated)

    def test_seed_does_not_select_a_precomputed_path(self):
        observation, info = self.env.reset(seed=3)
        agents = [Agent(observation_space=self.env.observation_space,
                        action_space=self.env.action_space, seed=seed) for seed in (0, 999)]
        np.testing.assert_array_equal(agents[0].act(observation, info), agents[1].act(observation, info))
        np.testing.assert_array_equal(np.array(agents[0].queue), np.array(agents[1].queue))
