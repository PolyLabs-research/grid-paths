"""
A first look: do heavy tails slow the approach to 2 on thin grids? Exploratory.

    python studies/thin-tails/look.py            measures, and saves scratch/look.json
    python studies/thin-tails/look.py read       reads the saved numbers again

**What is asked.** D9 (c). In stage 7 laplace numbers left 2 by 0.258 times the direction
factor v(p) at 1 by 128, 4.2 errors above the 0.2216 the other kinds of no skew share, while
at 1 by 64 they shared it. Refitting stage 7's laplace world without its smallest grids did
not move the value (0.258 to 0.276), so it is not the few-rowed grids straining the fit.
Two readings are left: a large fluctuation, or a real slowdown that comes with heavy tails.

**What is read**, on look streams, each world read with the power fixed exactly as the loop's
worlds are (twelve sides, 100 to 4,800, 200 grids at each, the same oblong sizing):

1. Laplace numbers at 1 by 128 again, on fresh grids: a fluctuation would not repeat.
2. Laplace numbers at 1 by 90.5 and 1 by 181, and logistic numbers at 1 by 181: does the
   gap grow as the grid thins?
3. Student's t of 5 degrees of freedom (tails heavier than laplace's, thinning as a power)
   at 1 by 128: does a heavier tail lag more?

Beside each, (2 - limit) / v(p) and the power with which the readings' spread shrinks.

**What it showed** (2026-12-01; look streams 7601 to 7605; 28 minutes at half a core).

    world                      (2 - limit) / v      from 0.2216    spread power
    laplace 1/128 (again)      0.235 ± 0.008        +1.7 errors    -0.678
    laplace 1/90.5             0.231 ± 0.006        +1.5           -0.683
    laplace 1/181              0.239 ± 0.010        +1.7           -0.698
    logistic 1/181             0.218 ± 0.011        -0.3           -0.677
    student t (5) 1/128        0.239 ± 0.008        +2.1           -0.640

1. Stage 7's 0.258 for laplace at 1/128 was partly chance: on fresh grids the same world
   gives 0.235, 2 combined errors lower.
2. It is not a lag that grows as the grid thins: laplace gives 0.229 (stage 7), 0.231,
   0.235 and 0.258 (two runs), 0.239 from 1/64 to 1/181, with no trend.
3. What is left is a small, steady excess for heavy tails. Laplace's five values pooled:
   0.2355 ± 0.0031, 3.9 errors above 0.2216; Student's t: 0.239 ± 0.008. The light-tailed
   kinds sit on 0.2216: logistic 0.229, 0.221, 0.218; triangular 0.224, 0.230; and the
   bell-curve and uniform values it came from.

Worth registering (`study.py`): heavy-tailed kinds (laplace, Student's t) above the light
kinds' constant at 1 by 64 and 1 by 181, with the bell curve at the same two as the control,
and no growth of laplace's value from 1 by 64 to 1 by 181.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

from gridpaths.asking import FIT_AT, HELDOUT_POOL
from gridpaths.firstorder import direction_factor
from gridpaths.limits import fixed_power_limit, spread_power
from gridpaths.world import reading

HERE = Path(__file__).resolve().parent
SAVED = HERE / "scratch" / "look.json"
SIDES = tuple(FIT_AT) + tuple(HELDOUT_POOL)
GRIDS = 200
CONSTANT = 0.2216  # studies/thin's look: the constant the kinds of no skew share
WORLDS = [  # id, kind, settings, proportion; look streams 7601 onwards in this order
    ("lap128", "laplace", {}, 1 / 128),
    ("lap90", "laplace", {}, 2.0**-6.5),
    ("lap181", "laplace", {}, 2.0**-7.5),
    ("log181", "logistic", {}, 2.0**-7.5),
    ("t128", "student_t", {"df": 5.0}, 1 / 128),
]
LOOK_STREAM = 7601


def measure(name: str, settings: dict, proportion: float, stream: int) -> dict:
    root = math.sqrt(proportion)
    sides = {}
    for side in SIDES:
        rows, cols = max(1, round(side * root)), max(1, round(side / root))
        y = np.array([reading(name, rows, cols, stream, seed, **settings)
                      for seed in range(1, GRIDS + 1)])  # fmt: skip
        sides[side] = (float(y.mean()), float(y.std(ddof=1) / math.sqrt(len(y))), len(y))
    fit = fixed_power_limit(sides)
    sp = spread_power(sides)
    v = direction_factor(proportion)
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"],
            "c": (2.0 - fit["limit"]) / v, "c_error": fit["error"] / v,
            "spread_power": sp[0], "spread_power_error": sp[1],
            "sides": {str(s): list(v) for s, v in sides.items()}}  # fmt: skip


def main() -> None:
    if sys.argv[1:] != ["read"]:
        out = {}
        for n, (wid, name, settings, proportion) in enumerate(WORLDS):
            start = time.time()
            out[wid] = measure(name, settings, proportion, LOOK_STREAM + n)
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    for wid, _, _, proportion in WORLDS:
        r = out[wid]
        print(
            f"{wid:7s} 1/{1 / proportion:5.1f}: limit {r['limit']:.4f} ± {r['error']:.4f}; "
            f"(2 - limit)/v {r['c']:.3f} ± {r['c_error']:.3f} "
            f"({(r['c'] - CONSTANT) / math.hypot(r['c_error'], 0.0018):+.1f} errors from "
            f"{CONSTANT}); spread power {r['spread_power']:.3f} ± {r['spread_power_error']:.3f}"
        )


if __name__ == "__main__":
    main()
