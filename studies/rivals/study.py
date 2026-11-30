"""
A registered test: the hazard rule where it is least safe, and what skewness leaves out.

    python studies/rivals/study.py register     then commit and push
    python studies/rivals/study.py run
    lab verify studies/rivals

**Why.** D4 (a). Stage 2 left two things standing. The hazard rule: a rising hazard reads
below 2, a falling one above. And a curve: for kinds with a rising or falling hazard, the
gamma family's limit at the same skewness was a close guide. The look in this folder, with
limits four times sharper, found the curve good to about 0.005 for continuous kinds and
plainly too high for whole-number kinds. This study tests each where it could break, on
fifteen worlds that nothing has run.

**What is run.** Fifteen kinds on fresh streams 10,340 to 10,354. Each is asked for its limit
through the loop as before (`gridpaths.asking.world_limit`), and a limit counts as read only
where the loop finds its usual law. The number used is then the limit with the power fixed,
from the same runs (`gridpaths.limits.fixed_power_limit`, checked in studies/errors), with
its own error.

    P  rising hazard, skewness above 2 (sparse whole-number kinds, the only ones that have
       both): a coin with p = 0.1; a coin with p = 0.03; poisson with average 0.15; negative
       binomial with r = 2, q = 0.1. The hazard rule says below 2. The curve says about 2.05.
       A search of the literature found the sign for sparse coins undecided by what is proved.
    B  two worlds outside the solved class with a published answer: a fair coin (simulations
       of 1993 put its limit, in this project's terms, between 1.60 and 1.70) and a coin with
       p = 0.8 (where the best path can collect a 1 at almost every step, so the limit is
       exactly 1).
    Q  skewness 0, tails from light to heavy: uniform, triangular, logistic, laplace. With the
       bell curve already measured (1.7404 ± 0.0011) that is five kinds the curve cannot tell
       apart.
    C  continuous kinds placed on the curve in advance: lognormal (sigma 0.5), gumbel,
       half-normal, beta (2, 5); and beta (5, 2), which leans the other way, to a skewness
       below 0 where the curve has no points.

**Predictions** (`predictions`).

- P1 to P4: each reads below 2 by at least two of its errors. W: no kind with a rising hazard
  reads above 2 by two errors or more.
- B1: the fair coin reads between 1.60 and 1.70. B2: the p = 0.8 coin reads within 0.005 of 1.
- T1: the five kinds at skewness 0 read in the order of their tails, lightest lowest.
  T2: laplace reads at least 0.02 above uniform.
- Q1 to Q4: each reads within 0.010 of the bell curve, as the curve would have it.
- C1 to C4: each reads within 0.010 of the curve at its skewness.
- C5: beta (5, 2) reads below the bell curve by at least two errors.

T and Q cannot all hold: if the tails matter by 0.02, some Q fails. The rough glimpse of
uniform numbers says Q1 will fail and T will hold. P is the open one: it is where the hazard
rule could be refuted. C tests whether the curve is a rule for continuous kinds or was a
coincidence of five.

A claim holds if its number is inside its bound and fails if it is not. A world whose limit
the loop does not read is not tested (`needs`), except B2, whose approach to its limit is
known to be of another kind and whose number is taken as it comes.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import math
from pathlib import Path

from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking
from gridpaths.limits import by_side, fixed_power_limit, records_of
from gridpaths.properties import hazard, kurtosis, skewness

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(__file__, "look")  # the curve, and the bell curve's sharp limit
FIRST_STREAM = 10_340  # data/ledger.jsonl: fifteen streams, 10,340 to 10,354

WORLDS = [  # id, kind, settings; streams in this order
    ("P1", "bernoulli", {"p": 0.1}),
    ("P2", "bernoulli", {"p": 0.03}),
    ("P3", "poisson", {"mean": 0.15}),
    ("P4", "negative_binomial", {"r": 2.0, "q": 0.1}),
    ("B1", "bernoulli", {"p": 0.5}),
    ("B2", "bernoulli", {"p": 0.8}),
    ("Q1", "uniform", {}),
    ("Q2", "triangular", {}),
    ("Q3", "logistic", {}),
    ("Q4", "laplace", {}),
    ("C1", "lognormal", {"sigma": 0.5}),
    ("C2", "gumbel", {}),
    ("C3", "half_normal", {}),
    ("C4", "beta", {"a": 2.0, "b": 5.0}),
    ("C5", "beta", {"a": 5.0, "b": 2.0}),
]

# the bounds, each with the rule it was set by
# As in stage 2: a limit within two of its errors of 2 cannot be told from 2. The errors are
# now about 0.002, so "clear" means 0.004 or more.
CLEAR = 2.0
# Greenberg, Schlunk and Whitt (1993) simulated a coin whose faces are 0 and 2 and put the
# limit of its best total over the side between 3.60 and 3.70 (Glynn and Whitt quote 3.63).
# For a coin of 0 and 1 that is 1.80 to 1.85, and levelled (average 0.5, spread 0.5) 1.60 to
# 1.70. From the literature search of 2026-11-29, which read their preprint; not read by me.
FAIR_COIN = (1.60, 1.70)
# With p = 0.8 the best total is 2 per unit side (Durrett and Liggett's flat edge, as cited by
# Rassoul-Agha 2018), so the reading's limit is (2 - 1.6)/0.4 = 1 exactly. 0.005 is two to
# three of a usual limit's errors.
FLAT, FLAT_WITHIN = 1.0, 0.005
# The look: five continuous kinds between 0.0004 below and 0.0048 above the curve. 0.010 is
# twice the largest of those: a curve good to 0.01 where limits range over 0.35.
ON_CURVE = 0.010
# The early rough glimpse put uniform numbers 0.024 below the bell curve. If tails matter at
# all at skewness 0, the lightest and heaviest tails here should differ by at least that.
TAIL_GAP = 0.02
ENOUGH = 8  # W says little unless at least this many rising kinds were read


def question() -> dict:
    return {
        "id": "rivals",
        "title": "The hazard rule where it is least safe, and what skewness leaves out",
        "why": (
            "With sharper limits the gamma family's curve against skewness is good to about "
            "0.005 for continuous kinds and too high for whole-number kinds, and the hazard "
            "rule has not been tried on kinds whose hazard rises while their skewness is "
            "above 2."
        ),
        "seen_before_registration": (
            "Every world of stages 0 to 2 and of studies/errors, read both ways (look.py and "
            "questions/sharp.py). A rough glimpse of uniform numbers on look stream 5, two "
            "sides, 20 and 40 grids: about 1.72, with the bell curve at 1.747 by the same "
            "rough method. The literature search's report: the published range for the fair "
            "coin, the flat edge at p = 0.8, and its own unverified estimate that for sparse "
            "coins the distance from 2 is of the order of p with its sign undecided. None of "
            "the fifteen kinds here has been put on a grid by this project, and streams "
            "10,340 to 10,354 have not been read by anything."
        ),
    }


def predictions() -> list[dict]:
    def read(wid: str) -> dict:
        return {"measure": f"read_{wid}", "at_least": 1}

    out = []
    for wid, name, settings in WORLDS[:4]:
        text = ", ".join(f"{k} = {v:g}" for k, v in settings.items())
        out.append(
            claim(
                wid,
                f"{name} ({text}): a rising hazard and a skewness of "
                f"{skewness(name, **settings):.2f}; it reads below 2 by at least {CLEAR:g} errors",
                measure=f"z_{wid}",
                at_most=-CLEAR,
                drawn_from="the hazard rule; all 15 rising kinds measured so far read below 2, "
                "but none had a skewness above 2",
                needs=read(wid),
            )
        )
    out.append(
        claim(
            "W",
            f"no kind with a rising hazard reads above 2 by {CLEAR:g} errors or more",
            measure="wrong_side",
            at_most=0,
            drawn_from="the hazard rule; one such kind refutes it",
            needs={"measure": "rising_read", "at_least": ENOUGH},
        )
    )
    out.append(
        claim(
            "B1",
            f"the fair coin reads between {FAIR_COIN[0]} and {FAIR_COIN[1]}, the published range",
            measure="limit_B1",
            at_least=FAIR_COIN[0],
            at_most=FAIR_COIN[1],
            drawn_from="see FAIR_COIN",
            needs=read("B1"),
        )
    )
    out.append(
        claim(
            "B2",
            f"the coin with p = 0.8 reads within {FLAT_WITHIN} of {FLAT:g}, its known limit",
            measure="flat_off",
            at_most=FLAT_WITHIN,
            drawn_from="see FLAT",
        )
    )
    symmetric = {"measure": "symmetric_read", "at_least": 4}
    out.append(
        claim(
            "T1",
            "at skewness 0 the limits are in the order of the tails: uniform, triangular, "
            "bell curve, logistic, laplace",
            measure="tail_order",
            equals=1,
            drawn_from="the rough glimpse put uniform below the bell curve; the look found "
            "heavier tails reading higher among continuous kinds",
            needs=symmetric,
        )
    )
    out.append(
        claim(
            "T2",
            f"laplace reads at least {TAIL_GAP} above uniform",
            measure="tail_gap",
            at_least=TAIL_GAP,
            drawn_from="see TAIL_GAP",
            needs=symmetric,
        )
    )
    for wid, name, _ in WORLDS[6:10]:
        out.append(
            claim(
                f"K{wid}",
                f"{name} numbers (skewness 0) read within {ON_CURVE} of the bell curve",
                measure=f"off_curve_{wid}",
                at_most=ON_CURVE,
                drawn_from="what the curve says of every kind at skewness 0; see ON_CURVE. The "
                "rough glimpse of uniform numbers says this fails for them",
                needs=read(wid),
            )
        )
    for wid, name, settings in WORLDS[10:14]:
        text = ", ".join(f"{k} = {v:g}" for k, v in settings.items())
        out.append(
            claim(
                f"K{wid}",
                f"{name} numbers{' (' + text + ')' if text else ''}, skewness "
                f"{skewness(name, **settings):.2f}, read within {ON_CURVE} of the curve there",
                measure=f"off_curve_{wid}",
                at_most=ON_CURVE,
                drawn_from="the look: five continuous kinds within 0.005; see ON_CURVE",
                needs=read(wid),
            )
        )
    out.append(
        claim(
            "C5",
            f"beta (5, 2) numbers, skewness below 0, read below the bell curve by at least "
            f"{CLEAR:g} errors",
            measure="left_below",
            at_least=CLEAR,
            drawn_from="the limit falls with skewness all the way down to 0; this says it "
            "goes on falling",
            needs=read("C5"),
        )
    )
    return out


def numbers(worlds: list[dict], bell: tuple[float, float], family) -> dict:
    """The measures. `worlds`: each with its sharp limit and error, and whether the loop read
    it. `bell`: the bell curve's sharp limit and error. `family`: the curve."""
    out: dict = {}
    by_id = {w["wid"]: w for w in worlds}
    wrong = rising = 0
    for w in worlds:
        wid = w["wid"]
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"] = w["limit"]
        z = (w["limit"] - 2.0) / w["error"]
        out[f"z_{wid}"] = z
        if w["read"] and hazard(w["world"], **w["settings"]) == "rising":
            rising += 1
            wrong += z >= CLEAR
    out["rising_read"] = rising
    out["wrong_side"] = int(wrong)
    out["flat_off"] = abs(by_id["B2"]["limit"] - FLAT)
    symmetric = [by_id[k] for k in ("Q1", "Q2", "Q3", "Q4")]
    out["symmetric_read"] = sum(w["read"] for w in symmetric)
    order = [by_id["Q1"]["limit"], by_id["Q2"]["limit"], bell[0], by_id["Q3"]["limit"],
             by_id["Q4"]["limit"]]  # fmt: skip
    out["tail_order"] = int(all(a < b for a, b in zip(order, order[1:], strict=False)))
    out["tail_gap"] = by_id["Q4"]["limit"] - by_id["Q1"]["limit"]
    for wid in ("Q1", "Q2", "Q3", "Q4"):
        out[f"off_curve_{wid}"] = abs(by_id[wid]["limit"] - bell[0])
    for wid in ("C1", "C2", "C3", "C4"):
        w = by_id[wid]
        out[f"off_curve_{wid}"] = abs(w["limit"] - float(family(w["skewness"])))
    left = by_id["C5"]
    out["left_below"] = (bell[0] - left["limit"]) / math.hypot(left["error"], bell[1])
    return out


def execute(path: Path, workers: int) -> None:
    worlds = []
    for i, (wid, name, settings) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid.lower(), name, FIRST_STREAM + i, **settings
        )
        fit = fixed_power_limit(by_side(records_of(LAB, wid.lower())))
        worlds.append(
            {
                "wid": wid,
                "id": answer["id"],
                "world": name,
                "settings": settings,
                "read": answer["read"],
                "verdict": answer["verdict"],
                "law": answer["law"],
                "loop_limit": answer.get("limit"),
                "loop_error": answer.get("limit_error"),
                "limit": fit["limit"],
                "error": fit["error"],
                "chi2": fit["chi2"],
                "dof": fit["dof"],
                "skewness": skewness(name, **settings),
                "kurtosis": kurtosis(name, **settings),
            }
        )
    bell = look.bell()
    record = {
        **numbers(worlds, bell, look.curve()),
        "bell": list(bell),
        "curve": [list(p) for p in look.curve_points()],
        "detail": worlds,
    }
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
