"""Test a physical throw, including the landing after first goal contact."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class TossingPlannerTests(unittest.TestCase):
    def test_flight_and_landing(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        obs, info = env.reset(seed=3)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=3,
        )
        state = env.observation_space.devectorize(obs)
        cube = state.get_object_from_name("cube_0")
        target = state.get_object_from_name("bin_0")
        barrier = state.get_object_from_name("cuboid_barrier")
        robot = state.get_object_from_name("robot")
        wall_x = state.get(barrier, "x")
        closed = False
        released = False
        landed = None
        for step in range(1000):
            before = obs.copy()
            action = agent.act(obs, info)
            np.testing.assert_array_equal(obs, before)
            self.assertTrue(env.action_space.contains(action))
            opening = closed and action[-1] == 0
            if opening:
                self.assertLess(state.get(cube, "x"), state.get(target, "x") - 0.15)
                self.assertGreater(state.get(cube, "z"), 0.4)
            closed = action[-1] == 1
            obs, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            state = env.observation_space.devectorize(obs)
            self.assertLess(state.get(robot, "pos_base_x"), wall_x)
            self.assertAlmostEqual(state.get(barrier, "x"), wall_x, delta=0.005)
            if opening:
                self.assertGreater(state.get(cube, "vx"), 0.3)
                self.assertLess(state.get(cube, "vz"), -0.5)
                released = True
            if terminated and landed is None:
                self.assertTrue(released)
                landed = step
            if landed is not None and step >= landed + 10:
                break
        else:
            self.fail("Cube did not land and settle")

        self.assertTrue(terminated)
        for axis in ("x", "y"):
            self.assertAlmostEqual(
                state.get(cube, axis), state.get(target, axis), delta=0.08
            )
        self.assertAlmostEqual(state.get(cube, "z"), 0.045, delta=0.003)
        velocity = [state.get(cube, axis) for axis in ("vx", "vy", "vz")]
        self.assertLess(np.linalg.norm(velocity), 0.01)


if __name__ == "__main__":
    unittest.main()
