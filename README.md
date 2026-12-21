# Cluttered Retrieval benchmark

With Python 3.10 installed, create an environment and install the evaluation command:

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

KinDER itself is the published `kindergarden` dependency; this local package adds
the benchmark command and agents.

```bash
evaluation_cluttered_retrieval --agent random
```

This evaluates `kinder/ClutteredRetrieval2D-o10-v0` on **10 scenes**, with seeds
0–9 and a **1,000-action limit per episode**, without rendering. The same seeds
are used for every agent so comparisons use the same scenes. A fresh agent is
created per episode. Evaluation stops an episode on success or truncation.

The reported average reward is the mean of the **summed rewards per episode**.
KinDER gives -1 per action (including the successful final action), so a timeout
at 1,000 actions earns -1,000. Higher returns are better. Success rate and mean
episode length are also reported.

```bash
evaluation_cluttered_retrieval --agent random --episodes 10 --max-steps 200 --seed 100
evaluation_cluttered_retrieval --agent random --output results/random.json
evaluation_cluttered_retrieval --agent random --workers 4
evaluation_cluttered_retrieval --agent random --episodes 100
```

`--workers 4` runs four independent episodes in parallel on CPU cores. It keeps
the same scene seeds, action seeds, step limits, and ordered results as the default
single-process run. Speedup depends on available CPU capacity and agent cost.

To rerun specific scenes, provide `--seeds` instead of a consecutive seed range.
The episode count is the number of seeds supplied:

```bash
evaluation_cluttered_retrieval --agent planner --seeds 96 232 249 --workers 3 --output results/planner_failures_fixed.json
```

You can also run `python evaluation_cluttered_retrieval.py --agent random`.

## Add an agent

Create `agents/my_agent/__init__.py` and `agents/my_agent/main.py` containing:

```python
class Agent:
    def __init__(self, *, observation_space, action_space, seed):
        self.observation_space = observation_space
        self.action_space = action_space
        self.action_space.seed(seed)
        # Initialize policy state here; use seed for any other random generators.

    def act(self, observation, info):
        # Replace this random baseline with your policy.
        return self.action_space.sample()
```

Then run `evaluation_cluttered_retrieval --agent my`. Agents receive the latest
129-value observation and info dictionary, and return a valid five-value action.
Use `self.observation_space.devectorize(observation)` to access named objects.
The agent is not given the environment instance.

## Planning agent

```bash
evaluation_cluttered_retrieval --agent planner --workers 4 --output results/planner.json
python cluttered_retrieval_demo.py --agent planner --seed 0
```

The implementation is in `agents/planner_agent/main.py`. It uses the observation's
object geometry and the known room dimensions for this specific environment:

1. Sample straight and angled suction grasps on exposed object faces.
2. Reject grasps in disconnected regions that the robot base cannot reach.
3. Plan collision-free base, rotation, and arm motion with bidirectional RRT.
4. Check the carried object's geometry during transport and shorten paths to
   reduce the number of actions (each action costs one reward point).
5. If retrieval is blocked, move clutter out of the goal or clear a grasp approach,
   then plan again using the resulting observation.

The policy does not access or modify the evaluated environment's internal state.
It uses geometry and hypothetical states inside its own model. Scene seeds are
used only for reproducible planning randomness, with no stored per-seed solutions.
This is a finite-budget planner, not a proof of globally optimal reward. Planning
adds computation time; the first action and clutter rearrangements can pause the
visual demo while a path is computed. Evaluation reward measures executed actions,
not planning time.

Measured with the installed KinDER 0.2.5 and a 1,000-action episode limit:

| Agent | Scene seeds | Success rate | Average episode reward |
| --- | --- | --- | --- |
| Random | 0–9 | 0/10 | -1000.0 |
| Planner | 0–9 | 10/10 | -55.3 |
| Planner, additional scenes | 10–19 | 10/10 | -58.2 |

The final planner runs took about 81 seconds and 70 seconds respectively with four
workers on this machine. Per-scene results are saved in `results/planner.json` and
`results/planner_unseen.json`; the random baseline is in `results/random.json`.

The larger evaluation in `results/planner_1000_seeds.json` succeeded on 997/1,000
scenes, with an average return of -61.838. Seeds 96, 232, and 249 failed because
valid initial target/blocker gaps were smaller than the planner's 0.0002 clearance
buffer. The corrected planner permits a physically collision-free starting pose
inside that buffer while retaining the normal buffer on subsequent waypoints,
edge midpoints, and goals. Actual initial overlaps are still rejected.

Targeted reruns solved those seeds in 50, 38, and 118 actions respectively. The
original 1,000-seed result is retained as the pre-fix baseline; it is not a complete
evaluation of the corrected planner.

The follow-up in `results/planner_failure_regression.json` passed all 26 scenes:
the 11 initial scenes with gaps inside the clearance buffer, seeds 0–9, and the
five longest successful episodes from the original run. The original 10-scene
benchmark kept its exact scores. Eleven unit tests pass, including close-gap
escape, rejection of actual overlap, and selection of explicit evaluation seeds.

Run a separate set of scenes with:

```bash
evaluation_cluttered_retrieval --agent planner --seed 10 --workers 4 --output results/planner_unseen.json
```

Run the evaluation and geometry regression tests with:

```bash
python -m unittest discover -s tests -v
```

## Interactive demo

```bash
python cluttered_retrieval_demo.py --paused --seed 42
```

Space pauses/resumes, N steps, R generates another scene, and Esc quits.
