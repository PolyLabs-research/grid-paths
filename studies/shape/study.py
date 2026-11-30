"""
A registered test: the shape. How the limit leaves 2 as the grid goes from a strip to a square.

    python studies/shape/study.py register     then commit and push
    python studies/shape/study.py run
    lab verify studies/shape

**Why.** Stage 3, D4 (b). The open problem is the world's shape: the limit in every direction
of travel. In this project's terms a direction is the grid's proportion, rows over columns.
For a thin strip the limit is 2 for every kind of number (Martin 2004). For the solved kinds
it is 2 in every direction. For any other kind, how the limit leaves 2 as the strip widens to
a square is not known; a search of the literature found nothing on it.

**What is run.** Thirty-three worlds on fresh streams 10,355 to 10,387, each asked for its
limit through the loop and then read with the power fixed, as in studies/rivals. The "side"
of an oblong grid is the side of the square of the same area.

    S  solved worlds on oblong grids, where the answer is 2: exponential at 1/16; geometric
       (q = 0.5) at 1/4 and at 1/64. The instrument's check off the square.
    N  bell-curve numbers (a rising hazard; 1.7404 on the square) at ten proportions from
       1/1.41 down to 1/32, each a factor of the square root of 2 from the last.
    U  uniform numbers (a rising hazard, lighter tails; measured on the square in
       studies/rivals) at the same ten.
    F  gamma numbers of shape 0.354 (a falling hazard; 2.0834 on the square) at the same ten.

With the square already measured that is eleven proportions for each of the three worlds.

**What is read.** Each world's limit. Then, for each of the three unsolved worlds: the limits
against the proportion, put to the loop as a table (nine laws on offer); and my own fit of a
level approached as a power of the proportion, limit = c + a * proportion**b, whose level c
is what the world reads on a thin strip and whose power b says how it leaves.

**Predictions** (`predictions`).

- S1: no solved oblong world is more than 3 errors from 2.
- E1 to E3: in each unsolved world, the level c of the fit is within 3 of its errors of 2. This
  is Martin's theorem, reached from the other end: ten oblong limits and the square,
  extended to the strip.
- W1 to W3: no direction reads on the wrong side of 2 by two errors or more (above, for
  the bell curve and for uniform numbers; below, for the gamma kind). The hazard rule in
  every direction.
- M1 to M3: the further from a strip, the further from 2: the limits fall steadily with the
  proportion for the two rising kinds and rise steadily for the gamma kind (rank correlation
  at least 0.9 in size).
- L1 to L3: where the loop finds a level approached as a power for the table, its level is
  within 3 of its errors of 2.

The power b is measured and not predicted: nothing here or in the literature says what it
should be. Whether it is the same in the three worlds is the thing most worth knowing, and
it will be reported with its errors as a reading.

A claim holds if its number is inside its bound and fails if it is not. A world whose limit
the loop does not read is left out of its family; a family with fewer than eight of its
eleven limits is not tested.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from scipy.optimize import curve_fit
from scipy.stats import spearmanr

from gridpaths import asking
from gridpaths.limits import by_side, fixed_power_limit, records_of

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LAB = HERE / "lab"
FIRST_STREAM = 10_355  # data/ledger.jsonl: 33 streams, 10,355 to 10,387

PROPORTIONS = [2.0 ** (-k / 2) for k in range(1, 11)]  # 1/1.41 down to 1/32
SOLVED = [  # id, kind, settings, proportion
    ("s1", "exponential", {}, 1 / 16),
    ("s2", "geometric", {"q": 0.5}, 1 / 4),
    ("s3", "geometric", {"q": 0.5}, 1 / 64),
]
FAMILIES = {  # letter: kind, settings, where the square was measured (lab, id), side of 2
    "n": ("normal", {}, ("studies/bell-curve/lab", "bell-curve"), "below"),
    "u": ("uniform", {}, ("studies/rivals/lab", "q1"), "below"),
    # the second of stage 1's gamma worlds, with the shape exactly as it was asked there
    "f": ("gamma", {"shape": 0.25 * 2**0.5}, ("lab", "gamma-01"), "above"),
}
NUMBER = {"n": "1", "u": "2", "f": "3"}  # a family's number in the claims' names

# the bounds, each with the rule it was set by
MISS = 3.0  # with honest errors a limit is three errors out 1 time in 370
CLEAR = 2.0  # as in stage 2: within two errors of 2 cannot be told from 2
STEADY = 0.9  # a rank correlation of 0.9 over eleven points allows one or two neighbours
# swapped by their errors near the strip, where the limits crowd towards 2, and no more
ENOUGH = 8  # of a family's eleven limits


def question() -> dict:
    return {
        "id": "shape",
        "title": "How does the limit leave 2 as the grid goes from a strip to a square?",
        "why": (
            "The limit is 2 on a thin strip for every kind, and known on the square for many "
            "kinds here. Between the two, for an unsolved world, nothing is known."
        ),
        "seen_before_registration": (
            "Every square world measured so far. The look: the exponential world's twin on "
            "oblong grids (1/4, 1/16, 1/64) on look streams, where the limit with the power "
            "fixed read 2 with an honest error. From the literature search, a rough hint "
            "that for a fair coin the limit leaves 2 in proportion to the square root of "
            "rows over columns; not checked and not used. No unsolved world has been put on "
            "an oblong grid, and streams 10,355 to 10,387 have not been read by anything."
        ),
    }


def predictions() -> list[dict]:
    out = [
        claim("S1", f"no solved oblong world is more than {MISS:g} errors from 2",
              measure="solved_worst", at_most=MISS,
              drawn_from="the look: the twin read 2 at 1/4, 1/16 and 1/64"),
    ]  # fmt: skip
    for letter, (name, settings, _, side) in FAMILIES.items():
        text = name + "".join(f", {k} = {v:.3g}" for k, v in settings.items())
        family = {"measure": f"{letter}_read", "at_least": ENOUGH}
        n = NUMBER[letter]
        out.append(
            claim(
                f"E{n}",
                f"{text}: the level its limits head for on a thin strip is within "
                f"{MISS:g} errors of 2",
                measure=f"{letter}_level_miss",
                at_most=MISS,
                drawn_from="Martin's theorem: every kind reads 2 on a thin strip",
                needs=family,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"W{n}",
                f"{text}: no direction reads {'above' if side == 'below' else 'below'}"
                f" 2 by {CLEAR:g} errors or more",
                measure=f"{letter}_wrong",
                at_most=0,
                drawn_from="the hazard rule, which has only been tested on squares",
                needs=family,
            )  # fmt: skip
        )
        steady = {"at_most": -STEADY} if side == "below" else {"at_least": STEADY}
        out.append(
            claim(
                f"M{n}",
                f"{text}: the limits {'fall' if side == 'below' else 'rise'} "
                "steadily as the grid goes from strip to square",
                measure=f"{letter}_steady",
                drawn_from="2 on the strip, and the square's limit on the square; see STEADY",
                needs=family,
                **steady,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"L{n}",
                f"{text}: where the loop finds a level approached as a power of the "
                f"proportion, that level is within {MISS:g} of its errors of 2",
                measure=f"{letter}_loop_level_miss",
                at_most=MISS,
                drawn_from="Martin's theorem again, by the loop's own fit",
                needs={"measure": f"{letter}_loop_found", "at_least": 1},
            )  # fmt: skip
        )
    return out


def level_power(x, c, a, b):
    return c + a * np.power(x, b)


def family_numbers(letter: str, rows: list[dict], side: str, table: dict) -> dict:
    """The measures for one unsolved world. `rows`: its limits by proportion (the square
    included), each read with the power fixed."""
    out: dict = {f"{letter}_read": len(rows)}
    if len(rows) < ENOUGH:
        return out
    x = np.array([r["proportion"] for r in rows])
    y = np.array([r["limit"] for r in rows])
    e = np.array([r["error"] for r in rows])
    z = (y - 2.0) / e
    out[f"{letter}_wrong"] = int(np.sum(z >= CLEAR) if side == "below" else np.sum(z <= -CLEAR))
    out[f"{letter}_steady"] = float(spearmanr(x, y).statistic)
    start = (2.0, float(y[np.argmax(x)] - 2.0), 0.5)
    # Added 2026-11-30, after registration, and the only change made to this study since: the
    # run stopped here when this fit failed to converge for the bell-curve world. A fit that
    # cannot be made gives no number, and the claims that need its level are then not tested.
    # Nothing else is altered: no claim, no bound, no other measure. Why the fit fails, and the
    # amended analysis, are in studies/shape-turned.
    try:
        constants, covariance = curve_fit(level_power, x, y, p0=start, sigma=e, absolute_sigma=True)
    except RuntimeError as failure:
        out[f"{letter}_fit"] = f"did not converge: {failure}"[:160]
    else:
        errors = np.sqrt(np.diag(covariance))
        out[f"{letter}_level"] = float(constants[0])
        out[f"{letter}_level_error"] = float(errors[0])
        out[f"{letter}_level_miss"] = float(abs(constants[0] - 2.0) / errors[0])
        out[f"{letter}_amplitude"] = float(constants[1])
        out[f"{letter}_power"] = float(constants[2])
        out[f"{letter}_power_error"] = float(errors[2])
        out[f"{letter}_chi2"] = float(np.sum(((level_power(x, *constants) - y) / e) ** 2))
        out[f"{letter}_dof"] = len(rows) - 3
    found = table.get("verdict") == "found" and table.get("law") == "shifted_power"
    out[f"{letter}_loop_found"] = int(found)
    out[f"{letter}_loop_verdict"] = f"{table.get('verdict')}: {table.get('law')}"
    fit = (table.get("fits") or {}).get("shifted_power")
    if found and fit:
        out[f"{letter}_loop_level"] = fit["constants"]["c"]
        out[f"{letter}_loop_level_miss"] = abs(fit["constants"]["c"] - 2.0) / fit["errors"]["c"]
        out[f"{letter}_loop_power"] = fit["constants"]["b"]
    return out


def sharp(lab: Path, qid: str) -> dict:
    fit = fixed_power_limit(by_side(records_of(lab, qid)))
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"]}


def execute(path: Path, workers: int) -> None:
    questions = LAB / "questions"
    stream = FIRST_STREAM
    solved = []
    for qid, name, settings, proportion in SOLVED:
        answer = asking.world_limit(questions, LAB, qid, name, stream, proportion=proportion,
                                    **settings)  # fmt: skip
        solved.append({"id": qid, "world": name, "settings": settings, "proportion": proportion,
                       "read": answer["read"], "verdict": answer["verdict"],
                       **sharp(LAB, qid)})  # fmt: skip
        stream += 1
    record: dict = {
        "solved_worst": max(abs(s["limit"] - 2.0) / s["error"] for s in solved),
        "detail": {"solved": solved},
    }
    for letter, (name, settings, (square_lab, square_id), side) in FAMILIES.items():
        rows = [{"proportion": 1.0, "read": True, "id": square_id,
                 **sharp(ROOT / square_lab, square_id)}]  # fmt: skip
        for k, proportion in enumerate(PROPORTIONS, start=1):
            qid = f"{letter}{k:02d}"
            answer = asking.world_limit(questions, LAB, qid, name, stream,
                                        proportion=proportion, **settings)  # fmt: skip
            rows.append({"proportion": proportion, "read": answer["read"], "id": qid,
                         "verdict": answer["verdict"], "law": answer["law"],
                         **sharp(LAB, qid)})  # fmt: skip
            stream += 1
        read = [r for r in rows if r["read"]]
        table = asking.family_law(
            questions, LAB, f"{letter}-family", "rows over columns",
            [{"x": r["proportion"], "limit": r["limit"], "limit_error": r["error"], "read": True}
             for r in read], "x",
        )  # fmt: skip
        record.update(family_numbers(letter, read, side, table))
        record["detail"][letter] = {"rows": rows, "table": table}
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
