"""
A registered test of the hypothesis that a kind's distance from 2 is one parabola in its
skewness, with a curvature that depends on the direction alone.

    python studies/parabola/study.py register     then commit and push
    python studies/parabola/study.py run
    lab verify studies/parabola

**The hypothesis** (D12, look.py): for a continuous kind of skewness s between 0 and 2, on a
grid of rows over columns p,

    limit  =  2 - v(p) [ (2 - s)/12 + b(p) (2 - s)² ],

with b(p) read off the bell curve at the same proportion. Nothing is fitted to the kind.

**What is run.** Six worlds never measured, each a kind, a skewness and a proportion not on the
record, at proportions where the bell curve was read; fresh streams 10,480 to 10,485; 200 grids
at each side; asked through the loop and read with the power fixed.

- lognormal (sigma 0.31426, skewness 1) on the square;
- beta (3, 4.9118) (skewness 0.3, bounded, kurtosis -0.43) on the square;
- weibull (c 1.83588, skewness 0.75) at 1 by 8;
- lognormal (sigma 0.38164, skewness 1.25) at 1 by 5.66;
- gamma (shape 64, skewness 0.25) at 1 by 16;
- half-normal (skewness 0.995) at 1 by 22.6.

**Predictions** (`predictions`).

- L for each world: its limit is within three errors of the hypothesis's. The error counts the
  limit's, the hypothesis's own (from the bell curve's), and is multiplied by sqrt(1.53), the
  look's chi-square per world over the 37 worlds on record in scope.
- C, a control that must NOT hold: for the gamma world at 1 by 16, the first-order line alone
  ((2 - s)/12, no curvature) is within three of the same errors.
- D, a control that must NOT hold: for the same world, the square's curvature (0.02325) in place
  of the direction's (0.01733) is within two of the same errors. If it were, the test could not
  tell a curvature that depends on the direction from one that does not.

The claims most likely to fail: L for the beta world (bounded, with a kurtosis below the gamma
family's; at skewness 0 bounded kinds fall well below the bell curve on the square) and for the
lognormal world on the square (where the look's residuals leaned positive).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking
from gridpaths.firstorder import direction_factor
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(__file__, "look")  # bell, curvature, law

FIRST_STREAM = 10_480  # data/ledger.jsonl: six streams, 10,480 to 10,485
DOUBLE = {"repeats": 200}
INFLATE = math.sqrt(1.53)  # the look's chi-square per world, in scope
MISS = 3.0
CLEAR = 2.0
P566, P8, P16, P226 = 2.0**-2.5, 1 / 8, 1 / 16, 2.0**-4.5
WORLDS = [  # id, kind, settings, skewness, proportion; streams in this order
    ("ln1", "lognormal", {"sigma": 0.31426}, 1.0, 1.0),
    ("beta", "beta", {"a": 3.0, "b": 4.9118}, 0.3, 1.0),
    ("wb", "weibull", {"c": 1.83588}, 0.75, P8),
    ("ln125", "lognormal", {"sigma": 0.38164}, 1.25, P566),
    ("g64", "gamma", {"shape": 64.0}, 0.25, P16),
    ("hn", "half_normal", {}, 0.9953, P226),
]


def nearest(p: float) -> float:
    """The bell curve's own proportion that is this one (they are written to more digits)."""
    return min(look.bell(), key=lambda q: abs(math.log(q / p)))


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for wid, _, _, s, p in WORLDS:
        w = worlds[wid]
        q = nearest(p)
        pred, perr = look.law(s, q)
        scale = INFLATE * math.hypot(w["error"], perr)
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"], out[f"law_{wid}"] = w["limit"], pred
        out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
        if wid == "g64":
            v = direction_factor(q)
            line = 2.0 - v * (2.0 - s) / 12.0
            square = 2.0 - v * ((2.0 - s) / 12.0 + look.curvature(1.0)[0] * (2.0 - s) ** 2)
            out["line_miss_g64"] = abs(w["limit"] - line) / scale
            out["square_b_miss_g64"] = abs(w["limit"] - square) / scale
    return out


def question() -> dict:
    return {
        "id": "parabola",
        "title": "One parabola in the skewness, with a curvature set by the direction alone",
        "why": (
            "The owner asked for a hypothesis rather than an explanation. This one says a "
            "kind's distance from 2 is the first-order line in its skewness plus a curvature "
            "that depends only on the direction, read off the bell curve."
        ),
        "seen_before_registration": (
            "Every limit on the record (look.py sets each continuous world of skewness 0 to 2 "
            "beside the hypothesis: within 2.6 errors for 37 worlds in scope, chi-square 1.53 "
            "per world; at skewness 0 on the square the tails move it). The bell curve at every "
            "proportion measured. Stage 10's fit of the thin rate. Not seen: lognormal of "
            "skewness 1 or 1.25, beta (3, 4.9118), weibull of skewness 0.75, gamma of shape 64, "
            "or half-normal numbers at the proportions here; streams 10,480 to 10,485."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, kind, settings, s, p in WORLDS:
        pred, _ = look.law(s, nearest(p))
        where = "on the square" if p == 1.0 else f"at 1/{1 / p:.2f}"
        out.append(
            claim(
                f"L_{wid}",
                f"{kind} {json.dumps(settings)} (skewness {s:g}) {where} reads "
                f"within {MISS:g} errors of the hypothesis's {pred:.4f}",
                measure=f"miss_{wid}",
                at_most=MISS,
                drawn_from="look.py: 37 worlds within 2.6 errors; errors inflated by sqrt(1.53)",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    out.append(
        claim(
            "C",
            f"control, which must not hold: for gamma (shape 64) at 1/16 the first-order "
            f"line alone is at least {MISS:g} of the same errors away",
            measure="line_miss_g64",
            at_least=MISS,
            drawn_from="the curvature term is 0.053 in the rate there",
            needs={"measure": "read_g64", "at_least": 1},
        )  # fmt: skip
    )
    out.append(
        claim(
            "D",
            f"control, which must not hold: for the same world the square's curvature in "
            f"place of the direction's is at least {CLEAR:g} of the same errors away",
            measure="square_b_miss_g64",
            at_least=CLEAR,
            drawn_from="the two curvatures differ by 0.0059, about 0.012 in the limit there",
            needs={"measure": "read_g64", "at_least": 1},
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, kind, settings, s, p) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, kind, FIRST_STREAM + i, DOUBLE, proportion=p,
            **settings,
        )  # fmt: skip
        worlds[wid] = {
            "id": wid, "world": kind, "settings": settings, "skewness": s, "proportion": p,
            "read": answer["read"], "verdict": answer["verdict"], **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
