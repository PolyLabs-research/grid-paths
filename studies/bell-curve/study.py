"""
A registered test: does the gamma family's law reach the bell-curve world?

    python studies/bell-curve/study.py register     then commit
    python studies/bell-curve/study.py run
    lab verify studies/bell-curve

**Why.** The loop found a law for how the limit of the reading depends on the shape of gamma
numbers (questions/gamma.py, docs/stage-1.md): a level approached as a power of the shape,
1.684 ± 0.024 + 0.309 * shape ** -0.284, from worlds of shape 0.35 to 32. Gamma numbers become
bell-curve numbers as the shape grows, so the law's level is its statement about the
bell-curve world, far outside the range it was fitted on. That is the boldest thing the law
says, and it can be tested on a world the law never saw.

**What is run.** The bell-curve world's size question, on fresh stream 10,026, by the
instrument stage 0 checked (`gridpaths.asking.world_limit`, design unchanged).

**What is read.** The limit, where the loop's verdict lets it be read.

**Predictions** (`predictions`).

- P1, the law's: the bell-curve world's limit lies inside the 95% interval of the law's level,
  widened by the error of one world's limit.
- P2, the trend's, much weaker: the limit is below the limit of the last gamma world (shape
  32), as it must be if the fall continues at all.

P1 is the one likely to fail, and the look in this folder expects it to: a rough glimpse of
the bell-curve world, taken before the family was asked, put its limit near 1.747, which is
2.6 of the level's errors above the level. If P1 fails and P2 holds, the law describes the
family over the shapes measured and extrapolates within reach of them (it predicted shapes 16
to 32 from shapes up to 8), but its level is not where the family ends.

A claim holds if its number is inside its bound and fails if it is not. Neither is tested
unless the loop reads the limit (`needs`).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import math
from pathlib import Path

from research_loop import Study, append_records, claim, judge, main

from gridpaths import asking

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
STREAM = 10_026  # data/ledger.jsonl: one stream claimed for this

# The law, as the loop reported it refitted to every shape it measured (lab/gamma.json, and
# lab/reports/gamma-family-266.md): its level and the level's standard error.
LEVEL, LEVEL_ERROR = 1.6844544189491304, 0.024330834971464863
# The error of one world's limit at this design: about 0.007 in stage 0 (0.006 to 0.009).
LIMIT_ERROR = 0.007
# P1's bound: the level's 95% interval (1.96 errors), with the limit's own error added in
# quadrature, since the limit read is itself a measurement.
WITHIN = 1.96 * math.hypot(LEVEL_ERROR, LIMIT_ERROR)
# P2's bound: the limit read at shape 32 (1.8026 ± 0.0045) less two of its errors.
BELOW = 1.8026 - 2 * 0.0045


def question() -> dict:
    return {
        "id": "bell-curve",
        "title": "Does the gamma family's law reach the bell-curve world?",
        "why": (
            "The law the loop found for the gamma family levels off at 1.684 ± 0.024 as the "
            "shape grows. Gamma numbers become bell-curve numbers there, so that level is "
            "the law's prediction for a world it never saw."
        ),
        "seen_before_registration": (
            "The gamma family's fifteen worlds and the loop's law for them (streams 10,011 "
            "to 10,025). A rough glimpse of the bell-curve world on look stream 5, taken "
            "before the family was asked: 40 grids at each of two sides, the power of the "
            "approach assumed, limit about 1.747 ± 0.004 (look.py). So P1 is registered "
            "expecting it to fail. Stream 10,026 has not been read by anything, and the "
            "bell-curve world has not been put to the loop."
        ),
    }


def predictions() -> list[dict]:
    read = {"measure": "read", "at_least": 1}
    return [
        claim(
            "P1",
            f"the bell-curve world's limit is within {WITHIN:.3f} of the law's level, {LEVEL:.3f}",
            measure="limit",
            at_least=LEVEL - WITHIN,
            at_most=LEVEL + WITHIN,
            drawn_from="the law's level and its error, from the loop's report; see WITHIN. "
            "The rough glimpse gave 1.747, outside this bound",
            needs=read,
        ),
        claim(
            "P2",
            f"the bell-curve world's limit is below {BELOW:.4f}: the fall continues past shape 32",
            measure="limit",
            at_most=BELOW,
            drawn_from="the limit read at shape 32, less two of its errors; the rough "
            "glimpse gave 1.747",
            needs=read,
        ),
    ]


def execute(path: Path, workers: int) -> None:
    world = asking.world_limit(LAB / "questions", LAB, "bell-curve", "normal", STREAM)
    record = {"read": int(world["read"]), "limit": world.get("limit") if world["read"] else None}
    append_records(path, [{**record, "detail": world}])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
