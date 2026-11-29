"""
After the verdict: the hazard test's worlds beside the gamma family. Exploratory.

    python studies/hazard/after.py

Not registered: this was thought of only after the run, and reads numbers already seen.

**What is asked.** The look in this folder found that skewness cannot decide a world's limit,
because the geometric worlds differ in skewness and all read 2. But how far off is it for the
other kinds? Each world of the hazard test is set beside the gamma family (with the bell
curve as its end) at the same skewness, by a straight line between the two gamma worlds
either side.

**What it showed** (2026-11-29). All eight kinds with a rising or falling hazard sit within
0.9 errors of the gamma family's curve, although none is a gamma kind and three are
whole-number kinds. The control does not: it is a geometric kind and reads 2.002 where the
curve reads 2.026, 2.4 errors away (3.8 from the 2 it is known to be). So skewness is a close
guide to the limit for every kind measured in this test except the kind without memory.

That is one pattern seen once, after the fact, and two things already known count against
reading it as a rule. The geometric worlds of stage 0 break it by up to 9 errors (look.py).
And an early rough glimpse put uniform numbers at 1.723 and bell-curve numbers at 1.747, by
the same rough method, though both have skewness 0. See docs/stage-2.md for what would test
it.
"""

from __future__ import annotations

import json
from pathlib import Path

from gridpaths.properties import skewness

ROOT = Path(__file__).resolve().parents[2]


def curve() -> list[tuple[float, float, float]]:
    """(skewness, limit, error) for the gamma worlds read in stage 1 and the bell curve."""
    gamma = json.loads((ROOT / "lab/gamma.json").read_text())["worlds"]
    points = [
        (skewness("gamma", shape=w["shape"]), w["limit"], w["limit_error"])
        for w in gamma
        if w["read"]
    ]
    bell = json.loads((ROOT / "studies/bell-curve/records.jsonl").read_text().splitlines()[-1])
    points.append((0.0, bell["detail"]["limit"], bell["detail"]["limit_error"]))
    return sorted(points)


def on_curve(points, value: float) -> tuple[float, float] | None:
    for (s0, y0, e0), (s1, y1, e1) in zip(points, points[1:], strict=False):
        if s0 <= value <= s1:
            t = (value - s0) / (s1 - s0)
            return (1 - t) * y0 + t * y1, ((1 - t) ** 2 * e0**2 + t**2 * e1**2) ** 0.5
    return None


def main() -> None:
    points = curve()
    record = json.loads((ROOT / "studies/hazard/records.jsonl").read_text().splitlines()[-1])
    print(
        "world  kind                skewness  limit              gamma family there  errors apart"
    )
    for w in record["detail"]:
        s = skewness(w["world"], **w["settings"])
        there = on_curve(points, s)
        if there is None or not w["read"]:
            continue
        y, e = there
        apart = (w["limit"] - y) / (e**2 + w["limit_error"] ** 2) ** 0.5
        limit = f"{w['limit']:.4f} ± {w['limit_error']:.4f}"
        there = f"{y:.4f} ± {e:.4f}"
        print(f"{w['wid']:5s}  {w['world']:18s}  {s:6.3f}    {limit}    {there}     {apart:+.1f}")


if __name__ == "__main__":
    main()
