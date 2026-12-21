# StickButton2D planner

`planner` touches every button using the robot and its suction-held stick.
Run from the repository root:

```bash
source .venv/bin/activate
kinder-bench --env kinder/StickButton2D-b3-v0 --agent planner --render --episodes 1 --max-steps 200
kinder-bench --env kinder/StickButton2D-b3-v0 --agent planner --episodes 10 --max-steps 200 --workers 2 --save
```

Use `--seed 10` for a different scene. `--paused` starts the viewer paused;
Space pauses/resumes and N single-steps. Planning may briefly pause rendering.

## Method

The agent reads the button positions/colors, robot configuration, and stick
geometry from the observation. It first visits buttons that the robot can reach
without a tool. For the remaining buttons it samples suction grasps, rejects
attachments that cannot reach all remaining targets, and plans collision-free
approach and contact motions with bidirectional RRT and path shortening.
The full stick can press buttons, so contact goals sample points along its length.

The collision model respects the table's height layers: the robot base stays
below the table while its arm and the stick can extend above it. The stick and
robot must remain inside the standard 3.5-by-2.5 room. Button contact is permitted;
buttons are not obstacles. The planner rechecks actual suction overlap from the
observation, releases unattached vacuum, and replans after unexpected motion.

The agent uses observations, spaces, and a seeded planning RNG only. It has no
access to the evaluated environment and no stored per-scene solutions. It reuses
the existing retrieval planner's geometry and motion primitives without changing
them. The fixed table/room layout comes from the standard benchmark definition.
Finite planning budgets and candidate sampling do not guarantee every scene.

## Validation

KinDER 0.2.5; **200 actions per episode**, two workers:

| Seeds | Success | Mean actions | Mean return |
| --- | --- | --- | --- |
| 0–9 | 10/10 | 66.6 | -65.6 |
| 10–19 | 10/10 | 73.7 | -72.7 |

The 20 scenes took 29–125 actions. A successful final action has reward zero,
so successful returns are one greater than the negative action count. This
200-action budget is larger than the repository's original 100-action random
baseline; those original reports are preserved. Full episode reports are in
[results/planner](results/planner/).

Tests cover a complete successful episode, valid actions and unchanged input
observations, actual suction attachment, unattached-vacuum recovery, predicted
button contact, and agreement with KinDER's carried-stick collision checks:

```bash
python -m unittest benchmarks.StickButton2D.test_planner -v
```
