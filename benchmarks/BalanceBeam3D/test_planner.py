"""Control-contract, contact-dwell and failed-pick recovery regression tests."""

from pathlib import Path
import unittest

import kinder
import numpy as np

from .planner_agent import Agent


class BalancePlannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        kinder.register_all_environments()
        cls.env = kinder.make("kinder/BalanceBeam3D-o3-v0")

    @classmethod
    def tearDownClass(cls):
        cls.env.close()
        del cls.env

    def setUp(self):
        self.observation, self.info = self.env.reset(seed=0)
        self.agent = Agent(
            observation_space=self.env.observation_space,
            action_space=self.env.action_space,
            seed=0,
        )

    def test_actions_are_valid_and_do_not_mutate_observation(self):
        before = self.observation.copy()
        for _ in range(10):
            action = self.agent.act(self.observation, self.info)
            self.assertTrue(self.env.action_space.contains(action))
        np.testing.assert_array_equal(before, self.observation)

    def test_failed_lift_retries_before_transport(self):
        self.agent.act(self.observation, self.info)
        self.agent.index = 4
        self.agent.elapsed = 0
        action = self.agent.act(self.observation, self.info)
        self.assertEqual(self.agent.index, 0)
        self.assertEqual(self.agent.retries, 1)
        self.assertEqual(action[-1], 0.0)

    def test_dropped_cube_restarts_pick_during_transport(self):
        self.agent.act(self.observation, self.info)
        self.agent.index = 20
        self.agent.elapsed = 12
        action = self.agent.act(self.observation, self.info)
        self.assertEqual(self.agent.index, 16)
        self.assertEqual(self.agent.elapsed, 1)
        self.assertEqual(self.agent.retries, 1)
        self.assertEqual(action[-1], 0.0)

    def test_contact_during_closing_does_not_deadlock(self):
        self.agent.act(self.observation, self.info)
        self.agent.index = 2
        self.agent.elapsed = self.agent.dwell = 0
        # Unchanged observations deliberately cannot meet this joint target.
        # Closing must still finish; the lift then checks actual object motion.
        for _ in range(25):
            self.agent.act(self.observation, self.info)
        self.assertEqual(self.agent.index, 3)

    def test_motion_timeout_is_bounded(self):
        for _ in range(300):
            self.agent.act(self.observation, self.info)
        self.assertTrue(self.agent.failed)
        self.assertEqual(self.agent.failure_reason, "motion_timeout")
        np.testing.assert_array_equal(
            self.agent.act(self.observation, self.info), np.zeros(11)
        )

    def test_release_occurs_above_goal_volume(self):
        # Let KinDER configure the headless backend before importing MuJoCo.
        import mujoco

        self.agent.act(self.observation, self.info)
        path = (
            Path(kinder.__file__).parent
            / "envs/dynamic3d/models/stanford_tidybot/tidybot.xml"
        )
        # This independent model only verifies IK geometry, not the live world.
        model = mujoco.MjModel.from_xml_path(str(path))
        data = mujoco.MjData(model)
        site = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_SITE, "pinch_site")
        for base in (0, 8, 16):
            above, holding, _ = self.agent.queue[base + 4]
            release, opening, _ = self.agent.queue[base + 5]
            np.testing.assert_array_equal(above, release)
            self.assertEqual(holding, 1.0)
            self.assertEqual(opening, 0.0)
            data.qpos[:10] = release
            mujoco.mj_forward(model, data)
            self.assertGreater(data.site_xpos[site, 2], 0.30)


if __name__ == "__main__":
    unittest.main()
