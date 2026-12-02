"""
A first look: below q = 0.27, where both geometric forms fail. Exploratory.

    python studies/geometric-small/look.py            measures, saves scratch/look.json
    python studies/geometric-small/look.py read       reads the saved numbers again

**What is asked.** D10, an open edge. The forms for what the geometric world's best paths
collect, the leftmost one (stage 5b) and the union's (stage 5c), both fitted from q = 0.27 up
and both failed at q = 0.2, where 80% of cells are 0. Is that the forms, or the measurement?
At small q the best paths tie most, and a class's share comes to its limit along the grid
sizes more slowly.

**What is read**, at q = 0.1, 0.15, 0.2 and 0.25 (look streams 7801 to 7804), measured exactly
as studies/geometric-form measures: for each class, the share on the leftmost best path and
on some best path, carried to an endless grid; each form's chi-square per class and its
misses class by class; and, beside the endless-grid values, the largest grids' own values,
to see whether the miss is in the extrapolation.

**What it showed** (2026-12-02; look streams 7801 to 7804; 25 minutes at half a core).

    q       union form          leftmost form       union's zeros     leftmost's zeros
            chi2 per class      chi2 per class      against form      against form
    0.25    2.74                2.03                -2.5 errors       +2.2 errors
    0.2     4.54                2.48                -4.2              +1.9
    0.15    8.87                6.52                -5.2              +3.4
    0.1     8.62                10.45               -2.8              +3.9

1. Both forms fail below about q = 0.27, more as q falls and the zeros come to dominate
   (70% to 90% of cells).
2. Not the measurement: the largest grids on their own miss the forms by the same amounts,
   about 1% to 4% in the main classes.
3. The misses lean one way. The union holds fewer zeros than its form says, and more of the
   larger numbers; its size per diagonal is below the form's at all four (by 1.0 to 3.3
   errors). The leftmost path holds more zeros and fewer ones than its form, the lean stage
   5b found at larger q, growing as q falls.

So the forms are close approximations, good to a fraction of a percent per class from q =
0.3 up and drifting by 1% to 2% below. Worth registering (`study.py`): the direction of the
drift, at q = 0.12 and 0.18.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SAVED = HERE / "scratch" / "look.json"
QS = (0.1, 0.15, 0.2, 0.25)
LOOK_STREAM = 7801


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    gf = load("geometric_form_look", ROOT / "studies/geometric-form/look.py")
    uf = load("union_form_look", ROOT / "studies/union-form/look.py")
    if sys.argv[1:] != ["read"]:
        out = [gf.measure(q, LOOK_STREAM + n) for n, q in enumerate(QS)]
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    for r in json.loads(SAVED.read_text()):
        q, top = r["q"], r["top"]
        p = gf.chances(q, top)
        left = gf.against(r, gf.form(q, top))
        union = uf.against(r, uf.form(q, top))
        print(f"q = {q}: leftmost form chi2/class {left[0]:.2f} (worst {left[1]:.1f}, {left[2]} "
              f"classes); union form {union[0]:.2f} (worst {union[1]:.1f}); union per diagonal "
              f"{r['checks'][2]:.4f} ± {r['checks_error'][2]:.4f}, form "
              f"{uf.union_per_diagonal(q):.4f}")  # fmt: skip
        for key, f in (("left", gf.form(q, top)), ("some", uf.form(q, top))):
            v = np.array([np.nan if x is None else x for x in r[key]], dtype=float)
            e = np.array([np.nan if x is None else x for x in r[f"{key}_error"]], dtype=float)
            big = np.array(r[f"{key}_largest_side"], dtype=float)
            ok = np.isfinite(v) & np.isfinite(e) & (e > 0) & (p[: len(v)] * 3e5 > 30)
            z = (v - f[: len(v)]) / e
            zb = (big[: len(v)] - f[: len(v)]) / f[: len(v)]
            print(f"   {key:4s} misses by class (errors): "
                  + " ".join(f"{z[k]:+.1f}" for k in range(len(v)) if ok[k])
                  + "   | largest grids, relative to the form: "
                  + " ".join(f"{zb[k]:+.3f}" for k in range(len(v)) if ok[k]))  # fmt: skip


if __name__ == "__main__":
    main()
