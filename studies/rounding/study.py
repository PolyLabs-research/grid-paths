"""
A registered test: rounding a kind down to whole numbers, on kinds the look never used.

    python studies/rounding/study.py register     then commit and push
    python studies/rounding/study.py run
    lab verify studies/rounding

**Why.** D7 (b), why whole-number kinds read below continuous kinds of the same skewness.
The look in this folder rounded five continuous kinds down at scales up to 1.5 spreads, on
grids shared with the kind itself. Rounding moved the limit little, in the hazard's
direction at small scales, and moved the skewness in ways that left every rounded kind
below the continuous skewness curve. This tests those three readings on four fresh kinds.

**What is run.** Weibull numbers of c = 1.5 and logistic numbers (rising hazards), weibull
numbers of c = 0.8 and lomax numbers of alpha = 12 (falling), and exponential numbers (level:
the control). Each rounded down at 0.5, 1 and 1.5 times its spread, W = floor(X / s), on the
same grids as the kind itself; square grids of side 100 to 1,600 (2,000 to 125 of them),
stream 10,443 (each kind on its own part of it). Each change in the limit, ell(W) - ell(X),
carried to an endless grid.

**Predictions** (`predictions`), for each of the four fresh kinds.

- H: at half a spread the limit moves in the hazard's direction (down for a rising hazard,
  up for a falling one) by at least two errors. The claims most likely to fail are the
  falling ones: the look had one falling kind, gamma 0.5, at four errors, and weibull 0.8 and
  lomax 12 fall more gently.
- M: at 1.5 spreads the limit moves by at most 0.04.
- G: at one spread, the rounded kind is further below the continuous skewness curve than the
  kind itself, by at least two errors (the errors of the change and an allowance for the
  curve, `CURVE`).
- C, the control: the exponential's limit does not move, within three errors, at each scale.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling
from scipy import stats
from scipy.interpolate import PchipInterpolator

from gridpaths.limits import fixed_power_limit
from gridpaths.world import generator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
look = sibling(__file__, "look")  # rounded_law, moments, hazard_direction, reading

STREAM = 10_443  # data/ledger.jsonl: one stream
SIDES = {100: 2000, 200: 1000, 400: 500, 800: 250, 1600: 125}
SCALES = (0.5, 1.0, 1.5)
KINDS = {  # name: (the kind, how to draw it, its hazard)
    "weibull 1.5": (stats.weibull_min(1.5), lambda rng, n: rng.weibull(1.5, (n, n)), "rising"),
    "logistic": (stats.logistic(), lambda rng, n: rng.logistic(0.0, 1.0, (n, n)), "rising"),
    "weibull 0.8": (stats.weibull_min(0.8), lambda rng, n: rng.weibull(0.8, (n, n)), "falling"),
    "lomax 12": (stats.lomax(12.0), lambda rng, n: rng.pareto(12.0, (n, n)), "falling"),
    "exponential": (stats.expon(), lambda rng, n: rng.exponential(1.0, (n, n)), "level"),
}
TAGS = {"weibull 1.5": "w15", "logistic": "lg", "weibull 0.8": "w08", "lomax 12": "lx12",
        "exponential": "ex"}  # fmt: skip

# the bounds, each with the rule it was set by
CLEAR = 2.0  # the hazard's direction and the fall below the curve, each by two errors
# The look: at 1.5 spreads the kinds without bounds moved by at most 0.031.
SMALL = 0.04
MISS = 3.0  # the control, with honest errors, three errors out 1 time in 370
# The curve is stage 1's sharp limits, each good to 0.0011 to 0.0021; where the rounded kind's
# skewness differs from the kind's, two points of it enter. 0.002 is the allowance.
CURVE = 0.002


def curve() -> PchipInterpolator:
    """The continuous skewness curve: the bell curve and stage 1's gamma worlds."""
    sharp = json.loads((ROOT / "lab/sharp.json").read_text())
    pts = {(2.0 / math.sqrt(w["settings"]["shape"]), w["limit"]) for w in sharp
           if w["kind"] == "gamma" and w["from"] == "stage 1"}  # fmt: skip
    pts.add((0.0, next(w["limit"] for w in sharp if w["kind"] == "normal")))
    x, y = zip(*sorted(pts), strict=True)
    return PchipInterpolator(x, y, extrapolate=False)


def one_grid(side: int, seed: int) -> dict:
    out = {}
    for number, (name, (kind, draw, _)) in enumerate(KINDS.items()):
        x = draw(generator(STREAM, seed, side, side, number), side)
        base = look.reading(x, float(kind.mean()), float(kind.std()))
        for f in SCALES:
            s = f * float(kind.std())
            mean, spread, _ = look.moments(*look.rounded_law(kind, s))
            out[f"{name} {f}"] = look.reading(np.floor(x / s), mean, spread) - base
    return out


def measures(changes: dict) -> dict:
    out: dict = {}
    c = curve()
    for name, (kind, _, hazard) in KINDS.items():
        t = TAGS[name]
        sign = {"rising": -1.0, "falling": 1.0, "level": 0.0}[hazard]
        for f in SCALES:
            out[f"change_{t}_{f:g}"], out[f"change_error_{t}_{f:g}"] = changes[f"{name} {f}"]
        d, e = changes[f"{name} 0.5"]
        if sign:
            out[f"hazard_z_{t}"] = sign * d / e
            out[f"size_{t}"] = abs(changes[f"{name} 1.5"][0])
            skew0 = float(kind.stats(moments="s"))
            _, _, skew1 = look.moments(*look.rounded_law(kind, float(kind.std())))
            shift = float(c(skew1)) - float(c(skew0))
            d1, e1 = changes[f"{name} 1.0"]
            out[f"skew_{t}"] = skew1
            out[f"below_curve_z_{t}"] = -(d1 - shift) / math.hypot(e1, CURVE)
        else:
            out[f"control_miss_{t}"] = max(abs(changes[f"{name} {f}"][0]) /
                                           changes[f"{name} {f}"][1] for f in SCALES)  # fmt: skip
    return out


def question() -> dict:
    return {
        "id": "rounding",
        "title": "Rounding a kind down to whole numbers: what it does to the limit",
        "why": (
            "Whole-number kinds read below continuous kinds of the same skewness. The look "
            "found that rounding moves the limit little, in the hazard's direction, and moves "
            "the skewness so that every rounded kind falls below the curve."
        ),
        "seen_before_registration": (
            "The look (studies/rounding/look.py; stream 7501): exponential, uniform, bell "
            "curve, gamma 2 and gamma 0.5 rounded at 0.1 to 1.5 spreads. At half a spread the "
            "changes were +0.0006, -0.0022, -0.0044, -0.0070, +0.0038 (errors 0.0008 to "
            "0.0009); at 1.5 spreads -0.0004, +0.0587, -0.0308, -0.0141, -0.0016; below the "
            "curve from rounding at one spread -0.019, -0.012, -0.017, -0.018, -0.027. Every "
            "whole-number kind on record below the curve. Not seen: weibull, logistic or "
            "lomax numbers rounded; stream 10,443."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for name, (_, _, hazard) in KINDS.items():
        t = TAGS[name]
        if hazard == "level":
            out.append(
                claim(
                    "C",
                    f"control: the exponential's limit does not move, within {MISS:g} "
                    "errors, at any of the three scales (its roundings are geometric)",
                    measure=f"control_miss_{t}",
                    at_most=MISS,
                    drawn_from="every geometric world reads 2 (Johansson); the look: within "
                    "1.1 errors",
                )  # fmt: skip
            )
            continue
        way = "down" if hazard == "rising" else "up"
        out.append(
            claim(
                f"H_{t}",
                f"{name}: at half a spread the limit moves {way} (its hazard is "
                f"{hazard}) by at least {CLEAR:g} errors",
                measure=f"hazard_z_{t}",
                at_least=CLEAR,
                drawn_from="the look: 2.7 to 7.8 errors at four kinds",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"M_{t}",
                f"{name}: at 1.5 spreads the limit moves by at most {SMALL:g}",
                measure=f"size_{t}",
                at_most=SMALL,
                drawn_from="the look: at most 0.031 for kinds without bounds; see SMALL",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"G_{t}",
                f"{name}: at one spread the rounded kind is further below the "
                f"continuous skewness curve than the kind, by at least {CLEAR:g} errors",
                measure=f"below_curve_z_{t}",
                at_least=CLEAR,
                drawn_from="the look: by 0.012 to 0.027 at five kinds; errors include CURVE",
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    per_side: dict = {}
    for side, grids in SIDES.items():
        rows = [one_grid(side, s) for s in range(1, grids + 1)]
        for key in rows[0]:
            v = np.array([r[key] for r in rows])
            per_side.setdefault(key, {})[side] = (
                float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), len(v)
            )  # fmt: skip
    changes = {}
    for key, sides in per_side.items():
        fit = fixed_power_limit(sides)
        changes[key] = (fit["limit"], fit["error"])
    record = measures(changes)
    record["detail"] = {k: list(v) for k, v in changes.items()}
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
