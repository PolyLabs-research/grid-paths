"""
A registered test: does a closed form, with no fitted constant, give what the geometric
world's leftmost best path collects?

    python studies/geometric-form/study.py register     then commit and push
    python studies/geometric-form/study.py run
    lab verify studies/geometric-form

**Why.** D7 (a). Martin, Sly and Zhang ask what the geometric world's best path collects. The
look in this folder found that the share of each whole number j on the leftmost best path,
over the kind's own chance P(j), is a quadratic in j whose j² coefficient is (ln q)² / 8, the
exponential theorem's x²/8 with x = j ln(1/q). With that coefficient the other two are fixed
by the path's total and its known average, which leaves a form with nothing fitted
(`look.form`). It fitted every class measured at q = 0.35, 0.5, 0.65 and 0.8, and failed at
q = 0.2. The rival, the exponential theorem rounded down to whole numbers, fitted as well at
q = 0.65 and above and failed at 0.35 and below.

**What is run.** Four values of q the look did not use: 0.3, 0.42, 0.58 and 0.72, streams
10,439 to 10,442, square grids of side 100 to 3,200 (4,000 to 60 of them), the middle half of
the anti-diagonals, as in the look (`look.measure`). Each class's share carried to an endless
grid.

**Predictions** (`predictions`).

- F: at each q, the form's chi-square per class, against every class measured well, is at
  most 2. F at q = 0.3 is the claim most likely to fail: it lies between where the form held
  (0.35) and where it failed (0.2).
- U: at each q, the j² coefficient of the share on some best path, over P(j), is within three
  errors of (ln q)² / 8. Nothing fixes this share's other two coefficients.
- N, the control, which must NOT hold: at q = 0.3 and 0.42, where the two differ, the rounded
  theorem's chi-square per class is at least 3. If it were not, the test could not tell the
  form from its rival there.
- I: at each q, the leftmost path's average is within three errors of
  q / (1 - q) + sqrt(q) / (1 - q), which it must be (the world reads 2).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

HERE = Path(__file__).resolve().parent
look = sibling(__file__, "look")  # measure, form, rounded_theorem, against

STREAM = 10_439  # data/ledger.jsonl: four streams, 10,439 to 10,442
QS = (0.3, 0.42, 0.58, 0.72)
CONTROLS = (0.3, 0.42)

# the bounds, each with the rule it was set by
# With honest errors and 9 to 25 classes, a chi-square per class above 2 comes about 3% of
# the time (9 classes) to 0.3% (25). The look: 0.84 to 1.28 where the form held, 3.78 where
# it failed.
FITS = 2.0
MISS = 3.0  # with honest errors, three errors out 1 time in 370
# The look: the rounded theorem's chi-square per class was 11.1 at q = 0.35 and 2.2 at 0.5.
CONTROL = 3.0


def tag(q: float) -> str:
    return f"{round(q * 100):02d}"


def numbers(r: dict) -> dict:
    q, top = r["q"], r["top"]
    t = tag(q)
    fit, worst, classes = look.against(r, look.form(q, top))
    rival, rival_worst, _ = look.against(r, look.rounded_theorem(q, top))
    out = {f"form_chi2_{t}": fit, f"form_worst_{t}": worst, f"classes_{t}": classes,
           f"rival_chi2_{t}": rival, f"rival_worst_{t}": rival_worst}  # fmt: skip
    # some best path: a free quadratic in j over P(j), its j² coefficient against (ln q)² / 8
    p = look.chances(q, top)
    v = np.array([np.nan if x is None else x for x in r["some"]], dtype=float)
    e = np.array([np.nan if x is None else x for x in r["some_error"]], dtype=float)
    ok = np.isfinite(v) & np.isfinite(e) & (e > 0) & (p[: len(v)] * 3e5 > 30)
    j = np.arange(len(v))[ok].astype(float)
    y, w = v[ok] / p[: len(v)][ok], e[ok] / p[: len(v)][ok]
    design = np.vander(j, 3, increasing=True) / w[:, None]
    cov = np.linalg.inv(design.T @ design)
    coef = cov @ design.T @ (y / w)
    c = math.log(q) ** 2 / 8.0
    out[f"some_c_{t}"] = float(coef[2])
    out[f"some_c_error_{t}"] = float(math.sqrt(cov[2, 2]))
    out[f"some_c_miss_{t}"] = float(abs(coef[2] - c) / math.sqrt(cov[2, 2]))
    # the identity: the leftmost path's average
    must = (q + math.sqrt(q)) / (1.0 - q)
    mean, mean_error = r["checks"][0], r["checks_error"][0]
    out[f"path_average_{t}"] = mean
    out[f"path_average_miss_{t}"] = abs(mean - must) / mean_error
    return out


def question() -> dict:
    return {
        "id": "geometric-form",
        "title": "A closed form for what the geometric world's leftmost best path collects",
        "why": (
            "Martin, Sly and Zhang ask what the geometric world's best path collects. The look "
            "found a form with no fitted constant that fits the leftmost best path from q = "
            "0.35 up, and fails at 0.2."
        ),
        "seen_before_registration": (
            "The look (studies/geometric-form/look.py; streams 7401 to 7405, q = 0.2, 0.35, "
            "0.5, 0.65, 0.8): the form's chi-square per class 3.78, 0.84, 1.28, 0.98, 0.90; "
            "the rounded theorem's 97.97, 11.08, 2.20, 0.83, 0.91; the j² coefficient of the "
            "leftmost path over (ln q)² / 8: 1.094, 1.010, 1.005, 1.024, 1.007 (± about 0.02); "
            "of some best path 1.061, 1.027, 0.992, 1.019, 0.999; every check within 2.1 "
            "errors. Stage 5's tallies at q = 0.5 (pooled). The form was chosen after seeing "
            "the j² coefficients, and its rival after seeing the form. Not seen: q = 0.3, "
            "0.42, 0.58 or 0.72 on any grid; streams 10,439 to 10,442."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for q in QS:
        t = tag(q)
        out.append(
            claim(
                f"F{t}",
                f"at q = {q:g} the form's chi-square per class is at most {FITS:g}",
                measure=f"form_chi2_{t}",
                at_most=FITS,
                drawn_from="the look: 0.84 to 1.28 where it held, 3.78 at q = 0.2; see FITS",
                needs={"measure": f"classes_{t}", "at_least": 5},
            )  # fmt: skip
        )
        out.append(
            claim(
                f"U{t}",
                f"at q = {q:g} the j² coefficient of the share on some best path is within "
                f"{MISS:g} errors of (ln q)² / 8",
                measure=f"some_c_miss_{t}",
                at_most=MISS,
                drawn_from="the look: within 1.5 errors at all five q",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"I{t}",
                f"at q = {q:g} the leftmost path's average is within {MISS:g} errors of "
                "q / (1 - q) + sqrt(q) / (1 - q)",
                measure=f"path_average_miss_{t}",
                at_most=MISS,
                drawn_from="the world reads 2 (Johansson); the look: within 2 errors",
            )  # fmt: skip
        )
    for q in CONTROLS:
        t = tag(q)
        out.append(
            claim(
                f"N{t}",
                f"control, which must not hold: at q = {q:g} the rounded theorem's "
                f"chi-square per class is at least {CONTROL:g}",
                measure=f"rival_chi2_{t}",
                at_least=CONTROL,
                drawn_from="the look: 11.1 at q = 0.35 and 2.2 at 0.5; see CONTROL",
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    record: dict = {"detail": []}
    for n, q in enumerate(QS):
        r = look.measure(q, STREAM + n)
        record.update(numbers(r))
        record["detail"].append(r)
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
