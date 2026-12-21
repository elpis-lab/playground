"""Verify the complete pick, carry and release after the first success flag."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class FrankaPlannerTests(unittest.TestCase):
    def test_cube_released_and_settled(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/FrankaPickPlace3D-o1-v0")
        self.addCleanup(env.close)
        observation, info = env.reset(seed=7)
        space = env.observation_space
        agent = Agent(observation_space=space, action_space=env.action_space, seed=7)
        state = space.devectorize(observation)
        cube = state.get_object_from_name("cube1")
        z0 = state.get(cube, "z")
        peak = z0
        # The goal predicate can fire mid-carry. Continue through release.
        for _ in range(150):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, _, info = env.step(action)
            state = space.devectorize(observation)
            peak = max(peak, state.get(cube, "z"))

        self.assertTrue(terminated)
        self.assertGreater(peak, z0 + 0.07)
        self.assertEqual(action[-1], 0)
        self.assertAlmostEqual(state.get(cube, "z"), z0, delta=0.002)
        np.testing.assert_allclose(
            [state.get(cube, axis) for axis in "xy"], [0.55, 0.195], atol=0.01
        )
        np.testing.assert_allclose(
            [state.get(cube, f"v{axis}") for axis in "xyz"], 0, atol=0.001
        )
