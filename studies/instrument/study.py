"""
A registered test: the instrument on the solved worlds (stage 0 of docs/plan.md).

    python studies/instrument/study.py register     then commit
    python studies/instrument/study.py run
    lab verify studies/instrument

**Why.** The later stages read the limit of the reading in worlds nobody has solved, and then
ask how that limit depends on a property of the world. Before either step is trusted it is
put where the answer is known. The look in this folder sized the test on the exponential
world's exact twin and saw two geometric worlds on real grids; this puts the whole instrument
on the record, on grids and streams nothing has read.

**What is run.** Ten solved worlds on fresh streams 10,001 to 10,010 (`lab seeds claim`):
exponential numbers, and geometric numbers with q = 0.1, 0.2, ..., 0.9. In each, the loop is
asked how the reading of a square grid depends on its side, with the design the look fixed
(100 grids at each of eight sides from 100 to 1,200 for the fit; a pool of four larger sides
up to 4,800 to hold out from; nine laws on offer). Then two tables are put to the loop: the
limits read in the geometric worlds against q, and the same table with a trend of 0.1 per unit
of q planted in it.

**What is read.** `look.numbers`: how many worlds got the right law (a limit approached as a
power of the side), a wrong law, or no answer; how far each limit read is from 2, in its own
stated errors and outright; the average limit and the average power; what the loop says of the
family; and what it says of the planted trend.

**Predictions** (`predictions`). Three families.

- A, one world's limit: no wrong law anywhere; a limit read in at least seven worlds of ten;
  every limit read within 3.5 of its own errors of 2 and within 0.03 outright; their average
  within 0.007 of 2; the average power within 0.075 of -2/3.
- B, a law across worlds: the loop finds "constant" for the geometric family, names no other
  law, and the constant is within 0.007 of 2.
- C, the control, where "constant" must not hold: with the trend planted, the loop does not
  find "constant", and the slope it fits is between 0.07 and 0.13.

The one most likely to fail is B or the worst-miss claim of A: the design was sized on the
exponential world, and the geometric worlds at the ends of the range (q = 0.1, where nine
cells in ten hold 0, and q = 0.9) may approach their limit less cleanly.

A claim holds if its number is inside its bound and fails if it is not. A claim is not tested
where too few cases stand behind it (`needs`).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

from pathlib import Path

from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # the measures are the look's

LAB = HERE / "lab"  # the loop's ledger, records and reports for this run
FIRST_STREAM = 10_001  # data/ledger.jsonl: ten streams, 10,001 to 10,010, claimed for this

# the bounds, each with the rule it was set by
WORLDS = 1 + len(look.GEOMETRIC_Q)  # 10
# On the twin the loop read the limit in 95 of 100 askings. Seven of ten is the count that a
# rate of 85% (ten points under the twin's, since nine of these worlds are not the twin's)
# misses 1 time in 20; under five the instrument would be answering less than half the time.
RIGHT_AT_LEAST = 7
# With honest errors the chance that any of ten limits is 3.5 errors out is 1 in 200. The
# twin's worst of 95 was 2.76.
WORST_MISS = 3.5
# The twin's worst of 95 was 0.019. 0.03 is about a tenth of the gap the first rough look saw
# between the uniform world and the solved ones (0.27): an error that large would blur that.
WORST_OFF = 0.03
# The error of an average of nine limits is about 0.0022 (each about 0.0066 on the twin).
# 0.007 is three of those, and is about one limit's own error: an average further out than
# that would mean the limits share a bias their stated errors do not show.
MEAN_WITHIN = 0.007
# The power is -2/3 in the solved worlds (Johansson 2000). On the twin the fitted powers
# averaged -0.673 and spread about 0.07 from one asking to the next, so an average of nine is
# good to about 0.023; 0.075 is three of those.
POWER, POWER_WITHIN = -2 / 3, 0.075
# The slope fitted to nine limits with errors of about 0.0066 over q = 0.1 to 0.9 is good to
# about 0.009. The planted slope is 0.1; 0.03 either side is three of those.
SLOPE_WITHIN = 0.03
ENOUGH_LIMITS = 5  # an average or a worst case of fewer limits than this says little


def question() -> dict:
    return {
        "id": "instrument",
        "title": "Does the loop read the solved worlds right?",
        "why": (
            "Two worlds have a known shape: the reading of a square grid settles to exactly 2 "
            "for exponential numbers and for geometric numbers of every q. The instrument "
            "that will be used on unsolved worlds is put to them first."
        ),
        "seen_before_registration": (
            "Look streams only (1 to 10,000). One asking of the exponential world on real "
            "grids (stream 11): found, the right law, limit 2.010 ± 0.008. The same question "
            "put 100 times to the exponential world's exact twin: the right law 95 times, a "
            "wrong law never, no answer 5 times; limits averaging 1.9992 with stated errors "
            "averaging 0.0066; 4 of 95 more than two errors from 2, the worst 2.76 errors and "
            "0.019 outright; powers averaging -0.673. Two geometric worlds on real grids at "
            "the full design (q = 0.1 and 0.9, streams 3010 and 3090): both found, the right "
            "law, limits 2.009 ± 0.010 and 1.998 ± 0.007. "
            "The whole pipeline once on tiny grids (sides 10 to 220), which showed only that "
            "the code runs. Streams 10,001 to 10,010 have not been read by anything."
        ),
    }


def predictions() -> list[dict]:
    limits = {"measure": "right", "at_least": ENOUGH_LIMITS}
    family = {"measure": "family_rows", "at_least": look.FAMILY_NEEDS}
    planted = {"measure": "planted_rows", "at_least": look.FAMILY_NEEDS}
    return [
        claim(
            "A1",
            "in no world does the loop find a law other than a limit approached as a power",
            measure="wrong",
            at_most=0,
            drawn_from="the twin: 0 of 100 askings; one wrong law here would be one too many",
        ),
        claim(
            "A2",
            f"the loop reads the limit in at least {RIGHT_AT_LEAST} of the {WORLDS} worlds",
            measure="right",
            at_least=RIGHT_AT_LEAST,
            drawn_from="the twin: 95 of 100; see RIGHT_AT_LEAST",
        ),
        claim(
            "A3",
            f"every limit read is within {WORST_MISS} of its own stated errors of 2",
            measure="worst_miss",
            at_most=WORST_MISS,
            drawn_from="the twin's worst of 95 was 2.76; see WORST_MISS",
            needs=limits,
        ),
        claim(
            "A4",
            f"every limit read is within {WORST_OFF} of 2 outright",
            measure="worst_off",
            at_most=WORST_OFF,
            drawn_from="the twin's worst of 95 was 0.019; see WORST_OFF",
            needs=limits,
        ),
        claim(
            "A5",
            f"the limits read average within {MEAN_WITHIN} of 2",
            measure="mean_limit",
            at_least=look.TRUE_LIMIT - MEAN_WITHIN,
            at_most=look.TRUE_LIMIT + MEAN_WITHIN,
            drawn_from="the twin: 1.9992 over 95; see MEAN_WITHIN",
            needs=limits,
        ),
        claim(
            "A6",
            f"the fitted powers average within {POWER_WITHIN} of -2/3",
            measure="mean_exponent",
            at_least=POWER - POWER_WITHIN,
            at_most=POWER + POWER_WITHIN,
            drawn_from="the twin: -0.673 over 95; see POWER_WITHIN",
            needs=limits,
        ),
        claim(
            "B1",
            "asked how the limit depends on q across the geometric worlds, the loop finds "
            "'constant'",
            measure="family_constant_found",
            equals=1,
            drawn_from="every geometric world's limit is 2; the tiny run found 'constant' "
            "from limits far rougher than these",
            needs=family,
        ),
        claim(
            "B2",
            "and it finds no other law for the family",
            measure="family_wrong",
            equals=0,
            drawn_from="every geometric world's limit is 2",
            needs=family,
        ),
        claim(
            "B3",
            f"the family's constant is within {MEAN_WITHIN} of 2",
            measure="family_constant",
            at_least=look.TRUE_LIMIT - MEAN_WITHIN,
            at_most=look.TRUE_LIMIT + MEAN_WITHIN,
            drawn_from="see MEAN_WITHIN: the constant is a weighted average of the limits",
            needs=family,
        ),
        claim(
            "C1",
            f"the control: with a trend of {look.PLANTED_SLOPE} per unit of q planted in the "
            "family's table, the loop does not find 'constant'",
            measure="planted_constant_found",
            equals=0,
            drawn_from="the planted trend is about eleven times the slope's error; see "
            "look.PLANTED_SLOPE",
            needs=planted,
        ),
        claim(
            "C2",
            f"and the slope it fits is within {SLOPE_WITHIN} of the {look.PLANTED_SLOPE} planted",
            measure="planted_slope",
            at_least=look.PLANTED_SLOPE - SLOPE_WITHIN,
            at_most=look.PLANTED_SLOPE + SLOPE_WITHIN,
            drawn_from="see SLOPE_WITHIN",
            needs=planted,
        ),
    ]


def execute(path: Path, workers: int) -> None:
    """Ask the ten worlds' questions, then the two tables, and write what was measured as one
    record. Every asking carries on from the loop's own ledger, so a run that stopped part-way
    repeats nothing when it is resumed."""
    spec = look.design()
    worlds = [look.grid_world(LAB, "exponential", "exponential", FIRST_STREAM, spec)]
    for i, q in enumerate(look.GEOMETRIC_Q):
        qid = f"geometric-{round(100 * q):02d}"
        worlds.append(look.grid_world(LAB, qid, "geometric", FIRST_STREAM + 1 + i, spec, q=q))
    rows = look.family_rows(worlds, "q")
    family = look.family_question(LAB, "geometric-family", "q", rows)
    planted = look.family_question(LAB, "geometric-family-planted", "q", look.plant(rows))
    record = {
        **look.numbers(worlds, family, planted),
        "detail": {"worlds": worlds, "family": family, "planted": planted},
    }
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    """The verdict, from the run's record and the registered claims alone."""
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
