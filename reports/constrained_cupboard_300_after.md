# ConstrainedCupboard3D: 300 seeds per variant

The evaluated planner solved **1800/1,800 episodes**, compared with **1,668/1,800** in the [original report](planner_results_300.md). It fixed **132/132 original failing cases**; **0** original failures remain and **0** previously successful cases now fail.

All six variants use seeds **0–299**, a **7,000-action limit**, a **600-second scene timeout**, and **24 workers**. The completed run has **0 runtime errors** and **0 scene timeouts**.

| Variant | Baseline solved | After solved | Mean actions | Max actions | Timeouts | Errors | Old failures fixed | New failures |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ConstrainedCupboard3D-o1-v0 | 300/300 | 300/300 | 369.79 | 420 | 0 | 0 | 0/0 | 0 |
| ConstrainedCupboard3D-o2-v0 | 297/300 | 300/300 | 390.22 | 1769 | 0 | 0 | 3/3 | 0 |
| ConstrainedCupboard3D-o3-v0 | 285/300 | 300/300 | 613.65 | 1185 | 0 | 0 | 15/15 | 0 |
| ConstrainedCupboard3D-o4-v0 | 276/300 | 300/300 | 803.79 | 1558 | 0 | 0 | 24/24 | 0 |
| ConstrainedCupboard3D-o5-v0 | 262/300 | 300/300 | 1003.04 | 1721 | 0 | 0 | 38/38 | 0 |
| ConstrainedCupboard3D-o6-v0 | 248/300 | 300/300 | 1210.49 | 2647 | 0 | 0 | 52/52 | 0 |
| **Total** | **1,668/1,800** | **1800/1,800** | **731.83** | **2647** | **0** | **0** | **132/132** | **0** |

Mean and maximum actions exclude runtime errors. Timeouts and action-limit failures are included. Success is the environment’s first goal flag; no additional settling period is applied.

## Failure regression details

| Variant | Original failing seeds | Fixed seeds | Remaining original failures | New failing seeds |
| --- | --- | --- | --- | --- |
| ConstrainedCupboard3D-o1-v0 | — | — | — | — |
| ConstrainedCupboard3D-o2-v0 | 86 160 201 | 86 160 201 | — | — |
| ConstrainedCupboard3D-o3-v0 | 7 13 34 53 62 87 92 96 97 158 163 197 213 255 256 | 7 13 34 53 62 87 92 96 97 158 163 197 213 255 256 | — | — |
| ConstrainedCupboard3D-o4-v0 | 7 14 34 39 44 62 81 87 92 96 97 102 136 142 158 213 228 241 250 252 255 256 272 297 | 7 14 34 39 44 62 81 87 92 96 97 102 136 142 158 213 228 241 250 252 255 256 272 297 | — | — |
| ConstrainedCupboard3D-o5-v0 | 4 43 51 56 59 62 67 79 86 87 96 97 106 109 110 135 136 145 157 164 167 168 177 183 186 205 210 217 220 224 226 246 261 264 271 277 278 290 | 4 43 51 56 59 62 67 79 86 87 96 97 106 109 110 135 136 145 157 164 167 168 177 183 186 205 210 217 220 224 226 246 261 264 271 277 278 290 | — | — |
| ConstrainedCupboard3D-o6-v0 | 4 7 23 25 29 34 43 51 55 56 59 62 67 70 79 86 87 96 97 103 106 110 127 134 135 145 153 157 174 177 183 184 193 205 210 216 217 220 224 226 227 231 236 246 261 264 271 273 277 278 284 290 | 4 7 23 25 29 34 43 51 55 56 59 62 67 70 79 86 87 96 97 103 106 110 127 134 135 145 153 157 174 177 183 184 193 205 210 216 217 220 224 226 227 231 236 246 261 264 271 273 277 278 284 290 | — | — |

## Evidence and reproduction

The compact [JSON results](constrained_cupboard_300_after.json) contain every episode outcome, original failing seeds, and the exact comparison. The original 300-seed report is unchanged.

Evaluated planner SHA256: `dc69250483f526b9ad5d5e390b7769c9336efd01639cc1229bc8cc51fafca4ba`. The current [planner source](../benchmarks/ConstrainedCupboard3D/planner_agent.py) matches that snapshot.

Run from the repository root:

```bash
source .venv/bin/activate
kinder-bench --env ConstrainedCupboard3D --agent planner --episodes 300 \
  --workers 24 --max-steps 7000 --timeout 600
```

The command prints all six variants. For a headless run from a desktop session, prefix it with `env -u DISPLAY`.
