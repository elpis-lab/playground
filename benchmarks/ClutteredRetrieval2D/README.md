# ClutteredRetrieval2D

Run these commands from the repository root after [installation](../../README.md).
The planner and historical measurements target `kinder/ClutteredRetrieval2D-o10-v0`.
Its 129-value observation can be decoded with
`self.observation_space.devectorize(observation)`. Actions contain five values.

Each action costs one reward point, including the final action. The original
1,000-step random run is in [results/random.json](results/random.json).
The [suite baselines](results/random/) cover all three variants at 100 steps.

## Planning agent

```bash
evaluation_cluttered_retrieval --agent planner --workers 4 --output benchmarks/ClutteredRetrieval2D/results/planner.json
python -m benchmarks.ClutteredRetrieval2D.demo --agent planner --seed 0
```

The implementation is in `planner_agent/main.py`. It uses the observation's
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
benchmark kept its exact scores.

Run a separate set of scenes with:

```bash
evaluation_cluttered_retrieval --agent planner --seed 10 --workers 4 --output benchmarks/ClutteredRetrieval2D/results/planner_unseen.json
```

Run the evaluation and geometry regression tests with:

```bash
python -m unittest discover -v
```

## Interactive demo

```bash
python -m benchmarks.ClutteredRetrieval2D.demo --paused --seed 42
```

Space pauses/resumes, N steps, R generates another scene, and Esc quits.
