"""Checks for benchmark scoring, episode boundaries, and agent loading."""

import unittest
from unittest.mock import patch

import gymnasium as gym
import numpy as np

from benchmarks.ClutteredRetrieval2D.random_agent import Agent
from kinder_benchmark.cli import main
from kinder_benchmark.evaluation import ENV_ID, EpisodeResult, evaluate, load_agent, summarize
from kinder_benchmark.visualization import VisualizationClosed


class SmallEnv(gym.Env):
    """Seed 0 succeeds after two actions; other seeds require truncation."""

    def __init__(self):
        self.observation_space = gym.spaces.Box(-10, 10, shape=(1,))
        self.action_space = gym.spaces.Box(-1, 1, shape=(1,))
        self.seeds = []
        self.closed = False

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self.seeds.append(seed)
        self.steps = 0
        return np.array([seed], dtype=np.float32), {}

    def step(self, action):
        self.steps += 1
        success = self.seeds[-1] == 0 and self.steps == 2
        return np.zeros(1, dtype=np.float32), 2.0, success, False, {}

    def close(self):
        self.closed = True

    def render(self):
        return np.zeros((20, 40, 3), dtype=np.uint8)


class EvaluationTests(unittest.TestCase):
    def test_returns_seeds_success_and_timeout(self):
        env = SmallEnv()
        factory = unittest.mock.Mock(side_effect=Agent)
        with patch("kinder.register_all_environments"), patch(
            "kinder.make", return_value=gym.wrappers.TimeLimit(env, max_episode_steps=3)
        ) as make:
            results = evaluate(factory, episodes=2, max_steps=3, progress=False)
        make.assert_called_once_with(ENV_ID, max_episode_steps=3)
        self.assertEqual(env.seeds, [0, 1])
        self.assertEqual(factory.call_count, 2)
        self.assertEqual([r.reward for r in results], [4.0, 6.0])
        self.assertEqual([r.steps for r in results], [2, 3])
        self.assertEqual([r.terminated for r in results], [True, False])
        self.assertEqual([r.truncated for r in results], [False, True])
        self.assertEqual(summarize(results)["average_reward"], 5.0)
        self.assertEqual(summarize(results)["success_rate"], 0.5)
        self.assertTrue(env.closed)

    def test_closes_environment_when_agent_fails(self):
        env = SmallEnv()
        with patch("kinder.register_all_environments"), patch("kinder.make", return_value=env):
            with self.assertRaisesRegex(RuntimeError, "agent failed"):
                evaluate(unittest.mock.Mock(side_effect=RuntimeError("agent failed")))
        self.assertTrue(env.closed)

    def test_viewer_opens_before_environment_and_closes_if_creation_fails(self):
        with patch("kinder.register_all_environments"), patch(
            "kinder_benchmark.evaluation.Viewer"
        ) as viewer:
            def make(*args, **kwargs):
                viewer.assert_called_once()
                raise RuntimeError("environment creation failed")

            with patch("kinder.make", side_effect=make):
                with self.assertRaisesRegex(RuntimeError, "environment creation failed"):
                    evaluate(Agent, render=True)
            viewer.return_value.close.assert_called_once()

    def test_rendering_preserves_episode_results(self):
        runs = []
        for render in (False, True):
            env = SmallEnv()
            with patch("kinder.register_all_environments"), patch(
                "kinder.make", return_value=gym.wrappers.TimeLimit(env, max_episode_steps=3)
            ), patch("kinder_benchmark.evaluation.Viewer") as viewer:
                runs.append(evaluate(Agent, episodes=2, max_steps=3, render=render, progress=False))
            self.assertTrue(env.closed)
            if render:
                self.assertEqual(viewer.return_value.wait_for_step.call_count, 5)
                self.assertEqual(viewer.return_value.draw.call_count, 7)
                viewer.return_value.close.assert_called_once()
            else:
                viewer.assert_not_called()
        self.assertEqual(runs[0], runs[1])

    def test_quitting_paused_viewer_closes_environment_without_taking_action(self):
        env = SmallEnv()
        with patch("kinder.register_all_environments"), patch(
            "kinder.make", return_value=env
        ), patch("kinder_benchmark.evaluation.Viewer") as viewer:
            viewer.return_value.wait_for_step.side_effect = VisualizationClosed
            with self.assertRaises(VisualizationClosed):
                evaluate(Agent, render=True, paused=True)
            viewer.return_value.close.assert_called_once()
        self.assertEqual(env.steps, 0)
        self.assertTrue(env.closed)

    def test_random_agent_is_reproducible(self):
        agents = [
            Agent(
                observation_space=None,
                action_space=gym.spaces.Box(-1, 1, shape=(5,)),
                seed=42,
            )
            for _ in range(2)
        ]
        for _ in range(10):
            np.testing.assert_array_equal(agents[0].act(None, {}), agents[1].act(None, {}))

    def test_agent_discovery_and_invalid_settings(self):
        self.assertIs(load_agent("random"), Agent)
        for name in ("../random", "missing"):
            with self.assertRaises(ValueError):
                load_agent(name)
        for settings in ({"episodes": 0}, {"max_steps": 0}, {"workers": 0}, {"seed": -1}):
            with self.assertRaises(ValueError):
                evaluate(Agent, **settings)

    def test_command_defaults_to_ten_scenes(self):
        result = EpisodeResult(seed=0, reward=-1000.0, steps=1000, terminated=False, truncated=True)
        with patch("sys.argv", ["kinder-bench", "--agent", "random"]), patch(
            "kinder_benchmark.cli.evaluate", return_value=[result]
        ) as run, patch("builtins.print"):
            main()
        run.assert_called_once_with(
            Agent, env_id=ENV_ID, episodes=10, max_steps=1000, seed=0,
            seeds=None, workers=1, render=False, fps=20, paused=False, timeout=None,
        )

    def test_explicit_seed_selection_preserves_order(self):
        env = SmallEnv()
        with patch("kinder.register_all_environments"), patch(
            "kinder.make", return_value=gym.wrappers.TimeLimit(env, max_episode_steps=3)
        ):
            results = evaluate(Agent, seeds=[7, 0, 3], max_steps=3, progress=False)
        self.assertEqual(env.seeds, [7, 0, 3])
        self.assertEqual([r.seed for r in results], [7, 0, 3])
        self.assertEqual([r.reward for r in results], [6.0, 4.0, 6.0])
        for seeds in ([], [-1], [0, 0]):
            with self.assertRaises(ValueError):
                evaluate(Agent, seeds=seeds)


if __name__ == "__main__":
    unittest.main()
