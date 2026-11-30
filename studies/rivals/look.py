"""
A first look: the worlds already measured, read sharply, beside the gamma family. Exploratory.

    python studies/rivals/look.py

**What is asked.** D4 (a). After stage 2 the eight new kinds with a rising or falling hazard
all sat within one error of the gamma family's curve against skewness. Those errors were the
loop's, about 0.007. `studies/errors` has since checked a limit about four times sharper
(the power of the approach fixed; `gridpaths.limits`). Does the agreement survive it?

**What is read.** Nothing new is measured. Every world's runs are on disk; each is read again
with the power fixed (as `questions/sharp.py` does), and set beside the gamma family's curve:
the bell curve and the fourteen gamma worlds read by the loop, joined in skewness by a smooth
curve through the points (a shape-preserving cubic, which adds no wiggles of its own).

**What it showed** (2026-11-30).

- *The agreement does not survive for whole-number kinds.* Poisson numbers (average 2) read
  1.8457 ± 0.0012 where the curve reads 1.8530: 0.0074 low, six errors. Negative binomial
  numbers with r = 0.5 read 0.0186 low, nine errors; with r = 3, 0.0027 low. The geometric
  kinds, which read 2, are up to 0.05 low. Every whole-number kind is below the curve.
- *It does survive, to about 0.005, for the continuous kinds.* The two weibull kinds, the
  mixture of exponentials and the lomax kind read between 0.0004 below and 0.0048 above the
  curve, where the limits themselves range over 0.35. The two furthest above (weibull with
  c = 0.8, and lomax) are the two with the heaviest tails for their skewness.
- So skewness is a close guide for continuous kinds, and something else lowers whole-number
  kinds. Nothing yet says what happens at skewness 0, where an early rough glimpse put
  uniform numbers 0.02 below the bell curve.

What is worth putting on the record (study.py): the hazard rule where it is least safe (a
rising hazard with skewness above 2, which only sparse whole-number kinds have, and where the
literature search found the sign undecided); whether continuous kinds chosen in advance fall
within 0.010 of the curve; whether kinds at skewness 0 with different tails read differently;
and two worlds outside the solved class whose answer is published.
"""

from __future__ import annotations

import json
from pathlib import Path

from scipy.interpolate import PchipInterpolator

from gridpaths.limits import by_side, fixed_power_limit, records_of
from gridpaths.properties import kurtosis, skewness

ROOT = Path(__file__).resolve().parents[2]


def sharp(lab: Path, qid: str) -> tuple[float, float]:
    fit = fixed_power_limit(by_side(records_of(lab, qid)))
    return fit["limit"], fit["error"]


def curve_points() -> list[tuple[float, float, float]]:
    """(skewness, limit, error) for the bell curve and the gamma worlds the loop read, each
    limit read with the power fixed from the runs on disk."""
    points = [(0.0, *sharp(ROOT / "studies/bell-curve/lab", "bell-curve"))]
    for w in json.loads((ROOT / "lab/gamma.json").read_text())["worlds"]:
        if w["read"]:
            points.append((skewness("gamma", shape=w["shape"]), *sharp(ROOT / "lab", w["id"])))
    return sorted(points)


def curve():
    """The gamma family's limit as a function of skewness, from 0 (the bell curve) to 3.36."""
    points = curve_points()
    return PchipInterpolator([p[0] for p in points], [p[1] for p in points])


def bell() -> tuple[float, float]:
    return sharp(ROOT / "studies/bell-curve/lab", "bell-curve")


def main() -> None:
    family = curve()
    top = curve_points()[-1][0]
    record = json.loads((ROOT / "studies/hazard/records.jsonl").read_text().splitlines()[-1])
    stage0 = json.loads((ROOT / "studies/instrument/records.jsonl").read_text().splitlines()[-1])
    rows = [(w["world"], w["settings"], ROOT / "studies/hazard/lab", w["id"])
            for w in record["detail"]]  # fmt: skip
    rows += [("geometric", {"q": w["q"]}, ROOT / "studies/instrument/lab", w["id"])
             for w in stage0["detail"]["worlds"] if "q" in w]  # fmt: skip
    print(
        "kind                 settings              skew   kurt    limit             curve    apart"
    )
    for name, settings, lab, qid in rows:
        s = skewness(name, **settings)
        if s > top:
            continue
        limit, error = sharp(lab, qid)
        there = float(family(s))
        text = ", ".join(f"{k}={v:g}" for k, v in settings.items())
        print(
            f"{name:20s} {text:20s} {s:5.2f} {kurtosis(name, **settings):6.2f}   "
            f"{limit:.4f} ± {error:.4f}   {there:.4f}   {limit - there:+.4f}"
        )


if __name__ == "__main__":
    main()
