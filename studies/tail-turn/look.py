"""
A first look, on fresh look streams: where does the tails' effect change sign between the
square and thin grids? Exploratory: it claims nothing.

    python studies/tail-turn/look.py         measures (about 25 minutes); scratch/look.json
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

**What it showed**: see docs/stage-16.md once written.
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
SAVED = HERE / "scratch" / "look.json"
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
    bell = {round(w["proportion"], 6): (w["limit"], w["error"])
            for w in rows if w["kind"] == "normal" and w["read"]}  # fmt: skip
    for kind, settings in KINDS:
        print(f"{kind} {settings or ''}: (limit - bell curve) / v, by proportion")
        for w in sorted(rows, key=lambda w: -w["proportion"]):
            p = round(w["proportion"], 6)
            if w["kind"] != kind or w["settings"] != settings or not w["read"] or p not in bell:
                continue
            v = direction_factor(w["proportion"])
            d = w["limit"] - bell[p][0]
            e = math.hypot(w["error"], bell[p][1])
            mark = "  (new)" if w.get("new") else ""
            print(f"    1/{1 / w['proportion']:6.1f}: {d / v:+.4f} ± {e / v:.4f}{mark}")


if __name__ == "__main__":
    main()
