"""
A registered test: on thin grids, do heavy-tailed kinds leave 2 a little more slowly than
light-tailed ones?

    python studies/thin-tails/study.py register     then commit and push
    python studies/thin-tails/study.py run
    lab verify studies/thin-tails

**Why.** D9, first item. Stage 7 found laplace numbers at 1 by 128 well above the constant
0.2216 that the light-tailed kinds of no skew share on thin grids, (2 - limit) / v(p). The look
in this folder found that value partly chance (0.235 on fresh grids), and no lag growing as
the grid thins, but a steady excess for heavy tails: laplace's five values pooled
0.2355 ± 0.0031, Student's t (5) 0.239 ± 0.008, against 0.218 to 0.230 for light kinds.

**What is run.** Fresh streams 10,457 to 10,462, each world asked through the loop and read with
the power fixed, 200 grids at each side, as in stage 7: laplace and Student's t (5 degrees of
freedom) at 1 by 64 and 1 by 181; the bell curve at the same two, the control.

**Predictions** (`predictions`).

- H_lap, H_t: each heavy kind's two values pooled are above 0.2216 by at least two errors
  (theirs and the constant's together).
- D: the four heavy values pooled are above the two bell-curve values pooled by at least two
  combined errors. This compares the kinds on the same footing, without the constant.
- L, the control: the bell curve's two pooled are within three errors of 0.2216.
- G: laplace at 1 by 181 is within three combined errors of laplace at 1 by 64 (no lag that
  grows as the grid thins).

How likely each is to fail, from the look: an excess of about 0.014, with pooled errors of
about 0.005 per heavy kind, would give about three errors for H_lap and H_t and somewhat
less for D. So the H and D claims could fail by chance even if the excess is real, and will
fail if it is not.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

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

FIRST_STREAM = 10_457  # data/ledger.jsonl: six streams, 10,457 to 10,462
DOUBLE = {"repeats": 200}
P64, P181 = 1 / 64, 2.0**-7.5
WORLDS = [  # id, kind, settings, proportion; streams in this order
    ("lap64", "laplace", {}, P64),
    ("lap181", "laplace", {}, P181),
    ("t64", "student_t", {"df": 5.0}, P64),
    ("t181", "student_t", {"df": 5.0}, P181),
    ("nor64", "normal", {}, P64),
    ("nor181", "normal", {}, P181),
]
CONSTANT, CONSTANT_ERROR = 0.2216, 0.0018  # studies/thin's look
CLEAR = 2.0  # above, by two errors: by chance alone about 1 time in 44
MISS = 3.0  # with honest errors, three errors out 1 time in 370


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def pooled(values: list[tuple[float, float]]) -> tuple[float, float]:
    w = np.array([1.0 / e**2 for _, e in values])
    c = np.array([c for c, _ in values])
    return float(np.sum(w * c) / w.sum()), float(1.0 / math.sqrt(w.sum()))


def numbers(worlds: dict) -> dict:
    out: dict = {}
    c = {}
    for wid, w in worlds.items():
        v = direction_factor(w["proportion"])
        c[wid] = ((2.0 - w["limit"]) / v, w["error"] / v)
        out[f"c_{wid}"], out[f"c_error_{wid}"] = c[wid]
        out[f"read_{wid}"] = int(w["read"])

    def read(ids):
        return [c[i] for i in ids if worlds[i]["read"]]

    for name, ids in (("lap", ("lap64", "lap181")), ("t", ("t64", "t181")),
                      ("nor", ("nor64", "nor181"))):  # fmt: skip
        vals = read(ids)
        out[f"n_{name}"] = len(vals)
        if vals:
            m, e = pooled(vals)
            out[f"pooled_{name}"], out[f"pooled_error_{name}"] = m, e
            out[f"z_{name}"] = (m - CONSTANT) / math.hypot(e, CONSTANT_ERROR)
    heavy, light = read(("lap64", "lap181", "t64", "t181")), read(("nor64", "nor181"))
    out["n_heavy"], out["n_light"] = len(heavy), len(light)
    if heavy and light:
        (h, he), (lt, le) = pooled(heavy), pooled(light)
        out["heavy"], out["light"] = h, lt
        out["z_heavy_light"] = (h - lt) / math.hypot(he, le)
    out["n_growth"] = int(worlds["lap64"]["read"] and worlds["lap181"]["read"])
    (a, ae), (b, be) = c["lap181"], c["lap64"]
    out["growth_miss"] = abs(a - b) / math.hypot(ae, be)
    out["abs_z_nor"] = abs(out.get("z_nor", 0.0))
    return out


def question() -> dict:
    return {
        "id": "thin-tails",
        "title": "On thin grids, do heavy tails leave 2 a little more slowly?",
        "why": (
            "Stage 7's laplace value at 1 by 128 was well off the light kinds' constant; the "
            "look found it partly chance, with a steady excess for heavy tails left over."
        ),
        "seen_before_registration": (
            "Everything in studies/thin, studies/strip and studies/shape; the look "
            "(studies/thin-tails/look.py, look streams 7601 to 7605): laplace 0.235, 0.231, "
            "0.239 at 1/128, 1/90.5, 1/181; logistic 0.218 at 1/181; Student's t (5) 0.239 at "
            "1/128; refits of stage 7's worlds without their smallest grids. The bell curve "
            "on thin grids from studies/strip (1/45 to 1/181: 0.215 to 0.225). Not seen: "
            "Student's t at 1/64 or 1/181, laplace or the bell curve on streams 10,457 to "
            "10,462."
        ),
    }


def predictions() -> list[dict]:
    return [
        claim("H_lap", f"laplace's two values pooled are above {CONSTANT} by at least "
              f"{CLEAR:g} errors", measure="z_lap", at_least=CLEAR,
              drawn_from="the look: laplace's five values pooled 0.2355 ± 0.0031",
              needs={"measure": "n_lap", "at_least": 2}),
        claim("H_t", f"Student's t (5): its two values pooled are above {CONSTANT} by at "
              f"least {CLEAR:g} errors", measure="z_t", at_least=CLEAR,
              drawn_from="the look: 0.239 ± 0.008 at 1/128",
              needs={"measure": "n_t", "at_least": 2}),
        claim("D", f"the four heavy values pooled are above the two bell-curve values pooled "
              f"by at least {CLEAR:g} combined errors", measure="z_heavy_light",
              at_least=CLEAR, drawn_from="the look: heavy about 0.236, light about 0.222",
              needs={"measure": "n_light", "at_least": 2}),
        claim("L", f"control: the bell curve's two values pooled are within {MISS:g} errors "
              f"of {CONSTANT}", measure="abs_z_nor", at_most=MISS,
              drawn_from="studies/strip: the bell curve's thin values are where the constant "
              "came from", needs={"measure": "n_nor", "at_least": 2}),
        claim("G", f"laplace at 1/181 is within {MISS:g} combined errors of laplace at 1/64",
              measure="growth_miss", at_most=MISS,
              drawn_from="the look: 0.229 to 0.239 from 1/64 to 1/181, no trend",
              needs={"measure": "n_growth", "at_least": 1}),
    ]  # fmt: skip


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
