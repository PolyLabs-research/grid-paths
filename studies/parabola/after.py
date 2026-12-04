"""
After the verdict, not registered: does stage 11's parabola reach above skewness 2?

    python studies/parabola/after.py

Exploratory. The hypothesis was stated for skewness 0 to 2. This reads the continuous worlds
on record above 2 against it, with nothing changed: the square worlds of stages 0 to 2b
(lab/sharp.json, written by questions/sharp.py) and gamma numbers of shape 0.354 (skewness
3.36) in every direction of stage 3 (studies/shape, family "f"). Whole-number kinds are left
out, as in the hypothesis.

**What it showed** (2026-12-04). On the square every such world sits above the parabola, and
by more as the skewness grows: gamma 0.71 (skewness 2.38) +2.1 errors, the mixed exponential
and gamma 0.5 (2.80 and 2.83) +2.1 and +2.5, Weibull 0.8 (2.81) +4.9, Lomax 8 (3.12) +5.8,
gamma 0.354 (3.36) +6.0. So on the square the curve bends less above 2 than the parabola does,
which is stage 2b's "levels off". Gamma 0.354 sits above it in every direction too, by 0.013
on the square, about 0.010 to 1 by 5.66, and 0.005 at 1 by 22.6 and 1 by 32 (1.6 errors
there). On thin grids stage 10's form, which is the parabola with its curvature near 1/72,
held to skewness 3 within its widened errors, though its gamma point at 3 also sat a little
on the high side. So the parabola is for skewness 0 to 2 as stated: above 2 it runs low,
most on the square.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop.study import sibling

ROOT = Path(__file__).resolve().parents[2]
look = sibling(__file__, "look")  # bell, law
CONTINUOUS = {"gamma", "weibull", "lognormal", "lomax", "mixed_exponential"}


def square() -> list[tuple[float, str, float, float, float, float]]:
    out = []
    for w in json.loads((ROOT / "lab/sharp.json").read_text()):
        s = w["skewness"]
        if w["kind"] in CONTINUOUS and s > 2.0 and w["read"]:
            law, law_error = look.law(s, 1.0)
            z = (w["limit"] - law) / math.hypot(w["error"], law_error)
            out.append((s, f"{w['kind']} {w['settings']}", 1.0, w["limit"], law, z))
    return sorted(out)


def turned() -> list[tuple[float, str, float, float, float, float]]:
    shape = json.loads((ROOT / "studies/shape/records.jsonl").read_text().splitlines()[-1])
    s = 2.0 / math.sqrt(1.0 / math.sqrt(8.0))  # gamma of shape 2^-1.5
    bell = look.bell()
    out = []
    for r in shape["detail"]["f"]["rows"]:
        p = r["proportion"]
        if r["read"] and p in bell and p < 1.0:  # the square is in square()
            law, law_error = look.law(s, p)
            z = (r["limit"] - law) / math.hypot(r["error"], law_error)
            out.append((s, "gamma {'shape': 0.354}", p, r["limit"], law, z))
    return out


if __name__ == "__main__":
    for s, name, p, found, law, z in square() + turned():
        print(f"{name:42s} s {s:.2f}  1/{1 / p:5.2f}  found {found:.4f}  law {law:.4f}  z {z:+.1f}")
