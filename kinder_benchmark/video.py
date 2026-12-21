"""Stream simulator frames to a labelled MP4 without changing the rollout."""

from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np


class VideoRecorder:
    """One episode per MP4, with a brief initial and final still."""

    def __init__(self, path, title, *, fps=60):
        from PIL import ImageFont

        self.path = Path(path)
        if self.path.suffix.lower() != ".mp4":
            raise ValueError("Video output must have an .mp4 extension")
        if self.path.exists():
            raise FileExistsError(f"Video already exists: {self.path}")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.title, self.fps = title.removeprefix("kinder/"), fps
        self.writer = None
        self.temporary = None
        self.last = None
        try:
            self.font = ImageFont.truetype("DejaVuSans.ttf", 16)
        except OSError:
            self.font = ImageFont.load_default()

    def render(self, env):
        """Draw the selected TidyBot camera, avoiding unused camera renders."""
        scene = getattr(env.unwrapped, "_object_centric_env", None)
        robot = getattr(scene, "_robot_env", None)
        sim = getattr(robot, "sim", None)
        context = getattr(sim, "_render_context_offscreen", None)
        camera = getattr(scene, "_render_camera_name", None)
        cameras = getattr(robot, "camera_names", [])
        if context is not None and cameras:
            import mujoco

            # Rendering flags only: the simulation model and state are unchanged.
            context.scn.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
            context.scn.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = False
            return sim.render(
                width=robot.camera_width, height=robot.camera_height,
                camera_name=camera if camera in cameras else cameras[0],
                depth=False, mode="offscreen",
            )
        return env.render()

    def _label(self, frame, seed, step, total_reward, status):
        from PIL import Image, ImageDraw

        picture = Image.fromarray(np.asarray(frame, dtype=np.uint8))
        # Keep native simulator pixels; add a separate caption area.
        width = max(640, picture.width)
        width += width % 2
        height = picture.height + 88
        height += height % 2
        canvas = Image.new("RGB", (width, height), (245, 245, 245))
        canvas.paste(picture, ((width - picture.width) // 2, 0))
        draw = ImageDraw.Draw(canvas)
        # Long task IDs are available in the filename; keep the caption legible.
        title = self.title if len(self.title) <= 65 else self.title.split("-", 1)[0]
        for index, line in enumerate((
            f"{title} | Seed {seed}",
            f"Step {step} | Return {total_reward:.1f} | {self.fps} actions/second",
            status,
        )):
            draw.text((12, picture.height + 7 + index * 25), line, font=self.font, fill=(25, 25, 25))
        return np.asarray(canvas)

    def draw(self, frame, *, seed, step, total_reward):
        if self.writer is None:
            import imageio.v2 as imageio

            with NamedTemporaryFile(dir=self.path.parent, suffix=".partial.mp4", delete=False) as file:
                self.temporary = Path(file.name)
            self.writer = imageio.get_writer(
                self.temporary, fps=self.fps, codec="libx264", quality=7,
                macro_block_size=2, output_params=["-movflags", "+faststart", "-threads", "2"],
            )
        self.last = (np.array(frame, copy=True), seed, step, total_reward)
        labelled = self._label(*self.last, "Running")
        for _ in range(self.fps if step == 0 else 1):
            self.writer.append_data(labelled)
        if step and step % 250 == 0:
            print(f"Recording {self.title}: step {step}", flush=True)

    def finish(self, result):
        status = "SUCCESS - environment goal reached" if result.terminated else "INCOMPLETE - step limit reached"
        final = self._label(*self.last, status)
        for _ in range(2 * self.fps):
            self.writer.append_data(final)
        self.writer.close()
        self.writer = None
        self.temporary.replace(self.path)
        self.temporary = None
        print(f"Video saved to {self.path}", flush=True)

    def close(self):
        try:
            if self.writer is not None:
                self.writer.close()
                self.writer = None
        finally:
            if self.temporary is not None:
                self.temporary.unlink(missing_ok=True)
                self.temporary = None
