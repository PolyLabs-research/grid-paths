"""
A first look: the constant the thin grids settle on. Exploratory: it reads studies/strip's
records, already judged, and claims nothing.

    python studies/thin/look.py

**What is asked.** D6 (c), agreed in D8. After studies/strip's verdict I read its ten thin
worlds (bell curve and uniform numbers, 1 by 45 to 1 by 181) against the direction factor
v(p) = 4 sqrt(p) / (1 + sqrt(p))² of stage 4: their distance from 2, divided by v, seemed to
settle on one constant, the same for both kinds. If so, on thin grids the limit leaves 2 as
the square root of the proportion, by the same amount for every continuous kind of no skew.

**What it showed** (2026-12-01). The ten values, weighted by their errors: 0.2216 ± 0.0018,
with a chi-square of 0.80 per degree of freedom about it (bell curve 0.225 to 0.215, uniform
0.218 to 0.241; each ± 0.004 to 0.011). On the square the two kinds give 0.260 and 0.275, so
they have come together on the way. Worth registering (`study.py`): three kinds of no skew
never put on thin grids, at 1 by 64 and 1 by 128.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from gridpaths.firstorder import direction_factor

ROOT = Path(__file__).resolve().parents[2]


def constant() -> tuple[float, float, float]:
    """The weighted constant from studies/strip's ten thin worlds, its error, and the
    chi-square per degree of freedom about it."""
    record = json.loads((ROOT / "studies/strip/records.jsonl").read_text().splitlines()[-1])
    c, e = [], []
    for w in record["detail"]:
        if w["id"][0] in "nu" and w["id"][1:].isdigit():
            v = direction_factor(w["proportion"])
            c.append((2.0 - w["limit"]) / v)
            e.append(w["error"] / v)
    c, e = np.array(c), np.array(e)
    weights = 1.0 / e**2
    mean = float(np.sum(weights * c) / weights.sum())
    chi2 = float(np.sum(((c - mean) / e) ** 2)) / (len(c) - 1)
    return mean, float(1.0 / math.sqrt(weights.sum())), chi2


if __name__ == "__main__":
    c, e, chi2 = constant()
    print(
        f"the thin-grid constant: {c:.4f} ± {e:.4f} (chi-square per degree of freedom {chi2:.2f})"
    )
