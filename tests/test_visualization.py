"""Exercise viewer controls using SDL's offscreen display."""

import os
import unittest
from unittest.mock import patch

import numpy as np

from kinder_benchmark.visualization import Viewer, VisualizationClosed


class ViewerTests(unittest.TestCase):
    def setUp(self):
        settings = patch.dict(os.environ, {"SDL_VIDEODRIVER": "dummy"})
        settings.start()
        self.addCleanup(settings.stop)
        self.viewer = Viewer("Test viewer", paused=True, fps=1000)
        self.addCleanup(self.viewer.close)
        self.viewer.draw(np.zeros((40, 80, 3), dtype=np.uint8), seed=0, step=0, total_reward=0)
        self.pygame = self.viewer.pygame

    def key(self, key):
        return self.pygame.event.Event(self.pygame.KEYDOWN, key=key)

    def test_frame_preserves_aspect_ratio(self):
        self.assertEqual(self.viewer.surface.get_size(), (900, 450))

    def test_pause_single_step_then_resume(self):
        with patch.object(self.pygame.event, "get", side_effect=[
            [], [self.key(self.pygame.K_n)],
        ]) as events:
            self.viewer.wait_for_step()
        self.assertEqual(events.call_count, 2)
        self.assertTrue(self.viewer.paused)
        with patch.object(self.pygame.event, "get", return_value=[self.key(self.pygame.K_SPACE)]):
            self.viewer.wait_for_step()
        self.assertFalse(self.viewer.paused)

    def test_quit_and_escape_work_while_paused(self):
        for event in (self.pygame.event.Event(self.pygame.QUIT), self.key(self.pygame.K_ESCAPE)):
            with patch.object(self.pygame.event, "get", return_value=[event]):
                with self.assertRaises(VisualizationClosed):
                    self.viewer.wait_for_step()
