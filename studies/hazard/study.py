"""
A registered test: does the direction of a kind's hazard say which side of 2 its world reads?

    python studies/hazard/study.py register     then commit and push
    python studies/hazard/study.py run
    lab verify studies/hazard

**Why.** The look in this folder found that none of three plain properties of a kind of
number decides its world's limit, and that what the worlds reading exactly 2 have in common
is having no memory (a level hazard). Among the worlds measured so far, those with a rising
hazard read below 2 and those with a falling hazard read above it. But fifteen of those
sixteen worlds are one family. This puts the pattern to kinds that nothing here has
simulated.

**What is run.** Nine worlds on fresh streams 10,027 to 10,035, each asked for its limit by
the instrument stage 0 checked (`gridpaths.asking.world_limit`, design unchanged).

    falling hazard   weibull c = 0.8; a mixture of two exponentials (averages 1 and 4, equal
                     chances); lomax alpha = 8 (a tail thinning as a power); negative
                     binomial r = 0.5
    rising hazard    weibull c = 1.5; weibull c = 3; negative binomial r = 3; poisson
                     (average 2)
    level hazard     negative binomial r = 1, which is a geometric kind (q = 0.35): the
                     control, where the limit is known to be exactly 2

Five are continuous kinds unlike gamma numbers in form, three are whole-number kinds, and
the two families with a knob (weibull, negative binomial) are taken on both sides of their
memoryless member. The falling kinds were chosen with a skewness of 3.1 or less, since the
most skewed gamma world tried (skewness 4) could not be read.

**What is read.** For each world, how far its limit is from 2 in units of its own stated
error (`z`), where the loop's verdict lets the limit be read.

**Predictions** (`predictions`).

- F1 to F4: each falling kind reads above 2 by at least two errors.
- R1 to R4: each rising kind reads below 2 by at least two errors.
- L1, the control: the kind without memory is within three errors of 2.
- W: no kind with a falling or rising hazard is on the wrong side of 2 by two errors or more.

W is the claim that would refute the pattern. F and R ask for more: that the departure from 2
is large enough to see. The ones most likely to fail are the whole-number kinds F4 and R3,
because geometric numbers show that a very lopsided whole-number kind can read exactly 2, so
their departures may be small; and F3, whose power-law tail may leave the loop unable to read
a limit at all.

A claim holds if its number is inside its bound and fails if it is not. A world whose limit
the loop does not read is not tested (`needs`).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

from pathlib import Path

from research_loop import Study, append_records, claim, judge, main

from gridpaths import asking
from gridpaths.properties import hazard

HERE = Path(__file__).resolve().parent
LAB = HERE / "lab"
FIRST_STREAM = 10_027  # data/ledger.jsonl: nine streams, 10,027 to 10,035, claimed for this

# id, kind, settings; in the order their streams are given out
WORLDS = [
    ("F1", "weibull", {"c": 0.8}),
    ("F2", "mixed_exponential", {"p": 0.5, "ratio": 4.0}),
    ("F3", "lomax", {"alpha": 8.0}),
    ("F4", "negative_binomial", {"r": 0.5, "q": 0.5}),
    ("R1", "weibull", {"c": 1.5}),
    ("R2", "weibull", {"c": 3.0}),
    ("R3", "negative_binomial", {"r": 3.0, "q": 0.5}),
    ("R4", "poisson", {"mean": 2.0}),
    ("L1", "negative_binomial", {"r": 1.0, "q": 0.35}),
]

# A limit within two of its own errors of 2 cannot be told from 2: in stage 0 all ten solved
# worlds were within 1.1 errors, and on the twin 4 of 95 were beyond 2.
CLEAR = 2.0
# The control's bound: with honest errors a solved world is three errors out 1 time in 370.
CONTROL = 3.0
ENOUGH = 4  # W says little unless at least this many of the eight worlds were read


def question() -> dict:
    return {
        "id": "hazard",
        "title": "Does the direction of a kind's hazard say which side of 2 its world reads?",
        "why": (
            "The worlds that read exactly 2 are the kinds without memory. Of the other "
            "worlds measured, those whose hazard rises read below 2 and those whose hazard "
            "falls read above it, but nearly all of them are one family."
        ),
        "seen_before_registration": (
            "The ten solved worlds of stage 0, the fifteen gamma worlds and the bell-curve "
            "world of stage 1, and rough glimpses on look streams of the gamma family, the "
            "bell curve and uniform numbers (all consistent with the pattern; the look is "
            "look.py). None of the nine kinds here, and no weibull, lomax, mixed "
            "exponential, negative binomial or poisson numbers at all, has been put on a "
            "grid: the only things computed from them are their averages, spreads and "
            "hazard directions on samples (tests/test_properties.py). Streams 10,027 to "
            "10,035 have not been read by anything."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for wid, name, settings in WORLDS:
        direction = hazard(name, **settings)
        text = ", ".join(f"{k} = {v:g}" for k, v in settings.items())
        needs = {"measure": f"read_{wid}", "at_least": 1}
        if direction == "falling":
            out.append(
                claim(
                    wid,
                    f"{name} ({text}), a falling hazard, reads above 2 by at least "
                    f"{CLEAR:g} errors",
                    measure=f"z_{wid}",
                    at_least=CLEAR,
                    drawn_from="gamma worlds with a falling hazard read 2.04 to 2.09, 4 to 9 "
                    "errors above 2; see CLEAR",
                    needs=needs,
                )
            )
        elif direction == "rising":
            out.append(
                claim(
                    wid,
                    f"{name} ({text}), a rising hazard, reads below 2 by at least {CLEAR:g} errors",
                    measure=f"z_{wid}",
                    at_most=-CLEAR,
                    drawn_from="gamma worlds with a rising hazard read 1.97 down to 1.80, 6 "
                    "to 44 errors below 2; see CLEAR",
                    needs=needs,
                )
            )
        else:
            out.append(
                claim(
                    wid,
                    f"the control: {name} ({text}), a kind without memory, reads within "
                    f"{CONTROL:g} errors of 2",
                    measure=f"abs_z_{wid}",
                    at_most=CONTROL,
                    drawn_from="it is a geometric kind, where the limit is exactly 2; see CONTROL",
                    needs=needs,
                )
            )
    out.append(
        claim(
            "W",
            f"no kind with a falling or rising hazard reads on the wrong side of 2 by "
            f"{CLEAR:g} errors or more",
            measure="wrong_side",
            at_most=0,
            drawn_from="none of the sixteen worlds measured so far does; one here would "
            "refute the pattern",
            needs={"measure": "read_count", "at_least": ENOUGH},
        )
    )
    return out


def numbers(worlds: list[dict]) -> dict:
    """The measures: each world's distance from 2 in its own errors, where its limit was read,
    and how many of the falling and rising kinds read on the wrong side by CLEAR or more."""
    out: dict = {}
    wrong = read = 0
    for world in worlds:
        wid = world["wid"]
        out[f"read_{wid}"] = int(world["read"])
        if not world["read"]:
            continue
        z = (world["limit"] - 2.0) / world["limit_error"]
        out[f"z_{wid}"] = z
        out[f"abs_z_{wid}"] = abs(z)
        direction = hazard(world["world"], **world["settings"])
        if direction in ("falling", "rising"):
            read += 1
            wrong += (z <= -CLEAR) if direction == "falling" else (z >= CLEAR)
    out["read_count"] = read
    out["wrong_side"] = int(wrong)
    return out


def execute(path: Path, workers: int) -> None:
    worlds = []
    for i, (wid, name, settings) in enumerate(WORLDS):
        answer = asking.world_limit(
            LAB / "questions", LAB, wid.lower(), name, FIRST_STREAM + i, **settings
        )
        worlds.append({"wid": wid, "settings": settings, **answer})
    append_records(path, [{**numbers(worlds), "detail": worlds}])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
