"""Integration check for the two-cube shelf planner."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class ShelfPlannerTests(unittest.TestCase):
    def test_both_cubes_settle_after_withdrawal(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=2)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=2,
        )

        # The evaluator stops during release. Continue through the planned
        # withdrawal to check that neither cube falls off the shelf.
        for _ in range(1000):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            if terminated:
                self.assertEqual(action[-1], 0)
            if agent.target is None:
                break
        else:
            self.fail("The arm did not complete the withdrawal")

        self.assertTrue(terminated)
        state = env.observation_space.devectorize(observation)
        shelf = state.get_object_from_name("cupboard_1")
        for name, offset in [("cube1", -0.12), ("cube2", 0.12)]:
            cube = state.get_object_from_name(name)
            relative = [state.get(cube, k) - state.get(shelf, k) for k in "xyz"]
            # Each centre should sit half a cube above the 54.61 cm shelf.
            self.assertLess(abs(relative[0]), 0.10)
            self.assertAlmostEqual(relative[1], offset, delta=0.02)
            self.assertAlmostEqual(relative[2], 0.5661, delta=0.002)
            speed = np.linalg.norm([state.get(cube, k) for k in ("vx", "vy", "vz")])
            self.assertLess(speed, 0.01)


if __name__ == "__main__":
    unittest.main()
