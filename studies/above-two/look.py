"""
A first look: what does the limit do above skewness 2? Exploratory: it reads only limits
already on the record, and claims nothing.

    python studies/above-two/look.py

**The question** (D13 (c), 2026-12-04). Stage 11's parabola was stated for skewness 0 to 2.
After its verdict, every continuous world on record above 2 sat above it, by up to 0.013 on
the square and less on thin grids (studies/parabola/after.py).

**The idea.** Add one cubic term to the parabola, the same in every direction apart from the
direction factor, and keep the curve through the bell curve at skewness 0:

    limit  =  2 - v(p) [ (2 - s)/12 + b(p) (2 - s)² + e (2 - s)³ ],
    b(p)   =  ((2 - bell limit) / v(p) - 1/6 - 8 e) / 4.

At e = 0 it is stage 11's parabola. The cubic term changes nothing at s = 0 and s = 2; between
them it raises the limit by v e s (2 - s)², and above 2 it raises it more.

**What it showed** (2026-12-04). Fitted to all 64 continuous worlds on record of skewness 0.17
to 3.4, in every direction where the bell curve was read, e = 0.00191 ± 0.00011. The
chi-square falls from 382.7 to 83.9 over the 64 (1.33 per degree of freedom): above 2 from
308.7 to 34.3 over 25 worlds, and between 0.17 and 2 from 74.0 to 49.6 over 39, so the cubic
is better inside the parabola's own range too. Gamma numbers of skewness 3.36 sit within 1.4
errors in all eleven directions, with e the same in each; the largest misses left are Weibull
0.8 (+2.9) and Lomax 8 (+2.4), both on the square. On thin grids (1 by 64 and 1 by 128, against
the bell curve on the same grids) the cubic and the parabola differ by less than the errors.
The best rival, a second curvature used only above 2, does worse (109.8, and it changes
nothing below 2).

What would count against it: continuous kinds above skewness 2, never measured, more than
three errors from it, in any direction; and above all a kind beyond the record's largest
skewness, 3.36, where a cubic term grows fastest and the curve might instead level off.
Worth registering (`study.py`).
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from research_loop.study import sibling

from gridpaths.firstorder import direction_factor
from gridpaths.onrecord import worlds

HERE = Path(__file__).resolve().parent
parabola = sibling(HERE.parent / "parabola" / "look.py", "look")  # bell
E, E_ERROR = 0.00191, 0.00011  # fitted below on the record (2026-12-04)
WHOLE = ("poisson", "geometric", "negative_binomial", "bernoulli")


def nearest(p: float) -> float | None:
    near = [q for q in parabola.bell() if abs(math.log(q / p)) < 1e-6]
    return near[0] if near else None


def cubic(s: float, p: float, e: float = E, e_error: float = E_ERROR) -> tuple[float, float]:
    """The cubic's limit at skewness s and proportion p (one the bell curve was read at), and
    its error from the bell curve's and from e's (none when e_error is 0)."""
    limit, error, _ = parabola.bell()[nearest(p)]
    v = direction_factor(nearest(p))
    t = 2.0 - s
    b = ((2.0 - limit) / v - 1.0 / 6.0 - 8.0 * e) / 4.0
    law = 2.0 - v * (t / 12.0 + b * t * t + e * t**3)
    return law, math.hypot(error / 4.0 * t * t, v * s * t * t * e_error)


def in_scope() -> list[dict]:
    return [w for w in worlds()
            if w["read"] and w["kind"] not in WHOLE and 0.17 <= w["skewness"] <= 3.5
            and nearest(w["proportion"]) is not None]  # fmt: skip


def chi_square(e: float, rows: list[dict]) -> float:
    total = 0.0
    for w in rows:  # the fit counts the bell curve's error, not e's own
        law, law_error = cubic(w["skewness"], w["proportion"], e, 0.0)
        error = math.hypot(w["error"], law_error)
        total += ((w["limit"] - law) / error) ** 2
    return total


def fit() -> tuple[float, float, float, int]:
    """e by least squares over the worlds in scope: (e, its error, chi-square, worlds)."""
    from scipy.optimize import minimize_scalar

    rows = in_scope()
    best = minimize_scalar(lambda e: chi_square(e, rows), bounds=(-0.1, 0.1), method="bounded")
    h = 1e-4
    curve = (chi_square(best.x + h, rows) - 2 * best.fun + chi_square(best.x - h, rows)) / h**2
    return float(best.x), float(np.sqrt(2.0 / curve)), float(best.fun), len(rows)


if __name__ == "__main__":
    e, e_error, chi, n = fit()
    rows = in_scope()
    below = [w for w in rows if w["skewness"] <= 2.0]
    above = [w for w in rows if w["skewness"] > 2.0]
    print(f"e = {e:.5f} ± {e_error:.5f}; chi-square {chi:.1f} over {n} worlds "
          f"(at e = 0: {chi_square(0.0, rows):.1f}); up to 2: {chi_square(e, below):.1f} "
          f"(at 0: {chi_square(0.0, below):.1f}) over {len(below)}; above 2: "
          f"{chi_square(e, above):.1f} (at 0: {chi_square(0.0, above):.1f}) "
          f"over {len(above)}")  # fmt: skip
    for w in sorted(in_scope(), key=lambda w: (w["skewness"] <= 2.0, -w["skewness"])):
        law, law_error = cubic(w["skewness"], w["proportion"])
        z = (w["limit"] - law) / math.hypot(w["error"], law_error)
        print(f"{w['kind']:17s} {str(w['settings'])[:24]:24s} 1/{1 / w['proportion']:5.2f} "
              f"s {w['skewness']:.2f} found {w['limit']:.4f} cubic {law:.4f} "
              f"z {z:+.1f}")  # fmt: skip
