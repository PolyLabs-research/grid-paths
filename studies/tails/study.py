"""
A registered test of the hypothesis that, on the square, the tails move the limit at skewness 0
by a fixed share of the first-order score's excess, and that this fades as the skewness leaves 0.

    python studies/tails/study.py register     then commit and push
    python studies/tails/study.py run
    lab verify studies/tails

**The hypothesis** (D13 (b), look.py). On the square, a continuous kind of no skew reads

    limit  =  1.7404 + 0.2354 (F1 - F1_bell),

F1 being its first-order score (gridpaths.firstorder.score) and F1_bell the bell curve's; and
for a kind of skewness s above 0 the same term, 0.2354 times the score's excess over the gamma
kind of skewness s, is mostly gone by s = 0.22: less than half of it is seen against stage
11's parabola.

**What is run.** Six worlds on the square never measured; fresh streams 10,492 to 10,497; 200
grids at each side; asked through the loop and read with the power fixed.

- beta (2, 2) (bounded; the rule says 0.0096 below the bell curve);
- Student's t with 6 degrees of freedom (tails that thin as a power; 0.0118 above);
- generalized normal of shape 4 (density exp(-|w|^4); 0.0080 below);
- asymmetric Laplace of kappa 0.95 (skewness 0.217, Laplace-like tails; the full term would be
  +0.0143);
- beta (1, 1.3) (skewness 0.222, nearly uniform; the full term would be -0.0133);
- beta (1, 1.15) (skewness 0.120): measured with no prediction, so that where the term fades
  can be looked at afterwards. Anything read from it is exploratory.

**Predictions** (`predictions`).

- T for each kind of no skew: its limit is within three errors of the rule's. The error counts
  the limit's, the bell curve's and the fitted share's, multiplied by sqrt(3.4/3), the look's
  chi-square per degree of freedom.
- C, a control that must NOT hold: for Student's t (6), the bell curve's limit alone is within
  three of the same errors. If it were, the rule would not be needed there.
- F for the two skewed kinds: the share of the term seen, f = (limit - parabola) / term, is at
  most 0.5. If the term did not fade, f would be near 1.

The claims most likely to fail: F (nothing on the record lies between skewness 0 and 0.17, and
the kinds above it have small excesses) and T for Student's t (a family the rule was not fitted
on, with power tails).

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
look = sibling(__file__, "look")  # BELL, LAMBDA, excess, rule
parabola = sibling(HERE.parent / "parabola" / "look.py", "look")  # law

FIRST_STREAM = 10_492  # data/ledger.jsonl: six streams, 10,492 to 10,497
DOUBLE = {"repeats": 200}
INFLATE = math.sqrt(3.4 / 3.0)  # the look's chi-square per degree of freedom at skewness 0
MISS = 3.0
SHARE = 0.5
WORLDS = [  # id, kind, settings, role; streams in this order
    ("b22", "beta", {"a": 2.0, "b": 2.0}, "rule"),
    ("t6", "student_t", {"df": 6.0}, "rule"),
    ("gn4", "generalized_normal", {"shape": 4.0}, "rule"),
    ("al95", "asymmetric_laplace", {"kappa": 0.95}, "fade"),
    ("b113", "beta", {"a": 1.0, "b": 1.3}, "fade"),
    ("b1115", "beta", {"a": 1.0, "b": 1.15}, "measured"),
]


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def term(kind: str, settings: dict) -> float:
    return look.LAMBDA * look.excess(kind, settings, skewness(kind, **settings))


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for wid, kind, settings, role in WORLDS:
        w = worlds[wid]
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"] = w["limit"]
        if role == "rule":
            pred, perr = look.rule(kind, settings)
            scale = INFLATE * math.hypot(w["error"], perr)
            out[f"rule_{wid}"] = pred
            out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
            if wid == "t6":
                out["bell_miss_t6"] = abs(w["limit"] - look.BELL[0]) / scale
        else:
            s = skewness(kind, **settings)
            base, base_error = parabola.law(s, 1.0)
            t = term(kind, settings)
            out[f"parabola_{wid}"], out[f"term_{wid}"] = base, t
            out[f"share_{wid}"] = (w["limit"] - base) / t
            out[f"share_error_{wid}"] = math.hypot(w["error"], base_error) / abs(t)
    return out


def question() -> dict:
    return {
        "id": "tails",
        "title": "The tails at skewness 0 on the square, through the first-order score",
        "why": (
            "D13 (b). Stage 11's parabola leaves out skewness 0 on the square, where kinds read "
            "in the order of their tails. The look found the first-order score carries them "
            "there, and that the same term is not seen above skewness 0.17."
        ),
        "seen_before_registration": (
            "Every limit on the record (look.py: at skewness 0 uniform, triangular, logistic "
            "and Laplace on the square give the share 0.2354 ± 0.0153, chi-square 3.4 over 3; "
            "kurtosis fails; above skewness 0.17 the fractions of the term seen are -0.3 to "
            "0.2 for the kinds with sizable excesses). The form (the score, and a fade) was "
            "chosen after seeing these. Not seen: beta (2, 2), (1, 1.3) or (1, 1.15), Student's "
            "t (6), generalized normal or asymmetric Laplace numbers on any grid; streams "
            "10,492 to 10,497."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, kind, settings, role in WORLDS:
        if role == "rule":
            pred, _ = look.rule(kind, settings)
            out.append(
                claim(
                    f"T_{wid}",
                    f"{kind} {json.dumps(settings)} on the square reads within {MISS:g} errors "
                    f"of the rule's {pred:.4f}",
                    measure=f"miss_{wid}",
                    at_most=MISS,
                    drawn_from="look.py: the four kinds of no skew within 1.5 errors; errors "
                    "inflated by sqrt(3.4/3)",
                    needs={"measure": f"read_{wid}", "at_least": 1},
                )  # fmt: skip
            )
        elif role == "fade":
            s = skewness(kind, **settings)
            out.append(
                claim(
                    f"F_{wid}",
                    f"{kind} {json.dumps(settings)} (skewness {s:.3f}) on the square keeps at "
                    f"most {SHARE:g} of the term {term(kind, settings):+.4f} against the "
                    "parabola",
                    measure=f"share_{wid}",
                    at_most=SHARE,
                    drawn_from="look.py: -0.3 to 0.2 of it seen above skewness 0.17; without a "
                    "fade, about 1",
                    needs={"measure": f"read_{wid}", "at_least": 1},
                )  # fmt: skip
            )
    out.append(
        claim(
            "C",
            f"control, which must not hold: Student's t (6) is at least {MISS:g} of the same "
            "errors from the bell curve's limit",
            measure="bell_miss_t6",
            at_least=MISS,
            drawn_from="the rule puts it 0.0118 above the bell curve, about 6 errors",
            needs={"measure": "read_t6", "at_least": 1},
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, kind, settings, _) in enumerate(WORLDS):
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
