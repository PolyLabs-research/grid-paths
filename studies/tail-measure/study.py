"""
A registered test of the hypothesis that, on the square, the far tail moves the limit by a
fixed amount per unit of the expected largest of 1,024 numbers, scaled by (s - 1.33)².

    python studies/tail-measure/study.py register     then commit and push
    python studies/tail-measure/study.py run
    lab verify studies/tail-measure

**The hypothesis** (D14 (b), look.py). On the square, a continuous kind of skewness s reads

    limit  =  cubic(s)  +  0.0053 (s - 1.33)²  [ M(kind) - M(gamma kind of skewness s) ],

cubic(s) being stage 14's curve and M the average of the largest of 1,024 levelled numbers
(`gridpaths.properties.expected_largest`; the bell curve stands for the gamma kind at s = 0).
The far tail matters at both ends of the skewness range and not near 1.33.

**What is run.** Six continuous kinds on the square never measured; fresh streams 10,504 to
10,509; 200 grids at each side; asked through the loop and read with the power fixed.

- Student's t (5) (skewness 0; a power tail heavier than any fitted; the term +0.0203);
- generalized normal of shape 8 (skewness 0; nearly uniform; -0.0110);
- asymmetric Laplace, kappa 0.7 (skewness 1.28; Laplace-like tails in the middle, where the
  term is +0.0000 though its excess is +0.57);
- beta (1, 2) (skewness 0.57; bounded; -0.0045);
- lognormal, sigma 0.75 (skewness 3.26; +0.0157);
- Weibull, c 0.7 (skewness 3.50; +0.0086).

**Predictions** (`predictions`).

- M for each world: its limit is within three errors of the hypothesis's. The error counts the
  limit's, the cubic's and the two fitted constants' (their covariance from the fit), and is
  multiplied by sqrt(47.5/27), the look's chi-square per degree of freedom.
- C, controls that must NOT hold: for Student's t (5) and the lognormal, the cubic alone is
  within three of the same errors. If it were, the term would not be needed there.

The claims most likely to fail: M for Student's t (5), whose excess lies beyond every world the
constants were fitted on, and for the lognormal (Lomax 8, the other heavy kind above 3, sits
2.3 errors below the hypothesis on the record).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking
from gridpaths.limits import by_side, fixed_power_limit, records_of
from gridpaths.properties import skewness

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(__file__, "look")  # law, fit, rows, above

FIRST_STREAM = 10_504  # data/ledger.jsonl: six streams, 10,504 to 10,509
DOUBLE = {"repeats": 200}
INFLATE = math.sqrt(47.5 / 27.0)  # the look's chi-square per degree of freedom
MISS = 3.0
WORLDS = [  # id, kind, settings; streams in this order
    ("t5", "student_t", {"df": 5.0}),
    ("gn8", "generalized_normal", {"shape": 8.0}),
    ("al70", "asymmetric_laplace", {"kappa": 0.7}),
    ("b12", "beta", {"a": 1.0, "b": 2.0}),
    ("ln75", "lognormal", {"sigma": 0.75}),
    ("wb70", "weibull", {"c": 0.7}),
]
CONTROLS = ("t5", "ln75")
_COV = None


def covariance():
    global _COV
    if _COV is None:
        _COV = look.fit(look.rows())[3]
    return _COV


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for wid, kind, settings in WORLDS:
        w = worlds[wid]
        pred, perr = look.law(kind, settings, covariance())
        scale = INFLATE * math.hypot(w["error"], perr)
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"], out[f"law_{wid}"] = w["limit"], pred
        out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
        if wid in CONTROLS:
            base, _ = look.above.cubic(skewness(kind, **settings), 1.0)
            out[f"cubic_{wid}"] = base
            out[f"cubic_miss_{wid}"] = abs(w["limit"] - base) / scale
    return out


def question() -> dict:
    return {
        "id": "tail-measure",
        "title": "On the square, the far tail through the expected largest of 1,024 numbers",
        "why": (
            "D14 (b). On the square, at a given skewness, heavier far tails read higher, at "
            "skewness 0 and above 2.5, and not in between; the look found one measure and one "
            "shape that place all 29 such worlds on record."
        ),
        "seen_before_registration": (
            "Every limit on the record (look.py: the 29 continuous non-gamma square worlds of "
            "skewness 0 to 3.6, including stages 13 and 14's runs; the measure, the shape "
            "(s - s0)² and both constants were chosen among about forty variants after seeing "
            "them; chi-square 47.5, against 837 with no term). Not seen: Student's t (5), the "
            "generalized normal of shape 8, the asymmetric Laplace of kappa 0.7, beta (1, 2), "
            "lognormal 0.75 or Weibull 0.7 on the square; streams 10,504 to 10,509."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, kind, settings in WORLDS:
        pred, _ = look.law(kind, settings, covariance())
        s = skewness(kind, **settings)
        out.append(
            claim(
                f"M_{wid}",
                f"{kind} {json.dumps(settings)} (skewness {s:.3f}) on the square reads within "
                f"{MISS:g} errors of the hypothesis's {pred:.4f}",
                measure=f"miss_{wid}",
                at_most=MISS,
                drawn_from="look.py: 29 worlds, largest miss 2.7; errors inflated by sqrt(47.5/27)",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    for wid in CONTROLS:
        kind, settings = next((k, st) for i, k, st in WORLDS if i == wid)
        base, _ = look.above.cubic(skewness(kind, **settings), 1.0)
        out.append(
            claim(
                f"C_{wid}",
                f"control, which must not hold: for {kind} {json.dumps(settings)} the cubic "
                f"alone ({base:.4f}) is at least {MISS:g} of the same errors away",
                measure=f"cubic_miss_{wid}",
                at_least=MISS,
                drawn_from="the term is +0.0203 and +0.0157 there",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, kind, settings) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, kind, FIRST_STREAM + i, DOUBLE, **settings
        )
        worlds[wid] = {
            "id": wid, "world": kind, "settings": settings, "proportion": 1.0,
            "read": answer["read"], "verdict": answer["verdict"], **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
