"""
A first look: does one property of a kind of number decide its world's limit? Exploratory.

    python studies/hazard/look.py

**What is asked.** Stage 2 of docs/plan.md. In the sister problem, where the path seeks the
smallest total, one statistic of the numbers nearly decides the answer (Alm and Deijfen
2015). Is there one here? This look measures nothing new. It reads what is already on the
record: the ten solved worlds of stage 0 (`studies/instrument`), which all read 2, and the
fourteen gamma worlds and the bell-curve world of stage 1, which read from 2.09 down to 1.74.

**What is read.** For each candidate property (`gridpaths.properties`: skewness, kurtosis,
and the average of the larger of two levelled numbers), each geometric world is set beside the
gamma family at the same value of that property. The gamma family's limit there is taken by
drawing a straight line between the two gamma worlds either side, with no law assumed. If the
property decided the limit, the two would agree.

**What it showed** (2026-11-29).

- *None of the three properties decides the limit.* At the skewness of geometric numbers
  with q = 0.2 the gamma family reads 2.052, where that geometric world reads 2.009 and the
  theorem says 2: apart by 4.1 errors, and 8.9 errors from 2. At the kurtosis of q = 0.1 the
  gap is 8.6 errors (11.9 from 2). At the larger-of-two of q = 0.3 it is 7.4 errors (9.7 from
  2). The geometric worlds differ from one another in all three properties and all read 2,
  while the gamma worlds, over the same range of each property, do not.
- That rules out more than these three. Any property that takes different values across the
  geometric worlds, and a value in that range somewhere in the gamma family away from shape
  1, cannot decide the limit.
- *What the worlds that read 2 have in common* is not a moment. Exponential and geometric
  numbers are the kinds without memory: however large such a number already is, its chance of
  stopping there is the same (a level hazard). Among the other worlds measured, every one
  whose hazard rises (gamma shapes above 1, the bell curve) reads below 2, and every one whose
  hazard falls (gamma shapes below 1) reads above 2.

What is worth putting on the record: that last pattern, as a prediction about kinds nothing
here has looked at. A kind with a falling hazard reads above 2; a kind with a rising hazard
reads below 2; a kind without memory reads 2. What would count against it: a kind with a
hazard that only rises or only falls, read by the loop on the wrong side of 2.

It is so far a pattern in one family and its end. Sixteen worlds agree with it, but fifteen of
them are gamma worlds, and within that family "hazard falls" and "shape below 1" are the same
statement.
"""

from __future__ import annotations

import json
from pathlib import Path

from gridpaths.properties import properties

ROOT = Path(__file__).resolve().parents[2]
PROPERTIES = ("skewness", "kurtosis", "max_of_two")


def recorded() -> tuple[list[dict], list[dict]]:
    """The geometric worlds of stage 0 and the gamma worlds of stage 1 whose limit was read,
    each with its limit, the limit's error and its exact properties."""
    record = json.loads((ROOT / "studies/instrument/records.jsonl").read_text().splitlines()[-1])
    geometric = [
        {"q": w["q"], "limit": w["c"], "error": w["c_error"], **properties("geometric", q=w["q"])}
        for w in record["detail"]["worlds"]
        if w["world"] == "geometric" and w["read"]
    ]
    gamma = [
        {
            "shape": w["shape"],
            "limit": w["limit"],
            "error": w["limit_error"],
            **properties("gamma", shape=w["shape"]),
        }
        for w in json.loads((ROOT / "lab/gamma.json").read_text())["worlds"]
        if w["read"]
    ]
    return geometric, gamma


def gamma_at(gamma: list[dict], name: str, value: float) -> tuple[float, float] | None:
    """The gamma family's limit where its property `name` equals `value`: a straight line
    between the two gamma worlds either side, with the error that carries over from them.
    None when `value` is outside the family's measured range."""
    ordered = sorted(gamma, key=lambda w: w[name])
    for low, high in zip(ordered, ordered[1:], strict=False):
        if low[name] <= value <= high[name]:
            t = (value - low[name]) / (high[name] - low[name])
            limit = (1 - t) * low["limit"] + t * high["limit"]
            error = ((1 - t) ** 2 * low["error"] ** 2 + t**2 * high["error"] ** 2) ** 0.5
            return limit, error
    return None


def comparisons() -> list[dict]:
    geometric, gamma = recorded()
    out = []
    for name in PROPERTIES:
        for world in geometric:
            beside = gamma_at(gamma, name, world[name])
            if beside is None:
                continue
            limit, error = beside
            apart = limit - world["limit"]
            out.append(
                {
                    "property": name,
                    "q": world["q"],
                    "value": world[name],
                    "geometric_limit": world["limit"],
                    "gamma_limit": limit,
                    "apart": apart,
                    "errors_apart": apart / (error**2 + world["error"] ** 2) ** 0.5,
                    # against the theorem's 2 in place of the geometric world's measurement
                    "errors_from_2": (limit - 2.0) / error,
                }
            )
    return out


def main() -> None:
    geometric, gamma = recorded()
    for name in PROPERTIES:
        g = [w[name] for w in geometric]
        h = [w[name] for w in gamma]
        print(
            f"{name}: geometric worlds {min(g):.3f} to {max(g):.3f}, all reading 2; "
            f"gamma worlds {min(h):.3f} to {max(h):.3f}"
        )
    print()
    print(
        "property     q    value  geometric  gamma family there  apart  in errors  (from exactly 2)"
    )
    for c in comparisons():
        print(
            f"{c['property']:11s} {c['q']:.1f}  {c['value']:6.3f}  {c['geometric_limit']:.4f}"
            f"     {c['gamma_limit']:.4f}          {c['apart']:+.4f}  {c['errors_apart']:+5.1f}"
            f"      {c['errors_from_2']:+5.1f}"
        )


if __name__ == "__main__":
    main()
