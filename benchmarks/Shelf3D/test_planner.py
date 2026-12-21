"""Check the single-row and two-row placements after withdrawal."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class ShelfPlannerTests(unittest.TestCase):
    def test_both_cubes_settle_after_withdrawal(self):
        self.check_placement(2, seed=2, offsets=[-0.12, 0.12])

    def test_eight_cubes_settle_in_two_rows(self):
        # In this scene cube 4 moves when cube 3 is picked up.
        self.check_placement(8, seed=21, offsets=list(np.linspace(-0.19, 0.19, 4)) * 2)

    def check_placement(self, count, seed, offsets):
        kinder.register_all_environments()
        env = kinder.make(f"kinder/Shelf3D-o{count}-v0")
        self.addCleanup(env.close)
        observation, info = env.reset(seed=seed)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=seed,
        )

        # The evaluator stops during release. Continue through the planned
        # withdrawal to check that no cube falls off the shelf.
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
        for index, offset in enumerate(offsets):
            cube = state.get_object_from_name(f"cube{index + 1}")
            relative = [state.get(cube, k) - state.get(shelf, k) for k in "xyz"]
            # Each centre should sit half a cube above the 54.61 cm shelf.
            self.assertLess(abs(relative[0]), 0.10)
            if count == 8:
                self.assertEqual(relative[0] > 0, index < 4)
            self.assertAlmostEqual(relative[1], offset, delta=0.02)
            self.assertAlmostEqual(relative[2], 0.5661, delta=0.002)
            speed = np.linalg.norm([state.get(cube, k) for k in ("vx", "vy", "vz")])
            self.assertLess(speed, 0.01)


if __name__ == "__main__":
    unittest.main()
