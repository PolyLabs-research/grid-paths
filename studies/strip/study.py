"""
A registered test: thinner grids, and whether kinds meet as the grid thins.

    python studies/strip/study.py register     then commit and push
    python studies/strip/study.py run
    lab verify studies/strip

**Why.** D5 (3). Stage 3 could not say how the limit leaves 2 at the strip. Its numbers
suggested two things (look.py): that kinds with the same skewness come to read the same as
the grid thins, and that a skewed kind's curve is the bell-curve world's, rescaled. This
tests both on worlds and directions nothing has run, and takes the two worlds that agree
down to grids 181 times as wide as tall.

**What is run.** Twenty-two worlds on fresh streams 10,388 to 10,409. Each is asked for its
limit through the loop and read with the power fixed, as in studies/shape.

    S  the instrument on the thinnest grids: exponential at 1/128 and geometric (q = 0.5) at
       1/181, where the answer is 2. 200 grids at each side.
    T  bell-curve and uniform numbers at five proportions thinner than any yet, from 1/45 to
       1/181, each a factor of the square root of 2 from the last. 200 grids at each side,
       twice the usual, because the limits there are close to 2 and to each other.
    M  kinds that should have met others of their skewness by now, at 1/16 and 1/32: laplace
       numbers and a fair coin (skewness 0, like uniform); gamma (shape 8) and poisson
       (average 2), which share a skewness of 0.71 and differ by 0.0073 on the square.
    X  gamma numbers of shape 2 at 1/2.83 and 1/16, where the rescaled bell curve says what
       they should read.

**Predictions** (`predictions`).

- S1: neither solved thin world is more than 3 errors from 2.
- T1, T2: in each of the two worlds the limit goes on rising as the grid thins, through all
  five new proportions. T3: no new direction reads above 2 by two errors.
- T4: the bell-curve and uniform worlds stay together: at none of the five new proportions
  do they differ by more than 3 of their combined errors.
- T5, T6: the fit of studies/shape-turned, on all of a world's proportions, now places its
  thin-strip level to 0.05 or better. T7, T8: that level is within 3 errors of 2.
- M1, M2: laplace numbers read as uniform numbers do, within 3 combined errors, at 1/16 and
  at 1/32. M3, M4: so does the fair coin. M5, M6: gamma (shape 8) and poisson (average 2)
  read the same, within 3 combined errors, at 1/16 and at 1/32.
- X1, X2: gamma (shape 2) reads within 0.008 of what the rescaled bell curve gives, at 1/2.83
  and at 1/16.

M3 and M4 are the ones most likely to fail. The fair coin is 0.10 below the bell curve on the
square, seven times as far as uniform numbers are, and it is a whole-number kind; nothing
seen so far says its difference dies as fast. T5 to T8 depend on a form that fitted too
easily in stage 3 and may still not place the level.

How the limit leaves 2 (the power) is measured and reported, not predicted.

A claim holds if its number is inside its bound and fails if it is not. A world whose limit
the loop does not read is left out, and a claim that needs it is then not tested.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling
from scipy.optimize import curve_fit
from scipy.stats import spearmanr

from gridpaths import asking
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LAB = HERE / "lab"
look = sibling(__file__, "look")
FIRST_STREAM = 10_388  # data/ledger.jsonl: 22 streams, 10,388 to 10,409

THIN = [2.0 ** (-k / 2) for k in range(11, 16)]  # 1/45.3, 1/64, 1/90.5, 1/128, 1/181
DOUBLE = {"repeats": 200}
P16, P32, P283 = 1 / 16, 1 / 32, 2.0**-1.5

# id, kind, settings, proportion, design; streams in this order
WORLDS = (
    [("s1", "exponential", {}, 1 / 128, DOUBLE), ("s2", "geometric", {"q": 0.5}, THIN[4], DOUBLE)]
    + [(f"n{k}", "normal", {}, THIN[k - 11], DOUBLE) for k in range(11, 16)]
    + [(f"u{k}", "uniform", {}, THIN[k - 11], DOUBLE) for k in range(11, 16)]
    + [
        ("l16", "laplace", {}, P16, None),
        ("l32", "laplace", {}, P32, None),
        ("c16", "bernoulli", {"p": 0.5}, P16, None),
        ("c32", "bernoulli", {"p": 0.5}, P32, None),
        ("g16", "gamma", {"shape": 8.0}, P16, None),
        ("g32", "gamma", {"shape": 8.0}, P32, None),
        ("p16", "poisson", {"mean": 2.0}, P16, None),
        ("p32", "poisson", {"mean": 2.0}, P32, None),
        ("x283", "gamma", {"shape": 2.0}, P283, None),
        ("x16", "gamma", {"shape": 2.0}, P16, None),
    ]
)

# the bounds, each with the rule it was set by
MISS = 3.0  # with honest errors, three errors out 1 time in 370
CLEAR = 2.0  # within two errors of 2 cannot be told from 2
STEADY = -0.9  # rank correlation of limit with proportion over the six thinnest read
PLACED = 0.05  # as in studies/shape-turned: a fifth of these worlds' distance from 2
# look.py, point 2: the gamma (shape 0.354) world's multiple of the bell curve's distance
# drifts from 0.32 to 0.40, which moves its limit by up to 0.012. Gamma (shape 2) is a third
# as far from 2, so the same drift would move it by about 0.004; 0.008 is twice that.
RESCALED_WITHIN = 0.008
ENOUGH = 4  # of a world's five new proportions


def question() -> dict:
    return {
        "id": "strip",
        "title": "Thinner grids, and whether kinds meet as the grid thins",
        "why": (
            "Stage 3 left open how the limit leaves 2 at the strip, and suggested that kinds "
            "of the same skewness meet before it and that a skewed kind's curve is the "
            "bell-curve world's rescaled."
        ),
        "seen_before_registration": (
            "Everything in studies/shape and studies/shape-turned: the bell-curve, uniform "
            "and gamma (shape 0.354) worlds from the square to 1 by 32 (look.py sets them "
            "side by side). Every square world measured, including laplace numbers, the "
            "fair coin, gamma of shapes 2 and 8 and poisson of average 2. The twin on grids "
            "of 1/128, 1/256 and 1/512 on look streams. Not seen: any kind but those three "
            "on an oblong grid; any grid thinner than 1 by 32 except the solved worlds of "
            "studies/shape and the twin; streams 10,388 to 10,409."
        ),
    }


def predictions() -> list[dict]:
    out = [
        claim("S1", f"neither solved thin world is more than {MISS:g} errors from 2",
              measure="solved_worst", at_most=MISS,
              drawn_from="the twin read 2 at 1/128; at 1/256 it was a third of an error low"),
    ]  # fmt: skip
    for n, (letter, text) in enumerate((("n", "bell curve"), ("u", "uniform")), start=1):
        out.append(
            claim(
                f"T{n}",
                f"{text}: the limit goes on rising as the grid thins, from 1/32 "
                "through the five new proportions",
                measure=f"{letter}_steady",
                at_most=STEADY,
                drawn_from="stage 3: a rank correlation of -1 from the square to 1/32; see STEADY",
                needs={"measure": f"{letter}_new", "at_least": ENOUGH},
            )  # fmt: skip
        )
    out.append(
        claim(
            "T3",
            f"no new direction of either world reads above 2 by {CLEAR:g} errors",
            measure="thin_wrong",
            at_most=0,
            drawn_from="the hazard rule; stage 3 found it in every direction to 1/32",
        )  # fmt: skip
    )
    out.append(
        claim(
            "T4",
            "the bell-curve and uniform worlds differ by no more than "
            f"{MISS:g} combined errors at any new proportion",
            measure="together_worst",
            at_most=MISS,
            drawn_from="stage 3: 0.0002, 0.0013 and 0.0001 apart at 1/16, 1/22.6 and 1/32",
            needs={"measure": "together_pairs", "at_least": ENOUGH},
        )  # fmt: skip
    )
    for n, (letter, text) in enumerate((("n", "bell curve"), ("u", "uniform")), start=5):
        out.append(
            claim(
                f"T{n}",
                f"{text}: the fit places the thin-strip level to {PLACED} or better",
                measure=f"{letter}_level_error",
                at_most=PLACED,
                drawn_from="stage 3 placed it to 0.117 and 0.024 with proportions to 1/32; "
                "five thinner proportions should do better",
                needs={"measure": f"{letter}_new", "at_least": ENOUGH},
            )  # fmt: skip
        )
    for n, (letter, text) in enumerate((("n", "bell curve"), ("u", "uniform")), start=7):
        out.append(
            claim(
                f"T{n}",
                f"{text}: that level is within {MISS:g} of its errors of 2",
                measure=f"{letter}_level_miss",
                at_most=MISS,
                drawn_from="Martin's theorem: every kind reads 2 on a thin strip",
                needs={"measure": f"{letter}_placed", "at_least": 1},
            )  # fmt: skip
        )
    pairs = [
        ("M1", "l16", "laplace numbers read as uniform numbers do at 1/16"),
        ("M2", "l32", "laplace numbers read as uniform numbers do at 1/32"),
        ("M3", "c16", "the fair coin reads as uniform numbers do at 1/16"),
        ("M4", "c32", "the fair coin reads as uniform numbers do at 1/32"),
        ("M5", "p16", "poisson (average 2) reads as gamma (shape 8) does at 1/16"),
        ("M6", "p32", "poisson (average 2) reads as gamma (shape 8) does at 1/32"),
    ]
    for cid, wid, says in pairs:
        out.append(
            claim(
                cid,
                f"{says}, within {MISS:g} combined errors",
                measure=f"apart_{wid}",
                at_most=MISS,
                drawn_from="look.py, point 1: the bell-curve and uniform "
                "worlds, 0.015 apart on the square, have met by 1/16",
                needs={"measure": f"pair_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    for cid, wid, where in (("X1", "x283", "1/2.83"), ("X2", "x16", "1/16")):
        out.append(
            claim(
                cid,
                f"gamma (shape 2) at {where} reads within {RESCALED_WITHIN} of the "
                "rescaled bell curve",
                measure=f"off_{wid}",
                at_most=RESCALED_WITHIN,
                drawn_from="look.py, point 2; see RESCALED_WITHIN",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    return out


def fit_level(rows: list[dict]) -> dict:
    """studies/shape-turned's fit, limit = c + a * u**b, on a world's limits by proportion;
    and the same with the level held at 2, for the power."""
    u = look.turned([r["proportion"] for r in rows])
    y = np.array([r["limit"] for r in rows])
    e = np.array([r["error"] for r in rows])
    start = (2.0, float(y[np.argmax(u)] - 2.0), 1.0)
    out: dict = {"points": len(rows)}
    try:
        constants, covariance = curve_fit(
            look.level_power, u, y, p0=start, sigma=e, absolute_sigma=True, maxfev=20000
        )
    except RuntimeError as failure:
        out["fit"] = f"did not converge: {failure}"[:120]
    else:
        errors = np.sqrt(np.diag(covariance))
        chi2 = float(np.sum(((look.level_power(u, *constants) - y) / e) ** 2))
        out.update(level=float(constants[0]), level_error=float(errors[0]),
                   power=float(constants[2]), power_error=float(errors[2]),
                   chi2_per_dof=chi2 / (len(rows) - 3))  # fmt: skip

    def from_two(x, a, b):
        return look.level_power(x, 2.0, a, b)

    try:
        held, held_cov = curve_fit(
            from_two, u, y, p0=start[1:], sigma=e, absolute_sigma=True, maxfev=20000
        )
    except RuntimeError:
        return out
    out.update(held_power=float(held[1]), held_power_error=float(np.sqrt(held_cov[1, 1])),
               held_chi2_per_dof=float(
                   np.sum(((from_two(u, *held) - y) / e) ** 2) / (len(rows) - 2)))  # fmt: skip
    return out


def numbers(worlds: dict[str, dict], earlier: dict[str, list[dict]], squares: dict) -> dict:
    """The measures. `worlds`: this run's worlds by id, each with its sharp limit, error and
    whether the loop read it. `earlier`: the bell-curve ("n") and uniform ("u") worlds'
    limits from studies/shape. `squares`: sharp limits on the square, by name."""
    out: dict = {}
    solved = [worlds["s1"], worlds["s2"]]
    out["solved_worst"] = max(abs(w["limit"] - 2.0) / w["error"] for w in solved)
    wrong = 0
    for letter in "nu":
        new = [worlds[f"{letter}{k}"] for k in range(11, 16)]
        read_new = [w for w in new if w["read"]]
        out[f"{letter}_new"] = len(read_new)
        wrong += sum((w["limit"] - 2.0) / w["error"] >= CLEAR for w in read_new)
        thinnest = [r for r in earlier[letter] if r["read"] and r["proportion"] <= P32 * 1.01]
        tail = thinnest + read_new
        if len(tail) >= 3:
            out[f"{letter}_steady"] = float(
                spearmanr([w["proportion"] for w in tail], [w["limit"] for w in tail]).statistic
            )
        rows = [r for r in earlier[letter] if r["read"]] + read_new
        fit = fit_level(rows)
        out.update({f"{letter}_{k}": v for k, v in fit.items()})
        if "level_error" in fit:
            out[f"{letter}_placed"] = int(fit["level_error"] <= PLACED)
            out[f"{letter}_level_miss"] = abs(fit["level"] - 2.0) / fit["level_error"]
    out["thin_wrong"] = int(wrong)
    apart = []
    for k in range(11, 16):
        a, b = worlds[f"n{k}"], worlds[f"u{k}"]
        if a["read"] and b["read"]:
            apart.append(abs(a["limit"] - b["limit"]) / math.hypot(a["error"], b["error"]))
    out["together_pairs"] = len(apart)
    out["together_worst"] = max(apart, default=None)
    uniform = {round(1 / r["proportion"]): r for r in earlier["u"] if r["read"]}
    for wid, other in (("l16", uniform.get(16)), ("l32", uniform.get(32)),
                       ("c16", uniform.get(16)), ("c32", uniform.get(32)),
                       ("p16", worlds["g16"]), ("p32", worlds["g32"])):  # fmt: skip
        w = worlds[wid]
        ok = w["read"] and other is not None and other["read"]
        out[f"pair_{wid}"] = int(bool(ok))
        if ok:
            out[f"apart_{wid}"] = abs(w["limit"] - other["limit"]) / math.hypot(
                w["error"], other["error"]
            )
            out[f"gap_{wid}"] = w["limit"] - other["limit"]
    bell = {round(1 / r["proportion"], 2): r for r in earlier["n"] if r["read"]}
    for wid, where in (("x283", 2.83), ("x16", 16.0)):
        w = worlds[wid]
        out[f"read_{wid}"] = int(w["read"] and where in bell)
        if out[f"read_{wid}"]:
            said = look.rescaled(squares["gamma 2"], squares["bell"], bell[where]["limit"])
            out[f"said_{wid}"] = said
            out[f"off_{wid}"] = abs(w["limit"] - said)
    return out


def sharp(lab: Path, qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(lab, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def execute(path: Path, workers: int) -> None:
    worlds = {}
    for i, (wid, name, settings, proportion, design) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, name, FIRST_STREAM + i, design,
            proportion=proportion, **settings,
        )  # fmt: skip
        worlds[wid] = {"id": wid, "world": name, "settings": settings,
                       "proportion": proportion, "read": answer["read"],
                       "verdict": answer["verdict"], **sharp(LAB, wid)}  # fmt: skip
    earlier = {letter: look.shape_rows(letter) for letter in "nu"}
    squares = {
        "bell": sharp(ROOT / "studies/bell-curve/lab", "bell-curve")["limit"],
        "gamma 2": sharp(ROOT / "lab", "gamma-06")["limit"],
    }
    record = {**numbers(worlds, earlier, squares), "squares": squares,
              "detail": list(worlds.values())}  # fmt: skip
    append_records(path, [json.loads(json.dumps(record, default=float))])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
