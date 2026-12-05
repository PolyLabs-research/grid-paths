"""
A first look, on fresh look streams: where does the tails' effect change sign between the
square and thin grids? Exploratory: it claims nothing.

    python studies/tail-turn/look.py         measures (about 25 minutes); measured.json
    python studies/tail-turn/look.py read    reads the saved numbers again

**The question** (D15 (c), 2026-12-05). On the square, kinds of no skew with heavy tails read
above the bell curve: Laplace +0.016, Student's t (5) +0.028. On thin grids they read below
it (stage 8): Laplace about −0.002 at 1 by 16 and 1 by 32 and −0.006 to −0.010 at 1 by 64 and
1 by 128; Student's t (5) −0.008 at 1 by 64. Light tails read below on the square (uniform
−0.015) and fade to nothing by 1 by 16 without turning. Between the square and 1 by 16 no
heavy-tailed kind has been measured.

**What is run.** Laplace numbers at 1 by 2, 1 by 4 and 1 by 8, and Student's t (5) at 1 by 4
and 1 by 16: look streams 8010 to 8014, 100 grids at each side, read with the power fixed.
Each is set beside the bell curve at the same proportion, divided by the direction factor,
with the record's values in the other directions.

**What it showed** (2026-12-05). The heavy-tailed kinds' distance from the bell curve,
divided by the direction factor:

| | square | 1/2 | 1/4 | 1/8 | 1/16 | 1/64 |
| --- | --- | --- | --- | --- | --- | --- |
| Laplace | +0.016 | +0.016 | +0.009 | +0.001 | −0.002 | −0.014 |
| Student's t (5) | +0.029 | | +0.020 | | +0.003 | −0.021 |

Each is about ±0.002 to ±0.004, and ±0.007 at 1 by 64. So the sign turns near 1 by 8 for
Laplace, and between 1 by 16 and 1 by 64 for Student's t, whose effect on the square is twice
as large. Light tails do not turn: the uniform's −0.015 on the square fades to about 0 by 1
by 16 and stays there. A reading: the square's tail effect fades over the same range for
every kind, about as the uniform's does (to about three quarters by 1 by 4 and a third by 1
by 8, gone by 1 by 16). Beyond about 1 by 16 heavy tails carry a second, thin-grid effect of
the other sign (stage 8). The bell curve at 1 by 4 and 1 by 32 was not read by the loop's own
test (marked *), though its limit with the power fixed lies smoothly between its neighbours.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

from research_loop.study import sibling

from gridpaths.firstorder import direction_factor
from gridpaths.onrecord import worlds

HERE = Path(__file__).resolve().parent
SAVED = HERE / "measured.json"  # the look's measurements, committed: write-ups cite them
LOOK_STREAM = 8010
split = sibling(HERE.parent / "tail-split" / "look.py", "look")  # measure
WORLDS = [  # id, kind, settings, proportion; look streams 8010 onwards in this order
    ("lap2", "laplace", {}, 1 / 2),
    ("lap4", "laplace", {}, 1 / 4),
    ("lap8", "laplace", {}, 1 / 8),
    ("t4", "student_t", {"df": 5.0}, 1 / 4),
    ("t16", "student_t", {"df": 5.0}, 1 / 16),
]
KINDS = (("laplace", {}), ("student_t", {"df": 5.0}), ("uniform", {}), ("logistic", {}),
         ("triangular", {}))  # fmt: skip


def on_record() -> list[dict]:
    out = list(worlds())
    record = json.loads((HERE.parent / "tail-measure/records.jsonl").read_text().splitlines()[-1])
    for d in record["detail"]:
        out.append({"kind": d["world"], "settings": d["settings"], "proportion": 1.0,
                    "limit": d["limit"], "error": d["error"], "read": d["read"]})  # fmt: skip
    return out


def main() -> None:
    if sys.argv[1:] != ["read"]:
        out = {}
        for n, (wid, name, settings, proportion) in enumerate(WORLDS):
            start = time.time()
            out[wid] = split.measure(name, settings, proportion, LOOK_STREAM + n)
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    rows = on_record()
    for wid, name, settings, proportion in WORLDS:
        r = out[wid]
        rows.append({"kind": name, "settings": settings, "proportion": proportion,
                     "limit": r["limit"], "error": r["error"], "read": True,
                     "new": True})  # fmt: skip
    # the bell curve's limit read with the power fixed, in every direction; at 1 by 4 and 1 by
    # 32 the loop's own held-out test did not pass ("not read"), marked * below
    shape = json.loads((HERE.parent / "shape/records.jsonl").read_text().splitlines()[-1])
    bell = {round(r["proportion"], 6): (r["limit"], r["error"], r["read"])
            for r in shape["detail"]["n"]["rows"]}  # fmt: skip
    for w in rows:
        if w["kind"] == "normal" and w["read"]:
            bell.setdefault(round(w["proportion"], 6), (w["limit"], w["error"], True))
    for kind, settings in KINDS:
        print(f"{kind} {settings or ''}: (limit - bell curve) / v, by proportion")
        for w in sorted(rows, key=lambda w: -w["proportion"]):
            p = round(w["proportion"], 6)
            if w["kind"] != kind or w["settings"] != settings or not w["read"] or p not in bell:
                continue
            v = direction_factor(w["proportion"])
            d = w["limit"] - bell[p][0]
            e = math.hypot(w["error"], bell[p][1])
            mark = ("  (new)" if w.get("new") else "") + ("" if bell[p][2] else "  *")
            print(f"    1/{1 / w['proportion']:6.1f}: {d / v:+.4f} ± {e / v:.4f}{mark}")


if __name__ == "__main__":
    main()
