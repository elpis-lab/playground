"""Check physical placement of all five cubes after a complete sweep."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class DrawerPlannerTests(unittest.TestCase):
    def test_cubes_settle_in_open_drawer(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        obs, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )

        # The goal region includes space above the drawer floor. Keep
        # simulating after termination to check the actual landing positions.
        settled_steps = 0
        for _ in range(1000):
            before = obs.copy()
            action = agent.act(obs, info)
            np.testing.assert_array_equal(obs, before)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            settled_steps = settled_steps + 1 if terminated else 0
            if settled_steps == 30:
                break
        self.assertEqual(settled_steps, 30)

        state = env.observation_space.devectorize(obs)
        drawer = state.get_object_from_name("kitchen_island_drawer_s1c1")
        extension = state.get(drawer, "pos")
        self.assertGreater(extension, 0.10)
        for i in range(5):
            cube = state.get_object_from_name(f"cube_{i}")
            self.assertLess(abs(state.get(cube, "x") - (0.505 + extension)), 0.367)
            self.assertLess(abs(state.get(cube, "y")), 0.309)
            # The drawer floor is at 0.2275 m and each cube is 2 cm tall.
            self.assertAlmostEqual(state.get(cube, "z"), 0.2375, delta=0.002)
            velocity = [state.get(cube, k) for k in ("vx", "vy", "vz")]
            self.assertLess(np.linalg.norm(velocity), 0.01)


if __name__ == "__main__":
    unittest.main()
