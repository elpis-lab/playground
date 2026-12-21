"""Check that successful episodes leave both cubes in a supported box."""

import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import evaluate, load_agent


class TransportPlannerTests(unittest.TestCase):
    def test_single_cube(self):
        result, = evaluate(
            load_agent("planner", "Transport3D"), env_id="kinder/Transport3D-o1-v0",
            episodes=1, max_steps=100, progress=False,
        )
        self.assertTrue(result.terminated)

    def test_carry_loaded_box(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/Transport3D-o2-v0", max_episode_steps=100)
        self.addCleanup(env.close)
        agent_class = load_agent("planner", "Transport3D")
        # Seed 10 requires circling the table and moving the empty box.
        # Seed 302 blocks the retreat path, so the box must move sideways.
        for seed in (0, 10, 302):
            with self.subTest(seed=seed):
                observation, info = env.reset(seed=seed)
                agent = agent_class(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=seed,
                )
                grasps = []
                previous = None
                for _ in range(100):
                    action = agent.act(observation, info)
                    self.assertTrue(env.action_space.contains(action))
                    observation, _, terminated, truncated, info = env.step(action)
                    state = env.observation_space.devectorize(observation)
                    if state.grasped_object and state.grasped_object != previous:
                        grasps.append(state.grasped_object)
                    previous = state.grasped_object
                    if terminated or truncated:
                        break

                self.assertTrue(terminated)
                self.assertIsNone(state.grasped_object)
                expected = ["cube0", "cube1", "box0"]
                if seed in (10, 302):
                    expected.insert(0, "box0")
                self.assertEqual(grasps, expected)

                # Termination checks height, so separately verify support,
                # upright orientation, and clearance inside the walls.
                box = state.get_object_pose("box0")
                np.testing.assert_allclose(box.position, (0.6, 0, 0.502), atol=1e-4)
                np.testing.assert_allclose(np.abs(box.orientation), [0, 0, 0, 1], atol=1e-4)
                ys = []
                for cube in ("cube0", "cube1"):
                    pose = state.get_object_pose(cube)
                    dx, dy, dz = np.subtract(pose.position, box.position)
                    self.assertLess(abs(dx) + 0.025, 0.09)
                    self.assertLess(abs(dy) + 0.025, 0.14)
                    self.assertAlmostEqual(dz, -0.063, places=4)
                    ys.append(dy)
                self.assertGreater(abs(ys[0] - ys[1]), 0.05)
