"""Measure seeded episodes and independently verify post-terminal settling."""

import json
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path
from statistics import fmean, pstdev

import kinder

from .planner_agent import Agent


def particle_counts(space, observation):
    """Count physical transfers and particles meeting the exact goal predicate."""
    state = space.devectorize(observation)
    particles = [obj for obj in state if obj.name.startswith("small_")]
    transferred = [obj for obj in particles
                   if state.get(obj, "x") > 1.75 and state.get(obj, "y") < .75]
    settled = [obj for obj in transferred
               if state.get(obj, "vx") ** 2 + state.get(obj, "vy") ** 2 < 1e-4]
    in_room = all(-.1 < state.get(obj, "x") < 3.6
                  and -.1 < state.get(obj, "y") < 3.1 for obj in settled)
    return len(transferred), len(settled), in_room


def evaluate_seed(seed):
    kinder.register_all_environments()
    env = kinder.make("kinder/DynScoopPour2D-o30-v0", max_episode_steps=2500)
    try:
        observation, info = env.reset(seed=seed)
        agent = Agent(observation_space=env.observation_space,
                      action_space=env.action_space, seed=seed)
        total_reward = 0.0
        for step in range(1, 2501):
            action = agent.act(observation, info)
            assert env.action_space.contains(action)
            observation, reward, terminated, truncated, info = env.step(action)
            total_reward += float(reward)
            if terminated or truncated:
                break
        episode = dict(seed=seed, reward=total_reward, steps=step,
                       terminated=bool(terminated), truncated=bool(truncated))
        first = particle_counts(env.observation_space, observation)
        physical = dict(seed=seed, transferred_at_first_done=first[0],
                        settled_at_first_done=first[1], continuation_steps=0)
        if terminated:
            # The simulator's terminal flag uses the previous observation.
            # Continue ordinary policy actions to inspect actual settled physics.
            counts = []
            for _ in range(100):
                observation, _, _, _, info = env.step(agent.act(observation, info))
                counts.append(particle_counts(env.observation_space, observation))
            physical.update(continuation_steps=100, settled_after_100=counts[-1][1],
                            minimum_settled_last_20=min(c[1] for c in counts[-20:]),
                            settled_particles_in_room=counts[-1][2],
                            physical_success=counts[-1][1] >= 15 and counts[-1][2])
        print(episode, physical, flush=True)
        return episode, physical
    finally:
        env.close()


def main():
    seeds = [0, 1, 10, 14]
    with ProcessPoolExecutor(max_workers=2,
                             mp_context=multiprocessing.get_context("spawn")) as pool:
        results = list(pool.map(evaluate_seed, seeds))
    episodes, physical = zip(*results)
    rewards = [episode["reward"] for episode in episodes]
    report = dict(
        environment="kinder/DynScoopPour2D-o30-v0", kindergarden=version("kindergarden"),
        agent="planner", first_seed=0, seeds=seeds, max_steps=2500, workers=2,
        summary=dict(episodes=len(episodes), average_reward=fmean(rewards),
                     reward_std=pstdev(rewards),
                     success_rate=fmean(ep["terminated"] for ep in episodes),
                     average_steps=fmean(ep["steps"] for ep in episodes)),
        episodes=episodes, physical_validation=physical,
    )
    target = Path(__file__).parent / "results/planner/DynScoopPour2D-o30-v0.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Saved {target}", flush=True)


if __name__ == "__main__":
    main()
