"""Measure releases and settling in addition to the permissive task flag.

This validation harness alone can inspect simulator state; the policy cannot.
"""

import argparse
import json
from pathlib import Path
import time

import kinder
import numpy as np

from .planner_agent import Agent, CUBES

ENVIRONMENT = "kinder/BalanceBeam3D-o3-v0"
MAX_STEPS = 1500
SETTLING_STEPS = 100


def beam_contacts(core):
    """Return cube/beam contacts from the evaluator's diagnostic simulator."""
    sim = core._robot_env.sim
    model, data = sim.model.mj_model, sim.data.mj_data
    touching = {name: False for name in CUBES}
    pairs = set()
    for contact in data.contact[: data.ncon]:
        bodies = tuple(
            model.body(model.geom_bodyid[geom]).name
            for geom in (contact.geom1, contact.geom2)
        )
        if "seesaw_1_beam" in bodies:
            pairs.add(tuple(sorted(bodies)))
            for name in CUBES:
                if name in bodies:
                    touching[name] = True
    return touching, sorted(pairs)


def evaluate(env, seed):
    observation, info = env.reset(seed=seed)
    agent = Agent(
        observation_space=env.observation_space,
        action_space=env.action_space,
        seed=seed,
    )
    first_success = None
    settling_steps = 0
    start = time.monotonic()
    for step in range(1, MAX_STEPS + 1):
        before = observation.copy()
        action = agent.act(observation, info)
        assert np.array_equal(observation, before)
        assert env.action_space.contains(action)
        observation, _, done, truncated, info = env.step(action)
        if done and first_success is None:
            first_success = step
        if agent.index >= len(agent.queue):
            settling_steps += 1
        if settling_steps >= SETTLING_STEPS or truncated or agent.failed:
            break

    state = env.observation_space.devectorize(observation)
    core = env.unwrapped._object_centric_env
    angle = core._objects_dict["seesaw_1"].get_beam_tilt_angle_degrees()
    cubes = {
        obj.name: {
            field: float(state.get(obj, field))
            for field in ("x", "y", "z", "vx", "vy", "vz")
        }
        for obj in state
        if obj.name in CUBES
    }
    stationary = all(
        np.linalg.norm([cube[field] for field in ("vx", "vy", "vz")]) < 0.01
        for cube in cubes.values()
    )
    touching, contact_pairs = beam_contacts(core)
    stable_success = bool(
        done
        and settling_steps >= SETTLING_STEPS
        and stationary
        and all(touching.values())
        and abs(angle) < 5
    )
    return {
        "seed": seed,
        "first_task_success_step": first_success,
        "steps": step,
        "controller_complete": agent.index >= len(agent.queue),
        "controller_phase": agent.index,
        "failed_pick_retries": agent.retries,
        "failure_reason": agent.failure_reason,
        "settling_steps": settling_steps,
        "stable_success": stable_success,
        "beam_tilt_degrees": angle,
        "cube_beam_contacts": touching,
        "beam_contact_body_pairs": contact_pairs,
        "cubes": cubes,
        "seconds": time.monotonic() - start,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 10])
    parser.add_argument("--output", type=Path, default=Path("/tmp/balance-validation.json"))
    args = parser.parse_args()
    kinder.register_all_environments()
    env = kinder.make(ENVIRONMENT, max_episode_steps=MAX_STEPS)
    results = []
    try:
        for seed in args.seeds:
            row = evaluate(env, seed)
            results.append(row)
            print(json.dumps(row), flush=True)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            report = {
                "environment": ENVIRONMENT,
                "max_steps": MAX_STEPS,
                "settling_steps_required": SETTLING_STEPS,
                "episodes": results,
            }
            args.output.write_text(json.dumps(report, indent=2) + "\n")
    finally:
        env.close()


if __name__ == "__main__":
    main()
