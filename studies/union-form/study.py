"""
A registered test: a form, with nothing fitted, for what the set of all best paths collects in
the geometric world.

    python studies/union-form/study.py register     then commit and push
    python studies/union-form/study.py run
    lab verify studies/union-form

**Why.** D9, second item. The cells on some best path carry the slope of the limit in a
whole-number world (stage 5). The look in this folder found that, in the geometric world of
parameter q, the share of the number j among them is P(j) (A + B j + C j²), with B and C the
exponential theorem's at the top of each class and A fixed by an exact constraint
(`look.form`): nothing fitted. It fitted every class at eight of nine values of q, failing
only at q = 0.2, and gave the union's cells per diagonal at all nine.

**What is run.** Four values of q never measured: 0.27, 0.45, 0.62 and 0.86, streams 10,453 to
10,456; square grids of side 100 to 3,200 (4,000 to 60 of them), the middle half of the
anti-diagonals, measured exactly as studies/geometric-form measured (its look's `measure`).

**Predictions** (`predictions`), at each q.

- U: the form's chi-square per class, against every class measured well, is at most 2. The
  claim most likely to fail is U at q = 0.27, between where the form held (0.3) and failed
  (0.2).
- N: the union's cells per diagonal are within three errors of the form's, in closed form.
- I: the leftmost best path's average is within three errors of q / (1 - q) + sqrt q / (1 - q)
  (a check of the measurement: the world reads 2).
- C, the control, which must NOT hold, at q = 0.27 and 0.45: the rival (the theorem at the top
  of each class with its own constant) has a chi-square per class of at least 3. If it did
  not, the test could not tell the constraint's constant from the theorem's.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import math
from pathlib import Path

from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # form, union_per_diagonal, against, measurer

STREAM = 10_453  # data/ledger.jsonl: four streams, 10,453 to 10,456
QS = (0.27, 0.45, 0.62, 0.86)
CONTROLS = (0.27, 0.45)
FITS = 2.0  # as in studies/geometric-form: honest errors exceed it 0.3% to 3% of the time
MISS = 3.0  # with honest errors, three errors out 1 time in 370
CONTROL = 3.0  # the look: the rival scored 20.6 at q = 0.3, 9.3 at 0.42, 3.7 at 0.5


def tag(q: float) -> str:
    return f"{round(q * 100):02d}"


def numbers(r: dict) -> dict:
    q, t = r["q"], tag(r["q"])
    top = len(r["some"])
    fit, worst, classes = look.against(r, look.form(q, top))
    rival, _, _ = look.against(r, look.form(q, top, constrained=False))
    union, union_error = r["checks"][2], r["checks_error"][2]
    must = (q + math.sqrt(q)) / (1.0 - q)
    return {
        f"form_chi2_{t}": fit,
        f"form_worst_{t}": worst,
        f"classes_{t}": classes,
        f"rival_chi2_{t}": rival,
        f"union_{t}": union,
        f"union_form_{t}": look.union_per_diagonal(q),
        f"union_miss_{t}": abs(union - look.union_per_diagonal(q)) / union_error,
        f"path_average_miss_{t}": abs(r["checks"][0] - must) / r["checks_error"][0],
    }


def question() -> dict:
    return {
        "id": "union-form",
        "title": "A form for what the set of all best paths collects in the geometric world",
        "why": (
            "The cells on some best path carry the slope in whole-number worlds. The look "
            "found a form for them with nothing fitted that fits from q = 0.3 up."
        ),
        "seen_before_registration": (
            "Everything studies/geometric-form measured, at q = 0.2, 0.3, 0.35, 0.42, 0.5, "
            "0.58, 0.65, 0.72, 0.8 (look.py sets the form beside it: chi-square per class "
            "3.72, 0.85, 0.64, 0.91, 1.01, 0.77, 0.87, 1.63, 1.01; the union's cells per "
            "diagonal within 0.1 to 2.1 errors; the rival 22.6, 20.6, 11.8, 9.3, 3.7, 1.7, "
            "1.4, 1.7, 1.05). The form's B and C were read off those coefficients and its A "
            "chosen as the one the exact constraint gives. Not seen: q = 0.27, 0.45, 0.62 or "
            "0.86 on any grid; streams 10,453 to 10,456."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for q in QS:
        t = tag(q)
        out.append(
            claim(
                f"U{t}",
                f"at q = {q:g} the union form's chi-square per class is at most {FITS:g}",
                measure=f"form_chi2_{t}",
                at_most=FITS,
                drawn_from="the look: 0.64 to 1.63 from q = 0.3 up, 3.72 at q = 0.2",
                needs={"measure": f"classes_{t}", "at_least": 5},
            )  # fmt: skip
        )
        out.append(
            claim(
                f"N{t}",
                f"at q = {q:g} the union's cells per diagonal are within {MISS:g} "
                "errors of the form's",
                measure=f"union_miss_{t}",
                at_most=MISS,
                drawn_from="the look: within 0.1 to 2.1 errors at nine values of q",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"I{t}",
                f"at q = {q:g} the leftmost path's average is within {MISS:g} errors "
                "of q/(1 - q) + sqrt(q)/(1 - q)",
                measure=f"path_average_miss_{t}",
                at_most=MISS,
                drawn_from="the world reads 2; studies/geometric-form: within 2",
            )  # fmt: skip
        )
    for q in CONTROLS:
        t = tag(q)
        out.append(
            claim(
                f"C{t}",
                f"control, which must not hold: at q = {q:g} the rival's chi-square "
                f"per class is at least {CONTROL:g}",
                measure=f"rival_chi2_{t}",
                at_least=CONTROL,
                drawn_from="the look: 20.6 at 0.3, 9.3 at 0.42, 3.7 at 0.5",
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    measure = look.measurer().measure
    record: dict = {"detail": []}
    for n, q in enumerate(QS):
        r = measure(q, STREAM + n)
        record.update(numbers(r))
        record["detail"].append(r)
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
