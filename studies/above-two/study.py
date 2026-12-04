"""
A registered test of the hypothesis that one cubic term, the same in every direction, carries
the limit above skewness 2.

    python studies/above-two/study.py register     then commit and push
    python studies/above-two/study.py run
    lab verify studies/above-two

**The hypothesis** (D13 (c), look.py). For a continuous kind of skewness s, on a grid of rows
over columns p,

    limit  =  2 - v(p) [ (2 - s)/12 + b(p) (2 - s)² + e (2 - s)³ ],
    b(p)   =  ((2 - bell limit) / v(p) - 1/6 - 8 e) / 4,      e = 0.00191,

e fitted once on the record (64 worlds, every direction) and b(p) read off the bell curve. It
is stage 11's parabola with one more term. This tests it above skewness 2.

**What is run.** Six continuous kinds above skewness 2 never measured, at proportions where the
bell curve was read; fresh streams 10,498 to 10,503; 200 grids at each side; asked through the
loop and read with the power fixed.

- Weibull (c 0.75, skewness 3.12) on the square;
- lognormal (sigma 0.7, skewness 2.89) at 1 by 2;
- Lomax (alpha 10, skewness 2.81) at 1 by 4;
- gamma (shape 0.4, skewness 3.16) at 1 by 8;
- the mixed exponential (p 0.2, ratio 3, skewness 3.58, beyond the record's largest, 3.36) on
  the square;
- the eased exponential (bend 0.8, skewness 2.75) at 1 by 16.

**Predictions** (`predictions`).

- K for each world: its limit is within three errors of the cubic's. The error counts the
  limit's and the cubic's own (from the bell curve's and e's), multiplied by sqrt(83.9/63), the
  look's chi-square per degree of freedom.
- P, a control that must NOT hold: for the mixed exponential, stage 11's parabola (e = 0) is
  within three of the same errors. If it were, the test could not tell the cubic from the
  parabola there.

The claims most likely to fail: K for the mixed exponential (beyond the skewness of any world on
record, where a cubic grows fastest and the curve might level off instead) and for Lomax
(a power-law tail; Lomax 8 is the second-largest miss on record, +2.4).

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
look = sibling(__file__, "look")  # cubic, nearest

FIRST_STREAM = 10_498  # data/ledger.jsonl: six streams, 10,498 to 10,503
DOUBLE = {"repeats": 200}
INFLATE = math.sqrt(83.9 / 63.0)  # the look's chi-square per degree of freedom
MISS = 3.0
WORLDS = [  # id, kind, settings, proportion; streams in this order
    ("wb75", "weibull", {"c": 0.75}, 1.0),
    ("ln7", "lognormal", {"sigma": 0.7}, 0.5),
    ("lx10", "lomax", {"alpha": 10.0}, 0.25),
    ("g04", "gamma", {"shape": 0.4}, 0.125),
    ("mx", "mixed_exponential", {"p": 0.2, "ratio": 3.0}, 1.0),
    ("ez8", "eased_exponential", {"bend": 0.8}, 1 / 16),
]


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for wid, kind, settings, p in WORLDS:
        w = worlds[wid]
        s = skewness(kind, **settings)
        pred, perr = look.cubic(s, p)
        scale = INFLATE * math.hypot(w["error"], perr)
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"], out[f"cubic_{wid}"] = w["limit"], pred
        out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
        if wid == "mx":
            flat, _ = look.cubic(s, p, 0.0, 0.0)
            out["parabola_mx"] = flat
            out["parabola_miss_mx"] = abs(w["limit"] - flat) / scale
    return out


def question() -> dict:
    return {
        "id": "above-two",
        "title": "One cubic term carries the limit above skewness 2, in every direction",
        "why": (
            "D13 (c). Above skewness 2 stage 11's parabola runs low, by up to 0.013 on the "
            "square. The look found that one cubic term, the same in every direction apart "
            "from the direction factor, mends it there and improves it below 2."
        ),
        "seen_before_registration": (
            "Every limit on the record (look.py: e = 0.00191 ± 0.00011 fitted to the 64 "
            "continuous worlds of skewness 0.17 to 3.4 in every direction where the bell curve "
            "was read; chi-square 83.9 against 382.7 for the parabola; studies/parabola/after.py "
            "on the worlds above 2). The cubic form was chosen after seeing these. Not seen: "
            "Weibull 0.75, lognormal 0.7, Lomax 10, gamma 0.4, the mixed exponential (0.2, 3) "
            "or the eased exponential 0.8 on any grid; streams 10,498 to 10,503."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, kind, settings, p in WORLDS:
        s = skewness(kind, **settings)
        pred, _ = look.cubic(s, p)
        where = "on the square" if p == 1.0 else f"at 1/{1 / p:.2f}"
        out.append(
            claim(
                f"K_{wid}",
                f"{kind} {json.dumps(settings)} (skewness {s:.3f}) {where} reads within "
                f"{MISS:g} errors of the cubic's {pred:.4f}",
                measure=f"miss_{wid}",
                at_most=MISS,
                drawn_from="look.py: 64 worlds; errors inflated by sqrt(83.9/63)",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    s = skewness("mixed_exponential", p=0.2, ratio=3.0)
    flat, _ = look.cubic(s, 1.0, 0.0, 0.0)
    out.append(
        claim(
            "P",
            f"control, which must not hold: for the mixed exponential the parabola's {flat:.4f} "
            f"is at least {MISS:g} of the same errors away",
            measure="parabola_miss_mx",
            at_least=MISS,
            drawn_from="the cubic and the parabola differ by 0.017 there",
            needs={"measure": "read_mx", "at_least": 1},
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, kind, settings, p) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, kind, FIRST_STREAM + i, DOUBLE, proportion=p,
            **settings,
        )  # fmt: skip
        worlds[wid] = {
            "id": wid, "world": kind, "settings": settings, "proportion": p,
            "read": answer["read"], "verdict": answer["verdict"], **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
