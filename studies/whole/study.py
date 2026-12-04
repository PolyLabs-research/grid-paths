"""
A registered test of the hypothesis that a whole-number kind reads as its jittered partner.

    python studies/whole/study.py register     then commit and push
    python studies/whole/study.py run
    lab verify studies/whole

**The hypothesis** (D13 (d), look.py): a whole-number kind W whose spread is at least 0.65 of a
step reads as W + U, U uniform on (0, 1) and independent, whose limit stage 11's parabola gives
from its skewness s_j = k3 / (var + 1/12)^(3/2):

    limit(W)  =  2 - v(p) [ (2 - s_j)/12 + b(p) (2 - s_j)² ],   b(p) from the bell curve.

Nothing is fitted to the kind.

**What is run.** Six whole-number worlds never measured, at proportions where the bell curve
was read; fresh streams 10,486 to 10,491; 200 grids at each side; asked through the loop and
read with the power fixed.

- Poisson (mean 0.7, spread 0.84) on the square;
- Poisson (mean 1.5, spread 1.22) on the square;
- negative binomial (r 2, q 0.4, spread 1.49) on the square;
- Poisson (mean 0.5, spread 0.71, near the edge of the scope) at 1 by 4;
- negative binomial (r 5, q 0.3, spread 1.75) at 1 by 8;
- negative binomial (r 1.5, q 0.5, spread 1.73) at 1 by 16.

**Predictions** (`predictions`).

- J for each world: its limit is within three errors of the partner's. The error counts the
  limit's and the parabola's own (from the bell curve's), multiplied by sqrt(1.39), the look's
  chi-square per world over the twelve whole-number worlds on record in scope.
- O, controls that must NOT hold: for Poisson 0.7 on the square and Poisson 0.5 at 1 by 4, the
  parabola at the kind's own skewness is within three of the same errors. If it were, the
  test could not tell the partner from the kind itself.

The claims most likely to fail: J for Poisson 0.5 (the spread nearest the scope's edge, which
was set after looking) and for Poisson 0.7.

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
look = sibling(__file__, "look")  # partner, law, nearest, parabola

FIRST_STREAM = 10_486  # data/ledger.jsonl: six streams, 10,486 to 10,491
DOUBLE = {"repeats": 200}
INFLATE = math.sqrt(1.39)  # the look's chi-square per world, in scope
MISS = 3.0
WORLDS = [  # id, kind, settings, proportion; streams in this order
    ("p07", "poisson", {"mean": 0.7}, 1.0),
    ("p15", "poisson", {"mean": 1.5}, 1.0),
    ("nb24", "negative_binomial", {"r": 2.0, "q": 0.4}, 1.0),
    ("p05", "poisson", {"mean": 0.5}, 0.25),
    ("nb53", "negative_binomial", {"r": 5.0, "q": 0.3}, 0.125),
    ("nb155", "negative_binomial", {"r": 1.5, "q": 0.5}, 1 / 16),
]
CONTROLS = ("p07", "p05")


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for wid, kind, settings, p in WORLDS:
        w = worlds[wid]
        pred, perr = look.law(kind, settings, p)
        scale = INFLATE * math.hypot(w["error"], perr)
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"], out[f"law_{wid}"] = w["limit"], pred
        out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
        if wid in CONTROLS:
            own, _ = look.parabola.law(skewness(kind, **settings), look.nearest(p))
            out[f"own_{wid}"] = own
            out[f"own_miss_{wid}"] = abs(w["limit"] - own) / scale
    return out


def question() -> dict:
    return {
        "id": "whole",
        "title": "Whole-number kinds read as their jittered partners",
        "why": (
            "D13 (d). Every whole-number kind is the rounding down of its jittered partner, and "
            "rounding hardly moves the limit (stage 6), so the parabola at the partner's "
            "skewness should give a whole-number kind's limit."
        ),
        "seen_before_registration": (
            "Every limit on the record (look.py: the twelve whole-number worlds of spread 0.78 "
            "or more within 2.5 errors of their partners, chi-square 1.39 per world; the coarser "
            "ones failing; stage 6's rounded Weibull at spreads 2.01, 1.02 and 0.68 within 1.5 "
            "errors). The scope (spread at least 0.65) was set after seeing these. Not seen: "
            "Poisson of mean 0.5, 0.7 or 1.5, negative binomial (2, 0.4), (5, 0.3) or (1.5, 0.5) "
            "on any grid; streams 10,486 to 10,491."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, kind, settings, p in WORLDS:
        pred, _ = look.law(kind, settings, p)
        s, spread = look.partner(kind, settings)
        where = "on the square" if p == 1.0 else f"at 1/{1 / p:.2f}"
        out.append(
            claim(
                f"J_{wid}",
                f"{kind} {json.dumps(settings)} (spread {spread:.2f}, partner's skewness "
                f"{s:.3f}) {where} reads within {MISS:g} errors of its partner's {pred:.4f}",
                measure=f"miss_{wid}",
                at_most=MISS,
                drawn_from="look.py: 12 worlds in scope within 2.5 errors; errors inflated by "
                "sqrt(1.39)",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    for wid in CONTROLS:
        kind, settings, p = next((k, st, p) for i, k, st, p in WORLDS if i == wid)
        own, _ = look.parabola.law(skewness(kind, **settings), look.nearest(p))
        out.append(
            claim(
                f"O_{wid}",
                f"control, which must not hold: for {kind} {json.dumps(settings)} the parabola "
                f"at its own skewness ({own:.4f}) is at least {MISS:g} of the same errors away",
                measure=f"own_miss_{wid}",
                at_least=MISS,
                drawn_from="the two predictions differ by 0.023 (mean 0.7) and 0.030 (mean 0.5)",
                needs={"measure": f"read_{wid}", "at_least": 1},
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
