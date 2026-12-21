"""Check that the grasp and release produce a stable placement."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class PickPlaceTests(unittest.TestCase):
    def test_cube_lands_after_release(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/PickPlace3D-o1-v0")
        self.addCleanup(env.close)
        observation, info = env.reset(seed=103)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=103,
        )
        lifted = False
        for _ in range(500):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, done, _, info = env.step(action)
            state = env.observation_space.devectorize(observation)
            cube = state.get_object_from_name("cube1")
            lifted |= state.get(cube, "z") > 0.10 and action[-1] == 1
            if done:
                break
        self.assertTrue(done)
        self.assertTrue(lifted)
        self.assertEqual(action[-1], 0)

        # KinDER reports success while the released cube is still falling.
        for _ in range(30):
            observation, _, _, _, _ = env.step(np.zeros_like(action))
        state = env.observation_space.devectorize(observation)
        np.testing.assert_allclose(state[cube][:2], [1.1, 0.5], atol=0.08)
        self.assertAlmostEqual(state.get(cube, "z"), 0.02, delta=0.002)
        self.assertLess(np.linalg.norm(state[cube][7:10]), 0.01)
