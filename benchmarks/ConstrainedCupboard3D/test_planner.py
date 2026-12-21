"""Check released rods after withdrawal from the shelf."""

import unittest
from types import SimpleNamespace

import kinder
import numpy as np

from . import planner_agent
from .planner_agent import Agent


class PoseState:
    """Minimal object poses for geometry checks without a physics rollout."""

    def __init__(self, **poses):
        self.poses = poses
        self.objects = {
            name: SimpleNamespace(name=name) for name in poses
        }

    def __iter__(self):
        return iter(self.objects.values())

    def get_object_from_name(self, name):
        return self.objects[name]

    def get(self, obj, field):
        return self.poses[obj.name][field]


class CupboardGeometryTests(unittest.TestCase):
    def test_grasp_tracks_tilt_and_side_rotation(self):
        # A 30-degree upward tilt followed by a 90-degree turn about z.
        half_tilt = np.pi / 12
        half_turn = np.pi / 4
        tilted = (
            np.cos(half_turn) * np.cos(half_tilt),
            np.cos(half_turn) * np.sin(half_tilt),
            np.sin(half_turn) * np.sin(half_tilt),
            np.sin(half_turn) * np.cos(half_tilt),
        )
        # Turning onto another face around local y leaves the long axis
        # pointing along world y, despite nonzero quaternion qy.
        on_side = (np.sqrt(0.5), 0.0, np.sqrt(0.5), 0.0)
        center = np.array([1.0, 0.2, 0.2])
        for quaternion, expected_axis in (
            (tilted, [-np.sqrt(3) / 2, 0.0, 0.5]),
            (on_side, [0.0, 1.0, 0.0]),
        ):
            with self.subTest(quaternion=quaternion):
                state = PoseState(cuboid_0={
                    **dict(zip(("x", "y", "z"), center)),
                    **dict(zip(("qw", "qx", "qy", "qz"), quaternion)),
                })
                rod = state.get_object_from_name("cuboid_0")
                np.testing.assert_allclose(
                    planner_agent.long_axis(state, rod), expected_axis, atol=1e-12
                )
                point, yaw = planner_agent.grasp_choice(state, rod)
                offset = point - center
                # The grasp lies on the observed rod, away from its centre
                # and inside its 15 cm half-length, including its elevation.
                np.testing.assert_allclose(
                    np.cross(offset, expected_axis), 0.0, atol=1e-12
                )
                self.assertGreater(np.linalg.norm(offset), 0.10)
                self.assertLess(np.linalg.norm(offset), 0.15)
                horizontal_axis = np.asarray(expected_axis[:2])
                horizontal_axis /= np.linalg.norm(horizontal_axis)
                alignment = np.dot([np.cos(yaw), np.sin(yaw)], horizontal_axis)
                self.assertAlmostEqual(abs(alignment), 1.0)

    def test_grasp_uses_clear_end_when_other_rod_blocks_near_end(self):
        state = PoseState(
            cuboid_0=dict(x=1.0, y=0.0, z=0.015,
                          qw=np.sqrt(0.5), qx=0.0, qy=0.0, qz=np.sqrt(0.5)),
            cuboid_1=dict(x=0.875, y=0.0, z=0.015,
                          qw=1.0, qx=0.0, qy=0.0, qz=0.0),
        )
        point, _ = planner_agent.grasp_choice(
            state, state.get_object_from_name("cuboid_0")
        )
        self.assertGreater(point[0], 1.0)
        np.testing.assert_allclose(point[1:], [0.0, 0.015], atol=1e-12)

    def test_placed_requires_correct_shelf_and_inclusive_region_bounds(self):
        for count, index, cupboard_index, floor in (
            (2, 0, 1, 0.02),
            (3, 0, 0, 0.14),
            (4, 3, 3, 0.02),
        ):
            rod_name = f"cuboid_{index}"
            state = PoseState(**{
                rod_name: dict(x=2.0, y=0.0, z=floor + 0.015),
                f"cupboard_{cupboard_index}": dict(x=2.0, y=0.0, z=0.0),
            })
            for field, value, expected in (
                ("x", 1.849, False), ("x", 1.85, True),
                ("x", 2.15, True), ("x", 2.151, False),
                ("y", -0.051, False), ("y", -0.05, True),
                ("y", 0.05, True), ("y", 0.051, False),
                ("z", floor - 0.001, False), ("z", floor, True),
                ("z", floor + 0.4, True), ("z", floor + 0.401, False),
            ):
                with self.subTest(count=count, field=field, value=value):
                    state.poses[rod_name] = dict(x=2.0, y=0.0, z=floor + 0.015)
                    state.poses[rod_name][field] = value
                    self.assertEqual(planner_agent.placed(state, index, count), expected)


class CupboardPlannerTests(unittest.TestCase):
    def assert_recovers_seed(self, count, seed):
        kinder.register_all_environments()
        env = kinder.make(f"kinder/ConstrainedCupboard3D-o{count}-v0")
        self.addCleanup(env.close)
        obs, info = env.reset(seed=seed)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=seed,
        )
        for _ in range(7000):
            action = agent.act(obs, info)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            if terminated:
                return
        self.fail(f"Planner did not solve o{count} seed {seed} within 7000 steps")

    def test_recovers_two_rod_tilted_grasp(self):
        self.assert_recovers_seed(count=2, seed=201)

    def test_recovers_rod_lodged_below_target_shelf(self):
        self.assert_recovers_seed(count=3, seed=96)

    def test_two_rods_stack_on_shared_shelf(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/ConstrainedCupboard3D-o2-v0")
        self.addCleanup(env.close)
        obs, info = env.reset(seed=0)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=0,
        )
        for _ in range(1000):
            action = agent.act(obs, info)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, _, info = env.step(action)
            if agent.target is None:
                break
        self.assertIsNone(agent.target)
        self.assertTrue(terminated)
        state = env.observation_space.devectorize(obs)
        rods = [state.get_object_from_name(f"cuboid_{i}") for i in range(2)]
        heights = sorted(state.get(rod, "z") for rod in rods)
        np.testing.assert_allclose(heights, [0.035, 0.065], atol=0.002)
        for rod in rods:
            velocity = [state.get(rod, axis) for axis in ("vx", "vy", "vz")]
            self.assertLess(np.linalg.norm(velocity), 0.01)

    def test_rod_settles_on_bottom_shelf(self):
        kinder.register_all_environments()
        env = kinder.make("kinder/ConstrainedCupboard3D-o1-v0")
        self.addCleanup(env.close)
        obs, info = env.reset(seed=1)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=1,
        )

        # The standard evaluator stops when the centre crosses the shelf
        # edge. Continue the same commands to check the actual placement.
        released = False
        for _ in range(1000):
            before = obs.copy()
            action = agent.act(obs, info)
            np.testing.assert_array_equal(obs, before)
            self.assertTrue(env.action_space.contains(action))
            obs, _, terminated, truncated, info = env.step(action)
            self.assertFalse(truncated)
            state = env.observation_space.devectorize(obs)
            rod = state.get_object_from_name("cuboid_0")
            if action[-1] == 0 and state.get(rod, "x") > 1.75:
                released = True
            if terminated:
                self.assertTrue(released)
            if agent.target is None:
                break
        else:
            self.fail("Planner did not withdraw")

        self.assertTrue(terminated)
        cupboard = state.get_object_from_name("cupboard_1")
        self.assertGreater(state.get(rod, "x"), state.get(cupboard, "x") - 0.10)
        self.assertAlmostEqual(
            state.get(rod, "y"), state.get(cupboard, "y"), delta=0.01
        )
        # 2 cm shelf thickness plus half the 3 cm rod cross-section.
        self.assertAlmostEqual(state.get(rod, "z"), 0.035, delta=0.002)
        velocity = [state.get(rod, axis) for axis in ("vx", "vy", "vz")]
        self.assertLess(np.linalg.norm(velocity), 0.01)


if __name__ == "__main__":
    unittest.main()
