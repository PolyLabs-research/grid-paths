"""
A first look: what the geometric world's best paths collect, in a form? Exploratory.

    python studies/geometric-form/look.py            measures, and saves scratch/look.json
    python studies/geometric-form/look.py read       reads the saved numbers again

**What is asked.** D7 (a). In the exponential world the numbers on the best path are a
theorem (Martin, Sly and Zhang): their density is the kind's own times 1/4 + x/2 + x²/8. For
the geometric world the same paper asks what they are, and notes that best paths there tie.
Stage 5 measured, at q = 0.5, the share of each whole number on the leftmost best path and on
some best path, and divided by the kind's own chance it rises with the number almost as a
quadratic. If a form holds across q, slopes near the geometric world follow with no grid.

**What is read**, at q = 0.2, 0.35, 0.5, 0.65 and 0.8 (look streams 7401 to 7405), square
grids of side 100 to 3,200 (4,000 to 60 of them), the middle half of the anti-diagonals:

1. Per diagonal, for each whole number j: the cells of number j on the leftmost best path
   (one cell per diagonal in all), and on some best path, the latter as the average of its
   two exact forms (`gridpaths.ties`). Each carried to an endless grid.
2. Each divided by the kind's own chance P(j): the ratio the theorem gives as a quadratic in
   the exponential world.
3. Checks: the leftmost path's numbers average q / (1 - q) + sqrt(q) / (1 - q) (the world
   reads 2); and sum over j of (j + 1) times the cells on some best path is
   (1 + sqrt(q))² / (2 sqrt(q) (1 - q)) (stage 5: the slope along the family is 0).

**What it showed** (2026-11-30; streams 7401 to 7405; 14 minutes at half a core).

1. At every q, both ratios (leftmost path over P(j), and some best path over P(j)) are
   quadratics in j: a cubic term is zero within its error everywhere (chi-square per degree
   of freedom 0.6 to 1.6 for the quadratic).
2. Their j² coefficient is the same for both, and it is (ln q)² / 8, which is the theorem's
   x²/8 with x = j ln(1/q): fitted over it, 1.010 ± 0.021, 1.005 ± 0.019, 1.024 ± 0.018,
   1.007 ± 0.019 for the leftmost path at q = 0.35, 0.5, 0.65, 0.8, and 0.99 to 1.03 for some
   best path; at q = 0.2, 1.094 ± 0.027 and 1.061 ± 0.042.
3. So a form with no fitted constant: the leftmost path holds the number j with chance
   P(j) (a + b j + (j ln q)² / 8), with a and b fixed by its total, 1, and its average,
   q / (1 - q) + sqrt(q) / (1 - q) (`form`). Against every class measured its chi-square per
   class is 0.84, 1.28, 0.98 and 0.90 at q = 0.35, 0.5, 0.65 and 0.8 (9 to 35 classes, the
   worst class 1.5 to 2.9 errors out), and 3.78 at q = 0.2 (6 classes, worst 3.1). It holds
   from q = 0.35 up and fails at q = 0.2, where 80% of the cells are 0.
4. The obvious rival, the exponential world's theorem rounded down to whole numbers (a
   geometric number is an exponential one rounded down on a scale ln(1/q)), fits as well at
   q = 0.65 and 0.8 (chi-square per class 0.83, 0.91), worse at 0.5 (2.20), and fails at 0.35
   (11.1) and 0.2 (98). Its average is not the path's (2.4001 against 2.4142 at q = 0.5), so
   it cannot be the form.
5. Checks: the leftmost path's average within 1 to 2 errors of q / (1 - q) + sqrt(q) / (1 - q)
   at every q; the sum of (j + 1) times the cells on some best path within 0.3 to 2.1 errors of
   (1 + sqrt(q))² / (2 sqrt(q) (1 - q)).
6. Cells per diagonal on some best path: 1.819, 1.474, 1.293, 1.173, 1.087 at q = 0.2 to 0.8.
   Some best path's ratio has the same j² coefficient as the leftmost path's; its other two
   are not fixed by anything known here, so it has no form yet.

What would count against the form: a fresh q in the range where it held whose classes it does
not fit. Worth registering (`study.py`): fresh q = 0.3 (near where it fails), 0.42, 0.58 and
0.72, with the rounded theorem as the control where the two differ.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

from gridpaths import ties
from gridpaths.limits import fixed_power_limit
from gridpaths.world import generator

HERE = Path(__file__).resolve().parent
SAVED = HERE / "scratch" / "look.json"
QS = (0.2, 0.35, 0.5, 0.65, 0.8)
SIDES = {100: 4000, 200: 2000, 400: 1000, 800: 500, 1600: 250, 3200: 60}
LOOK_STREAM = 7401


def top_for(q: float) -> int:
    """Numbers tallied one by one: past the point where one cell in 10**12 holds them."""
    return int(math.log(1e-12) / math.log(q)) + 2


def chances(q: float, top: int) -> np.ndarray:
    return (1.0 - q) * q ** np.arange(top)


def form(q: float, top: int) -> np.ndarray:
    """The candidate: P(j) (a + b j + c j²) with c = (ln q)² / 8 and a, b fixed by a total
    of 1 and an average of q / (1 - q) + sqrt(q) / (1 - q), for j = 0 to top - 1."""
    mu = q / (1.0 - q)
    m2 = q * (1.0 + q) / (1.0 - q) ** 2
    m3 = q * (1.0 + 4.0 * q + q * q) / (1.0 - q) ** 3
    c = math.log(q) ** 2 / 8.0
    a, b = np.linalg.solve(
        np.array([[1.0, mu], [mu, m2]]),
        np.array([1.0 - c * m2, mu + math.sqrt(q) / (1 - q) - c * m3]),
    )
    j = np.arange(top)
    return chances(q, top) * (a + b * j + c * j * j)


def rounded_theorem(q: float, top: int) -> np.ndarray:
    """The rival: the exponential world's best-path numbers (density (1/4 + x/2 + x²/8) e^-x)
    rounded down on the scale ln(1/q), in closed form."""
    theta = -math.log(q)

    def above(x: float) -> float:  # the chance such a number exceeds x
        return (1.0 + 0.75 * x + x * x / 8.0) * math.exp(-x)

    return np.array([above(k * theta) - above((k + 1) * theta) for k in range(top)])


def against(r: dict, chances_of: np.ndarray) -> tuple[float, float, int]:
    """Chi-square per class and the worst class, in errors, of the leftmost path's measured
    shares against these chances, over the classes measured well (P(j) * 300,000 > 30)."""
    v = np.array([np.nan if x is None else x for x in r["left"]], dtype=float)
    e = np.array([np.nan if x is None else x for x in r["left_error"]], dtype=float)
    p = chances(r["q"], len(v))
    ok = np.isfinite(v) & np.isfinite(e) & (e > 0) & (p * 3e5 > 30)
    z = (v[ok] - chances_of[: len(v)][ok]) / e[ok]
    return float(np.mean(z**2)), float(np.max(np.abs(z))), int(ok.sum())


def one_grid(u: np.ndarray, q: float, top: int) -> dict:
    cdf = 1.0 - q ** (np.arange(top + 60) + 1)
    t = ties.tallies(ties.numbers(u, cdf), middle=0.5, top=top)
    p = chances(q, top)
    some = t["some"].copy()
    # the average of the two exact forms of "some best path" (their expectations are equal)
    some[:-1] = (t["some"][:-1] + t["every"][1:] * p[:-1] / p[1:]) / 2.0
    j = np.arange(top)
    return {
        "left": t["left"],
        "some": some,
        "checks": np.array([np.sum(j * t["left"]), np.sum((j + 1) * some), some.sum()]),
    }


def measure(q: float, stream: int) -> dict:
    top = top_for(q)
    per_side: dict = {"left": {}, "some": {}, "checks": {}}
    for side, grids in SIDES.items():
        start = time.time()
        rows = [one_grid(generator(stream, s, side, side).random((side, side)), q, top)
                for s in range(1, grids + 1)]  # fmt: skip
        for key in per_side:
            a = np.array([r[key] for r in rows])
            per_side[key][side] = (a.mean(axis=0), a.std(axis=0, ddof=1) / math.sqrt(len(a)))
        print(f"  q {q:g}, side {side}: {grids} grids in {time.time() - start:.0f} s")
        sys.stdout.flush()
    out: dict = {"q": q, "top": top}
    for key, sides in per_side.items():
        values, errors = [], []
        for j in range(top):
            if j >= len(sides[max(SIDES)][0]):
                break
            by = {s: (float(m[j]), float(e[j]), 0) for s, (m, e) in sides.items()}
            if any(v[1] == 0.0 for v in by.values()):  # never seen at some size: not carried
                values.append(None)
                errors.append(None)
                continue
            fit = fixed_power_limit(by)
            values.append(fit["limit"])
            errors.append(fit["error"])
        out[key] = values
        out[f"{key}_error"] = errors
        out[f"{key}_largest_side"] = [float(x) for x in sides[max(SIDES)][0]]
    return out


def report(r: dict) -> None:
    q, top = r["q"], r["top"]
    p = chances(q, top)
    j = np.arange(top)

    def arr(key):
        return np.array([np.nan if v is None else v for v in r[key]])

    left, some, le, se = arr("left"), arr("some"), arr("left_error"), arr("some_error")
    checks, checks_e = arr("checks"), arr("checks_error")
    mean_must = (q + math.sqrt(q)) / (1.0 - q)
    sum_must = (1.0 + math.sqrt(q)) ** 2 / (2.0 * math.sqrt(q) * (1.0 - q))
    print(f"q = {q:g}: leftmost path's average {checks[0]:.4f} ± {checks_e[0]:.4f} (must be "
          f"{mean_must:.4f}); sum of (j + 1) x some {checks[1]:.4f} ± {checks_e[1]:.4f} (must "
          f"be {sum_must:.4f}); cells on some best path per diagonal {checks[2]:.4f} ± "
          f"{checks_e[2]:.4f}")  # fmt: skip
    print("     j    P(j)      left/P            some/P")
    shown = [k for k in range(top) if p[k] * 3e5 > 30 and np.isfinite(some[k])][:14]
    for k in shown:
        print(
            f"  {k:4d}  {p[k]:.5f}  {left[k] / p[k]:7.4f} ± {le[k] / p[k]:.4f}  "
            f"{some[k] / p[k]:7.4f} ± {se[k] / p[k]:.4f}"
        )
    for name, v, e in (("left", left, le), ("some", some, se)):
        x, y, w = j[shown], v[shown] / p[shown], np.maximum(e[shown] / p[shown], 1e-9)
        for degree in (2, 3):
            design = np.vander(x, degree + 1, increasing=True) / w[:, None]
            cov = np.linalg.inv(design.T @ design)
            c = cov @ design.T @ (y / w)
            chi2 = float(np.sum((design @ c - y / w) ** 2)) / (len(x) - degree - 1)
            terms = ", ".join(
                f"{c[i]:+.4f} ± {math.sqrt(cov[i, i]):.4f}" for i in range(degree + 1)
            )
            print(
                f"  {name}/P as a polynomial of degree {degree} in j: {terms}; chi2/dof {chi2:.2f}"
            )
    print()


def main() -> None:
    if sys.argv[1:] != ["read"]:
        results = []
        for n, q in enumerate(QS):
            results.append(measure(q, LOOK_STREAM + n))
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(results))
    for r in json.loads(SAVED.read_text()):
        report(r)


if __name__ == "__main__":
    main()
