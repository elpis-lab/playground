"""Geometry and end-to-end checks for the hook planner."""

import unittest

import kinder
import numpy as np

from kinder_benchmark.evaluation import evaluate, load_agent

from .planner_agent import Hook, delta


class HookPlannerTests(unittest.TestCase):
    def test_distance_to_each_bar_and_inside_corner(self):
        hook = Hook(1.25, 0.625, 0.05)
        points = np.array([-0.5 + 0.04j, 0.03 - 0.35j, -0.2 - 0.2j, -0.2 - 0.02j])
        np.testing.assert_allclose(hook.distance(points), [0.04, 0.03, 0.15, 0])

    def test_rotation_uses_shortest_arc(self):
        start = np.array([0, 0, np.pi - 0.04])
        goal = np.array([0, 0, -np.pi + 0.06])
        np.testing.assert_allclose(delta(start, goal), [0, 0, 0.1])

    def test_push_pull_and_detours(self):
        # Include an obstructed grasp, both stroke directions and a long carry.
        agent = load_agent("planner", "PushPullHook2D")
        results = evaluate(
            agent, env_id="kinder/PushPullHook2D-v0", seeds=[1, 5, 9, 13, 195],
            max_steps=100, progress=False,
        )
        for episode in results:
            with self.subTest(seed=episode.seed):
                self.assertTrue(episode.terminated)
                self.assertEqual(episode.reward, 1 - episode.steps)

    def test_reproducible_hook_grasp(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/PushPullHook2D-v0")
        self.addCleanup(env.close)
        agent = load_agent("planner", "PushPullHook2D")
        observation, info = env.reset(seed=1)
        policies = [
            agent(observation_space=env.observation_space, action_space=env.action_space, seed=1)
            for _ in range(2)
        ]
        state = env.observation_space.devectorize(observation)
        hook = state.get_object_from_name("hook")
        for _ in range(100):
            action = policies[0].act(observation, info)
            np.testing.assert_array_equal(action, policies[1].act(observation, info))
            observation, _, done, _, info = env.step(action)
            if done:
                break
        final = env.observation_space.devectorize(observation)
        self.assertTrue(done)
        self.assertGreater(abs(final.get(hook, "x") - state.get(hook, "x")), 0.1)
