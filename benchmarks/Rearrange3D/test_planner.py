"""Check both final drink poses in a real Rearrange3D episode."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class RearrangeTests(unittest.TestCase):
    def test_variant_selects_drinks_and_sides(self):
        # Several tasks have identical observations and opposite goals.
        for task, axis, sign in [
            ("o1-put_the_boxed_drink_behind_the_bowl", 0, -1),
            ("o1-put_the_boxed_drink_on_the_right_side_of_the_bowl", 1, 1),
            ("o2-put_the_can_in_front_of_and_the_boxed_drink_behind_the_bowl", 0, -1),
            ("o2-put_the_can_on_the_left_and_the_boxed_drink_on_the_right_side_of_the_bowl", 1, 1),
        ]:
            with self.subTest(task=task):
                agent = Agent(observation_space=None, action_space=None, seed=0,
                              env_id=f"kinder/Rearrange3D-{task}-v0")
                self.assertGreater(sign * agent.carton_offset[axis], 0.05)
                self.assertEqual(agent.carton_offset[1 - axis], 0)

    def test_place_both_drinks(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        observation, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )
        initial = env.observation_space.devectorize(observation)
        starts = {obj.name: initial[obj][:3].copy() for obj in initial}
        for _ in range(1000):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(env.action_space.contains(action))
            observation, _, terminated, truncated, info = env.step(action)
            if terminated or truncated:
                break

        self.assertTrue(terminated)
        self.assertFalse(truncated)
        self.assertEqual(action[-1], 0)
        state = env.observation_space.devectorize(observation)
        objects = {obj.name: state[obj] for obj in state}
        bowl = objects["bowl_0"][:3]
        np.testing.assert_allclose(bowl, starts["bowl_0"], atol=0.003)
        for name, side in (("boxed_drink_0", -1), ("can_0", 1)):
            drink = objects[name]
            dx, dy, dz = drink[:3] - bowl
            self.assertLess(abs(dx), 0.05)
            self.assertTrue(0.05 < side * dy < 0.12)
            self.assertTrue(0 < dz < 0.04)
            self.assertAlmostEqual(drink[2], starts[name][2], delta=0.003)
            # A vertical object can rotate about z without changing its tilt.
            self.assertLess(np.linalg.norm(drink[4:6]), 0.08)


if __name__ == "__main__":
    unittest.main()
