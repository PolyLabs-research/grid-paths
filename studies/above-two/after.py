"""
After the verdict, not registered: which kinds above skewness 2 read above the cubic?

    python studies/above-two/after.py

Exploratory. The registered run held off the square (four of four) and failed on it: Weibull
0.75 (skewness 3.12) read 0.0073 above the cubic and the mixed exponential (0.2, 3; skewness
3.58) 0.0107 above. This sets every continuous square world above skewness 2, on record and
in the run, beside the cubic, with how its tails differ from the gamma kind of the same
skewness: the excess of its first-order score and of its kurtosis.

**What it showed** (2026-12-04). Gamma kinds sit on the cubic (within 1.8 errors, up to
skewness 3.36). The kinds that read well above it are those whose far tail is heavier than
the gamma kind's: Weibull 0.8 and 0.75, Lomax 8 and the mixed exponential (0.2, 3), with
kurtosis excesses of +0.9 to +5.2, read 0.005 to 0.011 high. Their first-order score is below
the gamma kind's, so here the score goes the wrong way: against it the misses fit a share of
-0.56 (chi-square 68.7 falls to 16.8 over 8), the opposite sign to the +0.235 that held at
skewness 0. Kurtosis orders them better but not cleanly (Lomax 8, with the largest excess, is
not the largest miss). So: on the square, at a given skewness, heavier far tails read higher,
at skewness 0 and above 2 alike, and neither the score nor the kurtosis measures it well.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop.study import sibling

from gridpaths.firstorder import score
from gridpaths.properties import kurtosis, skewness

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # cubic, in_scope


def rows() -> list[dict]:
    out = [w for w in look.in_scope() if w["proportion"] == 1.0 and w["skewness"] > 2.0]
    record = json.loads((HERE / "records.jsonl").read_text().splitlines()[-1])
    for d in record["detail"]:
        if d["proportion"] == 1.0:
            out.append({"kind": d["world"], "settings": d["settings"], "limit": d["limit"],
                        "error": d["error"], "source": "run",
                        "skewness": skewness(d["world"], **d["settings"])})  # fmt: skip
    return out


if __name__ == "__main__":
    xs, ys, es = [], [], []
    for w in sorted(rows(), key=lambda w: w["skewness"]):
        s = w["skewness"]
        law, law_error = look.cubic(s, 1.0)
        gap = score(w["kind"], **w["settings"]) - score("gamma", shape=4.0 / s**2)
        tail = kurtosis(w["kind"], **w["settings"]) - 1.5 * s * s
        d, e = w["limit"] - law, math.hypot(w["error"], law_error)
        if w["kind"] != "gamma":
            xs.append(gap), ys.append(d), es.append(e)
        print(f"{w['kind']:17s} {str(w['settings'])[:22]:22s} s {s:.2f} above the cubic "
              f"{d:+.4f} ({d / e:+.1f}) score excess {gap:+.4f} kurtosis excess {tail:+.2f} "
              f"[{w['source']}]")  # fmt: skip
    import numpy as np

    x, y, e = map(np.array, (xs, ys, es))
    share = float(np.sum(x * y / e**2) / np.sum(x * x / e**2))
    before, after = float(np.sum((y / e) ** 2)), float(np.sum(((y - share * x) / e) ** 2))
    print(f"non-gamma kinds: share {share:+.2f}, chi-square {before:.1f} -> {after:.1f} "
          f"over {len(xs)}")  # fmt: skip
