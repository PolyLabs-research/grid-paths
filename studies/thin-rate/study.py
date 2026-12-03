"""
A registered test: the thin-grid rate as a function of skewness, predicted for a family it
was not fitted to.

    python studies/thin-rate/study.py register     then commit and push
    python studies/thin-rate/study.py run
    lab verify studies/thin-rate

**Why.** D11 (b). On thin grids kinds of one skewness leave 2 at one rate (stage 9). The look in
this folder mapped that rate along the gamma family from skewness 0.25 to 3 and found it
described, with the first-order slope 1/12 at skewness 2 held, by one constant:

    rate(s) = (2 - s)/12 + b (2 - s)²,   b = 0.01441.

**What is run.** Weibull numbers (a different family) at four skewnesses never measured on thin
grids, two on each side of 2: 0.4 (c = 2.41032), 1.25 (c = 1.36318), 2.25 (c = 0.92481) and 2.75
(c = 0.81188); each at 1 by 64 and 1 by 128, 200 grids at each side, asked through the loop and
read with the power fixed; streams 10,472 to 10,479. At each skewness the two proportions are
pooled.

**Predictions** (`predictions`).

- R at each skewness: the pooled rate is within three errors of the form. The error counts the
  measurement's, the form's own (from b), and is then multiplied by sqrt(2), the look's excess
  scatter about the form (a chi-square of 1.96 per degree of freedom): the form was not exact
  on the data it came from, and the bound says so.
- C, the control, which must NOT hold: at skewness 0.4 the first-order line (2 - s)/12 alone is
  within three of the same errors. Far from skewness 2 the line is not enough; if it were, the
  form's curvature would be untested.

The claims most likely to fail are R at 0.4 (furthest from where the line alone holds, and
where the look's points scattered most) and at 2.75 (furthest beyond 2).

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

FIRST_STREAM = 10_472  # data/ledger.jsonl: eight streams, 10,472 to 10,479
DOUBLE = {"repeats": 200}
B, B_ERROR = 0.01441, 0.00054  # look.py: the one constant, its error scaled by the scatter
INFLATE = math.sqrt(1.96)  # the look's chi-square per degree of freedom about the form
MISS = 3.0
SKEWNESS = {0.4: 2.41032, 1.25: 1.36318, 2.25: 0.92481, 2.75: 0.81188}  # skewness: weibull c
WORLDS = [
    (f"w{s:g}_{n}", s, c, p) for s, c in SKEWNESS.items() for n, p in ((64, 1 / 64), (128, 1 / 128))
]


def form(s: float) -> tuple[float, float]:
    u = 2.0 - s
    return u / 12.0 + B * u * u, u * u * B_ERROR


def tag(s: float) -> str:
    return f"{s:g}".replace(".", "p")


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    for s in SKEWNESS:
        vals = []
        for n in (64, 128):
            w = worlds[f"w{s:g}_{n}"]
            v = direction_factor(w["proportion"])
            out[f"c_{tag(s)}_{n}"] = (2.0 - w["limit"]) / v
            if w["read"]:
                vals.append(((2.0 - w["limit"]) / v, w["error"] / v))
        out[f"n_{tag(s)}"] = len(vals)
        if not vals:
            continue
        weights = np.array([1.0 / e**2 for _, e in vals])
        m = float(np.sum(weights * np.array([x for x, _ in vals])) / weights.sum())
        e = float(1.0 / math.sqrt(weights.sum()))
        f, fe = form(s)
        scale = INFLATE * math.hypot(e, fe)
        out[f"rate_{tag(s)}"], out[f"rate_error_{tag(s)}"], out[f"form_{tag(s)}"] = m, e, f
        out[f"miss_{tag(s)}"] = abs(m - f) / scale
        out[f"line_miss_{tag(s)}"] = abs(m - (2.0 - s) / 12.0) / scale
    return out


def question() -> dict:
    return {
        "id": "thin-rate",
        "title": "The thin-grid rate as a function of skewness, for a family it was not fitted to",
        "why": (
            "The look mapped the thin-grid rate along the gamma family and found one constant "
            "describes it, with the first-order slope held; this predicts weibull numbers."
        ),
        "seen_before_registration": (
            "The look (studies/thin-rate/look.py, look streams 7901 to 7910): gamma at "
            "skewness 0.25, 0.75, 1.5, 2.5, 3 on thin grids (0.1979, 0.1219, 0.0480, -0.0428, "
            "-0.0732), with stage 3b's 0.2216 at 0, stage 9's 0.1636 at 0.5 and its look's "
            "0.0999 at 1; the fit b = 0.01441, chi-square 1.96 per degree of freedom; the "
            "form (2 - s)(8 - s)/72 looked at and set aside. Every square world on record. "
            "Not seen: weibull numbers of skewness 0.4, 1.25, 2.25 or 2.75 on any oblong "
            "grid; streams 10,472 to 10,479."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for s in SKEWNESS:
        f, _ = form(s)
        out.append(
            claim(
                f"R_{tag(s)}",
                f"weibull numbers of skewness {s:g}: the thin rate is within "
                f"{MISS:g} errors of the form, {f:+.4f}",
                measure=f"miss_{tag(s)}",
                at_most=MISS,
                drawn_from="look.py: b = 0.01441, errors inflated by sqrt(1.96)",
                needs={"measure": f"n_{tag(s)}", "at_least": 1},
            )  # fmt: skip
        )
    out.append(
        claim(
            "C",
            f"control, which must not hold: at skewness 0.4 the first-order line "
            f"{(2 - 0.4) / 12:+.4f} alone is at least {MISS:g} of the same errors away",
            measure=f"line_miss_{tag(0.4)}",
            at_least=MISS,
            drawn_from="the look: the line misses skewness 0 to 0.75 by 0.02 to 0.055",
            needs={"measure": f"n_{tag(0.4)}", "at_least": 1},
        )  # fmt: skip
    )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, s, c, proportion) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, "weibull", FIRST_STREAM + i, DOUBLE,
            proportion=proportion, c=c,
        )  # fmt: skip
        worlds[wid] = {
            "id": wid, "world": "weibull", "settings": {"c": c}, "skewness": s,
            "proportion": proportion, "read": answer["read"], "verdict": answer["verdict"],
            **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
