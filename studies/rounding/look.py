"""
A first look: what does rounding a kind down to whole numbers do to its limit? Exploratory.

    python studies/rounding/look.py            measures, and saves scratch/look.json
    python studies/rounding/look.py read       reads the saved numbers again

**What is asked.** D7 (b). Stage 2b found that whole-number kinds read below continuous kinds
of the same skewness. But a geometric number is an exponential one rounded down, and both
read exactly 2, while rounding raises the skewness (from 2 to (1 + q) / sqrt(q)). So "below
the curve" may say more about skewness than about whole numbers. This look separates the two:
take a continuous kind X, round it down on a scale s, W = floor(X / s), and measure how the
limit moves, ell(W) - ell(X), on grids that share their uniform numbers.

**What is read.** Five kinds: exponential (the control: every rounding is geometric, and the
change must be exactly 0), uniform and the bell curve (rising hazard, skewness 0), gamma of
shape 2 (rising) and of shape 0.5 (falling). Scales s of 0.1 to 1.5 times the kind's spread.
Square grids of side 100 to 1,600 (2,000 to 125 of them), look stream 7501; each difference
carried to an endless grid. Beside each, the rounded kind's skewness and its exact hazard
direction.

**What it showed** (2026-11-30; stream 7501; 11 minutes at half a core).

1. Rounding moves the limit only a little: at most 0.031 for kinds without bounds, at 1.5
   spreads, and 0.059 for uniform numbers. The exponential control does not move at all
   (every change within 1.1 errors of 0), as it must not: its roundings are geometric.
2. At small scales the change follows the hazard. At half a spread: bell curve -0.0044 ±
   0.0008, gamma 2 -0.0070 ± 0.0009, uniform -0.0022 ± 0.0008 (rising hazards: down); gamma
   0.5 +0.0038 ± 0.0009 (falling: up); exponential +0.0006 ± 0.0009 (level). At larger
   scales the uniform turns up and gamma 0.5 back down.
3. Rounding moves the skewness, by amounts that depend on the kind: the exponential's from 2
   to 2.59 at 1.5 spreads (2 cosh(s/2) exactly), gamma 0.5's from 2.83 to 3.81, the
   uniform's from 0 to 0.47; the bell curve's not at all.
4. So against the continuous skewness curve (stage 1's gamma limits and the bell curve),
   every rounded kind falls below where the kind itself stood, by an amount that grows about
   as the square of the scale: -0.004 to -0.007 at half a spread, -0.012 to -0.027 at one,
   -0.020 to -0.046 at 1.5. For the exponential all of it is skewness (its limit does not
   move: near 2 the curve rises as (skewness - 2) / 12, so the gap is s²/48); for the bell
   curve all of it is the limit (its skewness does not move).
5. Every whole-number kind on record sits below the curve too, the geometric ones by 0.003
   to 0.088, coins and sparse kinds by up to 0.12.

So stage 2b's "whole-number kinds read below continuous kinds of the same skewness" holds
for every rounded kind here, but for more than one reason: rounding hardly moves the limit,
and skewness is the wrong ruler for a lattice. What it does to the limit has the hazard's
direction at small scales.

Worth registering (`study.py`), on kinds the look did not use: the hazard's direction at half
a spread, the small size of the change at 1.5 spreads, and the fall below the curve at one
spread; the exponential as the control that must not move.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy import stats

from gridpaths.geodesic import best_totals
from gridpaths.limits import fixed_power_limit
from gridpaths.world import generator

HERE = Path(__file__).resolve().parent
SAVED = HERE / "scratch" / "look.json"
SIDES = {100: 2000, 200: 1000, 400: 500, 800: 250, 1600: 125}
LOOK_STREAM = 7501
SCALES = (0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5)  # times the kind's spread
KINDS = {
    "exponential": stats.expon(),
    "uniform": stats.uniform(),
    "normal": stats.norm(),
    "gamma 2": stats.gamma(2.0),
    "gamma 0.5": stats.gamma(0.5),
}
DRAW = {  # each kind drawn directly; a kind and its roundings share one grid of numbers
    "exponential": lambda rng, n: rng.exponential(1.0, (n, n)),
    "uniform": lambda rng, n: rng.random((n, n)),
    "normal": lambda rng, n: rng.standard_normal((n, n)),
    "gamma 2": lambda rng, n: rng.gamma(2.0, 1.0, (n, n)),
    "gamma 0.5": lambda rng, n: rng.gamma(0.5, 1.0, (n, n)),
}


def rounded_law(kind, s: float) -> tuple[np.ndarray, np.ndarray]:
    """The whole numbers floor(X / s) can take, with their chances."""
    lo, hi = kind.ppf(1e-15), kind.isf(1e-15)
    k = np.arange(math.floor(lo / s) - 1, math.floor(hi / s) + 2)
    upper = k * s >= kind.median()  # the upper tail from the survival function, for precision
    chance = np.where(upper, kind.sf(k * s) - kind.sf((k + 1) * s),
                      kind.cdf((k + 1) * s) - kind.cdf(k * s))  # fmt: skip
    keep = chance > 0
    return k[keep].astype(float), chance[keep] / chance[keep].sum()


def moments(values: np.ndarray, chance: np.ndarray) -> tuple[float, float, float]:
    mean = float(np.sum(values * chance))
    var = float(np.sum((values - mean) ** 2 * chance))
    skew = float(np.sum((values - mean) ** 3 * chance)) / var**1.5
    return mean, math.sqrt(var), skew


def hazard_direction(chance: np.ndarray) -> str:
    """Rising, falling or neither: of h_j = P(j) / P(W >= j), over the numbers that matter."""
    tail = np.cumsum(chance[::-1])[::-1]
    use = (tail > 1e-9) & (chance > 1e-12)
    h = chance[use] / tail[use]
    d = np.diff(h)
    tol = 1e-6 * float(np.max(h))
    if np.all(d >= -tol):
        return "rising" if np.any(d > tol) else "level"
    if np.all(d <= tol):
        return "falling"
    return "neither"


def reading(grid: np.ndarray, mean: float, spread: float) -> float:
    rows, cols = grid.shape
    return (best_totals(grid)[-1, -1] - (rows + cols - 1) * mean) / (
        spread * math.sqrt(rows * cols)
    )


def one_grid(side: int, seed: int) -> dict:
    out = {}
    for number, (name, kind) in enumerate(KINDS.items()):
        x = DRAW[name](generator(LOOK_STREAM, seed, side, side, number), side)
        base = reading(x, float(kind.mean()), float(kind.std()))
        out[f"{name} base"] = base
        for f in SCALES:
            s = f * float(kind.std())
            values, chance = rounded_law(kind, s)
            mean, spread, _ = moments(values, chance)
            out[f"{name} {f}"] = reading(np.floor(x / s), mean, spread) - base
    return out


def main() -> None:
    if sys.argv[1:] != ["read"]:
        per_side: dict = {}
        for side, grids in SIDES.items():
            start = time.time()
            rows = [one_grid(side, s) for s in range(1, grids + 1)]
            for key in rows[0]:
                v = np.array([r[key] for r in rows])
                per_side.setdefault(key, {})[side] = (
                    float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), len(v)
                )  # fmt: skip
            print(f"side {side}: {grids} grids in {time.time() - start:.0f} s")
            sys.stdout.flush()
        out = {}
        for key, sides in per_side.items():
            fit = fixed_power_limit(sides)
            out[key] = {"limit": fit["limit"], "error": fit["error"],
                        "by_side": {str(s): v[0] for s, v in sides.items()}}  # fmt: skip
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    for name, kind in KINDS.items():
        b = out[f"{name} base"]
        print(f"{name}: its own limit {b['limit']:.4f} ± {b['error']:.4f}; skewness "
              f"{float(kind.stats(moments='s')):.3f}")  # fmt: skip
        print("   scale    rounded kind: skewness, hazard    limit moves by")
        for f in SCALES:
            values, chance = rounded_law(kind, f * float(kind.std()))
            _, _, skew = moments(values, chance)
            d = out[f"{name} {f}"]
            print(
                f"   {f:5g}    {skew:+.3f}  {hazard_direction(chance):8s}       "
                f"{d['limit']:+.4f} ± {d['error']:.4f}"
            )
        print()


if __name__ == "__main__":
    main()
