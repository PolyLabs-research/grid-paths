"""
A registered test: on thin grids, does every continuous kind of no skew leave 2 by the same
constant times the direction factor?

    python studies/thin/study.py register     then commit and push
    python studies/thin/study.py run
    lab verify studies/thin

**Why.** D6 (c), agreed in D8. After studies/strip's verdict, its ten thin worlds of
bell-curve and uniform numbers gave (2 - limit) / v(p) = 0.2216 ± 0.0018, the same for both
kinds (look.py), where on the square they give 0.260 and 0.275. If that is a property of
thin grids and not of those two kinds, the limit leaves 2 as the square root of the
proportion, by an amount shared by every continuous kind of no skew. And studies/strip's one
claim I could not account for, M5 (poisson numbers of average 2 against gamma numbers of
shape 8 at 1 by 16, which differed by 4.5 errors), is repeated on fresh grids as the
protocol asks.

**What is run.** Logistic, triangular and laplace numbers (all of skewness 0, none put on a
thin grid before; laplace's thinnest was 1 by 32) at 1 by 64 and 1 by 128, 200 grids at each
side; poisson (average 2) and gamma (shape 8) at 1 by 16 with the design of the first M5 (100
grids at each side); exponential numbers at 1 by 128 (200), the solved control. Streams
10,444 to 10,452 in that order; each world asked through the loop and read with the power
fixed, as before.

**Predictions** (`predictions`).

- K: for each new kind and proportion, (2 - limit) / v(p) is within three errors of 0.2216
  (its error and the constant's, together).
- P: the six values pooled (weighted by their errors) are within three errors of 0.2216.
  This is the claim most likely to fail and the one that would mean most: the pooled error
  is about 0.003, so a common constant that differs by 0.01 would fail it.
- E: at each proportion the three kinds read the same within three combined errors (the
  worst pair).
- M: the repeat of M5: poisson and gamma read the same at 1 by 16 within three combined
  errors.
- S: the exponential world at 1 by 128 reads 2 within three errors (the control).

A world the loop does not read is left out; a claim with too few worlds is not tested.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking
from gridpaths.firstorder import direction_factor
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(__file__, "look")

FIRST_STREAM = 10_444  # data/ledger.jsonl: nine streams, 10,444 to 10,452
DOUBLE = {"repeats": 200}
P64, P128, P16 = 1 / 64, 1 / 128, 1 / 16
KINDS = ("logistic", "triangular", "laplace")
WORLDS = (  # id, kind, settings, proportion, design; streams in this order
    [(f"{k[:3]}{n}", k, {}, p, DOUBLE) for k in KINDS for n, p in ((64, P64), (128, P128))]
    + [("p16", "poisson", {"mean": 2.0}, P16, None), ("g16", "gamma", {"shape": 8.0}, P16, None),
       ("s128", "exponential", {}, P128, DOUBLE)]
)  # fmt: skip

# the bounds, each with the rule it was set by
CONSTANT, CONSTANT_ERROR = 0.2216, 0.0018  # look.constant(), from studies/strip's records
MISS = 3.0  # with honest errors, three errors out 1 time in 370


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    values = []
    for wid, w in worlds.items():
        out[f"read_{wid}"] = int(w["read"])
    for kind in KINDS:
        for n, p in ((64, P64), (128, P128)):
            w = worlds[f"{kind[:3]}{n}"]
            v = direction_factor(p)
            c, e = (2.0 - w["limit"]) / v, w["error"] / v
            out[f"c_{kind[:3]}{n}"], out[f"c_error_{kind[:3]}{n}"] = c, e
            out[f"miss_{kind[:3]}{n}"] = abs(c - CONSTANT) / math.hypot(e, CONSTANT_ERROR)
            if w["read"]:
                values.append((c, e))
    out["pooled_read"] = len(values)
    if values:
        c = np.array([x[0] for x in values])
        weights = 1.0 / np.array([x[1] for x in values]) ** 2
        pooled = float(np.sum(weights * c) / weights.sum())
        error = float(1.0 / math.sqrt(weights.sum()))
        out["pooled"], out["pooled_error"] = pooled, error
        out["pooled_miss"] = abs(pooled - CONSTANT) / math.hypot(error, CONSTANT_ERROR)
    for n in (64, 128):
        read = [worlds[f"{k[:3]}{n}"] for k in KINDS if worlds[f"{k[:3]}{n}"]["read"]]
        out[f"together_read_{n}"] = len(read)
        out[f"together_worst_{n}"] = max(
            (abs(a["limit"] - b["limit"]) / math.hypot(a["error"], b["error"])
             for a, b in itertools.combinations(read, 2)), default=0.0,
        )  # fmt: skip
    a, b = worlds["p16"], worlds["g16"]
    out["m5_read"] = int(a["read"] and b["read"])
    out["m5_apart"] = abs(a["limit"] - b["limit"]) / math.hypot(a["error"], b["error"])
    s = worlds["s128"]
    out["solved_miss"] = abs(s["limit"] - 2.0) / s["error"]
    return out


def question() -> dict:
    return {
        "id": "thin",
        "title": "On thin grids, one constant for every continuous kind of no skew?",
        "why": (
            "studies/strip's bell-curve and uniform worlds, after its verdict, left 2 by the "
            "same 0.2216 times the direction factor on thin grids; and its claim M5 failed "
            "for a reason not understood."
        ),
        "seen_before_registration": (
            "Everything in studies/strip, studies/shape and studies/shape-turned, and every "
            "square world on record, including logistic (1.7494), triangular (1.7359) and "
            "laplace (1.7561) numbers on the square and laplace at 1 by 16 and 1 by 32 "
            "(1.8474, 1.8797); the constant from look.py, 0.2216 ± 0.0018. M5's first run: "
            "poisson 1.9036 ± 0.0020 and gamma 1.9164 ± 0.0020 at 1 by 16. Not seen: "
            "logistic or triangular numbers on any oblong grid, laplace thinner than 1 by "
            "32; streams 10,444 to 10,452."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for kind in KINDS:
        for n in (64, 128):
            t = f"{kind[:3]}{n}"
            out.append(
                claim(
                    f"K_{t}",
                    f"{kind} at 1/{n}: (2 - limit) / v is within {MISS:g} errors of {CONSTANT}",
                    measure=f"miss_{t}",
                    at_most=MISS,
                    drawn_from="look.py: studies/strip's ten thin worlds",
                    needs={"measure": f"read_{t}", "at_least": 1},
                )  # fmt: skip
            )
    out.append(
        claim(
            "P",
            f"the six pooled are within {MISS:g} errors of {CONSTANT}",
            measure="pooled_miss",
            at_most=MISS,
            drawn_from="look.py; the claim most likely to fail (pooled error about 0.003)",
            needs={"measure": "pooled_read", "at_least": 4},
        )  # fmt: skip
    )
    for n in (64, 128):
        out.append(
            claim(
                f"E{n}",
                f"at 1/{n} the three kinds read the same within {MISS:g} combined "
                "errors (the worst pair)",
                measure=f"together_worst_{n}",
                at_most=MISS,
                drawn_from="studies/strip: bell curve and uniform within 1.3 at five "
                "proportions; laplace with uniform within 0.5 at 1/16 and 1/32",
                needs={"measure": f"together_read_{n}", "at_least": 2},
            )  # fmt: skip
        )
    out.append(
        claim(
            "M",
            f"the repeat of M5: poisson (average 2) and gamma (shape 8) at 1/16 read the "
            f"same within {MISS:g} combined errors",
            measure="m5_apart",
            at_most=MISS,
            drawn_from="studies/strip's M5, failed at 4.5 errors; the protocol's repeat",
            needs={"measure": "m5_read", "at_least": 1},
        )  # fmt: skip
    )
    out.append(
        claim(
            "S",
            f"control: the exponential world at 1/128 reads 2 within {MISS:g} errors",
            measure="solved_miss",
            at_most=MISS,
            drawn_from="Johansson; studies/strip: 2.0017 ± 0.0027 at the same proportion",
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, name, settings, proportion, design) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, name, FIRST_STREAM + i, design,
            proportion=proportion, **settings,
        )  # fmt: skip
        worlds[wid] = {
            "id": wid, "world": name, "settings": settings, "proportion": proportion,
            "read": answer["read"], "verdict": answer["verdict"], **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
