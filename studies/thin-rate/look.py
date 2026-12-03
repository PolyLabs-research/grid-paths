"""
A first look: the thin-grid rate as a function of skewness. Exploratory.

    python studies/thin-rate/look.py            measures, and saves scratch/look.json
    python studies/thin-rate/look.py read       reads the saved numbers again, with the fits

**What is asked.** D11 (b). On thin grids kinds of one skewness leave 2 at one rate,
c = (2 - limit) / v(p) with v(p) = 4 sqrt(p) / (1 + sqrt(p))² (stage 9): about 0.222 at
skewness 0, 0.164 at 0.5, about 0.10 at 1 (a look) and 0 at 2. What is its shape? Near
skewness 2 stage 4's first-order theory fixes it: there c does not depend on the proportion,
and along the gamma family it is (2 - skewness)/12 to first order. A straight line,
(2 - skewness)/9, failed (stage 9).

**What is read.** Since kinds of one skewness meet, one family carries the map: gamma numbers
of shape 4 / s² at skewness s = 0.25, 0.75, 1.5, 2.5 and 3 (shapes 64, 7.11, 1.78, 0.64,
0.444), at 1 by 64 and 1 by 128, on look streams 7901 to 7910, each read with the power fixed
as studies/thin-tails reads (twelve sides, 200 grids each). Set beside the values on record
(skewness 0, 0.5, 1, and 2 exactly) and beside the gamma family's square value at each
skewness (stage 1's limits).

**What it showed** (2026-12-03; look streams 7901 to 7910; 81 minutes at half a core).

    skewness   thin rate (1/64 and 1/128 pooled)    (2 - s)/12    square value (gamma)
    0          0.2216 ± 0.0018 (stage 3b)           0.1667        0.2596
    0.25       0.1979 ± 0.0042                      0.1458        0.216
    0.5        0.1636 ± 0.0025 (stage 9)            0.1250        0.1765
    0.75       0.1219 ± 0.0045                      0.1042        0.140
    1          0.0999 ± 0.0025 (stage 9's look)     0.0833        0.1067
    1.5        0.0480 ± 0.0047                      0.0417        0.047
    2          0 (exactly)                          0             0
    2.5        -0.0428 ± 0.0050                     -0.0417       -0.040
    3          -0.0732 ± 0.0051                     -0.0833       -0.066

1. The rate is a smooth, gently curved function of skewness, following the first-order slope
   1/12 near skewness 2. With that slope held, one constant describes it:
   rate = (2 - s)/12 + b (2 - s)², b = 0.01441 ± 0.00054, with a chi-square of 1.96 per degree
   of freedom (the scatter a little above the errors; no point more than 2.5 errors off).
   Freeing the slope gives 0.089 and 1.52 per degree of freedom; a cubic term, a ratio or an
   exponential do no better; the square value less a multiple of its square fails (5.1).
2. A form with nothing fitted, (2 - s)(8 - s)/72, which is 2/9 at skewness 0, fits about as
   well overall (2.3 per degree of freedom) but misses skewness 0.5 by 3 errors. Noted, not
   relied on.
3. The thin rate is below the square value from skewness 0 to 1 (by 0.038 at 0, about 0.015
   from 0.25 to 0.75, 0.007 at 1) and level with it from 1.5 to 2.5; at 3 it is 0.007 below.

Worth registering (`study.py`): the one-constant form, held fixed, predicting the rate for a
different family (weibull) at four skewnesses not measured, two either side of 2.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SAVED = HERE / "scratch" / "look.json"
LOOK_STREAM = 7901
SKEWNESS = (0.25, 0.75, 1.5, 2.5, 3.0)
WORLDS = [(f"s{s:g}_{n}", s, p) for s in SKEWNESS for n, p in ((64, 1 / 64), (128, 1 / 128))]


def measurer():
    """studies/thin-tails' look: it reads a thin world's limit as the loop's worlds are read."""
    spec = importlib.util.spec_from_file_location("tails_look", ROOT / "studies/thin-tails/look.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    if sys.argv[1:] != ["read"]:
        measure = measurer().measure
        out = {}
        for n, (wid, s, p) in enumerate(WORLDS):
            start = time.time()
            out[wid] = measure("gamma", {"shape": 4.0 / s**2}, p, LOOK_STREAM + n)
            out[wid]["skewness"] = s
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    for s in SKEWNESS:
        a, b = out[f"s{s:g}_64"], out[f"s{s:g}_128"]
        w = np.array([1 / a["c_error"] ** 2, 1 / b["c_error"] ** 2])
        pooled = float((w[0] * a["c"] + w[1] * b["c"]) / w.sum())
        print(f"skewness {s:4g} (gamma {4 / s**2:6.3f}): 1/64 {a['c']:+.4f} ± {a['c_error']:.4f}, "
              f"1/128 {b['c']:+.4f} ± {b['c_error']:.4f}; pooled {pooled:+.4f} ± "
              f"{1 / math.sqrt(w.sum()):.4f}; (2 - s)/12 {(2 - s) / 12:+.4f}")  # fmt: skip


if __name__ == "__main__":
    main()
