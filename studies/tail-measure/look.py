"""
A first look: one measure of the far tail for the square? Exploratory: it reads only limits
already on the record, and claims nothing.

    python studies/tail-measure/look.py      (about a minute: many integrals)

**The question** (D14 (b), 2026-12-05). On the square, at a given skewness, kinds whose far
tail is heavier than the gamma kind's read higher than stage 14's cubic, at skewness 0 (stage
13: Student's t above Laplace) and above 2.5 (stage 14: Weibull, Lomax, the mixed
exponential). Neither the first-order score nor the kurtosis measured it.

**What is read.** Every continuous square world on record of skewness 0 to 3.6 that is not a
gamma kind (29: those of `gridpaths.onrecord`, and the square worlds of studies/tails and
studies/above-two). For each, its residual from the cubic (studies/above-two/look.py) and,
for each candidate measure, its excess over the gamma kind of the same skewness (the bell
curve at 0). Candidates: the first-order score, the kurtosis, the expected largest of n for n
= 2 to 16,384, the expected smallest of n for n = 4 to 64; each times one constant, times a
constant and |s - s0|, or times a constant and (s - s0)².

**What it showed** (2026-12-05). With one constant, no measure fits all 29 (the best,
the largest of 256, leaves a chi-square of 164; with none, 837). The reason: in the middle
(skewness 0.3 to 2.4) kinds read on the cubic whatever their tails (13 worlds, chi-square 19
with no term), while at the two ends the tails move the limit. With the term made to vanish at
one middle skewness, the expected largest of 1,024 numbers fits best:

    limit  =  cubic(s)  +  0.0053 (s - 1.33)²  [ M(kind) - M(gamma kind of skewness s) ],

M being the average of the largest of 1,024 levelled numbers (`properties.expected_largest`).
Chi-square 47.5 over 29 worlds, two constants fitted; the largest residuals are triangular
(+2.7 errors) and Lomax 8 (-2.3). It also fits Student's t (6) (+1.9), which the score missed
by 5.3, and the near-zero middle. With the same shape, the first-order score does far worse
(122), the kurtosis too (120), and the largest of 256 or 4,096 somewhat worse (57, 59); this
script prints those. The measure, the shape and both constants were chosen after seeing these
29 worlds, among about forty variants. The others were the expected smallest of 4, 16 and 64,
the largest of 2 to 64 and of 16,384, and a shape |s - s0|. They were tried in a scratch
script that was not kept, and none did better.

What would count against it: fresh square kinds more than three errors from it, above all a
power tail at skewness 0 (Student's t (5)), a heavy-tailed kind in the middle where it says the
tails do not matter, and heavy kinds above 3. Worth registering (`study.py`).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from research_loop.study import sibling

from gridpaths.firstorder import score
from gridpaths.onrecord import worlds
from gridpaths.properties import expected_largest, kurtosis, skewness

HERE = Path(__file__).resolve().parent
above = sibling(HERE.parent / "above-two" / "look.py", "look")  # cubic
N = 1024
LAMBDA, S0 = 0.0053, 1.33  # fitted below (2026-12-05); see fit()
WHOLE = ("poisson", "geometric", "negative_binomial", "bernoulli")
REFERENCE = ("gamma", "exponential", "normal")


def reference(s: float) -> tuple[str, dict]:
    return ("normal", {}) if s <= 0.0 else ("gamma", {"shape": 4.0 / s**2})


def excess(kind: str, settings: dict, n: int = N) -> float:
    """The kind's expected largest of n less the gamma kind's of the same skewness."""
    rk, rs = reference(skewness(kind, **settings))
    return expected_largest(kind, n, **settings) - expected_largest(rk, n, **rs)


def law(kind: str, settings: dict, cov: np.ndarray | None = None) -> tuple[float, float]:
    """The hypothesis's limit on the square, and its error: the cubic's and, if given, the
    fitted constants' (cov is their covariance, lambda then s0)."""
    s = skewness(kind, **settings)
    base, base_error = above.cubic(s, 1.0)
    x = excess(kind, settings)
    term = LAMBDA * (s - S0) ** 2 * x
    error = base_error
    if cov is not None:
        grad = np.array([(s - S0) ** 2 * x, -2.0 * LAMBDA * (s - S0) * x])
        error = math.hypot(error, float(np.sqrt(grad @ cov @ grad)))
    return base + term, error


def rows() -> list[dict]:
    out = [w for w in worlds() if w["proportion"] == 1.0 and w["read"] and w["kind"] not in WHOLE
           and w["kind"] not in REFERENCE and -0.01 <= w["skewness"] <= 3.7]  # fmt: skip
    for study in ("tails", "above-two"):
        record = json.loads((HERE.parent / study / "records.jsonl").read_text().splitlines()[-1])
        for d in record["detail"]:
            if d.get("proportion", 1.0) == 1.0 and d["read"]:
                out.append({"kind": d["world"], "settings": d["settings"], "limit": d["limit"],
                            "error": d["error"],
                            "skewness": skewness(d["world"], **d["settings"])})  # fmt: skip
    return out


def fit(data: list[dict]) -> tuple[float, float, float, np.ndarray]:
    """(lambda, s0, chi-square, covariance of lambda and s0) by least squares."""
    from scipy.optimize import least_squares

    s = np.array([max(w["skewness"], 0.0) for w in data])
    x = np.array([excess(w["kind"], w["settings"]) for w in data])
    base = np.array([above.cubic(max(w["skewness"], 0.0), 1.0) for w in data])
    y = np.array([w["limit"] for w in data]) - base[:, 0]
    e = np.hypot([w["error"] for w in data], base[:, 1])

    def resid(c):
        return (y - c[0] * (s - c[1]) ** 2 * x) / e

    best = least_squares(resid, [0.005, 1.3])
    jac = best.jac
    cov = np.linalg.inv(jac.T @ jac)
    return float(best.x[0]), float(best.x[1]), float(np.sum(best.fun**2)), cov


if __name__ == "__main__":
    data = rows()
    lam, s0, chi, cov = fit(data)
    print(f"{len(data)} worlds; lambda {lam:.5f} ± {math.sqrt(cov[0, 0]):.5f}, s0 {s0:.3f} ± "
          f"{math.sqrt(cov[1, 1]):.3f}, chi-square {chi:.1f}")  # fmt: skip
    for w in sorted(data, key=lambda w: w["skewness"]):
        pred, pred_error = law(w["kind"], w["settings"])
        z = (w["limit"] - pred) / math.hypot(w["error"], pred_error)
        print(f"{w['kind']:18s} {str(w['settings'])[:20]:20s} s {w['skewness']:.2f} found "
              f"{w['limit']:.4f} law {pred:.4f} z {z:+.1f}")  # fmt: skip
    # the rivals, each with one constant over all the worlds
    y = np.array([w["limit"] - above.cubic(max(w["skewness"], 0.0), 1.0)[0] for w in data])
    e = np.array([math.hypot(w["error"], above.cubic(max(w["skewness"], 0.0), 1.0)[1])
                  for w in data])  # fmt: skip
    print(f"no term: chi-square {np.sum((y / e) ** 2):.1f}")
    rivals = {
        "first-order score": lambda w: (
            score(w["kind"], **w["settings"])
            - score(*reference(w["skewness"])[:1], **reference(w["skewness"])[1])
        ),
        "kurtosis": lambda w: kurtosis(w["kind"], **w["settings"]) - 1.5 * w["skewness"] ** 2,
        "largest of 256": lambda w: excess(w["kind"], w["settings"], 256),
        "largest of 1,024": lambda w: excess(w["kind"], w["settings"], 1024),
    }
    s = np.array([max(w["skewness"], 0.0) for w in data])
    rivals["largest of 4,096"] = lambda w: excess(w["kind"], w["settings"], 4096)
    from scipy.optimize import minimize_scalar

    for name, measure in rivals.items():
        x = np.array([measure(w) for w in data])
        c = float(np.sum(x * y / e**2) / np.sum(x * x / e**2))
        one = float(np.sum(((y - c * x) / e) ** 2))

        def shaped(s0, x=x):
            z = x * (s - s0) ** 2
            k = np.sum(z * y / e**2) / np.sum(z * z / e**2)
            return float(np.sum(((y - k * z) / e) ** 2))

        best = minimize_scalar(shaped, bounds=(0.2, 3.0), method="bounded")
        print(f"{name}: one constant, chi-square {one:.1f}; times (s - s0)², "
              f"{best.fun:.1f} at s0 {best.x:.2f}")  # fmt: skip
