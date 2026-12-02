"""
A registered test: below q = 0.27, which way do the geometric forms miss?

    python studies/geometric-small/study.py register     then commit and push
    python studies/geometric-small/study.py run
    lab verify studies/geometric-small

**Why.** D10, the open edge "below q = 0.27". The forms for what the geometric world's
leftmost best path (stage 5b) and set of all best paths (stage 5c) collect fail there. The
look in this folder found the misses leaning one way at q = 0.1 to 0.25: the union holds
fewer zeros than its form says, the leftmost path more. This registers that direction at
two values of q never measured.

**What is run.** Geometric worlds of q = 0.12 and 0.18, streams 10,470 and 10,471, measured
exactly as studies/geometric-form measures.

**Predictions** (`predictions`), at each q.

- F: the union form fails: its chi-square per class is above 2.
- Z: the union's share of zeros is below the union form's by at least two errors.
- L: the leftmost path's share of zeros is above the leftmost form's by at least two errors.
- I: the leftmost path's average is within three errors of q / (1 - q) + sqrt q / (1 - q)
  (a check of the measurement).

The claim most likely to fail: L at q = 0.18 (the look's leftmost zeros were 1.9 errors
above the form at q = 0.2).

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STREAM = 10_470  # data/ledger.jsonl: two streams, 10,470 and 10,471
QS = (0.12, 0.18)
FITS = 2.0  # as in studies/union-form, now as the line the form must cross
CLEAR = 2.0
MISS = 3.0


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tag(q: float) -> str:
    return f"{round(q * 100):02d}"


def numbers(r: dict, gf, uf) -> dict:
    q, t = r["q"], tag(r["q"])
    top = len(r["some"])
    union_fit, _, classes = uf.against(r, uf.form(q, top))
    out = {f"union_chi2_{t}": union_fit, f"classes_{t}": classes}
    for key, form, name in (("some", uf.form(q, top), "union"), ("left", gf.form(q, top), "left")):
        v0, e0 = r[key][0], r[f"{key}_error"][0]
        out[f"{name}_zeros_z_{t}"] = (v0 - form[0]) / e0
    out[f"union_zeros_below_{t}"] = -out[f"union_zeros_z_{t}"]
    must = (q + math.sqrt(q)) / (1.0 - q)
    out[f"path_average_miss_{t}"] = abs(r["checks"][0] - must) / r["checks_error"][0]
    return out


def question() -> dict:
    return {
        "id": "geometric-small",
        "title": "Below q = 0.27, which way do the geometric forms miss?",
        "why": (
            "Both forms for what the geometric world's best paths collect fail below q = 0.27; "
            "the look found the misses leaning one way."
        ),
        "seen_before_registration": (
            "Everything in studies/geometric-form and studies/union-form; the look "
            "(studies/geometric-small/look.py, look streams 7801 to 7804) at q = 0.1, 0.15, "
            "0.2, 0.25: union form chi-square per class 8.62, 8.87, 4.54, 2.74; the union's "
            "zeros 2.8, 5.2, 4.2, 2.5 errors below its form; the leftmost path's zeros 3.9, "
            "3.4, 1.9, 2.2 errors above its form. Not seen: q = 0.12 or 0.18; streams 10,470 "
            "and 10,471."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for q in QS:
        t = tag(q)
        out += [
            claim(f"F{t}", f"at q = {q:g} the union form fails: chi-square per class "
                  f"above {FITS:g}",
                  measure=f"union_chi2_{t}", at_least=FITS,
                  drawn_from="the look: 2.74 to 8.87 below q = 0.27",
                  needs={"measure": f"classes_{t}", "at_least": 3}),
            claim(f"Z{t}", f"at q = {q:g} the union's share of zeros is below the form's by at "
                  f"least {CLEAR:g} errors", measure=f"union_zeros_below_{t}", at_least=CLEAR,
                  drawn_from="the look: 2.5 to 5.2 errors below at four values of q"),
            claim(f"L{t}", f"at q = {q:g} the leftmost path's share of zeros is above its form's "
                  f"by at least {CLEAR:g} errors", measure=f"left_zeros_z_{t}", at_least=CLEAR,
                  drawn_from="the look: 1.9 to 3.9 errors above; stage 5b: the same lean"),
            claim(f"I{t}", f"at q = {q:g} the leftmost path's average is within {MISS:g} errors "
                  "of q/(1 - q) + sqrt(q)/(1 - q)", measure=f"path_average_miss_{t}",
                  at_most=MISS, drawn_from="the world reads 2"),
        ]  # fmt: skip
    return out


def execute(path: Path, workers: int) -> None:
    gf = load("geometric_form_look", ROOT / "studies/geometric-form/look.py")
    uf = load("union_form_look", ROOT / "studies/union-form/look.py")
    record: dict = {"detail": []}
    for n, q in enumerate(QS):
        r = gf.measure(q, STREAM + n)
        record.update(numbers(r, gf, uf))
        record["detail"].append(r)
    record = {k: (float(v) if isinstance(v, np.floating) else v) for k, v in record.items()}
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
