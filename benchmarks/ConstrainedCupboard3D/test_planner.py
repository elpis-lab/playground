"""Check released rods after withdrawal from the shelf."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class CupboardPlannerTests(unittest.TestCase):
    def test_two_rods_stack_on_shared_shelf(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/ConstrainedCupboard3D-o2-v0")
        self.addCleanup(env.close)
        obs, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )
        for _ in range(1000):
            action = agent.act(obs, info)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, _, info = env.step(action)
            if agent.target is None:
                break
        self.assertIsNone(agent.target)
        self.assertTrue(terminated)
        state = env.observation_space.devectorize(obs)
        rods = [state.get_object_from_name(f"cuboid_{i}") for i in range(2)]
        heights = sorted(state.get(rod, "z") for rod in rods)
        np.testing.assert_allclose(heights, [0.035, 0.065], atol=0.002)
        for rod in rods:
            velocity = [state.get(rod, axis) for axis in ("vx", "vy", "vz")]
            self.assertLess(np.linalg.norm(velocity), 0.01)

    def test_rod_settles_on_bottom_shelf(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/ConstrainedCupboard3D-o1-v0")
        self.addCleanup(env.close)
        obs, info = env.reset(seed=1)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=1,
        )

        # The standard evaluator stops when the centre crosses the shelf
        # edge. Continue the same commands to check the actual placement.
        released = False
        for _ in range(1000):
            before = obs.copy()
            action = agent.act(obs, info)
            np.testing.assert_array_equal(obs, before)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            state = env.observation_space.devectorize(obs)
            rod = state.get_object_from_name("cuboid_0")
            if action[-1] == 0 and state.get(rod, "x") > 1.75:
                released = True
            if terminated:
                self.assertTrue(released)
            if agent.target is None:
                break
        else:
            self.fail("Planner did not withdraw")

        self.assertTrue(terminated)
        cupboard = state.get_object_from_name("cupboard_1")
        self.assertGreater(state.get(rod, "x"), state.get(cupboard, "x") - 0.10)
        self.assertAlmostEqual(
            state.get(rod, "y"), state.get(cupboard, "y"), delta=0.01
        )
        # 2 cm shelf thickness plus half the 3 cm rod cross-section.
        self.assertAlmostEqual(state.get(rod, "z"), 0.035, delta=0.002)
        velocity = [state.get(rod, axis) for axis in ("vx", "vy", "vz")]
        self.assertLess(np.linalg.norm(velocity), 0.01)


if __name__ == "__main__":
    unittest.main()
