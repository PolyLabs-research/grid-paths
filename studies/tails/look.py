"""
A first look: how do the tails move the limit near skewness 0? Exploratory: it reads only
limits already on the record, and claims nothing.

    python studies/tails/look.py

**The question** (D13 (b), 2026-12-04). Stage 11's parabola leaves out skewness 0 on the
square, where kinds of no skew read in the order of their tails (stage 2b): uniform 10.7
errors below the bell curve, triangular 3.1 below, logistic 6.0 above, Laplace 9.6 above.

**What it showed** (2026-12-04).

- *At skewness 0 the first-order formula carries the tails.* Its score (gridpaths.firstorder,
  the limit less 2 to first order near the exponential kind) differs between kinds of no skew,
  and the limit's distance from the bell curve's is 0.2354 ± 0.0153 times the score's
  distance from the bell curve's score: chi-square 3.4 over 3 degrees of freedom for the four
  kinds (residuals -0.1, +1.5, +1.0, +0.1 errors). Kurtosis in its place fails (chi-square
  31.9 over 3).
- *Above skewness 0 the same term is not seen.* For continuous kinds of skewness 0.17 to 2
  whose score departs from the gamma kind's of the same skewness, the term predicts
  departures from the parabola of -0.005 to +0.0015; what is measured is near zero: the
  fraction of the term present (f below) is -0.3 (Weibull 3, skewness 0.17), 0.2 (beta
  (3, 4.91), 0.30), -0.3 (beta (2, 5), 0.60), -0.9 (half-normal, 1.0), and the constant
  term misses beta (2, 5) by 4.8 errors, half-normal and beta (3, 4.91) by 3.8. Splitting
  the score into the parts from below and above any level does not mend it (chi-square 40 or
  more over 13).

So the reading: the tails move the limit at skewness 0, by 0.235 times the score's excess,
and that term fades as the skewness leaves 0, being mostly gone by 0.17 to 0.3. Where between
0 and 0.17 it fades is not seen: the record has nothing there, and the kinds above 0.17 have
small excesses. What would count against it: fresh kinds of no skew off the rule by more than
three errors; or kinds of skewness about 0.22 with large excesses keeping more than half of
the term. Worth registering (`study.py`).
"""

from __future__ import annotations

import math

import numpy as np

from gridpaths.firstorder import score
from gridpaths.onrecord import worlds

BELL = (1.7404, 0.0011)  # the bell curve's limit on the square (studies/bell-curve, sharp)
LAMBDA, LAMBDA_ERROR = 0.2354, 0.0153  # fitted below on the record (2026-12-04)
SYMMETRIC = ("uniform", "triangular", "logistic", "laplace")


def reference(s: float) -> float:
    """The score of the reference kind of skewness s: the bell curve at 0, else gamma."""
    return score("normal") if s <= 0.0 else score("gamma", shape=4.0 / s**2)


def excess(kind: str, settings: dict, s: float) -> float:
    """The kind's first-order score less its reference's."""
    return score(kind, **settings) - reference(s)


def rule(kind: str, settings: dict) -> tuple[float, float]:
    """The limit of a kind of no skew on the square, and its error, by the rule."""
    x = excess(kind, settings, 0.0)
    return BELL[0] + LAMBDA * x, math.hypot(BELL[1], LAMBDA_ERROR * x)


def fit() -> tuple[float, float, float, list[float]]:
    """LAMBDA from the four kinds of no skew on record: (lambda, error, chi-square, residuals)."""
    xs, ys, es = [], [], []
    for w in worlds():
        if w["kind"] in SYMMETRIC and w["proportion"] == 1.0 and w["read"]:
            xs.append(excess(w["kind"], w["settings"], 0.0))
            ys.append(w["limit"] - BELL[0])
            es.append(math.hypot(w["error"], BELL[1]))
    x, y, e = map(np.array, (xs, ys, es))
    lam = float(np.sum(x * y / e**2) / np.sum(x**2 / e**2))
    resid = (y - lam * x) / e
    return lam, float(1.0 / math.sqrt(np.sum(x**2 / e**2))), float(np.sum(resid**2)), list(resid)


if __name__ == "__main__":
    import importlib.util
    from pathlib import Path

    here = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location("parabola", here.parent / "parabola/look.py")
    parabola = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parabola)
    lam, lam_error, chi, resid = fit()
    print(f"lambda {lam:.4f} ± {lam_error:.4f}, chi-square {chi:.1f} over 3; residuals",
          " ".join(f"{r:+.1f}" for r in resid))  # fmt: skip
    for w in sorted(worlds(), key=lambda w: w["skewness"]):
        s = w["skewness"]
        if w["proportion"] != 1.0 or not w["read"] or not 0.15 <= s <= 2.0:
            continue
        if w["kind"] in ("gamma", "exponential", "normal", "poisson", "geometric",
                         "negative_binomial", "bernoulli"):  # fmt: skip
            continue
        law, law_error = parabola.law(s, 1.0)
        term = LAMBDA * excess(w["kind"], w["settings"], s)
        f = (w["limit"] - law) / term
        z = (w["limit"] - law - term) / math.hypot(w["error"], law_error)
        print(f"{w['kind']:17s} {str(w['settings']):26s} s {s:.2f} term {term:+.4f} "
              f"found - parabola {w['limit'] - law:+.4f}  f {f:+.1f}  "
              f"constant term z {z:+.1f}")  # fmt: skip
