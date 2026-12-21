"""Enforce per-scene wall-clock limits outside the process running the planner."""

import multiprocessing
from contextlib import ExitStack
from multiprocessing.connection import wait
from time import monotonic

import kinder

from .evaluation import EpisodeResult, print_problem, run_episode
from .visualization import Viewer, VisualizationClosed


def _serve(pipe, progress, max_steps, describe, description_seed, viewer_options):
    """Reuse an environment, starting each clock immediately before reset."""
    kinder.register_all_environments()

    def record(step, reward):
        # Publish the step last. If killed mid-update, the previous step's
        # reward is still available in the other slot.
        progress[1 + step % 2] = reward
        progress[0] = step

    current = None
    with pipe, ExitStack() as resources:
        while (job := pipe.recv()) is not None:
            env_id, agent, seed = job
            try:
                if current != env_id:
                    resources.close()
                    current = None
                    # SDL must open its window before MuJoCo creates a GL context.
                    viewer = Viewer(env_id, **viewer_options) if viewer_options else None
                    if viewer:
                        resources.callback(viewer.close)
                    options = {"render_mode": "rgb_array"} if viewer_options else {}
                    env = kinder.make(env_id, max_episode_steps=max_steps, **options)
                    resources.callback(env.close)
                    description = describe(env) if describe else ""
                    current = env_id
                if seed == description_seed:
                    print_problem(env)
                record(0, 0.0)
                pipe.send(("start", monotonic(), description))
                description = ""
                outcome = run_episode(env, agent, seed, max_steps, viewer, on_step=record)
            except VisualizationClosed as exc:
                outcome = exc
            except Exception as exc:
                outcome = RuntimeError(f"{type(exc).__name__} {exc}")
            pipe.send(("done", monotonic(), outcome))


class _Slot:
    """One replaceable worker with its own pipe and partial step count."""

    def __init__(self, ctx, options):
        self.pipe, child = ctx.Pipe()
        self.progress = ctx.RawArray("d", 3)
        self.process = ctx.Process(target=_serve, args=(child, self.progress, *options))
        self.process.start()
        child.close()

    def assign(self, job):
        self.env_id, _, self.seed = job
        self.deadline = None
        self.description = ""
        self.pipe.send(job)

    def close(self, *, kill=False):
        if not kill and self.process.is_alive():
            try:
                self.pipe.send(None)
            except OSError:
                pass
            self.process.join(timeout=1)
        if self.process.is_alive():
            self.process.kill()
        self.process.join()
        self.process.close()
        self.pipe.close()

    def timeout_result(self):
        steps = int(self.progress[0])
        return EpisodeResult(self.seed, self.progress[1 + steps % 2], steps, False, True, timed_out=True)


def timed_episodes(jobs, workers, max_steps, timeout, *, describe=None,
                   description_seed=None, viewer_options=None):
    """Yield results as workers finish. A hung call cannot block the other slots."""
    ctx = multiprocessing.get_context("spawn")
    options = max_steps, describe, description_seed, viewer_options
    jobs = iter(jobs)
    active = {}
    idle = []

    def dispatch(slot=None):
        job = next(jobs, None)
        if job is None:
            if slot:
                # Avoid waiting for simulator cleanup while other clocks run.
                idle.append(slot)
            return
        if slot is None:
            slot = _Slot(ctx, options)
        active[slot.pipe] = slot
        slot.assign(job)

    try:
        for _ in range(workers):
            dispatch()
        while active:
            deadlines = [s.deadline for s in active.values() if s.deadline is not None]
            delay = max(0, min(3600, min(deadlines) - monotonic())) if deadlines else None
            ready = set(wait(active, timeout=delay))
            for pipe, slot in list(active.items()):
                stamp = monotonic()
                if pipe not in ready and (slot.deadline is None or stamp < slot.deadline):
                    continue
                # A result may have arrived while another slot was being handled.
                # Compare the worker's finish time to the original deadline.
                if pipe in ready or pipe.poll():
                    try:
                        event, stamp, outcome = pipe.recv()
                    except (EOFError, OSError):
                        outcome = RuntimeError("Scene worker exited unexpectedly")
                        event, stamp = "disconnected", monotonic()
                    if event == "start":
                        slot.deadline = stamp + timeout
                        slot.description = outcome
                        continue
                else:
                    event = "expired"

                del active[pipe]
                expired = slot.deadline is not None and stamp >= slot.deadline
                replace = expired or event == "disconnected"
                if replace:
                    slot.close(kill=True)
                if expired:
                    outcome = slot.timeout_result()
                result = slot.env_id, slot.seed, slot.description, outcome
                dispatch(None if replace else slot)
                yield result
    finally:
        for slot in active.values():
            slot.close(kill=True)
        for slot in idle:
            slot.close()
