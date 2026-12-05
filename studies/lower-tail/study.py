"""
A registered test of the hypothesis that, at skewness 0 on the square, the lower tail carries
most of the tails' effect on the limit.

    python studies/lower-tail/study.py register     then commit and push
    python studies/lower-tail/study.py run
    lab verify studies/lower-tail

**The hypothesis** (D15 (b); studies/tail-split/look.py). On the square, a continuous kind of
skewness 0 reads

    limit  =  L_bell  +  a × (upper reach)  +  c × (lower reach),     a = 0.00103, c = 0.00642,

the reaches being how much further the largest of 4,096 levelled numbers reaches above, and
the smallest of 4,096 below, than the bell curve's. A longer lower tail reads higher, about
six times as much as a longer upper one. The constants were fitted on the fifteen worlds of
skewness 0 on the square, nine symmetric ones and the look's six mirrored two-piece kinds.

**What is run.** Six two-piece kinds of skewness 0 on the square, never measured, built from two
half-kinds the look did not use: half Student's t (5), a power tail ("t"), and half generalized
normal of shape 4, a light one ("g"). Fresh streams 10,510 to 10,515; 200 grids at each side;
asked through the loop and read with the power fixed.

- t above, uniform below (rule 1.7315), and its mirror, uniform above, t below (1.7522);
- g above, exponential below (1.7478), and its mirror (1.7373);
- half-normal above, t below (1.7593);
- g above, uniform below (1.7274).

**Predictions** (`predictions`).

- R for each world: its limit is within three errors of the rule's. The error counts the limit's,
  the bell curve's and the two constants' (their covariance from the fit), and is multiplied
  by sqrt(25.4/13), the look's chi-square per degree of freedom.
- U, controls that must NOT hold: for the first pair, the rival "only the upper tail matters"
  (one constant on the upper reach, calibrated on the nine symmetric kinds, where both reaches
  are equal) is within three of the same errors. If it were, the test could not tell the
  rule from its rival.

The claims most likely to fail: R for the three kinds with a power tail (Student's t is where
every measure tried so far has erred, stages 13 and 15) and for the kind with a power tail
below, whose lower reach is the largest here.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(HERE.parent / "tail-split" / "look.py", "look")  # fit_zero, reach, symmetric_rows

FIRST_STREAM = 10_510  # data/ledger.jsonl: six streams, 10,510 to 10,515
DOUBLE = {"repeats": 200}
N = 4096
MISS = 3.0
WORLDS = [  # id, settings of the two-piece kind (b sets skewness 0 to 1e-5); streams in order
    ("t_u", {"up": 3.0, "low": 0.0, "b": 3.746704}),
    ("u_t", {"up": 0.0, "low": 3.0, "b": 0.266901}),
    ("g_e", {"up": 4.0, "low": 2.0, "b": 0.274019}),
    ("e_g", {"up": 2.0, "low": 4.0, "b": 3.649377}),
    ("h_t", {"up": 1.0, "low": 3.0, "b": 0.607789}),
    ("g_u", {"up": 4.0, "low": 0.0, "b": 1.136791}),
]
CONTROLS = ("t_u", "u_t")
_FIT = None


def fitted():
    """(constants, covariance, chi-square per degree of freedom, upper-only constant)."""
    global _FIT
    if _FIT is None:
        coef, cov, chi, dof = look.fit_zero(N)
        bell = look.above.cubic(0.0, 1.0)[0]
        sym = look.symmetric_rows()
        x = np.array([look.reach(w["kind"], w["settings"], N)[0] for w in sym])
        y = np.array([w["limit"] - bell for w in sym])
        e = np.array([w["error"] for w in sym])
        alpha = float(np.sum(x * y / e**2) / np.sum(x * x / e**2))
        _FIT = (coef, cov, chi / dof, alpha)
    return _FIT


def rule(settings: dict) -> tuple[float, float]:
    coef, cov, _, _ = fitted()
    bell, bell_error = look.above.cubic(0.0, 1.0)
    r = np.array(look.reach("two_piece", settings, N))
    return bell + float(coef @ r), math.hypot(bell_error, float(np.sqrt(r @ cov @ r)))


def rival(settings: dict) -> float:
    alpha = fitted()[3]
    return look.above.cubic(0.0, 1.0)[0] + alpha * look.reach("two_piece", settings, N)[0]


def sharp(qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(LAB, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def numbers(worlds: dict) -> dict:
    out: dict = {}
    inflate = math.sqrt(fitted()[2])
    for wid, settings in WORLDS:
        w = worlds[wid]
        pred, perr = rule(settings)
        scale = inflate * math.hypot(w["error"], perr)
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"], out[f"rule_{wid}"] = w["limit"], pred
        out[f"miss_{wid}"] = abs(w["limit"] - pred) / scale
        if wid in CONTROLS:
            out[f"rival_{wid}"] = rival(settings)
            out[f"rival_miss_{wid}"] = abs(w["limit"] - rival(settings)) / scale
    return out


def question() -> dict:
    return {
        "id": "lower-tail",
        "title": "At skewness 0 on the square, the lower tail carries the tails' effect",
        "why": (
            "D15 (b). A kind and its mirror image share spread, skewness and kurtosis and swap "
            "their tails. In the look's three mirrored pairs the limit followed the lower tail, "
            "not the upper."
        ),
        "seen_before_registration": (
            "Every limit on the record, and studies/tail-split's look (look streams 8001 to "
            "8009): the three mirrored pairs at skewness 0 and three kinds at skewness 1.3; the "
            "constants, the reach of 4,096 and the two-term form were chosen after seeing the "
            "fifteen worlds of skewness 0 (chi-square 25.4 over 13; reaches of 256, 1,024 and "
            "16,384 did worse). At skewness 1.3 a longer lower tail read lower, which this test "
            "does not touch. Not seen: any two-piece kind with a half Student's t or half "
            "generalized normal piece, on any grid; streams 10,510 to 10,515."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, settings in WORLDS:
        pred, _ = rule(settings)
        out.append(
            claim(
                f"R_{wid}",
                f"two_piece {json.dumps(settings)} (skewness 0) on the square reads within "
                f"{MISS:g} errors of the rule's {pred:.4f}",
                measure=f"miss_{wid}",
                at_most=MISS,
                drawn_from="studies/tail-split/look.py: fifteen worlds, chi-square 25.4 over 13; "
                "errors inflated by its square root per degree of freedom",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    for wid in CONTROLS:
        settings = dict(WORLDS)[wid]
        out.append(
            claim(
                f"U_{wid}",
                f"control, which must not hold: for two_piece {json.dumps(settings)} the "
                f"upper-tail-only rival ({rival(settings):.4f}) is at least {MISS:g} of the same "
                "errors away",
                measure=f"rival_miss_{wid}",
                at_least=MISS,
                drawn_from="the rule and the rival differ by about 0.02 there",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, settings) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, "two_piece", FIRST_STREAM + i, DOUBLE, **settings
        )
        worlds[wid] = {
            "id": wid, "world": "two_piece", "settings": settings, "proportion": 1.0,
            "read": answer["read"], "verdict": answer["verdict"], **sharp(wid),
        }  # fmt: skip
    record = {**numbers(worlds), "detail": list(worlds.values())}
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
