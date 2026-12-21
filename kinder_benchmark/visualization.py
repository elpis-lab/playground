"""Display benchmark frames without changing episode or agent state."""

import os


class VisualizationClosed(Exception):
    """The user stopped the run before all requested episodes completed."""


class Viewer:
    """A paced RGB viewer with pause, single-step, and quit controls."""

    def __init__(self, title, *, fps=20, paused=False):
        # Frames are already rendered by the simulator. Keep SDL's window
        # surface in software so it does not create a competing GL context.
        os.environ.setdefault("SDL_FRAMEBUFFER_ACCELERATION", "0")
        os.environ.setdefault("SDL_RENDER_DRIVER", "software")
        import pygame

        self.pygame = pygame
        self.fps = fps
        self.paused = paused
        self.surface = None
        self.status = "Loading scene…"
        try:
            pygame.display.init()
            pygame.font.init()
            pygame.display.set_caption(title)
            self.screen = pygame.display.set_mode((900, 710))
            self.font = pygame.font.Font(None, 24)
            self.clock = pygame.time.Clock()
            self._paint()
            pygame.event.pump()
        except Exception:
            self.close()
            raise

    def draw(self, frame, *, seed, step, total_reward):
        pygame = self.pygame
        height, width = frame.shape[:2]
        scale = min(900 / width, 650 / height)
        size = (max(1, round(width * scale)), max(1, round(height * scale)))
        surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
        self.surface = pygame.transform.smoothscale(surface, size)
        self.status = f"Seed {seed} | Step {step} | Return {total_reward:.1f}"
        self._paint()

    def _paint(self):
        self.screen.fill((245, 245, 245))
        if self.surface is not None:
            self.screen.blit(self.surface, self.surface.get_rect(center=(450, 325)))
        state = "Paused" if self.paused else "Running"
        for index, line in enumerate((
            f"{state} | {self.status}",
            "Space: pause/resume | N: single step | Esc: quit",
        )):
            self.screen.blit(self.font.render(line, True, (30, 30, 30)), (12, 655 + index * 26))
        self.pygame.display.flip()

    def wait_for_step(self):
        """Pump events even while paused; return only when an action is requested."""
        pygame = self.pygame
        while True:
            single_step = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    raise VisualizationClosed
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        raise VisualizationClosed
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                    elif event.key == pygame.K_n:
                        self.paused = True
                        single_step = True
            self._paint()
            self.clock.tick(self.fps)
            if not self.paused or single_step:
                return

    def close(self):
        self.pygame.display.quit()
        self.pygame.font.quit()
