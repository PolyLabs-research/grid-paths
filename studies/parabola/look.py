"""
A first look: one parabola in the skewness, in every direction? Exploratory: it reads only
limits already on the record, and claims nothing.

    python studies/parabola/look.py

**The hypothesis** (D12: "propose a hypothesis", 2026-12-04). For a continuous kind of number
of skewness s between 0 and 2, on a grid of rows over columns p,

    2 - limit  =  v(p) [ (2 - s)/12  +  b(p) (2 - s)² ],     v(p) = 4 sqrt(p) / (1 + sqrt(p))²,

where b(p) depends on the direction alone and is read off the bell curve (s = 0) at the same
proportion: b(p) = (c_bell(p) - 1/6) / 4, c_bell = (2 - limit) / v. The linear term is stage 4's
first-order theory, exact at s = 2 (the exponential world); b runs from 0.023 on the square to
about 1/72 on thin grids, where the formula becomes (2 - s)(8 - s)/72 (stage 10's fit, with its
one constant at 1/72, one error from the fitted 0.0144), which is 2/9 at s = 0.

**What is read.** Every continuous world on record with skewness 0 to 2, on the square and off
it, against the formula with b(p) from the bell curve (interpolated in log p where the bell
curve was not measured at that exact proportion).

**What it showed** (2026-12-04). The formula, with nothing fitted beyond the bell curve,
places every continuous kind on record with skewness 0.17 to 2 within 2.6 errors: the whole
gamma family on the square (0.35 to 2), weibull, gumbel, half-normal, lognormal, beta (2, 5)
(bounded, kurtosis -0.12), the near-exponential kinds; gamma 2 at 1/2.83 and 1/16, gamma 8 at
1/16 and 1/32, the eased kind at 1/4 and 1/16; every thin-grid world of stages 9 and 10. Its
chi-square over those 37 worlds is 1.53 per world, the residuals leaning a little positive on
the square (+0.8 errors on average). The exceptions are the known ones: at skewness exactly 0
on the square the tails move the limit (uniform -10.7 errors, triangular -3.1, logistic +6.0,
laplace +9.6), an effect that is gone on thin grids for light tails and leaves about 7% for
heavy ones (stage 8).

What would count against it: a kind, a skewness and a proportion never measured, landing
more than three errors off. Worth registering (`study.py`).
"""

from __future__ import annotations

import json
from pathlib import Path

from gridpaths.firstorder import direction_factor

ROOT = Path(__file__).resolve().parents[2]


def bell() -> dict[float, tuple[float, float, bool]]:
    """The bell curve's limit at each proportion measured: proportion -> (limit, error, read)."""
    out = {1.0: (1.7404, 0.0011, True)}  # studies/bell-curve, the sharp limit (lab/sharp.json)
    shape = json.loads((ROOT / "studies/shape/records.jsonl").read_text().splitlines()[-1])
    for r in shape["detail"]["n"]["rows"]:
        out[r["proportion"]] = (r["limit"], r["error"], r["read"])
    return out


def curvature(p: float) -> tuple[float, float]:
    """b(p) and its error, from the bell curve read at exactly this proportion."""
    limit, error, _ = bell()[p]
    v = direction_factor(p)
    return ((2.0 - limit) / v - 1.0 / 6.0) / 4.0, error / v / 4.0


def law(s: float, p: float) -> tuple[float, float]:
    """The hypothesis's limit for skewness s at proportion p, and its error from the bell
    curve's."""
    b, be = curvature(p)
    v = direction_factor(p)
    return 2.0 - v * ((2.0 - s) / 12.0 + b * (2.0 - s) ** 2), v * be * (2.0 - s) ** 2


if __name__ == "__main__":
    for p in sorted(bell(), reverse=True):
        b, be = curvature(p)
        print(f"1/{1 / p:6.2f}: b = {b:.5f} ± {be:.5f}")
