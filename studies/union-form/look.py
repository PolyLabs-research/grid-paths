"""
A first look: a form for what the set of all best paths collects in the geometric world.
Exploratory: it reads what studies/geometric-form measured, already judged.

    python studies/union-form/look.py

**What is asked.** D9, second item. Stage 5b found a close form for what the geometric
world's leftmost best path collects; for the cells on some best path (the union of all best
paths, the object stage 5 found to carry the slope) it found only the j² coefficient,
(ln q)² / 8. Is there a whole form?

**What is read.** studies/geometric-form's tallies of the union, per diagonal, for each number
j, carried to an endless grid, at nine values of q: 0.2, 0.35, 0.5, 0.65, 0.8 (its look) and
0.3, 0.42, 0.58, 0.72 (its registered run). Each is set beside:

- the *union form*: P(j) (A + B j + C j²) with, writing theta = ln(1/q), C = theta² / 8 and
  B = theta/2 + theta²/4 (the j and j² terms of the exponential theorem's ratio
  1/4 + x/2 + x²/8 at the top of each class, x = theta (j + 1)), and A fixed by stage 5's
  exact constraint: the sum over j of (j + 1) times the union's cells is
  (1 + sqrt q)² / (2 sqrt q (1 - q)). Nothing fitted.
- its rival, the theorem's ratio at the top of each class with its own constant (no
  constraint).

**What it showed** (2026-12-01). The union form fits every class at eight of the nine values
(chi-square per class 0.64 to 1.63, worst class 1.1 to 2.4 errors) and not at q = 0.2 (3.72,
worst 3.6), where the leftmost path's form failed too. The union's cells per diagonal, which
the form gives in closed form, are within 0.1 to 2.1 errors at all nine. The rival fails at
q = 0.5 and below (chi-square per class 3.7 to 22.6) and matches the form from 0.65 up.
Unlike the leftmost path's form, the union form fits at q = 0.42.

What would count against it: fresh values of q, from 0.3 up, whose classes it does not fit.
Worth registering (`study.py`).
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "studies/geometric-form"


def measurer():
    """studies/geometric-form's look: it measures the tallies (`measure`) the same way."""
    spec = importlib.util.spec_from_file_location("geometric_form_look", SOURCE / "look.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficients(q: float, constrained: bool = True) -> tuple[float, float, float]:
    """A, B, C of the union form (or, unconstrained, of the theorem at the class top)."""
    theta = -math.log(q)
    c = theta * theta / 8.0
    b = theta / 2.0 + theta * theta / 4.0
    if not constrained:
        return 0.25 + theta / 2.0 + theta * theta / 8.0, b, c
    mu = q / (1.0 - q)
    m2 = q * (1.0 + q) / (1.0 - q) ** 2
    m3 = q * (1.0 + 4.0 * q + q * q) / (1.0 - q) ** 3
    total = (1.0 + math.sqrt(q)) ** 2 / (2.0 * math.sqrt(q) * (1.0 - q))
    a = (total - b * (m2 + mu) - c * (m3 + m2)) / (1.0 + mu)
    return a, b, c


def form(q: float, top: int, constrained: bool = True) -> np.ndarray:
    a, b, c = coefficients(q, constrained)
    j = np.arange(top)
    return (1.0 - q) * q**j * (a + b * j + c * j * j)


def union_per_diagonal(q: float) -> float:
    """The form's cells per diagonal on some best path, in closed form."""
    a, b, c = coefficients(q)
    mu = q / (1.0 - q)
    m2 = q * (1.0 + q) / (1.0 - q) ** 2
    return a + b * mu + c * m2


def against(r: dict, chances_of: np.ndarray) -> tuple[float, float, int]:
    """Chi-square per class and the worst class, in errors, of the union's measured shares
    against these chances, over the classes measured well (P(j) * 300,000 > 30)."""
    v = np.array([np.nan if x is None else x for x in r["some"]], dtype=float)
    e = np.array([np.nan if x is None else x for x in r["some_error"]], dtype=float)
    p = (1.0 - r["q"]) * r["q"] ** np.arange(len(v))
    ok = np.isfinite(v) & np.isfinite(e) & (e > 0) & (p * 3e5 > 30)
    z = (v[ok] - chances_of[: len(v)][ok]) / e[ok]
    return float(np.mean(z**2)), float(np.max(np.abs(z))), int(ok.sum())


def main() -> None:
    look = json.loads((SOURCE / "scratch/look.json").read_text())
    run = json.loads((SOURCE / "records.jsonl").read_text().splitlines()[-1])["detail"]
    for r in sorted(look + run, key=lambda r: r["q"]):
        q, top = r["q"], len(r["some"])
        f = against(r, form(q, top))
        g = against(r, form(q, top, constrained=False))
        u, ue = r["checks"][2], r["checks_error"][2]
        print(
            f"q {q:4}: union form chi2/class {f[0]:5.2f} worst {f[1]:4.1f} | rival {g[0]:6.2f} "
            f"| union per diagonal {u:.4f} ± {ue:.4f}, form {union_per_diagonal(q):.4f} "
            f"({(u - union_per_diagonal(q)) / ue:+.1f} errors)  [{f[2]} classes]"
        )


if __name__ == "__main__":
    main()
