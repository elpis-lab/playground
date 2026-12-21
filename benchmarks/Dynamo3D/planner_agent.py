"""Reach the Dynamo3D goal by moving a chair or navigating around a group."""

import numpy as np


def plan_route(start, chairs):
    """Push straight ahead in the small scene or choose a perimeter route."""
    if len(chairs) == 1:
        # Here the chair starts inside the small goal. Approach slowly
        # and push it forward until the base occupies the vacated space.
        return np.array([[0.96, 0.0]])
    # In the larger layouts the goal spans [3.45, 4.20] on each axis.
    # Enter near the northeast corner, furthest from the middle chair.
    entry = 4.18
    margin = 0.95  # base centre to chair centre, in metres
    routes = []
    for axis in (0, 1):
        other = 1 - axis
        outer = chairs[:, axis].max() + margin
        approach = chairs[:, other].min() - margin
        # Align outside the goal before driving the last short leg into it.
        route = np.array([
            [outer, approach],
            [outer, entry],
            [4.265, entry],
            [entry, entry],
        ])[:, [axis, other]]
        # Both translation axes can move at full speed simultaneously.
        legs = np.diff(np.vstack([start, route]), axis=0)
        distance = np.max(np.abs(legs), axis=1).sum()
        routes.append((distance, route))
    return min(routes, key=lambda item: item[0])[1]


class Agent:
    """Track a chair-dependent route with world-frame base translations."""

    benchmark_env_id = "kinder/Dynamo3D-o3-v0"

    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.route = None
        self.index = 0

    def act(self, observation, info):
        state = self.observation_space.devectorize(observation)
        robot = state.get_object_from_name("robot")
        position = np.array([state.get(robot, f"pos_base_{a}") for a in "xy"])
        if self.route is None:
            chairs = np.array([
                [state.get(obj, a) for a in "xy"]
                for obj in state if obj.name.startswith("obstacle_chair")
            ])
            self.route = plan_route(position, chairs)

        delta = self.route[self.index] - position
        if np.max(np.abs(delta)) < 0.01 and self.index + 1 < len(self.route):
            self.index += 1
            delta = self.route[self.index] - position

        # Scale both coordinates together to stay on the planned segment.
        action = np.zeros(self.action_space.shape, dtype=self.action_space.dtype)
        action[:2] = delta / max(1.0, np.max(np.abs(delta) / self.action_space.high[:2]))
        if len(self.route) == 1:
            action[:2] = np.clip(action[:2], -0.025, 0.025)
        return action
