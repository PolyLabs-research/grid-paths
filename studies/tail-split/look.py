"""
A first look, on fresh look streams: does the upper tail or the lower tail move the limit on
the square? Exploratory: it claims nothing.

    python studies/tail-split/look.py         measures (about 40 minutes); measured.json
    python studies/tail-split/look.py read    reads the saved numbers again

**The question** (D15 (b), 2026-12-05). On the square, at a given skewness, the tails move
the limit (stages 13 to 15). The kinds on record cannot say which tail does it. A kind's upper
tail and lower tail mostly differ from the reference kind's in step: a symmetric kind with a
long upper tail has a long lower one.

**The design.** The two-piece kind (`gridpaths.kinds`, "two_piece"): a fair coin chooses an
upper half-kind of scale 1 or a lower one of scale b, mirrored below 0. With b set so the
skewness is 0, a kind X and its mirror image −X have the same spread, skewness and kurtosis,
and their tails swapped. The symmetric kinds on record fix only the sum of the two tails'
effects, since for them the upper and lower tails reach equally far; a mirrored pair splits
it. Calibrated on the symmetric kinds, if all of the effect came from the upper tail, X with an
exponential top and a uniform bottom would read about +0.006 and its mirror about −0.013; if
all of it came from the lower tail, the reverse.

Three pairs on the square, look streams 8001 to 8006:
- exponential above, uniform below, and its mirror;
- exponential above, half-normal below, and its mirror;
- half-normal above, uniform below, and its mirror.

And at skewness 1.3, in the middle where the upper-tail measure of stage 15 says nothing, three
kinds with the same exponential upper half and a lower half that is uniform, half-normal or
exponential (look streams 8007 to 8009). That tests the one-world hint of stage 15 that a long
lower tail pulls the limit down.

Each world: grids of side 100 to 4,800, 100 at each side, read with the power fixed.

**What it showed** (2026-12-05).

- *At skewness 0 the lower tail carries most of the effect.* Each mirrored pair split the
  way the lower tail predicts, not the upper:
  - exponential above and uniform below read −0.0112, and its mirror +0.0025;
  - half-normal above and exponential below read +0.0135, and its mirror +0.0026;
  - half-normal above and uniform below read −0.0124, and its mirror −0.0059.

  Calibrated on the nine symmetric kinds, "only the upper tail" leaves a chi-square of 446
  over the six, and "only the lower tail" 21.6. Fitted freely, the six give 0.0019 × upper
  reach + 0.0092 × lower reach (6.1 over 6).
- *Over all fifteen worlds of skewness 0 on the square*, the reach of the largest and
  smallest of 4,096 numbers fits best: 0.0010 × upper + 0.0064 × lower, chi-square 25.4, the
  worst triangular at +3.2. The reaches of 256, 1,024 and 16,384 give 87.2, 36.7 and 47.0. A
  longer lower tail reads higher: with the spread held at 1, rare low numbers that a best path
  can step round take up spread that the rest would otherwise have.
- *At skewness 1.3 the sign is the other way.* The three kinds with the same exponential
  upper half read −0.0022 (uniform below), −0.0028 (half-normal) and −0.0087 (exponential)
  against the cubic. The longer the lower tail, the lower they read, as the asymmetric Laplace
  did in stage 15. So the lower tail's effect changes sign between skewness 0 and 1.3, or the
  reach is the wrong measure of it there.

All of this was read after the data. Worth registering: the lower-tail rule at skewness 0, on
fresh kinds whose two tails differ.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from research_loop.study import sibling

from gridpaths.asking import FIT_AT, HELDOUT_POOL
from gridpaths.firstorder import direction_factor
from gridpaths.limits import fixed_power_limit, spread_power
from gridpaths.onrecord import worlds
from gridpaths.properties import expected_largest, skewness
from gridpaths.world import reading

HERE = Path(__file__).resolve().parent
SAVED = HERE / "measured.json"  # the look's measurements, committed: write-ups cite them
SIDES = tuple(FIT_AT) + tuple(HELDOUT_POOL)
GRIDS = 100
LOOK_STREAM = 8001
above = sibling(HERE.parent / "above-two" / "look.py", "look")  # cubic
WORLDS = [  # id, kind, settings, proportion; look streams 8001 onwards in this order
    ("e_u", "two_piece", {"up": 2.0, "low": 0.0, "b": 4.14790}, 1.0),
    ("u_e", "two_piece", {"up": 0.0, "low": 2.0, "b": 1 / 4.14790}, 1.0),
    ("e_h", "two_piece", {"up": 2.0, "low": 1.0, "b": 1.81124}, 1.0),
    ("h_e", "two_piece", {"up": 1.0, "low": 2.0, "b": 1 / 1.81124}, 1.0),
    ("h_u", "two_piece", {"up": 1.0, "low": 0.0, "b": 2.29294}, 1.0),
    ("u_h", "two_piece", {"up": 0.0, "low": 1.0, "b": 1 / 2.29294}, 1.0),
    ("m_eu", "two_piece", {"up": 2.0, "low": 0.0, "b": 1.5046}, 1.0),
    ("m_eh", "two_piece", {"up": 2.0, "low": 1.0, "b": 0.79546}, 1.0),
    ("m_ee", "two_piece", {"up": 2.0, "low": 2.0, "b": 0.50908}, 1.0),
]
SYMMETRIC = ("uniform", "triangular", "logistic", "laplace", "student_t", "generalized_normal")


def measure(name: str, settings: dict, proportion: float, stream: int, grids: int = GRIDS):
    root = math.sqrt(proportion)
    sides = {}
    for side in SIDES:
        rows, cols = max(1, round(side * root)), max(1, round(side / root))
        y = np.array([reading(name, rows, cols, stream, seed, **settings)
                      for seed in range(1, grids + 1)])  # fmt: skip
        sides[side] = (float(y.mean()), float(y.std(ddof=1) / math.sqrt(len(y))), len(y))
    fit = fixed_power_limit(sides)
    sp = spread_power(sides)
    v = direction_factor(proportion)
    return {"limit": fit["limit"], "error": fit["error"], "chi2": fit["chi2"], "dof": fit["dof"],
            "c": (2.0 - fit["limit"]) / v, "c_error": fit["error"] / v,
            "spread_power": sp[0], "spread_power_error": sp[1],
            "sides": {str(s): list(v) for s, v in sides.items()}}  # fmt: skip


def reference(s: float) -> tuple[str, dict]:
    return ("normal", {}) if s <= 1e-9 else ("gamma", {"shape": 4.0 / s**2})


def mirror(kind: str, settings: dict) -> tuple[str, dict]:
    if kind == "two_piece":
        return kind, {"up": settings["low"], "low": settings["up"], "b": 1.0 / settings["b"]}
    return kind, settings  # the symmetric kinds are their own mirror


def reach(kind: str, settings: dict, n: int = 1024) -> tuple[float, float]:
    """(upper, lower): how much further the largest of n reaches above, and the smallest of n
    below, than the reference kind's of the same skewness. The smallest of n of X is minus the
    largest of n of its mirror; the gamma reference's lower end is computed the same way."""
    s = max(skewness(kind, **settings), 0.0)
    rk, rs = reference(s)
    top = expected_largest(kind, n, **settings) - expected_largest(rk, n, **rs)
    mk, ms = mirror(kind, settings)
    if rk == "normal":
        ref_bottom = expected_largest("normal", n)
    else:  # the gamma kind's smallest of n, from its quantile near 0
        from scipy import integrate

        from gridpaths.firstorder import quantile

        q = quantile(rk, **rs)
        smallest, _ = integrate.quad(lambda e: float(q(e)) * n * math.exp(-n * e), 1e-12,
                                     60.0 / n, limit=800)  # fmt: skip
        ref_bottom = -smallest
    bottom = expected_largest(mk, n, **ms) - ref_bottom
    return top, bottom


def symmetric_rows() -> list[dict]:
    out = [w for w in worlds() if w["proportion"] == 1.0 and w["read"]
           and w["kind"] in SYMMETRIC]  # fmt: skip
    for study in ("tails", "tail-measure"):
        record = json.loads((HERE.parent / study / "records.jsonl").read_text().splitlines()[-1])
        for d in record["detail"]:
            if d["world"] in SYMMETRIC or (
                d["world"] == "beta" and d["settings"]["a"] == d["settings"]["b"]
            ):
                out.append({"kind": d["world"], "settings": d["settings"], "limit": d["limit"],
                            "error": d["error"]})  # fmt: skip
    return out


def zero_rows() -> list[tuple[str, dict, float, float]]:
    """The fifteen worlds of skewness 0 on the square: kind, settings, limit, error."""
    out = json.loads(SAVED.read_text())
    rows = [(w["kind"], w["settings"], w["limit"], w["error"]) for w in symmetric_rows()]
    rows += [(name, settings, out[wid]["limit"], out[wid]["error"])
             for wid, name, settings, _ in WORLDS if not wid.startswith("m_")]  # fmt: skip
    return rows


def fit_zero(n: int = 4096):
    """limit - bell = a x upper reach + c x lower reach over the fifteen worlds: ((a, c), their
    covariance, chi-square, degrees of freedom)."""
    bell, bell_error = above.cubic(0.0, 1.0)
    rows = zero_rows()
    y = np.array([r[2] - bell for r in rows])
    e = np.hypot([r[3] for r in rows], bell_error)
    X = np.array([reach(r[0], r[1], n) for r in rows])
    A = X / e[:, None]
    cov = np.linalg.inv(A.T @ A)
    coef = cov @ A.T @ (y / e)
    return coef, cov, float(np.sum(((y - X @ coef) / e) ** 2)), len(rows) - 2


def main() -> None:
    if sys.argv[1:] != ["read"]:
        out = {}
        for n, (wid, name, settings, proportion) in enumerate(WORLDS):
            start = time.time()
            out[wid] = measure(name, settings, proportion, LOOK_STREAM + n)
            print(f"  {wid}: {time.time() - start:.0f} s")
            sys.stdout.flush()
        SAVED.parent.mkdir(exist_ok=True)
        SAVED.write_text(json.dumps(out))
    out = json.loads(SAVED.read_text())
    bell = above.cubic(0.0, 1.0)[0]
    # calibrate on the symmetric kinds: there the upper reach is minus the lower reach
    sym = symmetric_rows()
    x = np.array([reach(w["kind"], w["settings"])[0] for w in sym])
    y = np.array([w["limit"] - bell for w in sym])
    e = np.array([w["error"] for w in sym])
    alpha = float(np.sum(x * y / e**2) / np.sum(x * x / e**2))
    print(f"symmetric kinds on record: {len(sym)}; limit - bell = {alpha:.4f} x upper reach, "
          f"chi-square {np.sum(((y - alpha * x) / e) ** 2):.1f}")  # fmt: skip
    rows = []
    for wid, name, settings, _ in WORLDS:
        r = out[wid]
        s = skewness(name, **settings)
        base, base_error = above.cubic(max(s, 0.0), 1.0)
        top, bottom = reach(name, settings)
        rows.append((wid, s, r["limit"] - base, math.hypot(r["error"], base_error), top, bottom))
        print(f"{wid:5s} s {s:+.2f} found {r['limit']:.4f} ± {r['error']:.4f} cubic {base:.4f} "
              f"minus cubic {r['limit'] - base:+.4f} upper reach {top:+.3f} lower reach "
              f"{bottom:+.3f}  upper-only {alpha * top:+.4f}  "
              f"lower-only {alpha * bottom:+.4f}")  # fmt: skip
    pairs = [r for r in rows if not r[0].startswith("m_")]
    X = np.array([[r[4], r[5]] for r in pairs])
    Y = np.array([r[2] for r in pairs])
    E = np.array([r[3] for r in pairs])
    coef, *_ = np.linalg.lstsq(X / E[:, None], Y / E, rcond=None)
    print(f"the six at skewness 0: limit - bell = {coef[0]:+.4f} x upper + {coef[1]:+.4f} x lower "
          f"reach, chi-square {np.sum(((Y - X @ coef) / E) ** 2):.1f} over 6")  # fmt: skip
    for label, c in (("upper only", (alpha, 0.0)), ("lower only", (0.0, alpha))):
        chi = np.sum(((Y - X @ np.array(c)) / E) ** 2)
        print(f"  {label}, calibrated on the symmetric kinds: chi-square {chi:.1f} over 6")
    # all fifteen worlds of skewness 0 on the square: the symmetric ones and the six
    zero = [(w["kind"], w["settings"], w["limit"], w["error"]) for w in sym]
    zero += [(name, settings, out[wid]["limit"], out[wid]["error"])
             for wid, name, settings, _ in WORLDS if not wid.startswith("m_")]  # fmt: skip
    y = np.array([z[2] - bell for z in zero])
    e = np.hypot([z[3] for z in zero], above.cubic(0.0, 1.0)[1])
    for n in (256, 1024, 4096, 16384):
        X = np.array([reach(z[0], z[1], n) for z in zero])
        c, *_ = np.linalg.lstsq(X / e[:, None], y / e, rcond=None)
        res = (y - X @ c) / e
        worst = max(range(len(res)), key=lambda i: abs(res[i]))
        print(f"all {len(zero)} at skewness 0, reach of {n}: {c[0]:+.4f} x upper + {c[1]:+.4f} x "
              f"lower, chi-square {np.sum(res**2):.1f}; worst {zero[worst][0]} "
              f"{res[worst]:+.1f}")  # fmt: skip


if __name__ == "__main__":
    main()
