"""Regression checks against the actual Obstruction2D transition and goal rules."""
import unittest
import kinder
import numpy as np
from kinder.envs.kinematic2d.utils import get_suctioned_objects, is_on
from kinder_benchmark.evaluation import run_episode
from .planner_agent import Agent, World


class ObstructionPlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make('kinder/Obstruction2D-o2-v0', max_episode_steps=1000)
        self.addCleanup(self.env.close)
        self.agent = Agent(observation_space=self.env.observation_space,
                           action_space=self.env.action_space, seed=0)

    def test_grasps_attach_only_requested_object(self):
        for seed in (0, 5, 10):
            observation, _ = self.env.reset(seed=seed)
            state = self.env.observation_space.devectorize(observation)
            world = World(state)
            for name in ('target_block', 'obstruction0', 'obstruction1'):
                grasps = self.agent.grasps(world, name)
                self.assertTrue(grasps)
                for grasp in grasps:
                    hypothetical = state.copy()
                    robot = world.objects['robot']
                    for feature, value in zip(('x', 'y', 'theta', 'arm_joint'), grasp):
                        hypothetical.set(robot, feature, value)
                    hypothetical.set(robot, 'vacuum', 1.)
                    self.assertEqual({o.name for o, _ in get_suctioned_objects(hypothetical, robot)}, {name})

    def test_table_and_room_are_collision_obstacles(self):
        observation, _ = self.env.reset(seed=0)
        world = World(self.env.observation_space.devectorize(observation))
        self.assertTrue(world.collision(np.array([.5, .15, -np.pi/2, .1])))
        self.assertTrue(world.collision(np.array([1.7, .8, -np.pi/2, .1])))
        self.assertFalse(world.collision(world.q))

    def test_dense_table_and_wall_grasp(self):
        env = kinder.make('kinder/Obstruction2D-o4-v0', max_episode_steps=200)
        self.addCleanup(env.close)
        for seed in (1, 2):
            with self.subTest(seed=seed):
                self.assertTrue(run_episode(env, Agent, seed, 200).terminated)

    def test_solves_scene_without_mutating_observations(self):
        observation, info = self.env.reset(seed=0)
        for _ in range(100):
            before = observation.copy()
            action = self.agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(self.env.action_space.contains(action))
            observation, _, terminated, truncated, info = self.env.step(action)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        state = self.env.observation_space.devectorize(observation)
        objects = {o.name: o for o in state}
        self.assertTrue(is_on(state, objects['target_block'], objects['target_surface'], {}))
