"""
A first look, on fresh look streams: how does the lower tail's effect on the square change
with the skewness? Exploratory: it claims nothing.

    python studies/lower-sweep/look.py         measures (about 75 minutes); measured.json
    python studies/lower-sweep/look.py read    reads the saved numbers again

**The question** (D16 (b), 2026-12-05). At skewness 0 on the square a longer lower tail reads
higher (stage 16, registered). At skewness 1.3 three two-piece kinds with one upper half read
lower the longer their lower tail (stage 16's look). Where, and how, does the sign turn?

**The design.** The same three lower halves (uniform, half-normal, exponential) under one
exponential upper half, at skewness 0.3, 0.6, 1.0, 2.0 and 2.5. Each b solves the skewness to
1e-6. That is fifteen two-piece kinds on the square, look streams 8015 to 8029, 100 grids at
each side, read with the power fixed. Skewness 0 and 1.3 come from stage 16 and the record.
At each skewness the three kinds' distance from stage 14's cubic is set against their lower
reach: how much further the smallest of 4,096 levelled numbers goes below than the gamma
kind's of the same skewness (the bell curve's at 0). The upper reach's part, taken at its
skewness-0 share (0.0010), is removed first.

**What it showed**: see docs/stage-17.md once written.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
from research_loop.study import sibling

HERE = Path(__file__).resolve().parent
SAVED = HERE / "measured.json"  # the look's measurements, committed: write-ups cite them
LOOK_STREAM = 8015
N = 4096
UPPER = 0.0010  # the upper reach's share at skewness 0 (studies/tail-split, fit_zero)
split = sibling(HERE.parent / "tail-split" / "look.py", "look")  # measure, reach, above
B = {  # skewness: b for the uniform, half-normal and exponential lower halves
    0.3: (3.209761, 1.502875, 0.867556),
    0.6: (2.550909, 1.252620, 0.749612),
    1.0: (1.897683, 0.975807, 0.607877),
    2.0: (0.744534, 0.417627, 0.285150),
    2.5: (0.229841, 0.136978, 0.101021),
}
WORLDS = [  # id, kind, settings; look streams 8015 onwards in this order
    (f"s{s:g}_{low}", "two_piece", {"up": 2.0, "low": float(low), "b": b})
    for s, bs in B.items()
    for low, b in zip((0, 1, 2), bs, strict=True)
]


def series() -> dict[float, list[tuple[str, dict, float, float]]]:
    """For each skewness, the worlds with an exponential upper half: (label, settings, limit,
    error), from this look, stage 16's look and the record (Laplace at 0)."""
    out = json.loads(SAVED.read_text())
    split_out = json.loads(split.SAVED.read_text())
    by: dict[float, list] = {0.0: [], 1.3: []}
    for wid in ("e_u", "e_h"):
        settings = next(st for i, _, st, _ in split.WORLDS if i == wid)
        by[0.0].append((wid, settings, split_out[wid]["limit"], split_out[wid]["error"]))
    laplace = next(w for w in split.symmetric_rows() if w["kind"] == "laplace")
    by[0.0].append(("laplace", {"up": 2.0, "low": 2.0, "b": 1.0}, laplace["limit"],
                    laplace["error"]))  # fmt: skip
    for wid in ("m_eu", "m_eh", "m_ee"):
        settings = next(st for i, _, st, _ in split.WORLDS if i == wid)
        by[1.3].append((wid, settings, split_out[wid]["limit"], split_out[wid]["error"]))
    for s in B:
        by[s] = [(wid, st, out[wid]["limit"], out[wid]["error"])
                 for wid, _, st in WORLDS if wid.startswith(f"s{s:g}_")]  # fmt: skip
    return dict(sorted(by.items()))


def main() -> None:
    if sys.argv[1:] != ["read"]:
        out = {}
        for n, (wid, name, settings) in enumerate(WORLDS):
            start = time.time()
            out[wid] = split.measure(name, settings, 1.0, LOOK_STREAM + n)
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.write_text(json.dumps(out))
    for s, rows in series().items():
        base, base_error = split.above.cubic(s, 1.0)
        x, y, e = [], [], []
        for label, settings, limit, error in rows:
            up, low = split.reach("two_piece", settings, N)
            r = limit - base - UPPER * up
            x.append(low), y.append(r), e.append(float(np.hypot(error, base_error)))
            print(f"s {s:3.1f} {label:8s} found {limit:.4f} cubic {base:.4f} found - cubic "
                  f"{limit - base:+.4f} upper reach {up:+.3f} lower reach {low:+.3f}")  # fmt: skip
        x, y, e = map(np.array, (x, y, e))
        slope = float(np.sum(x * y / e**2) / np.sum(x * x / e**2))
        err = float(1.0 / np.sqrt(np.sum(x * x / e**2)))
        chi = float(np.sum(((y - slope * x) / e) ** 2))
        print(f"  s {s:3.1f}: lower-tail share {slope:+.4f} ± {err:.4f} (chi-square {chi:.1f} "
              f"over {len(x) - 1})")  # fmt: skip


if __name__ == "__main__":
    main()
