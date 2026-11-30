"""
A registered test: what the best path collects, and the limit it implies near the solved world.

    python studies/collected/study.py register     then commit and push
    python studies/collected/study.py run
    lab verify studies/collected

**Why.** D5 (2). The look in this folder started from an exact fact: change every number in a
grid a little and the best total changes, to first order, by the sum of the changes along
the best path. So near the exponential world a kind's limit is fixed by which numbers that
world's best path collects, and what it collects is known (Martin, Sly and Zhang). Put
together (`gridpaths.firstorder`) that gives, with no simulation and no fitted constant, a
kind's limit to first order, in every direction of travel; and a bound that holds for every
kind. The look found the pieces agree with what is on the record. This tests them on grids
and kinds nothing has run.

**What is run.**

- A, the best path's numbers: exponential grids on fresh stream 10,410. Square grids of side
  250 to 4,000; grids of rows over columns 1/4 and 1/16 with the area of squares of side 500
  to 4,000. The middle half of each best path; each average taken to an endless grid by a
  straight line in side**(-2/3).
- B, eight kinds near the exponential kind that nothing has put on a grid, square, streams
  10,411 to 10,418, 200 grids at each side: gamma (shapes 0.85 and 1.2), weibull (c = 0.9
  and 1.12), the exponential kind with its small numbers pushed up or down ("eased", bend
  0.4 and -0.4), and with a ripple ("wavy", wave 0.25 and -0.25). The two wavy kinds have a
  hazard that rises and falls by turns, so the hazard rule says nothing of them.
- C, two of those kinds on oblong grids, streams 10,419 to 10,422: weibull (c = 0.9) and
  eased (bend -0.4), each at 1/4 and at 1/16.

**Predictions** (`predictions`).

- A1: the square's best-path numbers average 2. A2: their spread squared is 5/2. A3: their
  average excess over each of eleven levels is the published form's. A4: at every level from
  0.5 to 6 it is above the size-biased numbers' by at least five errors. A5, A6: on the two
  oblong shapes the excess over each of eleven levels is the published form's for that
  direction.
- B1 to B8: each kind's limit is within 0.006 of 2 plus its first-order score.
- B9, B10: the wavy kind with wave 0.25 reads below 2, and with wave -0.25 above 2, each by
  at least two errors.
- C1 to C4: each oblong limit is within 0.006 of 2 plus the kind's score times that
  direction's factor.
- D: no limit, of the twelve, is below the bound that holds for every kind by more than three
  errors.
- W: none of the six square kinds with a rising or falling hazard reads on the wrong side of 2.

B and C are the test. The scores are between 0.014 and 0.031 in size and a limit here is
good to about 0.0013, so 0.006 is a real constraint: a formula a quarter off would fail most
of them. B9 and B10 are where the score says something the hazard rule cannot. A checks the
simulator and the best-path code against a published theorem. D cannot fail if the argument
and the simulator are both sound, which is why it is worth registering.

A claim holds if its number is inside its bound and fails if it is not. A kind whose limit
the loop does not read is not tested.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import asking, firstorder
from gridpaths.limits import by_side, fixed_power_limit, records_of
from gridpaths.properties import hazard

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
look = sibling(__file__, "look")  # how the best path's numbers are gathered and averaged

PATH_STREAM = 10_410  # data/ledger.jsonl: thirteen streams, 10,410 to 10,422
SQUARE = {250: 640, 500: 320, 1000: 160, 2000: 80, 4000: 40}  # side: grids
OBLONG = {500: 240, 1000: 120, 2000: 60, 4000: 30}
SHAPES = (0.25, 1 / 16)
LEVELS = (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0)
DOUBLE = {"repeats": 200}
WORLDS = [  # id, kind, settings, proportion; streams 10,411 to 10,422 in this order
    ("b1", "gamma", {"shape": 0.85}, 1.0),
    ("b2", "gamma", {"shape": 1.2}, 1.0),
    ("b3", "weibull", {"c": 0.9}, 1.0),
    ("b4", "weibull", {"c": 1.12}, 1.0),
    ("b5", "eased_exponential", {"bend": 0.4}, 1.0),
    ("b6", "eased_exponential", {"bend": -0.4}, 1.0),
    ("b7", "wavy_exponential", {"wave": 0.25}, 1.0),
    ("b8", "wavy_exponential", {"wave": -0.25}, 1.0),
    ("c1", "weibull", {"c": 0.9}, 0.25),
    ("c2", "weibull", {"c": 0.9}, 1 / 16),
    ("c3", "eased_exponential", {"bend": -0.4}, 0.25),
    ("c4", "eased_exponential", {"bend": -0.4}, 1 / 16),
]

# the bounds, each with the rule it was set by
MISS = 3.0  # with honest errors, three errors out 1 time in 370
# Eleven levels at once: with honest errors the worst of eleven is past 3.5 about 1 time in
# 200. The look's levels were each within about one error (square) and 1.7 (oblong).
FORM_WORST = 3.5
# The look: the best path's excess was above the size-biased numbers' by 13 to 40 errors at
# levels 0.5 to 6. Five is a floor far under that and far over chance.
EXCEEDS = 5.0
# The look: four measured kinds whose score is under 0.04 in size agreed with it within
# 0.003. A limit from 200 grids a side is good to about 0.0013. 0.006 is 0.003 and a little
# over two of those.
ON_SCORE = 0.006
CLEAR = 2.0


def question() -> dict:
    return {
        "id": "collected",
        "title": "What the best path collects, and the limit it implies near the solved world",
        "why": (
            "To first order a world's limit near the exponential world is fixed by which "
            "numbers that world's best path collects, and those are known. The look found "
            "the limit this implies matches kinds already measured."
        ),
        "seen_before_registration": (
            "The look (look streams 7001 to 7003; square grids of side 250 to 2,000, oblong "
            "ones of side 500 to 2,000): the square's best-path numbers average 1.9995 ± "
            "0.0014, spread squared 2.51, excess over ten levels within about one error of "
            "the three-part form, which I had guessed from the first two before learning it "
            "is a theorem of Martin, Sly and Zhang; the oblong shapes within 1.7 errors of "
            "their form for other directions (and not of my own first guess for them). "
            "Every kind measured so far beside its score: agreement within 0.003 for gamma "
            "(shapes 0.71, 1.41), weibull (c = 0.8) and lognormal; too small in size "
            "further out; wrong for coarse whole-number kinds. Stage 3's three worlds "
            "beside the direction factor: within 0.06 to 0.09 of it at 1/16, on either "
            "side. The bound beside all 50 square worlds on record: none below it by more "
            "than a third of an error. The agent's report on the literature; I have not "
            "read the papers. Not seen: stream 10,410, or any best path on a grid of side "
            "4,000; any of the eight kinds on a grid (the eased and wavy kinds did not "
            "exist); streams 10,411 to 10,422."
        ),
    }


def predictions() -> list[dict]:
    out = [
        claim("A1", f"the square's best-path numbers average within {MISS:g} errors of 2",
              measure="a_mean_miss", at_most=MISS,
              drawn_from="it must be 2; the look gave 1.9995 ± 0.0014"),
        claim("A2", f"their spread squared is within {MISS:g} errors of 5/2",
              measure="a_spread_miss", at_most=MISS,
              drawn_from="the published form; the look gave 2.51"),
        claim("A3", "their average excess over each of eleven levels is within "
              f"{FORM_WORST} errors of the published form's", measure="a_form_worst",
              at_most=FORM_WORST, drawn_from="Martin, Sly and Zhang; the look: ten levels, "
              "each within about one error; see FORM_WORST"),
        claim("A4", "at every level from 0.5 to 6 their excess is above the size-biased "
              f"numbers' by at least {EXCEEDS:g} errors", measure="a_exceeds_least",
              at_least=EXCEEDS, drawn_from="the look: 13 to 40 errors; see EXCEEDS"),
    ]  # fmt: skip
    for n, shape in enumerate(SHAPES, start=5):
        out.append(
            claim(
                f"A{n}",
                f"on grids of rows over columns 1/{1 / shape:g} the excess over "
                f"each of eleven levels is within {FORM_WORST} errors of the published "
                "form's for that direction",
                measure=f"a_form_worst_{1 / shape:g}",
                at_most=FORM_WORST,
                drawn_from="the look: five levels, each within 1.7 errors",
            )  # fmt: skip
        )
    for n, (wid, name, settings, shape) in enumerate(WORLDS, start=1):
        text = ", ".join(f"{k} = {v:g}" for k, v in settings.items())
        said = firstorder.score(name, shape, **settings)
        where = "" if shape == 1.0 else f" at 1/{1 / shape:g}"
        cid = f"B{n}" if shape == 1.0 else f"C{n - 8}"
        out.append(
            claim(
                cid,
                f"{name} ({text}){where} reads within {ON_SCORE} of 2 {said:+.4f}, "
                "its first-order score there",
                measure=f"off_{wid}",
                at_most=ON_SCORE,
                drawn_from="gridpaths.firstorder.score; see ON_SCORE",
                needs={"measure": f"read_{wid}", "at_least": 1},
            )  # fmt: skip
        )
    out.append(
        claim(
            "B9",
            f"the wavy kind with wave 0.25 reads below 2 by at least {CLEAR:g} errors",
            measure="z_b7",
            at_most=-CLEAR,
            drawn_from="its score is -0.031; the hazard rule says nothing of it",
            needs={"measure": "read_b7", "at_least": 1},
        )  # fmt: skip
    )
    out.append(
        claim(
            "B10",
            f"the wavy kind with wave -0.25 reads above 2 by at least {CLEAR:g} errors",
            measure="z_b8",
            at_least=CLEAR,
            drawn_from="its score is +0.031; the hazard rule says nothing of it",
            needs={"measure": "read_b8", "at_least": 1},
        )  # fmt: skip
    )
    out.append(
        claim(
            "D",
            f"no limit is below the bound that holds for every kind by more than {MISS:g} errors",
            measure="under_bound_worst",
            at_most=MISS,
            drawn_from="it cannot be, if the argument and the simulator are sound; the "
            "look: 50 worlds, none more than a third of an error under",
        )  # fmt: skip
    )
    out.append(
        claim(
            "W",
            "none of the six square kinds with a rising or falling hazard reads on "
            f"the wrong side of 2 by {CLEAR:g} errors or more",
            measure="wrong_side",
            at_most=0,
            drawn_from="the hazard rule, which has held in 36 kinds",
        )  # fmt: skip
    )
    return out


def path_numbers() -> dict:
    """Part A: the measures of what the best path collects, each taken to an endless grid."""
    out: dict = {}
    for shape, design in ((1.0, SQUARE), *((s, OBLONG) for s in SHAPES)):
        samples = {side: look.paths(side, grids, PATH_STREAM, shape)
                   for side, grids in design.items()}  # fmt: skip

        def endless(f, samples=samples) -> tuple[float, float]:
            return look.to_endless({s: look.average(samples[s], f) for s in samples})

        levels, form = [], []
        for level in LEVELS:
            value, error = endless(lambda t, c=level: np.maximum(t - c, 0.0))
            said = float(firstorder.on_path_excess(level, shape))
            levels.append({"level": level, "excess": value, "error": error, "form": said})
            form.append(abs(value - said) / error)
        tag = "" if shape == 1.0 else f"_{1 / shape:g}"
        out[f"a_form_worst{tag}"] = max(form)
        out[f"a_levels{tag}"] = levels
        if shape != 1.0:
            continue
        mean = endless(lambda t: t)
        spread = endless(lambda t: (t - 2.0) ** 2)  # about the average it must have
        out.update(
            a_mean=mean[0], a_mean_error=mean[1], a_mean_miss=abs(mean[0] - 2.0) / mean[1],
            a_spread=spread[0], a_spread_error=spread[1],
            a_spread_miss=abs(spread[0] - 2.5) / spread[1],
        )  # fmt: skip
        out["a_exceeds_least"] = min(
            (lv["excess"] - float(firstorder.size_biased_excess(lv["level"]))) / lv["error"]
            for lv in levels
            if 0.5 <= lv["level"] <= 6.0
        )
        # each square kind scored from these paths, with no form assumed for them
        for wid, name, settings, where in WORLDS:
            if where == 1.0:
                on_path = endless(firstorder.quantile(name, **settings))
                biased = firstorder._average(name, settings, "two")
                out[f"path_score_{wid}"] = 2.0 * (on_path[0] - biased)
                out[f"path_score_error_{wid}"] = 2.0 * on_path[1]
    return out


def world_numbers(worlds: list[dict]) -> dict:
    out: dict = {}
    wrong, under = 0, []
    for w in worlds:
        wid = w["id"]
        out[f"read_{wid}"] = int(w["read"])
        out[f"limit_{wid}"] = w["limit"]
        out[f"score_{wid}"] = w["score"]
        z = (w["limit"] - 2.0) / w["error"]
        out[f"z_{wid}"] = z
        out[f"off_{wid}"] = abs(w["limit"] - 2.0 - w["score"])
        if w["proportion"] == 1.0:
            under.append((w["bound"] - w["limit"]) / w["error"])
            direction = hazard(w["world"], **w["settings"])
            if w["read"] and direction in ("rising", "falling"):
                wrong += (z >= CLEAR) if direction == "rising" else (z <= -CLEAR)
    out["wrong_side"] = int(wrong)
    out["under_bound_worst"] = max(under)
    return out


def execute(path: Path, workers: int) -> None:
    saved = HERE / "paths.json"  # part A is kept, so that a resumed run does not repeat it
    if not saved.exists():
        saved.write_text(json.dumps(path_numbers(), indent=1))
    record = json.loads(saved.read_text())
    worlds = []
    for i, (wid, name, settings, shape) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, name, PATH_STREAM + 1 + i, DOUBLE,
            proportion=shape, **settings,
        )  # fmt: skip
        fit = fixed_power_limit(by_side(records_of(LAB, wid)))
        worlds.append({"id": wid, "world": name, "settings": settings, "proportion": shape,
                       "read": answer["read"], "verdict": answer["verdict"],
                       "limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"],
                       "dof": fit["dof"], "score": firstorder.score(name, shape, **settings),
                       "bound": firstorder.lower_bound(name, **settings)})  # fmt: skip
    record.update(world_numbers(worlds))
    record["detail"] = worlds
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
