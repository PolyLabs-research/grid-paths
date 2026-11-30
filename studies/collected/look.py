"""
A first look: what the best path collects, and what that says about a world's limit.
Exploratory.

    python studies/collected/look.py

**What is asked.** D5 (2): what, beside skewness, decides a world's limit? Instead of
searching through statistics of the numbers, this starts from an exact fact. Change the
numbers in every cell a little, and the best total changes, to first order, by the sum of the
changes along the best path (the path itself is already the best, so moving it gains nothing
more at first order). So near a world we can solve, the limit of any other world is fixed by
one thing: which numbers the solved world's best path collects.

Put precisely. Write every kind of number as a function of an exponential number E: the
kind's numbers are Q(E), where Q is the kind's quantile function read on the exponential's
scale. The exponential kind is Q(E) = E. Level Q(E) to average 0 and spread 1. Then for a
kind close to the exponential one,

    limit  =  2  +  2 * ( average of the levelled Q over the numbers on the best path
                          -  average of the levelled Q over "size-biased" numbers )

where the best path is the exponential world's, and a size-biased exponential number is one
drawn with chance in proportion to its size (density E * exp(-E)). The second average is
simply the correlation between the kind's numbers and E. Call the bracket times two the
kind's first-order score.

Two things follow, and both can be checked against what is on the record.

1. The score is a property of the kind computed without running its world, and for kinds
   near the exponential one it should equal the measured limit less 2.
2. The hazard rule, near the exponential world, becomes a statement about the best path
   alone. A falling hazard is a Q that curves upward and a rising hazard one that curves
   downward. The score is positive for every upward-curving Q exactly when the numbers on the
   best path are more spread out than size-biased numbers of the same average, in the sense
   that their average excess over any level is at least as large.

**What is read.** In the exponential world on look streams: the numbers on the best path of
grids of side 250 to 2,000 (the middle half of each path, away from the corners), each
average taken to an endless grid by a straight line in side**(-2/3). Then every kind already
measured: its score, beside its measured limit.

**What it showed** (2026-11-30).

- *The best path's numbers average 2, as they must.* Taken to an endless grid, 1.9995 ± 0.0014.
  Their spread squared is 2.51, where size-biased numbers have 2.
- *They exceed size-biased numbers at every level.* The average excess over a level is larger
  on the best path at every one of nine levels from 0.5 to 8, by 8 to 40 errors. That is the
  condition under which, near the solved world, every upward-curving Q raises the limit and
  every downward-curving one lowers it: the hazard rule, to first order, from a fact about
  the solved world alone.
- *They have a simple form.* A quarter single exponential numbers, a half sums of two, a
  quarter sums of three, which is one exponential number plus two more that are each there
  with chance a half: density (2 + 4x + x**2) * exp(-x) / 8. Its average excess over a level
  c is exp(-c) * (2 + c + c**2 / 8), and the measured excess agrees with that at all ten
  levels, each within about one error. I guessed the form from the average and the spread
  and then checked it against the excesses. (It turned out to be a known theorem: below.)
- *The score is right where it should be.* For the four measured kinds whose score is under
  0.04 in size (gamma of shapes 0.71 and 1.41, weibull with c = 0.8 a little further out,
  lognormal) the score and the measured limit less 2 agree within 0.003. Further from the
  exponential kind the score has the right sign but falls short (the bell curve scores -0.16
  and reads -0.26). For coarse whole-number kinds it fails: geometric kinds read exactly 2
  and score up to +0.17, and sparse coins score above 0 and read below.

Then two things came in, in this order (2026-11-30).

- *A look at oblong grids* (stream 7003; proportions 1/4 and 1/16). I guessed that the form
  would be the same with the two extra numbers each present with chance u/2 in place of a
  half. At 1/4 that fitted; at 1/16 it did not (the spread squared was 1.891 ± 0.015 against
  the guess's 1.830, and the excesses were up to 3.8 errors high). The guess was wrong.
- *The literature.* A search by an agent found that the form on the square is a theorem:
  Martin, Sly and Zhang, "Convergence of the environment seen from geodesics in exponential
  last-passage percolation" (arXiv:2106.05242), who state the density
  (1/4 + x/2 + x**2/8) * exp(-x) in their abstract. I had found it from these grids without
  knowing that. Their theorem also gives the mixture in every direction, and it is not my
  guess: at 1/16 theirs gives a spread squared of 1.870 and excesses within 1.5 errors of the
  look's. The first-order argument itself is published for the sister problem (Bates 2024,
  Lemma 3.5) and, as far as the search found, has not been used here. From the agent's
  report; I have not read either paper.

With their mixture for every direction, the same argument gives a kind's score in any
direction: its score on the square times 4 * sqrt(p) / (1 + sqrt(p))**2 for rows over columns
p. Stage 3's three worlds, which are far from the exponential kind, sit on either side of
that factor: at 1/16 it is 0.640, where the two rising worlds have 0.58 and 0.55 of their
distance from 2 on the square and the falling one 0.73.

And one thing follows with no "first order" in it: a world's best total is at least its total
along the exponential world's best path, so every kind's limit is at least twice the average
of its levelled Q over that mixture. Across the 50 square worlds on record no limit is below
that bound by more than a third of an error, and for the seven continuous kinds with a
falling hazard the bound is itself above 2.

What is worth putting on the record (study.py): what the best path collects, on fresh grids,
a larger size and two oblong shapes, against their theorem; the score as a prediction for
eight kinds near the exponential one that nothing has measured, two of them with a hazard
that neither rises nor falls, where the hazard rule says nothing and the score says which
side of 2; the score in two oblong directions; and the bound.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from gridpaths import firstorder, generator
from gridpaths.geodesic import collected

ROOT = Path(__file__).resolve().parents[2]
SIDES = (250, 500, 1000, 2000)
GRIDS = {250: 640, 500: 320, 1000: 160, 2000: 80}  # about the same number of cells on paths
LEVELS = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0])
LOOK_STREAM = 7001


def paths(
    side: int, grids: int, stream: int = LOOK_STREAM, proportion: float = 1.0
) -> list[np.ndarray]:
    """The numbers on the middle half of the best path of `grids` exponential grids. For a
    grid that is not square, `side` is the side of the square of the same area."""
    root = math.sqrt(proportion)
    rows, cols = max(1, round(side * root)), max(1, round(side / root))
    out = []
    for seed in range(1, grids + 1):
        rng = generator(stream, seed, rows, cols)
        out.append(collected(rng.exponential(1.0, (rows, cols)), middle=0.5))
    return out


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


def average(sample: list[np.ndarray], f) -> tuple[float, float]:
    """The average of f over the numbers on best paths, and its error from grid to grid."""
    per_grid = np.array([np.mean(f(numbers)) for numbers in sample])
    return float(per_grid.mean()), float(per_grid.std(ddof=1) / np.sqrt(len(per_grid)))


def measured_kinds() -> list[dict]:
    """Every kind measured on the square, with its sharp limit (lab/sharp.json)."""
    return json.loads((ROOT / "lab/sharp.json").read_text())


def main() -> None:
    samples = {side: paths(side, GRIDS[side]) for side in SIDES}
    print("the numbers on the best path of the exponential world (middle half of each path)")
    for side, sample in samples.items():
        m, me = average(sample, lambda t: t)
        v, _ = average(sample, lambda t: (t - 2.0) ** 2)
        print(f"  side {side:5d}: {len(sample)} grids, average {m:.4f} ± {me:.4f}, "
              f"average squared distance from 2: {v:.3f}")  # fmt: skip
    mean = to_endless({s: average(samples[s], lambda t: t) for s in SIDES})
    second = to_endless({s: average(samples[s], lambda t: t**2) for s in SIDES})
    print(f"  endless grid: average {mean[0]:.4f} ± {mean[1]:.4f} (it must be 2); "
          f"spread squared {second[0] - mean[0] ** 2:.3f} (size-biased numbers: 2)")  # fmt: skip
    print()
    print("average excess over a level: best path, beside size-biased numbers of average 2")
    print("  level   best path          size-biased   difference (in its errors)")
    for level in LEVELS:
        excess = to_endless({s: average(samples[s], lambda t, c=level: np.maximum(t - c, 0.0))
                             for s in SIDES})  # fmt: skip
        biased = float(np.exp(-level) * (level + 2.0))
        print(f"  {level:4.1f}   {excess[0]:.4f} ± {excess[1]:.4f}   {biased:.4f}       "
              f"{excess[0] - biased:+.4f} ({(excess[0] - biased) / excess[1]:+.1f})")  # fmt: skip
    print()
    print("each kind measured: its first-order score, beside its measured limit less 2")
    print("  kind               settings              hazard   from paths         closed    "
          "measured   apart")  # fmt: skip
    rows = []
    for w in measured_kinds():
        q = firstorder.quantile(w["kind"], **w["settings"])
        on_path = to_endless({s: average(samples[s], q) for s in SIDES})
        biased = firstorder._average(w["kind"], w["settings"], "two")
        closed = firstorder.score(w["kind"], **w["settings"])
        rows.append((w, 2.0 * (on_path[0] - biased), 2.0 * on_path[1], closed))
    for w, score, error, closed in sorted(rows, key=lambda r: r[0]["limit"]):
        text = ", ".join(f"{k}={v:g}" for k, v in w["settings"].items())
        measured = w["limit"] - 2.0
        print(f"  {w['kind']:18s} {text:21s} {w['hazard']:8s} {score:+.4f} ± {error:.4f}   "
              f"{closed:+.4f}   {measured:+.4f}    {closed - measured:+.4f}")  # fmt: skip


if __name__ == "__main__":
    main()
