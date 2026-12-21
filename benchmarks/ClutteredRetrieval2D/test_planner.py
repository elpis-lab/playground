"""Validate the planner's geometry against KinDER and its action interpolation."""

import unittest

import kinder
import numpy as np
from kinder.envs.kinematic2d.object_types import Kinematic2DRobotEnvTypeFeatures
from kinder.envs.kinematic2d.utils import (
    create_walls_from_world_boundaries,
    get_suctioned_objects,
    snap_suctioned_objects,
)
from kinder.envs.utils import state_2d_has_collision
from relational_structs.utils import create_state_from_dict

from benchmarks.ClutteredRetrieval2D.planner_agent.geometry import World, difference
from benchmarks.ClutteredRetrieval2D.planner_agent.main import Agent
from benchmarks.ClutteredRetrieval2D.planner_agent.motion import edge, interpolate, plan


class PlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make("kinder/ClutteredRetrieval2D-o10-v0")
        self.addCleanup(self.env.close)
        obs, _ = self.env.reset(seed=0)
        self.state = self.env.observation_space.devectorize(obs)
        self.agent = Agent(
            observation_space=self.env.observation_space,
            action_space=self.env.action_space,
            seed=0,
        )

    def test_grasps_attach_only_the_requested_object(self):
        world = World(self.state)
        robot = world.objects["robot"]
        grasps = self.agent.grasps(world, "target_block")
        self.assertTrue(grasps)
        for q in grasps:
            state = self.state.copy()
            for feature, value in zip(("x", "y", "theta", "arm_joint"), q):
                state.set(robot, feature, value)
            state.set(robot, "vacuum", 1.0)
            held = {obj.name for obj, _ in get_suctioned_objects(state, robot)}
            self.assertEqual(held, {"target_block"})

    def test_safe_configurations_match_environment_collision_checks(self):
        world = World(self.state)
        grasp = self.agent.grasps(world, "target_block")[0]
        robot = world.objects["robot"]
        walls = create_walls_from_world_boundaries(0, 0, 2.5, 2.5, -.05, -.05, .05, .05)
        wall_state = create_state_from_dict(walls, Kinematic2DRobotEnvTypeFeatures)
        rng = np.random.default_rng(123)
        for carrying in (False, True):
            model = World(self.state, held="target_block", grasp=grasp) if carrying else world
            full = self.state.copy()
            full.data.update(wall_state.data)
            held = []
            if carrying:
                for feature, value in zip(("x", "y", "theta", "arm_joint"), grasp):
                    full.set(robot, feature, value)
                full.set(robot, "vacuum", 1.0)
                held = get_suctioned_objects(full, robot)
            moving = {robot} | {obj for obj, _ in held}
            checked = 0
            for _ in range(100):
                q = np.array([
                    rng.uniform(.11, 2.39), rng.uniform(.11, 2.39),
                    rng.uniform(-np.pi, np.pi), rng.uniform(.1, .2),
                ])
                if model.collision(q):
                    continue  # The model deliberately includes a safety margin.
                for feature, value in zip(("x", "y", "theta", "arm_joint"), q):
                    full.set(robot, feature, value)
                if held:
                    snap_suctioned_objects(full, robot, held)
                self.assertFalse(state_2d_has_collision(full, moving, set(full) - moving, {}))
                checked += 1
            self.assertGreater(checked, 20)

    def test_interpolation_respects_action_bounds_across_angle_wrap(self):
        start = np.array([.2, .3, np.pi - .01, .1])
        end = np.array([1.5, .6, -np.pi + .02, .2])
        previous = start
        for q in interpolate(start, end, self.agent.limits):
            self.assertTrue(np.all(np.abs(difference(previous, q)) <= self.agent.limits + 1e-8))
            previous = q
        np.testing.assert_allclose(previous, end)

    def test_can_escape_valid_start_inside_clearance_buffer(self):
        # These seeds failed in the 1,000-scene evaluation: their positive gaps
        # are smaller than 0.0002. No seed-specific behavior belongs in the agent.
        for seed, blocker in ((96, "obstruction0"), (232, "obstruction2"), (249, "obstruction5")):
            with self.subTest(seed=seed):
                observation, _ = self.env.reset(seed=seed)
                state = self.env.observation_space.devectorize(observation)
                # Isolate the offending pair. Other clutter can prevent a direct
                # translation independently of the start-clearance regression.
                for obj in list(state):
                    if obj.name.startswith("obstruction") and obj.name != blocker:
                        del state.data[obj]
                world = World(state)
                grasp = self.agent.grasps(world, "target_block")[0]
                carrying = World(state, held="target_block", grasp=grasp)
                self.assertTrue(carrying.collision(grasp))
                self.assertFalse(carrying.collision(grasp, margin=0.0))
                escape = None
                for angle in np.linspace(-np.pi, np.pi, 32, endpoint=False):
                    goal = grasp.copy()
                    goal[:2] += .03 * np.array([np.cos(angle), np.sin(angle)])
                    if (carrying.connected(grasp, goal)
                            and edge(carrying, grasp, goal, self.agent.limits) is not None):
                        escape = goal
                        break
                self.assertIsNotNone(escape)
                path = plan(carrying, grasp, escape, self.agent.limits,
                            np.random.default_rng(seed), iterations=0)
                self.assertIsNotNone(path)
                self.assertTrue(all(not carrying.collision(q) for q in path[1:]))

    def test_real_start_overlap_is_still_rejected(self):
        observation, _ = self.env.reset(seed=96)
        state = self.env.observation_space.devectorize(observation)
        for obj in list(state):
            if obj.name.startswith("obstruction") and obj.name != "obstruction0":
                del state.data[obj]
        world = World(state)
        grasp = self.agent.grasps(world, "target_block")[0]
        carrying = World(state, held="target_block", grasp=grasp)
        toward = world.rectangles["obstruction0"][0] - world.rectangles["target_block"][0]
        start = grasp.copy()
        start[:2] += .01 * toward / np.linalg.norm(toward)
        goal = grasp.copy()
        goal[:2] -= .1 * toward / np.linalg.norm(toward)
        self.assertTrue(carrying.collision(start, margin=0.0))
        self.assertFalse(carrying.collision(goal))
        self.assertTrue(carrying.connected(start, goal))
        self.assertIsNone(plan(carrying, start, goal, self.agent.limits,
                               np.random.default_rng(0), iterations=0))


if __name__ == "__main__":
    unittest.main()
