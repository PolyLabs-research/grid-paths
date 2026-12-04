"""
A first look: do whole-number kinds read as their jittered partners? Exploratory: it reads
only limits already on the record, and claims nothing.

    python studies/whole/look.py

**The idea** (D13 (d), 2026-12-04). Stage 6 found that rounding a continuous kind down to whole
numbers hardly moves its limit while it moves the skewness, so whole-number kinds sit below
the skewness curve. Every whole-number kind W is exactly the rounding down of one continuous
kind: W + U, with U uniform between 0 and 1 and independent of W (the "jittered partner"). Its
skewness is W's third cumulant over (variance + 1/12) to the power 3/2, since U adds 1/12 to the
variance and nothing to the third cumulant. If rounding moves the limit little, W should read
as W + U, and stage 11's parabola gives that from the partner's skewness:

    limit(W)  =  2 - v(p) [ (2 - s_j)/12 + b(p) (2 - s_j)² ],   s_j = k3 / (var + 1/12)^(3/2).

Stage 6 found rounding moves the limit little only while the step is small beside the spread,
so the idea can hold only for kinds whose spread is not much below one step.

**What it showed** (2026-12-04). Every whole-number world on record, against the parabola at
its own skewness and at its partner's:

- with a spread of 0.78 or more (geometric q = 0.3 to 0.9, negative binomial (3, 0.5) and
  (1, 0.35), Poisson 2 on the square, at 1/16 and at 1/32), the partner's skewness places all
  twelve within 2.5 errors (chi-square 1.39 per world), where their own skewness misses
  Poisson 2 on the square by 6.1 errors and the geometric kinds by up to 16;
- with a spread of 0.56 or less (geometric q = 0.1, 0.2; Poisson 0.15; negative binomial (2,
  0.1); coins), it fails, by 5.6 to 48 errors, the skewed ones all reading above it. The coins
  at skewness 0 sit far below (a fair coin 0.10 below the bell curve) and the p = 0.8 coin is
  the known flat edge.

Stage 6's rounded Weibull worlds (c = 1.5, rounded down at 0.5, 1 and 1.5 spreads; their
limits are the kind's own on record plus the registered change) say the same: at spreads of
2.01, 1.02 and 0.68 steps they sit 1.5, 0.5 and 1.0 errors from their partners, and 1.0, 7.1
and 12.6 errors from the parabola at their own skewness.

The scope, a spread of at least 0.65 steps, was set after seeing where it held (0.68 held,
0.56 failed). What would count against it: a whole-number kind in scope, never measured,
more than three errors from its partner. Worth registering (`study.py`).
"""

from __future__ import annotations

import math
from pathlib import Path

from research_loop.study import sibling
from scipy import stats

from gridpaths.onrecord import worlds

HERE = Path(__file__).resolve().parent
parabola = sibling(HERE.parent / "parabola" / "look.py", "look")  # bell, law
WHOLE = ("poisson", "geometric", "negative_binomial", "bernoulli")
SPREAD = 0.65  # the scope: a spread of at least this many steps (set after looking)


def frozen(kind: str, settings: dict):
    if kind == "poisson":
        return stats.poisson(settings["mean"])
    if kind == "geometric":
        return stats.geom(1.0 - settings["q"], loc=-1)
    if kind == "negative_binomial":
        return stats.nbinom(settings["r"], 1.0 - settings["q"])
    if kind == "bernoulli":
        return stats.bernoulli(settings["p"])
    raise ValueError(kind)


def partner(kind: str, settings: dict) -> tuple[float, float]:
    """The jittered partner's skewness, and the kind's own spread (in steps)."""
    _, var, skew, _ = (float(x) for x in frozen(kind, settings).stats(moments="mvsk"))
    third = skew * var**1.5
    return third / (var + 1.0 / 12.0) ** 1.5, math.sqrt(var)


def nearest(p: float) -> float | None:
    near = [q for q in parabola.bell() if abs(math.log(q / p)) < 1e-6]
    return near[0] if near else None


def law(kind: str, settings: dict, p: float) -> tuple[float, float]:
    """The hypothesis's limit for a whole-number kind at proportion p, and its error."""
    s, _ = partner(kind, settings)
    return parabola.law(s, nearest(p))


def rounded_weibull() -> list[tuple[float, float, float, float, float]]:
    """Stage 6's Weibull (c = 1.5) rounded down at 0.5, 1 and 1.5 spreads: (scale, the rounded
    kind's spread in steps, its own skewness, its partner's, its limit and that limit's error)."""
    import json

    import numpy as np

    record = json.loads((HERE.parent / "rounding/records.jsonl").read_text().splitlines()[-1])
    kind = stats.weibull_min(1.5)
    own = next(w for w in worlds() if w["kind"] == "weibull" and w["settings"] == {"c": 1.5})
    out = []
    for h in (0.5, 1.0, 1.5):
        j = np.arange(400)
        chance = kind.cdf((j + 1) * h * kind.std()) - kind.cdf(j * h * kind.std())
        mean = float(np.sum(j * chance))
        var = float(np.sum((j - mean) ** 2 * chance))
        third = float(np.sum((j - mean) ** 3 * chance))
        limit = own["limit"] + record[f"change_w15_{h:g}"]
        error = math.hypot(own["error"], record[f"change_error_w15_{h:g}"])
        out.append((h, math.sqrt(var), third / var**1.5, third / (var + 1 / 12) ** 1.5, limit,
                    error))  # fmt: skip
    return out


if __name__ == "__main__":
    chi, n = 0.0, 0
    for w in sorted(worlds(), key=lambda w: (w["kind"], w["proportion"])):
        q = nearest(w["proportion"])
        if w["kind"] not in WHOLE or not w["read"] or q is None:
            continue
        s, spread = partner(w["kind"], w["settings"])
        own, own_error = parabola.law(w["skewness"], q)
        pred, pred_error = parabola.law(s, q)
        z_own = (w["limit"] - own) / math.hypot(w["error"], own_error)
        z = (w["limit"] - pred) / math.hypot(w["error"], pred_error)
        if spread >= SPREAD and 0.0 <= s <= 2.0:
            chi, n = chi + z * z, n + 1
        print(f"{w['kind']:17s} {str(w['settings']):26s} 1/{1 / q:5.2f} spread {spread:4.2f} "
              f"own s {w['skewness']:+.2f} z {z_own:+6.1f}  "
              f"partner s {s:+.2f} z {z:+6.1f}")  # fmt: skip
    print(f"in scope: {n} worlds, chi-square {chi / n:.2f} per world")
    for h, spread, own_s, s, limit, error in rounded_weibull():
        own, own_error = parabola.law(own_s, 1.0)
        pred, pred_error = parabola.law(s, 1.0)
        print(
            f"weibull 1.5 rounded at {h:g} spreads: spread {spread:.2f}, own s {own_s:.2f} z "
            f"{(limit - own) / math.hypot(error, own_error):+.1f}, partner s {s:.2f} z "
            f"{(limit - pred) / math.hypot(error, pred_error):+.1f}"
        )
