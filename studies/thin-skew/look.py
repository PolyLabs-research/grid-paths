"""
A first look: on thin grids, do kinds of the same skewness meet? Exploratory.

    python studies/thin-skew/look.py            measures, and saves scratch/look.json
    python studies/thin-skew/look.py read       reads the saved numbers again

**What is asked.** D10, the first open edge: the thin end for skewed kinds. On thin grids the
light-tailed kinds of no skew all leave 2 at one rate, (2 - limit) / v(p) of about 0.222
(stages 3b, 7, 8), though they differ on the square. Is that a property of skewness 0, or do
kinds of any one skewness meet on thin grids? On record: gamma (shape 8) and poisson (average
2), both of skewness 0.707, agree at 1 by 32; near the exponential kind the constant does not
move with the proportion at all (stage 4's direction factor), so gamma 2 and gamma 0.354 sit
at their square values. A first guess, that the thin constant is (2 - skewness) / 9, fits at
skewness 0 and 2 and fails between and beyond (gamma 0.354: -0.09 against -0.15), so it is
set aside.

**What is read.** Three families at skewness exactly 1: gamma (shape 4), weibull (c = 1.56391)
and lognormal (sigma = 0.31426), at 1 by 64 and 1 by 128, on look streams 7701 to 7706, each
read with the power fixed as studies/thin-tails does (twelve sides, 200 grids each). Beside
them, their constant on the square (2 - limit), from the skewness curve.

**What it showed** (2026-12-02; look streams 7701 to 7706; 64 minutes at half a core).

    kind (skewness 1)       1 by 64           1 by 128
    gamma (shape 4)         0.102 ± 0.005     0.114 ± 0.008
    weibull (c = 1.564)     0.096 ± 0.005     0.084 ± 0.009
    lognormal (0.314)       0.103 ± 0.005     0.096 ± 0.009

1. The three families of skewness 1 meet on thin grids: every pair within about two
   combined errors at each proportion, at about 0.10.
2. On the square they stand at about 0.105 (gamma 4: 0.107; the skewness curve), so at
   skewness 1 the thin constant has hardly moved from the square's. At skewness 0 it moves
   from about 0.26 to 0.222, and near skewness 2 it does not move at all (stage 4). Gamma 8
   (skewness 0.707): 0.147 on the square, 0.133 at 1 by 32. So the drift from square to
   thin shrinks as the skewness rises toward 2.

Worth registering (`study.py`), at skewness 0.5 where nothing has been measured thin: that
gamma, weibull and lognormal numbers meet there, that they sit below their square value (as
the kinds of no skew do), and whether a whole-number kind of that skewness (poisson, average
4) meets them.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SAVED = HERE / "scratch" / "look.json"
LOOK_STREAM = 7701
WORLDS = [
    ("g64", "gamma", {"shape": 4.0}, 1 / 64),
    ("g128", "gamma", {"shape": 4.0}, 1 / 128),
    ("w64", "weibull", {"c": 1.56391}, 1 / 64),
    ("w128", "weibull", {"c": 1.56391}, 1 / 128),
    ("l64", "lognormal", {"sigma": 0.31426}, 1 / 64),
    ("l128", "lognormal", {"sigma": 0.31426}, 1 / 128),
]


def measurer():
    """studies/thin-tails' look: it reads a thin world's limit exactly as the loop's worlds are."""
    spec = importlib.util.spec_from_file_location("tails_look", ROOT / "studies/thin-tails/look.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    if sys.argv[1:] != ["read"]:
        measure = measurer().measure
        out = {}
        for n, (wid, name, settings, p) in enumerate(WORLDS):
            start = time.time()
            out[wid] = measure(name, settings, p, LOOK_STREAM + n)
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    for wid, name, _, p in WORLDS:
        r = out[wid]
        print(f"{wid:5s} {name:9s} 1/{1 / p:3.0f}: limit {r['limit']:.4f} ± {r['error']:.4f}; "
              f"(2 - limit)/v {r['c']:.4f} ± {r['c_error']:.4f}; spread power "
              f"{r['spread_power']:.3f}")  # fmt: skip


if __name__ == "__main__":
    main()
