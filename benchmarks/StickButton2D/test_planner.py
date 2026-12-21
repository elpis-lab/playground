"""Contact, attachment, and collision regression checks for the stick planner."""
import unittest
import numpy as np
import kinder
from kinder.envs.kinematic2d.utils import get_suctioned_objects, snap_suctioned_objects
from kinder.envs.utils import state_2d_has_collision
from .planner_agent import Agent, World

class StickPlannerTests(unittest.TestCase):
    def setUp(self):
        kinder.register_all_environments()
        self.env = kinder.make('kinder/StickButton2D-b3-v0', max_episode_steps=200)
        self.addCleanup(self.env.close)
        self.obs, self.info = self.env.reset(seed=3)
        self.agent = Agent(observation_space=self.env.observation_space,
                           action_space=self.env.action_space, seed=3)

    def test_unattached_vacuum_is_released(self):
        state = self.env.observation_space.devectorize(self.obs)
        robot = next(o for o in state if o.name=='robot')
        # Test observation feedback without modifying the evaluation environment.
        state.set(robot, 'vacuum', 1.)
        from unittest.mock import patch
        with patch.object(self.agent.observation_space, 'devectorize', return_value=state):
            action = self.agent.act(self.obs, {})
        np.testing.assert_array_equal(action, np.zeros(5))

    def test_tool_collision_model_matches_physics(self):
        state = self.env.observation_space.devectorize(self.obs)
        world = World(state)
        commands = self.agent.grasp(world)
        self.assertTrue(commands)
        grasp = commands[-1][0]
        robot = world.objects['robot']
        full = self.env.unwrapped._object_centric_env.full_state.copy()
        for f, value in zip(('x','y','theta','arm_joint'), grasp):
            full.set(robot, f, value)
        full.set(robot, 'vacuum', 1.)
        held = get_suctioned_objects(full, robot)
        self.assertEqual([o.name for o, _ in held], ['stick'])
        carrying = World(state, held='stick', grasp=grasp)
        self.assertFalse(carrying.collision(grasp))
        rng = np.random.default_rng(9)
        accepted = 0
        for _ in range(200):
            q = np.array([rng.uniform(.11,3.39),rng.uniform(.11,1.14),
                          rng.uniform(-np.pi,np.pi),rng.uniform(.1,.2)])
            if carrying.collision(q):
                continue
            for f,value in zip(('x','y','theta','arm_joint'),q):
                full.set(robot,f,value)
            snap_suctioned_objects(full,robot,held)
            moving={robot, world.objects['stick']}
            self.assertFalse(state_2d_has_collision(full,moving,set(full)-moving,{}))
            accepted+=1
        self.assertGreater(accepted,5)
        outside=grasp.copy(); outside[1]=1.2
        self.assertTrue(carrying.collision(outside))
        for button in state:
            if not button.name.startswith('button'):
                continue
            goals = self.agent.button_goals(carrying, button)
            self.assertTrue(goals)
            for f, value in zip(('x', 'y', 'theta', 'arm_joint'), goals[0]):
                full.set(robot, f, value)
            snap_suctioned_objects(full, robot, held)
            self.assertTrue(state_2d_has_collision(
                full, {button}, {robot, world.objects['stick']}, {}, ignore_z_orders=True,
            ))

    def test_solves_scene_and_observations_are_unchanged(self):
        obs,info=self.obs,self.info
        for _ in range(200):
            before=obs.copy()
            action=self.agent.act(obs,info)
            np.testing.assert_array_equal(obs,before)
            self.assertTrue(self.env.action_space.contains(action))
            obs,_,terminated,truncated,info=self.env.step(action)
            if terminated or truncated:
                break
        self.assertTrue(terminated)
        state=self.env.observation_space.devectorize(obs)
        self.assertTrue(all(state.get(o,'color_g')>.5 for o in state if o.name.startswith('button')))
