"""
A registered test: on thin grids, do kinds of one skewness meet, at skewness 0.5?

    python studies/thin-skew/study.py register     then commit and push
    python studies/thin-skew/study.py run
    lab verify studies/thin-skew

**Why.** D10, the open edge "skewed kinds on thin grids". On thin grids the kinds of no skew
meet at (2 - limit) / v(p) of about 0.222 (stages 3b, 7, 8), below their square values of
0.24 to 0.28; the look in this folder found three families of skewness 1 meeting at about
0.10, close to their square value. Do kinds of one skewness always meet on thin grids, and
does the thin value sit below the square's when the skewness is below 1?

**What is run.** Fresh streams 10,463 to 10,469, each world asked through the loop and read
with the power fixed, 200 grids at each side: gamma (shape 16), weibull (c = 2.2156) and
lognormal (sigma = 0.16405) numbers, all of skewness 0.5, at 1 by 64 and 1 by 128; and poisson
numbers of average 4 (skewness 0.5, whole numbers) at 1 by 128.

**Predictions** (`predictions`).

- M64, M128: at each proportion the three continuous kinds read the same, within three
  combined errors for the worst pair.
- B: their six values pooled are below the square value at skewness 0.5, 2 - 1.8235 =
  0.1765 (gamma 16, on record), by at least two errors.
- P: poisson numbers of average 4 at 1 by 128 read as the three continuous kinds there,
  pooled, within three combined errors. The claim most likely to fail: a fair coin did not
  join the continuous kinds of its skewness on thin grids (stage 3b), while poisson numbers
  of average 2 did join gamma numbers of shape 8 (stage 7).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main

from gridpaths import asking
from gridpaths.firstorder import direction_factor
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"

FIRST_STREAM = 10_463  # data/ledger.jsonl: seven streams, 10,463 to 10,469
DOUBLE = {"repeats": 200}
P64, P128 = 1 / 64, 1 / 128
CONTINUOUS = {"g": ("gamma", {"shape": 16.0}), "w": ("weibull", {"c": 2.2156}),
              "l": ("lognormal", {"sigma": 0.16405})}  # fmt: skip
WORLDS = (
    [(f"{t}{n}", kind, settings, p) for t, (kind, settings) in CONTINUOUS.items()
     for n, p in ((64, P64), (128, P128))]
    + [("p128", "poisson", {"mean": 4.0}, P128)]
)  # fmt: skip
SQUARE, SQUARE_ERROR = 2.0 - 1.8235, 0.0012  # gamma 16 on the square (lab/sharp.json)
CLEAR = 2.0  # below, by two errors
MISS = 3.0  # with honest errors, three errors out 1 time in 370


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    c = {}
    for wid, w in worlds.items():
        v = direction_factor(w["proportion"])
        c[wid] = ((2.0 - w["limit"]) / v, w["error"] / v)
        out[f"c_{wid}"], out[f"c_error_{wid}"] = c[wid]
        out[f"read_{wid}"] = int(w["read"])
    for n in (64, 128):
        read = [c[f"{t}{n}"] for t in CONTINUOUS if worlds[f"{t}{n}"]["read"]]
        out[f"n_{n}"] = len(read)
        out[f"worst_{n}"] = max(
            (abs(a[0] - b[0]) / math.hypot(a[1], b[1]) for a, b in itertools.combinations(read, 2)),
            default=0.0,
        )
    vals = [c[f"{t}{n}"] for t in CONTINUOUS for n in (64, 128) if worlds[f"{t}{n}"]["read"]]
    out["n_all"] = len(vals)
    if vals:
        w = np.array([1.0 / e**2 for _, e in vals])
        m = float(np.sum(w * np.array([x for x, _ in vals])) / w.sum())
        e = float(1.0 / math.sqrt(w.sum()))
        out["pooled"], out["pooled_error"] = m, e
        out["below_square_z"] = (SQUARE - m) / math.hypot(e, SQUARE_ERROR)
    at128 = [c[f"{t}128"] for t in CONTINUOUS if worlds[f"{t}128"]["read"]]
    out["n_poisson"] = int(worlds["p128"]["read"] and bool(at128))
    if at128:
        w = np.array([1.0 / e**2 for _, e in at128])
        m = float(np.sum(w * np.array([x for x, _ in at128])) / w.sum())
        e = float(1.0 / math.sqrt(w.sum()))
        out["continuous_128"] = m
        out["poisson_apart"] = abs(c["p128"][0] - m) / math.hypot(c["p128"][1], e)
    return out


def question() -> dict:
    return {
        "id": "thin-skew",
        "title": "On thin grids, do kinds of one skewness meet, at skewness 0.5?",
        "why": (
            "Kinds of no skew meet on thin grids, below their square values; the look found "
            "three families of skewness 1 meeting too, near their square value."
        ),
        "seen_before_registration": (
            "Everything in studies/strip, studies/thin, studies/thin-tails and studies/shape; "
            "the look (studies/thin-skew/look.py, look streams 7701 to 7706): gamma 4, weibull "
            "(c = 1.564) and lognormal (sigma = 0.314), all of skewness 1, at 1/64 and 1/128: "
            "0.102, 0.114; 0.096, 0.084; 0.103, 0.096. Every square world on record, including "
            "gamma 16 (1.8235) and poisson 4 nowhere. Not seen: any kind of skewness 0.5 on an "
            "oblong grid; streams 10,463 to 10,469."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for n in (64, 128):
        out.append(
            claim(
                f"M{n}",
                f"at 1/{n} gamma, weibull and lognormal numbers of skewness 0.5 read "
                f"the same, within {MISS:g} combined errors (worst pair)",
                measure=f"worst_{n}",
                at_most=MISS,
                drawn_from="the look: three kinds of skewness 1 within about two; kinds of no "
                "skew in stages 3b, 7, 8",
                needs={"measure": f"n_{n}", "at_least": 2},
            )  # fmt: skip
        )
    out.append(
        claim(
            "B",
            f"their six values pooled are below the square value {SQUARE:.4f} by at least "
            f"{CLEAR:g} errors",
            measure="below_square_z",
            at_least=CLEAR,
            drawn_from="the look: the drift from square to thin is 0.04 at skewness 0, about "
            "0.006 at 1; at 0.5 between",
            needs={"measure": "n_all", "at_least": 4},
        )  # fmt: skip
    )
    out.append(
        claim(
            "P",
            f"poisson numbers of average 4 at 1/128 read as the three continuous kinds "
            f"there, pooled, within {MISS:g} combined errors",
            measure="poisson_apart",
            at_most=MISS,
            drawn_from="stage 7: poisson 2 joined gamma 8 at 1/16; stage 3b: a "
            "fair coin did not join uniform numbers",
            needs={"measure": "n_poisson", "at_least": 1},
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, name, settings, proportion) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, name, FIRST_STREAM + i, DOUBLE,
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
