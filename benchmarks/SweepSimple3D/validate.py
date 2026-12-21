"""Continue the release after the first success flag and measure settled cubes."""

import argparse
import json

import kinder
import numpy as np

from .planner_agent import Agent

SETTLING_STEPS = 81


def validate(seed, limit, env_id=Agent.benchmark_env_id):
    kinder.register_all_environments()
    if env_id not in kinder.get_env_classes()["SweepSimple3D"]["variants"]:
        raise ValueError(f"Unknown SweepSimple3D variant {env_id!r}")
    env = kinder.make(env_id, max_episode_steps=limit + SETTLING_STEPS)
    try:
        obs, info = env.reset(seed=seed)
        policy = Agent(observation_space=env.observation_space,
                       action_space=env.action_space, seed=seed, env_id=env_id)
        first = None
        for step in range(1, limit + SETTLING_STEPS + 1):
            action = policy.act(obs, info)
            assert env.action_space.contains(action)
            obs, _, done, truncated, info = env.step(action)
            if done and first is None:
                first = step
            finished = first is not None and step == first + SETTLING_STEPS
            if step % 500 == 0 or step in (first, limit) or finished or truncated:
                state = env.observation_space.devectorize(obs)
                cubes = np.array([state.data[o] for o in state if o.name.startswith("cube_")])
                settled = ((np.abs(cubes[:, 2] - .01) < .002)
                           & (np.linalg.norm(cubes[:, 7:10], axis=1) < .01))
                placed = policy.placed(cubes)
                print(json.dumps(dict(seed=seed, step=step, first_success=first,
                                      in_rectangle=int(placed.sum()),
                                      settled_in_rectangle=int((placed & settled).sum()),
                                      done=bool(done))), flush=True)
            if finished or truncated or (first is None and step == limit):
                break
    finally:
        env.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default=Agent.benchmark_env_id, help="Full SweepSimple3D ID")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--limit", type=int, default=7000)
    args = parser.parse_args()
    validate(args.seed, args.limit, args.env)
