"""
After the verdict, not registered: how much of the tail term is left as the skewness grows?

    python studies/tails/after.py

Exploratory. The registered run refuted the fade claimed in the hypothesis: at skewness 0.22
the asymmetric Laplace kept 0.87 of the term and beta (1, 1.3) 0.51 (bound 0.5), and the
unclaimed beta (1, 1.15) at 0.12 kept 0.72. This sets every kind on record and in the run with
a sizable term (at least 0.002) beside two baselines: stage 11's parabola, against which the
hypothesis was stated, and the cubic of studies/above-two, which sits a little higher between
skewness 0 and 2.

**What it showed** (2026-12-04). See docs/stage-13.md. Against the cubic the share falls
smoothly with the skewness, about 0.8 near 0.1 to 0.2, 0.5 at 0.3, near 0.2 at 0.6 and near 0
by 1; against the parabola the same, a little lower. Bounded kinds and the heavy-tailed one
fall off alike at first, the heavy one a little slower. At skewness 0, Student's t (6), whose
tails thin as a power, reads 0.0062 above the rule: the first-order score undercounts such
tails, as Laplace's place shows (a larger score excess, a smaller lift).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop.study import sibling

from gridpaths.onrecord import worlds

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # LAMBDA, excess
parabola = sibling(HERE.parent / "parabola" / "look.py", "look")  # law
above = sibling(HERE.parent / "above-two" / "look.py", "look")  # cubic
SKIP = ("gamma", "exponential", "normal", "poisson", "geometric", "negative_binomial",
        "bernoulli")  # fmt: skip


def rows() -> list[dict]:
    out = [w for w in worlds() if w["proportion"] == 1.0 and w["read"]
           and 0.05 <= w["skewness"] <= 2.0 and w["kind"] not in SKIP]  # fmt: skip
    record = json.loads((HERE / "records.jsonl").read_text().splitlines()[-1])
    from gridpaths.properties import skewness

    for d in record["detail"]:
        s = skewness(d["world"], **d["settings"])
        if s > 0.05:
            out.append({"kind": d["world"], "settings": d["settings"], "skewness": s,
                        "limit": d["limit"], "error": d["error"], "source": "tails"})  # fmt: skip
    return out


if __name__ == "__main__":
    for w in sorted(rows(), key=lambda w: w["skewness"]):
        s = w["skewness"]
        term = look.LAMBDA * look.excess(w["kind"], w["settings"], s)
        if abs(term) < 0.002:
            continue
        p_law, p_err = parabola.law(s, 1.0)
        c_law, c_err = above.cubic(s, 1.0)
        e = math.hypot(w["error"], p_err) / abs(term)
        print(f"{w['kind']:18s} {str(w['settings'])[:24]:24s} s {s:.3f} term {term:+.4f} "
              f"share vs parabola {(w['limit'] - p_law) / term:+.2f}  vs cubic "
              f"{(w['limit'] - c_law) / term:+.2f}  ± {e:.2f}  [{w['source']}]")  # fmt: skip
