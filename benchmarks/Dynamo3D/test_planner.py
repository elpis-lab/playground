"""Exercise both approaches in KinDER's three-chair scene."""

import unittest

import kinder
import numpy as np

from .planner_agent import Agent


def chair_positions(state):
    return np.array([
        [state.get(obj, a) for a in "xyz"]
        for obj in state if obj.name.startswith("obstacle_chair_")
    ])


class DynamoPlannerTests(unittest.TestCase):
    def test_reaches_marked_square_without_moving_chairs(self):
        kinder.register_all_environments()
        env = kinder.make(Agent.benchmark_env_id)
        self.addCleanup(env.close)
        for seed in (0, 1):
            with self.subTest(seed=seed):
                obs, info = env.reset(seed=seed)
                agent = Agent(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=seed,
                )
                state = env.observation_space.devectorize(obs)
                initial = chair_positions(state)
                for _ in range(150):
                    before = obs.copy()
                    action = agent.act(obs, info)
                    np.testing.assert_array_equal(obs, before)
                    self.assertTrue(env.action_space.contains(action))
                    obs, _, terminated, truncated, info = env.step(action)
                    self.assertFalse(truncated)
                    state = env.observation_space.devectorize(obs)
                    # Resting chairs can drift slightly as the simulation runs.
                    np.testing.assert_allclose(chair_positions(state), initial, atol=0.002)
                    if terminated:
                        break
                else:
                    self.fail("Base did not reach the goal")

                robot = state.get_object_from_name("robot")
                for field in ("pos_base_x", "pos_base_y"):
                    self.assertGreaterEqual(state.get(robot, field), 3.45)
                    self.assertLessEqual(state.get(robot, field), 4.20)


if __name__ == "__main__":
    unittest.main()
