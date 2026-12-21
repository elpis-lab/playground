"""Check packing and motion geometry against KinDER's actual rules."""

import unittest

import kinder
import numpy as np
from relational_structs.utils import create_state_from_dict

from kinder.envs.kinematic2d.object_types import Kinematic2DRobotEnvTypeFeatures
from kinder.envs.kinematic2d.utils import (
    create_walls_from_world_boundaries, get_suctioned_objects,
    is_inside_shelf, snap_suctioned_objects,
)
from kinder.envs.utils import state_2d_has_collision

from .planner_agent import Agent, World, rotation


class StoragePlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make("kinder/ClutteredStorage2D-b7-v0", max_episode_steps=1000)
        self.addCleanup(self.env.close)
        self.agent = Agent(
            observation_space=self.env.observation_space,
            action_space=self.env.action_space, seed=0,
        )

    def test_layout_satisfies_shelf_goal_without_overlaps(self):
        for seed in (0, 1, 3, 17):
            with self.subTest(seed=seed):
                observation, _ = self.env.reset(seed=seed)
                original = observation.copy()
                state = self.env.observation_space.devectorize(observation)
                world = World(state)
                packed = state.copy()
                for name, center, angle in self.agent.layout(world):
                    obj = world.objects[name]
                    lower_corner = center - rotation(angle) @ world.rectangles[name][2]
                    for feature, value in zip(("x", "y", "theta"), (*lower_corner, angle)):
                        packed.set(obj, feature, value)
                for obj in packed:
                    if obj.name.startswith("block"):
                        self.assertTrue(is_inside_shelf(packed, obj, world.objects["shelf"], {}))
                        obstacles = set(packed) - {obj, world.objects["robot"]}
                        self.assertFalse(state_2d_has_collision(packed, {obj}, obstacles, {}))
                np.testing.assert_array_equal(observation, original)

    def test_grasps_and_carried_geometry_agree_with_environment(self):
        observation, _ = self.env.reset(seed=0)
        state = self.env.observation_space.devectorize(observation)
        world = World(state)
        robot = world.objects["robot"]
        wall_dict = create_walls_from_world_boundaries(0, 0, 5, 3, -.05, -.05, .05, .05)
        walls = create_state_from_dict(wall_dict, Kinematic2DRobotEnvTypeFeatures)
        rng = np.random.default_rng(123)
        for name, _, angle in self.agent.layout(world):
            grasps = self.agent.grasps(world, name, angle)
            self.assertTrue(grasps)
            for grasp in grasps[::max(1, len(grasps) // 5)]:
                full = state.copy()
                full.data.update(walls.data)
                for feature, value in zip(("x", "y", "theta", "arm_joint"), grasp):
                    full.set(robot, feature, value)
                full.set(robot, "vacuum", 1.0)
                held = get_suctioned_objects(full, robot)
                self.assertEqual({obj.name for obj, _ in held}, {name})
                carrying = World(state, held=name, grasp=grasp)
                moving = {robot, world.objects[name]}
                safe = 0
                for _ in range(20):
                    q = np.array([rng.uniform(.21, 4.79), rng.uniform(.21, 2.79),
                                  rng.uniform(-np.pi, np.pi), rng.uniform(.2, .8)])
                    if carrying.collision(q):
                        continue
                    for feature, value in zip(("x", "y", "theta", "arm_joint"), q):
                        full.set(robot, feature, value)
                    snap_suctioned_objects(full, robot, held)
                    self.assertFalse(state_2d_has_collision(full, moving, set(full) - moving, {}))
                    safe += 1
                self.assertGreater(safe, 0)

    def test_solves_seven_block_scene_with_valid_actions(self):
        for seed in (2, 26, 153):
            with self.subTest(seed=seed):
                self.check_complete_scene(seed)

    def check_complete_scene(self, seed):
        observation, info = self.env.reset(seed=seed)
        agent = Agent(observation_space=self.env.observation_space,
                      action_space=self.env.action_space, seed=seed)
        for _ in range(1000):
            before = observation.copy()
            action = agent.act(observation, info)
            np.testing.assert_array_equal(observation, before)
            self.assertTrue(self.env.action_space.contains(action))
            observation, _, terminated, truncated, info = self.env.step(action)
            state = self.env.observation_space.devectorize(observation)
            self.assertLessEqual(len(get_suctioned_objects(
                state, state.get_object_from_name("robot")
            )), 1)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        state = self.env.observation_space.devectorize(observation)
        world = World(state)
        for obj in state:
            if obj.name.startswith("block"):
                self.assertTrue(is_inside_shelf(state, obj, world.objects["shelf"], {}))
