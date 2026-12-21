"""Measure partial transfers from the final observation of a rollout."""

import argparse

import kinder
import numpy as np

from .planner_agent import Agent


def count_transfers(state):
    """Count cube centers in the upright tray's goal box with 1 cm tolerance."""
    target = state[state.get_object_from_name("bin_green_0")][:3]
    cubes = np.array([state[o][:3] for o in state if o.name.startswith("cube_")])
    offset = cubes - target - [0, 0, 0.0425]
    return int(np.all(np.abs(offset) <= [0.195, 0.12, 0.0225], axis=1).sum())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cubes", type=int, choices=[10, 20, 30, 40, 50, 100], default=100)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--max-steps", type=int, default=400)
    args = parser.parse_args()
    kinder.register_all_environments()
    env = kinder.make(f"kinder/ScoopPour3D-o{args.cubes}-v0", max_episode_steps=args.max_steps)
    try:
        obs, info = env.reset(seed=args.seed)
        agent = Agent(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=args.seed,
        )
        for step in range(1, args.max_steps + 1):
            obs, _, done, truncated, info = env.step(agent.act(obs, info))
            if done or truncated or step == args.max_steps:
                count = count_transfers(env.observation_space.devectorize(obs))
                print(f"seed={args.seed} steps={step} transferred={count} success={done}")
                break
    finally:
        env.close()


if __name__ == "__main__":
    main()
