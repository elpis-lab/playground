"""Visualize KinDER ClutteredRetrieval2D with a selected agent.

Run: python -m benchmarks.ClutteredRetrieval2D.demo
Controls: Space = pause/resume, N = single step, R = new scene, Esc = quit.
The goal is to move the purple target block into the brown target region.
"""

import argparse

import kinder
import pygame

from kinder_benchmark.evaluation import ENV_ID, load_agent, print_problem
from kinder.envs.kinematic2d.clutteredretrieval2d import (
    ClutteredRetrieval2DEnvConfig,
)



def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=0, help="Initial scene/action seed")
    parser.add_argument("--fps", type=int, default=20, help="Maximum actions per second")
    parser.add_argument("--steps", type=int, default=1000, help="Steps before pausing")
    parser.add_argument("--paused", action="store_true", help="Start paused for inspection")
    parser.add_argument("--agent", default="random", help="Agent name, e.g. random or planner")
    args = parser.parse_args()
    if args.fps <= 0 or args.steps <= 0:
        parser.error("--fps and --steps must be positive")
    try:
        agent_class = load_agent(args.agent)
    except ValueError as exc:
        parser.error(str(exc))

    kinder.register_all_environments()
    env = kinder.make(
        ENV_ID,
        render_mode="rgb_array",
        # Lower image resolution keeps live rendering responsive.
        config=ClutteredRetrieval2DEnvConfig(render_dpi=200),
        max_episode_steps=args.steps,
    )
    try:
        print(f"Environment: {ENV_ID}\nAgent: {args.agent}", flush=True)
        print_problem(env)
        env.action_space.seed(args.seed)
        observation, info = env.reset(seed=args.seed)
        agent = agent_class(
            observation_space=env.observation_space,
            action_space=env.action_space,
            seed=args.seed,
        )
        pygame.display.init()
        pygame.font.init()
        font = pygame.font.Font(None, 24)
        screen = pygame.display.set_mode((800, 870))
        pygame.display.set_caption(ENV_ID)
        clock = pygame.time.Clock()
        paused = args.paused
        done = False
        running = True
        steps = 0
        total_reward = 0.0
        episode = 0
        frame = env.render()

        print("Goal: move the purple block into the brown region; red blocks are clutter.")
        print("Space: pause/resume | N: single step | R: new scene | Esc: quit")

        while running:
            single_step = False
            reset_requested = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        paused = not paused
                    elif event.key == pygame.K_n:
                        paused = True
                        single_step = True
                    elif event.key == pygame.K_r:
                        reset_requested = True
            if not running:
                break

            if reset_requested:
                episode += 1
                env.action_space.seed(args.seed + episode)
                observation, info = env.reset(seed=args.seed + episode)
                agent = agent_class(
                    observation_space=env.observation_space,
                    action_space=env.action_space,
                    seed=args.seed + episode,
                )
                steps, total_reward, done = 0, 0.0, False
                frame = env.render()
            elif not done and (not paused or single_step):
                action = agent.act(observation, info)
                observation, reward, terminated, truncated, info = env.step(action)

                steps += 1
                total_reward += float(reward)
                done = terminated or truncated
                frame = env.render()
                if done:
                    outcome = "Goal reached" if terminated else "Step limit reached"
                    print(f"{outcome}: {steps} steps, return {total_reward:.1f}. R resets.")

            # KinDER returns (height, width, RGB); Pygame expects (width, height, RGB).
            surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
            surface = pygame.transform.smoothscale(surface, (800, 800))
            screen.fill((245, 245, 245))
            screen.blit(surface, (0, 0))
            status = "Finished (R to reset)" if done else "Paused" if paused else "Running"
            lines = [
                f"{status} | Step {steps}/{args.steps} | Return {total_reward:.0f}",
                "Space: pause/resume | N: step | R: new scene | Esc: quit",
            ]
            for index, line in enumerate(lines):
                screen.blit(font.render(line, True, (30, 30, 30)), (12, 810 + index * 26))
            pygame.display.flip()
            clock.tick(args.fps)
    finally:
        env.close()
        pygame.quit()


if __name__ == "__main__":
    main()
