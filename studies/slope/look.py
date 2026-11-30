"""
A first look: does a world's own best path give the slope of its limit, away from the solved
world? Exploratory: it uses look streams and the limits already on the record, and claims
nothing.

    python studies/slope/look.py

**What is asked.** D6 (a). Stage 4 rests on one argument: change every number in a grid a
little, and the best total changes, to first order, by the sum of the changes along the best
path. At the exponential world what that path collects is a theorem, and the argument
passed its test there. Nothing says it works anywhere else, and if it does not, the formula
of stage 4 is a fact about one point and not a way of thinking about the whole problem.

The gamma family is where to ask, because stage 1 measured its limits at fifteen shapes, so
the slope of its curve is on the record. The argument predicts that slope from a different
measurement altogether.

Write every gamma number of shape k as Q_k(E), where E is its cumulative hazard (the number a
fraction exp(-E) of the kind exceeds is Q_k(E)), and level it: X_k(E) = (Q_k(E) - k) / sqrt(k).
Move the shape a little, keeping every cell's E. Each number moves by the change in X_k(E),
and by the argument the limit moves by twice the average of that change over the numbers on
the world's own best path. Per unit of the logarithm of the shape:

    slope(k)  =  2 k  *  average over the best path's numbers of  dX_k(E)/dk.

Nothing in it is fitted, and none of stage 1's limits go into it.

**What is read**, at shapes 0.5, 2 and 8, each with both neighbours (k / sqrt(2) and
k * sqrt(2)) read in stage 1; and at shape 1, the exponential world, as a check, where the
best path's numbers are known and the slope must be -1/12 (stage 4: near the exponential
world the limit is 2 + (skewness - 2) / 12, and the skewness is 2 / sqrt(k)).

1. The best paths of square grids of side 250 to 2,000 (640 to 80 grids), on look streams.
   The numbers on the middle half of each path, as in stage 4.
2. An identity, to check the measurement: twice the average levelled number on the path is
   the world's limit. Compared with stage 1's sharp limit at that shape.
3. The predicted slope, taken to an endless grid as stage 4 took its averages (a straight
   line in side**(-2/3)).
4. The measured slope: stage 1's sharp limits at the two neighbours, their difference over
   the logarithm of 2. Its error from theirs. Beside it the slope of a smooth curve through
   all fourteen read limits, to show how much the difference loses to the curve's bend.
5. Two controls, which the prediction must beat to mean anything: the same average taken
   over the exponential world's best-path numbers (the slope of stage 4's bound), and over
   size-biased numbers. Over plain numbers of the kind the average is 0 by construction.
6. What the best path collects, on the exponential scale: the average E on the path, and its
   excess over a few levels, beside the exponential world's.

**What it showed** (2026-11-30; streams 7201 to 7204; about two minutes of paths in all).

The slope per unit of log shape:

    shape   predicted from the     stage 1: smooth curve /    control: the exponential
            world's own path       the two neighbours         world's path numbers
    1       -0.0832 ± 0.0014       -0.0840 ± 0.0010 / -0.0881 ± 0.0036   -0.0833 (exactly -1/12)
    0.5     -0.0781 ± 0.0017       -0.0775 ± 0.0028 / -0.0738 ± 0.0041   -0.0369
    2       -0.0771 ± 0.0009       -0.0784 ± 0.0011 / -0.0762 ± 0.0031   -0.0955
    8       -0.0510 ± 0.0005       -0.0505 ± 0.0010 / -0.0524 ± 0.0026   -0.0713

At shape 1 the paths give the known answer. At the other three the prediction is within
about one error of the measured slope, while the control misses it by 6 to 12 errors, and
size-biased numbers by more (+0.073, -0.037, -0.045). So the argument seems to work away
from the solved world, and the world's own best path is what it needs: not the exponential
world's, and not a plain transform of the kind.

What the best path collects changes with the shape. On the exponential scale its average
excess over 4 is 0.160 at shape 0.5, 0.144 at shape 1 (the theorem's 0.147), 0.132 at shape
2 and 0.119 at shape 8: the path leans on large numbers less as the shape grows.

The identity (twice the path's average levelled number against stage 1's limit) is within
1.4 errors at shapes 1, 2 and 8, and 2.3 errors low at shape 0.5 (2.0486 ± 0.0034 against
2.0577 ± 0.0018). Path averages are taken to an endless grid by a straight line in
side**(-2/3); the largest grids here were 2,000, and at shape 1 the excess over high levels
again comes out a little low (as in stage 4), so the extrapolation is the weak part.

What would count against it: a fresh slope more than three errors from its prediction, at
shapes nothing has measured. Worth registering: fresh shapes, fresh paths including grids of
side 4,000, fresh limits either side of each shape (`study.py`).
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate, special

from gridpaths.geodesic import collected
from gridpaths.world import generator

ROOT = Path(__file__).resolve().parents[2]

SHAPES = (1.0, 0.5, 2.0, 8.0)  # 1 is the check, where the answer is known
SIDES = (250, 500, 1000, 2000)
GRIDS = {250: 640, 500: 320, 1000: 160, 2000: 80}  # about the same number of cells on paths
LOOK_STREAM = 7201  # looks use streams 1 to 10,000; this look uses 7201 to 7204
LEVELS = (1.0, 2.0, 4.0, 6.0)
STEP = 1e-4  # relative step in the shape for the derivative (checked against 1e-3 below)


# ----------------------------------------------------------------------------- the kind


def hazard_of(shape: float, w: np.ndarray) -> np.ndarray:
    """E, the cumulative hazard of gamma numbers w of this shape: -log of the chance of
    exceeding w."""
    return -np.log(special.gammaincc(shape, w))


def levelled(shape: float, e: np.ndarray) -> np.ndarray:
    """X_k(E): the gamma number with cumulative hazard E, levelled to average 0, spread 1."""
    q = special.gammainccinv(shape, np.exp(-np.asarray(e, dtype=float)))
    return (q - shape) / math.sqrt(shape)


def moved(shape: float, e: np.ndarray, step: float = STEP) -> np.ndarray:
    """k * dX_k(E)/dk: how a number with cumulative hazard E moves, levelled, per unit of
    the logarithm of the shape. A central difference in the shape."""
    h = step * shape
    return shape * (levelled(shape + h, e) - levelled(shape - h, e)) / (2.0 * h)


def over(shape: float, density) -> float:
    """2 * k * the average of dX_k(E)/dk with E drawn from `density` (on 0 to infinity)."""
    value, _ = integrate.quad(
        lambda e: float(moved(shape, np.array([e]))[0]) * density(e), 1e-12, 80.0, limit=800
    )
    return 2.0 * value


def on_path_density(e: float) -> float:
    """The exponential world's best-path numbers (Martin, Sly and Zhang): a quarter, a half
    and a quarter sums of one, two and three exponential numbers."""
    return (0.25 + e / 2.0 + e * e / 8.0) * math.exp(-e)


def size_biased_density(e: float) -> float:
    return e * math.exp(-e)


# ----------------------------------------------------------------------------- the paths


def paths(shape: float, side: int, grids: int, stream: int) -> list[np.ndarray]:
    """The gamma numbers on the middle half of the best path of `grids` square grids."""
    out = []
    for seed in range(1, grids + 1):
        rng = generator(stream, seed, side, side)
        out.append(collected(rng.gamma(shape, 1.0, (side, side)), middle=0.5))
    return out


def average(sample: list[np.ndarray], f) -> tuple[float, float]:
    """The average of f over the numbers on best paths, and its error from grid to grid."""
    per_grid = np.array([np.mean(f(numbers)) for numbers in sample])
    return float(per_grid.mean()), float(per_grid.std(ddof=1) / np.sqrt(len(per_grid)))


def to_endless(values: dict[int, tuple[float, float]]) -> tuple[float, float]:
    """A quantity measured at several sides, taken to an endless grid by a weighted straight
    line in side**(-2/3). Returns the value there and its error."""
    n = np.array(list(values), dtype=float)
    y = np.array([v[0] for v in values.values()])
    e = np.array([v[1] for v in values.values()])
    design = np.stack([np.ones_like(n), n ** (-2.0 / 3.0)], axis=1) / e[:, None]
    covariance = np.linalg.inv(design.T @ design)
    constants = covariance @ design.T @ (y / e)
    return float(constants[0]), float(np.sqrt(covariance[0, 0]))


# ----------------------------------------------------------------------------- the record


def stage_one() -> dict[float, tuple[float, float]]:
    """Stage 1's sharp limits of the gamma worlds the loop read: shape -> (limit, error)."""
    out = {}
    for w in json.loads((ROOT / "lab/sharp.json").read_text()):
        if w["kind"] == "gamma" and w["from"] == "stage 1" and w["read"]:
            out[round(w["settings"]["shape"], 6)] = (w["limit"], w["error"])
    return out


def measured_slope(shape: float, limits: dict) -> tuple[float, float]:
    """The slope per unit of log shape from stage 1's two neighbours of `shape`."""
    lo, hi = limits[round(shape / math.sqrt(2.0), 6)], limits[round(shape * math.sqrt(2.0), 6)]
    return (hi[0] - lo[0]) / math.log(2.0), math.hypot(hi[1], lo[1]) / math.log(2.0)


def smooth_slope(shape: float, limits: dict, degree: int = 4) -> tuple[float, float]:
    """The slope at `shape` of a weighted polynomial in log shape through every read limit."""
    x = np.log(np.array(list(limits)))
    y = np.array([v[0] for v in limits.values()])
    e = np.array([v[1] for v in limits.values()])
    design = np.vander(x, degree + 1, increasing=True) / e[:, None]
    covariance = np.linalg.inv(design.T @ design)
    constants = covariance @ design.T @ (y / e)
    at = math.log(shape)
    gradient = np.array([j * at ** (j - 1) if j else 0.0 for j in range(degree + 1)])
    return float(gradient @ constants), float(np.sqrt(gradient @ covariance @ gradient))


# ----------------------------------------------------------------------------- the look


def apart(a: tuple[float, float], b: tuple[float, float]) -> float:
    return (a[0] - b[0]) / math.hypot(a[1], b[1])


def main() -> None:
    limits = stage_one()
    check = over(1.0, on_path_density)
    print("the check of the derivative: at shape 1 over the exponential world's path numbers")
    print(f"  {check:+.5f} (it must be -1/12 = {-1 / 12:+.5f})")
    print()
    for number, shape in enumerate(SHAPES):
        start = time.time()
        stream = LOOK_STREAM + number
        samples = {s: paths(shape, s, GRIDS[s], stream) for s in SIDES}
        took = time.time() - start
        hazards = {s: [hazard_of(shape, w) for w in samples[s]] for s in SIDES}

        def endless(f, on) -> tuple[float, float]:
            return to_endless({s: average(on[s], f) for s in SIDES})

        def twice_levelled(w, k=shape):
            return 2.0 * (w - k) / math.sqrt(k)

        def slope_of(e, k=shape):
            return 2.0 * moved(k, e)

        identity = endless(twice_levelled, samples)
        predicted = endless(slope_of, hazards)
        rough = endless(lambda e, k=shape: 2.0 * moved(k, e, 1e-3), hazards)
        mean_e = endless(lambda e: e, hazards)
        print(f"shape {shape:g}  (stream {stream}; paths took {took:.0f} s)")
        for s in SIDES:
            m, me = average(hazards[s], slope_of)
            i, ie = average(samples[s], twice_levelled)
            print(f"  side {s:5d}: predicted slope {m:+.4f} ± {me:.4f}   "
                  f"twice the levelled average {i:.4f} ± {ie:.4f}")  # fmt: skip
        key = round(shape, 6)
        if key in limits:
            lim = limits[key]
            print(f"  identity: twice the levelled path average {identity[0]:.4f} ± "
                  f"{identity[1]:.4f}; stage 1's limit {lim[0]:.4f} ± {lim[1]:.4f}; "
                  f"apart {apart(identity, lim):+.1f} errors")  # fmt: skip
        print(f"  predicted slope (endless grid): {predicted[0]:+.4f} ± {predicted[1]:.4f} "
              f"(step ten times larger: {rough[0]:+.4f})")  # fmt: skip
        low, high = round(shape / math.sqrt(2.0), 6), round(shape * math.sqrt(2.0), 6)
        if low in limits and high in limits:
            ms, sm = measured_slope(shape, limits), smooth_slope(shape, limits)
            print(f"  measured slope, stage 1's neighbours: {ms[0]:+.4f} ± {ms[1]:.4f}; "
                  f"apart {apart(predicted, ms):+.1f} errors")  # fmt: skip
            print(f"  smooth curve's slope there: {sm[0]:+.4f} ± {sm[1]:.4f}")
        nu, biased = over(shape, on_path_density), over(shape, size_biased_density)
        print(f"  controls: over the exponential world's path numbers {nu:+.4f}; over "
              f"size-biased numbers {biased:+.4f}; over the kind's own numbers 0")  # fmt: skip
        print(f"  average E on the path {mean_e[0]:.4f} ± {mean_e[1]:.4f} (exponential world 2)")
        for level in LEVELS:
            x = endless(lambda e, c=level: np.maximum(e - c, 0.0), hazards)
            ref = integrate.quad(lambda e, c=level: max(e - c, 0.0) * on_path_density(e), 0, 80)
            print(f"    excess over {level:g}: {x[0]:.4f} ± {x[1]:.4f} "
                  f"(exponential world {ref[0]:.4f})")  # fmt: skip
        print()
        sys.stdout.flush()


if __name__ == "__main__":
    main()
