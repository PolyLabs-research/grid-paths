"""
A first look: what stage 3 left to ask about the strip. Exploratory.

    python studies/strip/look.py            # what is on the record, set side by side
    python studies/strip/look.py twin       # the instrument on very thin grids (the twin)

**What is asked.** D5 (3). Stage 3 measured three unsolved worlds from the square to 1 by 32
and could not say how the limit leaves 2 at the strip. Its numbers suggest two sharper
questions, and this look sets them out from what is already on the record.

**What is read.** Nothing new on grids. From `studies/shape`: the limits of the bell-curve,
uniform and gamma (shape 0.354) worlds by proportion. From the twin, on look streams: whether
the limit with the power fixed still reads 2 on grids thinner than 1 by 64.

**What it showed** (2026-11-30).

1. *Two kinds with the same skewness meet as the grid thins.* The bell-curve and uniform
   worlds differ by 0.0150 on the square, 0.0105 at 1/2.83, 0.0041 at 1/8, and by 0.0002,
   0.0013 and 0.0001 at 1/16, 1/22.6 and 1/32. The difference dies far faster than either
   world's distance from 2, which only halves over the same range. So what tails add to a
   world's limit on the square is gone by 1 by 16. If that is general, any two kinds with the
   same skewness should read the same there, whole-number kinds included.
2. *A skewed world's curve looks like the bell curve's, rescaled.* Write D(p) for the
   bell-curve world's distance below 2 at proportion p. The gamma world sits at
   2 + 0.32 * D(p) at 1/2, 2 + 0.35 * D(p) at 1/8, 2 + 0.40 * D(p) at 1/16 and at 1/32: a
   multiple of the bell curve's distance that drifts only a little, where D itself halves.
   On the square the multiple is 0.32. If that is general, a kind's whole curve follows from
   its limit on the square and the bell-curve world's curve.
3. *The instrument on thinner grids* (the twin, 100 draws each, the usual twelve sides):

   | Proportion | Rows, smallest to largest grid | Limits average | Stated error | Misses (rms) |
   | --- | --- | --- | --- | --- |
   | 1/128 | 9 to 424 | 2.0001 | 0.0038 | 0.84 |
   | 1/256 | 6 to 300 | 1.9984 | 0.0046 | 1.04 |
   | 1/512 | 4 to 212 | 1.9965 | 0.0057 | 1.17 |

   Honest at 1/128. Low by a third of an error at 1/256 and by two thirds at 1/512, where the
   smallest grids are only a few rows tall. So 1/181 is about as thin as this design should
   go.

What is worth putting on the record (study.py): the two unsolved worlds that agree, taken
down to 1 by 181 with twice the grids, to see whether they stay together, whether the limit
keeps rising toward 2, and whether the fit can now place the level; whether other kinds of
skewness 0 (laplace, and a fair coin, which reads 0.10 below the bell curve on the square)
have met them by 1 by 16; whether two kinds of the same nonzero skewness meet; and whether a
skewed kind's limits off the square follow from point 2.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

from gridpaths.limits import by_side, fixed_power_limit
from gridpaths.twin import twin_reading

ROOT = Path(__file__).resolve().parents[2]
SIDES = (100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800)


def turned(proportion):
    """u = 2 * sqrt(p) / (1 + p): the same for a grid and the grid on its side; 1 for a
    square, 0 for a strip (studies/shape-turned)."""
    proportion = np.asarray(proportion, dtype=float)
    return 2.0 * np.sqrt(proportion) / (1.0 + proportion)


def level_power(x, c, a, b):
    return c + a * np.power(x, b)


def shape_rows(letter: str) -> list[dict]:
    """A world's limits by proportion from studies/shape: n bell curve, u uniform, f gamma."""
    record = json.loads((ROOT / "studies/shape/records.jsonl").read_text().splitlines()[-1])
    return record["detail"][letter]["rows"]


def rescaled(square: float, bell_square: float, bell_there: float) -> float:
    """Point 2 above as a prediction: a kind's limit at a proportion, from its limit on the
    square and the bell-curve world's limits on the square and at that proportion."""
    multiple = (square - 2.0) / (2.0 - bell_square)
    return 2.0 + multiple * (2.0 - bell_there)


def look_record() -> None:
    bell, uniform, gamma = (shape_rows(letter) for letter in "nuf")
    print("proportion   bell     uniform  apart    gamma    its multiple of the bell's distance")
    for b, u, g in zip(bell, uniform, gamma, strict=True):
        multiple = (g["limit"] - 2.0) / (2.0 - b["limit"])
        print(f"1/{1 / b['proportion']:6.2f}   {b['limit']:.4f}   {u['limit']:.4f}   "
              f"{b['limit'] - u['limit']:+.4f}  {g['limit']:.4f}   {multiple:.3f}")  # fmt: skip


def look_twin() -> None:
    for proportion in (1 / 128, 1 / 256, 1 / 512):
        root = math.sqrt(proportion)
        fits = []
        for r in range(100):
            stream = 6001 + r + int(100000 * proportion)
            sides = by_side(
                {"x": s, "y": twin_reading(max(1, round(s * root)), max(1, round(s / root)),
                                           stream, seed)}
                for s in SIDES for seed in range(1, 101)
            )  # fmt: skip
            fits.append(fixed_power_limit(sides))
        limits = np.array([f["limit"] for f in fits])
        errors = np.array([f["error"] for f in fits])
        miss = (limits - 2.0) / errors
        rms = np.sqrt(np.mean(miss**2))
        print(f"1/{1 / proportion:.0f}: limits average {limits.mean():.4f}, stated error "
              f"{errors.mean():.4f}, misses rms {rms:.2f}", flush=True)  # fmt: skip


if __name__ == "__main__":
    look_twin() if sys.argv[1:] == ["twin"] else look_record()
