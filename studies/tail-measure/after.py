"""
After the verdict, not registered: what the six fresh worlds say about the tails.

    python studies/tail-measure/after.py      (about a minute)

Exploratory. Prints, for each world of the registered run, its distance from the cubic, the
hypothesis's tail term, and the share of the term that was seen; and, beside every square
world on record of skewness 0.6 to 2.4 (the middle, where the hypothesis says the tails do not
matter), how far its lower tail reaches below the gamma kind's, as the expected smallest of 64
levelled numbers. Everything is read through `gridpaths.onrecord` and the run's own record.

**What it showed** (2026-12-05). See docs/stage-15.md.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop.study import sibling
from scipy import integrate

from gridpaths.firstorder import quantile
from gridpaths.properties import skewness

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # law, excess, rows, reference, above
study = sibling(__file__, "study")  # WORLDS, covariance


def expected_smallest(kind: str, n: int, **settings) -> float:
    q = quantile(kind, **settings)
    value, _ = integrate.quad(lambda e: float(q(e)) * n * math.exp(-n * e), 1e-12, 60.0 / n,
                              limit=800)  # fmt: skip
    return float(value)


def lower_excess(kind: str, settings: dict, n: int = 64) -> float:
    rk, rs = look.reference(skewness(kind, **settings))
    return expected_smallest(kind, n, **settings) - expected_smallest(rk, n, **rs)


if __name__ == "__main__":
    record = json.loads((HERE / "records.jsonl").read_text().splitlines()[-1])
    cov = study.covariance()
    print("the run:")
    for wid, kind, settings in study.WORLDS:
        d = next(x for x in record["detail"] if x["id"] == wid)
        s = skewness(kind, **settings)
        law, law_error = look.law(kind, settings, cov)
        base, _ = look.above.cubic(s, 1.0)
        term = law - base
        share = (d["limit"] - base) / term if abs(term) > 1e-4 else float("nan")
        z = (d["limit"] - law) / math.hypot(d["error"], law_error)
        print(f"  {kind:18s} {str(settings):18s} s {s:.2f} found - cubic {d['limit'] - base:+.4f}"
              f" term {term:+.4f} share {share:+.2f} raw z {z:+.1f} lower excess "
              f"{lower_excess(kind, settings):+.3f}")  # fmt: skip
    middle = [w for w in look.rows() if 0.25 < w["skewness"] < 2.5]
    chi = sum(((w["limit"] - look.above.cubic(w["skewness"], 1.0)[0])
               / math.hypot(w["error"], look.above.cubic(w["skewness"], 1.0)[1])) ** 2
              for w in middle)  # fmt: skip
    print(f"the {len(middle)} non-gamma square worlds of skewness 0.3 to 2.4 against the cubic "
          f"with no tail term: chi-square {chi:.1f}")  # fmt: skip
    print("the middle on record (skewness 0.6 to 2.4), against the cubic:")
    for w in sorted(look.rows(), key=lambda w: w["skewness"]):
        if not 0.55 <= w["skewness"] <= 2.4:
            continue
        base, base_error = look.above.cubic(w["skewness"], 1.0)
        z = (w["limit"] - base) / math.hypot(w["error"], base_error)
        print(f"  {w['kind']:18s} {str(w['settings'])[:18]:18s} s {w['skewness']:.2f} "
              f"found - cubic {w['limit'] - base:+.4f} ({z:+.1f}) lower excess "
              f"{lower_excess(w['kind'], w['settings']):+.3f}")  # fmt: skip
