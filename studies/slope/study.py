"""
A registered test: does a world's own best path give the slope of its limit, away from the
solved world?

    python studies/slope/study.py register     then commit and push
    python studies/slope/study.py run
    lab verify studies/slope

**Why.** D6 (a). Stage 4's formula rests on an argument (change the numbers a little and the
best total changes by the change along the best path) that passed its test at the
exponential world, where what the best path collects is a theorem. Elsewhere nothing vouches
for it. The look in this folder put it to the gamma family: the argument predicts the slope
of the limit against the shape from what each world's own best path collects, and stage 1
measured that slope. At shapes 0.5, 2 and 8 the two agreed within about one error, and the
same prediction made with the exponential world's best-path numbers missed by 6 to 12.

**What is run.** Three shapes nothing has measured: 0.6, 3.4 and 19.

- Paths: square gamma grids of side 250 to 4,000 (640 to 40 grids) at each shape, streams
  10,423 to 10,425. The numbers on the middle half of each best path. From them, taken to an
  endless grid by a straight line in side**(-2/3): the predicted slope (twice the average of
  k dX_k(E)/dk over the path's numbers, per unit of log shape) and the identity (twice the
  average levelled number, which must be the limit).
- Limits: nine gamma worlds, at each shape and a factor sqrt(2) either side of it, streams
  10,426 to 10,434, 200 grids at each side, each asked through the loop and read with the
  power fixed. The measured slope is the difference of the two neighbours over log 2.

**Predictions** (`predictions`), at each shape.

- S: the predicted slope is within three errors of the measured one. The error is the two
  slopes' errors and an allowance for the bend of the curve (BEND), together.
- N, the control, which must NOT hold: the slope predicted from the exponential world's
  best-path numbers (Martin, Sly and Zhang's mixture), with nothing else changed, is at
  least three errors from the measured one. If it were not, the test could not tell a
  world's own path from the solved world's.
- I: twice the average levelled number on the path is within three errors of the world's
  limit at that shape. A check of the path measurement, not of the argument.

S is the test, and the claim most likely to fail: nothing proves the argument at these
shapes, and its prediction contains nothing fitted. A claim needs the limits it uses to have
been read by the loop.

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
look = sibling(__file__, "look")  # the path measures and the controls

PATH_STREAM = 10_423  # data/ledger.jsonl: twelve streams, 10,423 to 10,434
WORLD_STREAM = 10_426
SHAPES = (0.6, 3.4, 19.0)
SQUARE = {250: 640, 500: 320, 1000: 160, 2000: 80, 4000: 40}  # side: grids
DOUBLE = {"repeats": 200}
SPAN = math.log(2.0)  # the two neighbours are a factor sqrt(2) either side of the shape
LEVELS = (1.0, 2.0, 4.0, 6.0)  # recorded, not claimed

# the bounds, each with the rule it was set by
MISS = 3.0  # with honest errors, three errors out 1 time in 370
# A difference over a factor of 2 is not the slope at the middle: the curve bends. Stage 1's
# limits through weighted polynomials in log shape of degree 4 and 5 (chi-square 1.01 and
# 0.91 per degree of freedom) put the loss at 0.0007 and 0.0013 at shape 0.6, 0.0002 and
# 0.0000 at 3.4, 0.0004 and 0.0001 at 19. The largest at any shape from 0.42 to 19 was
# 0.0017. That is the allowance, added to the errors in quadrature.
BEND = 0.0017


def worlds() -> list[tuple[str, float, int]]:
    """(id, shape, stream) of the nine worlds, in the order their streams are given out."""
    out = []
    for n, shape in enumerate(SHAPES, start=1):
        for tag, factor in (("lo", 1 / math.sqrt(2.0)), ("at", 1.0), ("hi", math.sqrt(2.0))):
            out.append((f"{tag}{n}", shape * factor, WORLD_STREAM + len(out)))
    return out


def question() -> dict:
    return {
        "id": "slope",
        "title": "Does a world's own best path give the slope of its limit, away from the "
        "solved world?",
        "why": (
            "Stage 4's argument passed its test at the exponential world. If it holds "
            "elsewhere, the slope of the gamma family's limit against the shape follows from "
            "what each world's own best path collects, with nothing fitted."
        ),
        "seen_before_registration": (
            "The look (look streams 7201 to 7204; square grids of side 250 to 2,000) at "
            "shapes 1, 0.5, 2 and 8: predicted slopes -0.0832 ± 0.0014, -0.0781 ± 0.0017, "
            "-0.0771 ± 0.0009, -0.0510 ± 0.0005, against stage 1's measured -0.0840, -0.0775, "
            "-0.0784, -0.0505 (smooth curve) or -0.0881, -0.0738, -0.0762, -0.0524 (the two "
            "neighbours); the control -0.0833, -0.0369, -0.0955, -0.0713. The identity within "
            "1.4 errors at three shapes and 2.3 errors low at shape 0.5. Stage 1's fifteen "
            "limits and the smooth curves through them, whose slopes at the three shapes "
            "here are about -0.081, -0.068 and -0.036, and the bend allowance from them. The "
            "control's values at the three shapes (-0.0528, -0.0901, -0.0514) and the "
            "size-biased ones (+0.0508, -0.0470, -0.0350), worked out without a grid. Not "
            "seen: any grid of shape 0.6, 3.4 or 19 or of their neighbours (0.424, 0.849, "
            "2.40, 4.81, 13.4, 26.9); any best path on a grid of side 4,000 outside stage 4; "
            "streams 10,423 to 10,434."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for n, shape in enumerate(SHAPES, start=1):
        neighbours = {"measure": f"slope_read_{n}", "at_least": 1}
        out.append(
            claim(
                f"S{n}",
                f"at shape {shape:g} the slope predicted from the world's own best path is "
                f"within {MISS:g} errors of the slope measured from its neighbours' limits",
                measure=f"slope_miss_{n}",
                at_most=MISS,
                drawn_from="the first-order argument; the look: within 1.0 error at three "
                "shapes; errors include BEND",
                needs=neighbours,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"N{n}",
                f"control, which must not hold: at shape {shape:g} the slope predicted "
                f"from the exponential world's best-path numbers is at least {MISS:g} "
                "errors from the measured slope",
                measure=f"control_miss_{n}",
                at_least=MISS,
                drawn_from="the look: the control missed by 6 to 12 errors at three shapes; "
                "here it differs from the smooth curves' slope by 0.015 to 0.028",
                needs=neighbours,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"I{n}",
                f"at shape {shape:g} twice the average levelled number on the best path "
                f"is within {MISS:g} errors of the world's limit",
                measure=f"identity_miss_{n}",
                at_most=MISS,
                drawn_from="an identity; the look: within 1.4 errors at three shapes, 2.3 at "
                "the fourth",
                needs={"measure": f"read_at{n}", "at_least": 1},
            )  # fmt: skip
        )
    return out


def path_numbers() -> dict:
    """For each shape, from fresh best paths: the predicted slope, the identity, and what the
    path collects, each taken to an endless grid."""
    out: dict = {}
    for n, shape in enumerate(SHAPES, start=1):
        samples = {s: look.paths(shape, s, g, PATH_STREAM + n - 1) for s, g in SQUARE.items()}
        hazards = {s: [look.hazard_of(shape, w) for w in samples[s]] for s in SQUARE}

        def endless(f, on) -> tuple[float, float]:
            return look.to_endless({s: look.average(on[s], f) for s in SQUARE})

        predicted = endless(lambda e, k=shape: 2.0 * look.moved(k, e), hazards)
        identity = endless(lambda w, k=shape: 2.0 * (w - k) / math.sqrt(k), samples)
        mean_e = endless(lambda e: e, hazards)
        out.update(
            {
                f"predicted_{n}": predicted[0],
                f"predicted_error_{n}": predicted[1],
                f"identity_{n}": identity[0],
                f"identity_error_{n}": identity[1],
                f"control_{n}": look.over(shape, look.on_path_density),
                f"size_biased_{n}": look.over(shape, look.size_biased_density),
                f"mean_hazard_{n}": mean_e[0],
                f"mean_hazard_error_{n}": mean_e[1],
                f"excess_{n}": [
                    [c, *endless(lambda e, c=c: np.maximum(e - c, 0.0), hazards)] for c in LEVELS
                ],
                f"by_side_{n}": {
                    str(s): look.average(hazards[s], lambda e, k=shape: 2.0 * look.moved(k, e))
                    for s in SQUARE
                },
            }
        )
    return out


def world_numbers(found: dict, paths: dict) -> dict:
    out: dict = {}
    for wid, w in found.items():
        out[f"read_{wid}"] = int(w["read"])
    for n in range(1, len(SHAPES) + 1):
        lo, at, hi = found[f"lo{n}"], found[f"at{n}"], found[f"hi{n}"]
        measured = (hi["limit"] - lo["limit"]) / SPAN
        error = math.hypot(hi["error"], lo["error"]) / SPAN
        predicted, perr = paths[f"predicted_{n}"], paths[f"predicted_error_{n}"]
        out[f"slope_read_{n}"] = int(lo["read"] and hi["read"])
        out[f"measured_{n}"] = measured
        out[f"measured_error_{n}"] = error
        out[f"slope_miss_{n}"] = abs(predicted - measured) / math.sqrt(perr**2 + error**2 + BEND**2)
        out[f"control_miss_{n}"] = abs(paths[f"control_{n}"] - measured) / math.hypot(error, BEND)
        out[f"identity_miss_{n}"] = abs(paths[f"identity_{n}"] - at["limit"]) / math.hypot(
            paths[f"identity_error_{n}"], at["error"]
        )
    return out


def execute(path: Path, workers: int) -> None:
    saved = HERE / "paths.json"  # the paths are kept, so that a resumed run does not repeat them
    if not saved.exists():
        saved.write_text(json.dumps(path_numbers(), indent=1))
    paths = json.loads(saved.read_text())
    found = {}
    for wid, shape, stream in worlds():
        answer = asking.world_limit(
            LAB / "questions", LAB, wid, "gamma", stream, DOUBLE, shape=shape
        )
        fit = fixed_power_limit(by_side(records_of(LAB, wid)))
        found[wid] = {"id": wid, "shape": shape, "read": answer["read"],
                      "verdict": answer["verdict"], "limit": fit["limit"], "error": fit["error"],
                      "chi2": fit["chi2"], "dof": fit["dof"]}  # fmt: skip
    record = dict(paths)
    record.update(world_numbers(found, paths))
    record["detail"] = list(found.values())
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
