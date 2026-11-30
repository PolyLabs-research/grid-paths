"""
A first look: what the geometric world's best paths collect, and what that says about the
slope of the limit for whole-number kinds near it. Exploratory.

    python studies/geometric/look.py

**What is asked.** D6 (b). Stage 4's formula fails for whole-number kinds, and they read
below continuous kinds of the same skewness. Their solved world is the geometric one, where
what the best path collects is not known (Martin, Sly and Zhang pose it as open). In a
whole-number world best paths tie, so there is no single best path, and the first-order
argument splits in two: raising some numbers, the best total gains at least what one best
path gains; lowering them, it loses at most what that path loses. The slope lies between.

**What is read**, geometric worlds of q = 0.5 (and the negative binomial kinds of r near 1
through them), all built from one table of uniform numbers per grid, so that neighbouring
kinds share their grids and their difference is measured with little noise:

1. Along the geometric world's best paths: the share of each whole number on the leftmost
   best path, on some best path, and on every best path (one cell to an anti-diagonal).
   The identity: the leftmost path's levelled average is 1 (the world reads 2).
2. The slope along the geometric family itself (q moved a little), whose answer is known to
   be 0: the measured slope from shared grids, and the two one-sided rates of the leftmost
   path, whose average I worked out to be exactly the true slope.
3. The slope along the negative binomial kinds at r = 1: the measured one-sided slopes from
   shared grids (r = 1 + d and 1 - d), against the leftmost path's two one-sided rates, and
   their average.

**What it showed, part 1: the geometric world** (2026-11-30; stream 7301; grids of side 100
to 3,200, 4,000 to 60 of them; about 19 minutes at half a core; the first run pooled the
tallies over sizes, the second carried them to an endless grid, and only the second is
quoted).

- Checks: the world reads 1.9978 ± 0.0019 (it is 2); the leftmost best path's average
  number is 2.4130 ± 0.0020 (it must be 2.4142).
- Best paths tie a great deal and in the same way at every size: about 1.29 cells per
  diagonal lie on some best path, and on 77% of diagonals all best paths pass one cell.
- One best path does not give the slope. Along the geometric family itself (true slope 0)
  the leftmost path's one-sided rates give -2.003 ± 0.006 going up and +1.993 ± 0.012 going
  down; along the negative binomial kinds at r = 1, -0.529 and +0.383, where the slopes
  measured from shared grids are about -0.07 (one-sided: up -0.096 ± 0.012, -0.069 ± 0.008,
  -0.066 ± 0.005 and down -0.059 ± 0.012, -0.066 ± 0.008, -0.080 ± 0.005 for r moved by
  0.05, 0.1, 0.2).
- An exact fact, with a proof (worked out during this look): raise a cell of number j that
  lies on some best path by 1, and every best path of the new grid passes through it; lower
  it again and it lies on some best path. So, on average and at any size, the cells of number
  j + 1 on every best path are P(j + 1) / P(j) times the cells of number j on some best path,
  for any whole-number kind. Checked on 23,000 small grids, within the noise. It means that
  the two one-sided slopes the tie-aware argument gives are equal: no corner, in any
  direction.
- The tie-aware slopes: along the geometric family, from cells on some best path +0.03 ±
  0.13 and from cells on every best path -0.08 ± 0.14 (true 0); along the negative binomial
  kinds -0.066 ± 0.027 and -0.086 ± 0.028 (measured about -0.07). Right where the answer is
  known, close to the measured slope where it is not, and far noisier than I would like.
- Not exact, though it looked it: the class-by-class tallies of "some best path" are close
  to the average of the leftmost path's at j and (rescaled) at j + 1, which would make the
  slope the average of the leftmost path's two one-sided rates (-0.073 here, and exactly 0
  along the family, as I worked out). On small grids it is off by 3% (geometric, side 12)
  and 19% (Poisson, side 20), so it is set aside.

**What it showed, part 2: Poisson numbers of mean 2** (`python look.py poisson`; stream
7311; about 11 minutes), an unsolved world.

- Checks: it reads 1.8474 ± 0.0015 (1.846 on the record); the leftmost path's average is
  3.3055 ± 0.0015, where twice its levelled value must be the limit (3.3063).
- About 1.30 cells per diagonal lie on some best path. For Poisson numbers moving the mean
  makes every number step up with the same chance, so the tie-aware rate is simply that
  count, and by the identity also the sum of the numbers on unavoidable cells over the mean
  (1.2987 ± 0.0189 and 1.3211 ± 0.0191: the same within the noise).
- Measured slope per unit of the mean, from shared grids: -0.0266, -0.0249, -0.0234 (the mean
  moved by 0.1, 0.2, 0.4 either side; errors 0.005 to 0.0016).
- Tie-aware, each form alone: -0.039 ± 0.027 and -0.008 ± 0.027. The leftmost path alone:
  -0.462 going up, +0.461 going down, and their average -0.0003, which is wrong by 0.025.

**Part 3: the two forms averaged** (`python look.py both`, the same streams). The two
tie-aware forms have one expectation, and a cluster of tied cells raises one and lowers the
other, so their average per grid is far steadier:

- Poisson mean 2: -0.0213 ± 0.0028, against the measured -0.025 to -0.023.
- Geometric q = 0.5 along the negative binomial r: -0.0764 ± 0.0024, against the measured
  -0.068 to -0.077.
- Geometric q = 0.5 along its own family: -0.021 ± 0.013, against the known 0 (1.7 errors),
  with values by grid size drifting from -0.21 to -0.03: the weakest of the three.

What would count against it: a fresh tie-aware slope more than three errors from the slope
measured on shared grids, in worlds not looked at. Worth registering (`study.py`): two
Poisson worlds, a geometric world along r, and a geometric world along its own family.
"""

from __future__ import annotations

import math
import sys
import time

import numpy as np
from scipy import stats

from gridpaths.geodesic import best_totals
from gridpaths.limits import fixed_power_limit
from gridpaths.world import generator

Q = 0.5
SIDES = (100, 200, 400, 800, 1600, 3200)
GRIDS = {100: 4000, 200: 2000, 400: 1000, 800: 500, 1600: 250, 3200: 60}
LOOK_STREAM = 7301
STEPS = (0.05, 0.1, 0.2)  # how far r is moved either side (q by a quarter of that, times q)
TOP = 24  # whole numbers 0 to TOP - 1 are tallied one by one; the rest together


def table(r: float, q: float) -> np.ndarray:
    """The chance of each whole number or less, for the negative binomial kind (failures
    before the r-th success, each trial failing with chance q); r = 1 is geometric."""
    kind = stats.nbinom(r, 1.0 - q)
    top = int(kind.isf(1e-17)) + 2
    return kind.cdf(np.arange(top))


def numbers(u: np.ndarray, cdf: np.ndarray) -> np.ndarray:
    """The whole numbers with these uniform numbers (the quantile coupling)."""
    return np.searchsorted(cdf, u, side="right").astype(float)


def levelled_total(w: np.ndarray, r: float, q: float) -> float:
    """The best total of a grid of numbers of NB(r, q), levelled, over sqrt(area)."""
    rows, cols = w.shape
    mean, spread = r * q / (1.0 - q), math.sqrt(r * q) / (1.0 - q)
    best = best_totals(w)[-1, -1]
    return (best - (rows + cols - 1) * mean) / (spread * math.sqrt(rows * cols))


def leftmost(totals: np.ndarray) -> list[tuple[int, int]]:
    i, j = totals.shape[0] - 1, totals.shape[1] - 1
    path = [(i, j)]
    while i or j:
        if i == 0 or (j > 0 and totals[i, j - 1] >= totals[i - 1, j]):
            j -= 1
        else:
            i -= 1
        path.append((i, j))
    return path[::-1]


def on_some(w: np.ndarray) -> np.ndarray:
    """Which cells lie on some best path: the best total to the cell and from it add up."""
    forward = best_totals(w)
    backward = best_totals(w[::-1, ::-1])[::-1, ::-1]
    return forward + backward - w == forward[-1, -1]


def one_grid(u: np.ndarray, side: int) -> dict:
    """Everything this look reads from one table of uniform numbers."""
    g = numbers(u, table(1.0, Q))
    totals = best_totals(g)
    path = leftmost(totals)
    lo, hi = len(path) // 4, len(path) - len(path) // 4
    cells = path[lo:hi]
    rows = np.array([c[0] for c in cells])
    cols = np.array([c[1] for c in cells])
    out: dict = {"left": np.bincount(np.minimum(g[rows, cols], TOP).astype(int), minlength=TOP + 1)}
    some = on_some(g)
    # the middle half of the anti-diagonals: cells (i, j) with i + j in that range
    diag = np.add.outer(np.arange(side), np.arange(side))
    middle = (diag >= lo) & (diag < hi)
    per_diag = np.bincount(diag[some & middle], minlength=2 * side - 1)
    alone = some & middle & (per_diag[diag] == 1)  # the only best-path cell on its diagonal
    out["some"] = np.bincount(np.minimum(g[some & middle], TOP).astype(int), minlength=TOP + 1)
    out["every"] = np.bincount(np.minimum(g[alone], TOP).astype(int), minlength=TOP + 1)
    out["cells"] = hi - lo
    # the slopes the tallies imply, from this grid alone (carried to an endless grid in main)
    own = OWN[:TOP]
    for direction in ("q", "r"):
        c = CROSSING[direction]
        for name in ("left", "some", "every"):
            dens = out[name][:TOP] / (hi - lo)
            up = float(np.sum(dens * c / own))
            down = float(np.sum(dens[1:] * c[:-1] / own[1:]))
            out[f"theory {direction} up {name}"] = slope_from(up, direction)
            out[f"theory {direction} down {name}"] = slope_from(down, direction)
    out["path average"] = float(np.sum(np.arange(TOP) * out["left"][:TOP]) / (hi - lo))
    for direction in ("q", "r"):  # the two tie-aware rates have one expectation: average them
        out[f"theory {direction} both"] = (
            out[f"theory {direction} up some"] + out[f"theory {direction} down every"]
        ) / 2.0
    out["reading"] = levelled_total(g, 1.0, Q)
    for d in STEPS:
        for name, r, q in (
            ("r+", 1 + d, Q),
            ("r-", 1 - d, Q),
            ("q+", 1.0, Q * (1 + d / 4)),
            ("q-", 1.0, Q * (1 - d / 4)),
        ):
            moved = numbers(u, table(r, q))
            out[f"{name}{d}"] = levelled_total(moved, r, q)
            # what the leftmost path of the geometric world gains or loses, levelled the same way
            mean, spread = r * q / (1.0 - q), math.sqrt(r * q) / (1.0 - q)
            on_path = moved[[c[0] for c in path], [c[1] for c in path]].sum()
            out[f"path {name}{d}"] = (on_path - len(path) * mean) / (spread * side)
    return out


def by_side(values, sides: dict, side: int) -> None:
    v = np.asarray(values, dtype=float)
    sides[side] = (float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), len(v))


def crossing(direction: str) -> np.ndarray:
    """c_j = -dF(j): how fast the chance of j or less falls as the kind moves (per unit of r,
    or of q), at the geometric kind, for j = 0 to TOP - 1."""
    j = np.arange(TOP)
    if direction == "q":  # F(j) = 1 - q**(j + 1)
        return (j + 1) * Q**j
    h = 1e-6
    return -(stats.nbinom(1 + h, 1 - Q).cdf(j) - stats.nbinom(1 - h, 1 - Q).cdf(j)) / (2 * h)


def slope_from(rate: float, direction: str) -> float:
    """The slope of the levelled limit from the rate at which the per-diagonal number on the
    best path moves (per unit of r or q), at the geometric kind, where the limit is 2."""
    mean, spread = Q / (1 - Q), math.sqrt(Q) / (1 - Q)
    if direction == "q":
        d_mean, d_spread = 1 / (1 - Q) ** 2, (1 + Q) / (2 * math.sqrt(Q) * (1 - Q) ** 2)
    else:
        d_mean, d_spread = mean, spread / 2.0
    return (2.0 * rate - 2.0 * d_mean - 2.0 * d_spread) / spread


OWN = stats.geom(1.0 - Q, loc=-1).pmf(np.arange(TOP + 1))
CROSSING = {d: crossing(d) for d in ("q", "r")}


def main() -> None:
    kind = stats.geom(1.0 - Q, loc=-1)
    own = kind.pmf(np.arange(TOP))
    tally = {k: np.zeros(TOP + 1) for k in ("left", "some", "every")}
    diagonals = 0
    keys = ["reading"] + [
        f"{p}{n}{d}" for d in STEPS for n in ("r+", "r-", "q+", "q-") for p in ("", "path ")
    ]
    absolute = ["path average"] + [
        f"theory {d} {s} {n}"
        for d in ("q", "r")
        for s in ("up", "down")
        for n in ("left", "some", "every")
    ]
    absolute += ["theory q both", "theory r both"]
    keys += absolute
    sides: dict = {k: {} for k in keys}
    for side in SIDES:
        start = time.time()
        rows = []
        for seed in range(1, GRIDS[side] + 1):
            rng = generator(LOOK_STREAM, seed, side, side)
            rows.append(one_grid(rng.random((side, side)), side))
        base = np.array([r["reading"] for r in rows])
        for k in keys:
            vals = np.array([r[k] for r in rows])
            by_side(vals if k == "reading" or k in absolute else vals - base, sides[k], side)
        for k in tally:
            tally[k] += sum(r[k] for r in rows)
        cells = sum(r["cells"] for r in rows)
        diagonals += cells
        some = sum(r["some"].sum() for r in rows) / cells
        alone = sum(r["every"].sum() for r in rows) / cells
        print(
            f"side {side}: {GRIDS[side]} grids in {time.time() - start:.0f} s; cells on some "
            f"best path per diagonal {some:.3f}; diagonals where all best paths meet {alone:.3f}"
        )
        sys.stdout.flush()
    lim = fixed_power_limit(sides["reading"])
    print(f"the geometric world's limit {lim['limit']:.4f} ± {lim['error']:.4f} (it is 2)")
    print()
    density = {k: tally[k][:TOP] / diagonals for k in tally}  # per diagonal, class by class
    pa = fixed_power_limit(sides["path average"])
    print(f"the leftmost path's average number {pa['limit']:.4f} ± {pa['error']:.4f} "
          f"(it must be {(Q + math.sqrt(Q)) / (1 - Q):.4f})")  # fmt: skip
    print("the slopes the tallies imply, each carried to an endless grid [by side]")
    for k in absolute[1:]:
        f = fixed_power_limit(sides[k])
        by = ", ".join(f"{sides[k][s][0]:+.3f}" for s in SIDES)
        print(f"  {k:24s} {f['limit']:+.4f} ± {f['error']:.4f}   [{by}]")
    print()
    print("slopes at the geometric kind: measured from shared grids (endless grid), beside the")
    print("rates of: the leftmost path, cells on some best path (up), on every best path (down)")
    for direction in ("q", "r"):
        c = crossing(direction)
        top = {k: float(np.sum(density[k] * c / own)) for k in density}  # values rising
        bottom = {k: float(np.sum(density[k][1:] * c[:-1] / own[1:])) for k in density}  # falling
        print(
            f"  along {direction}: theory up (some) {slope_from(top['some'], direction):+.4f}, "
            f"down (every) {slope_from(bottom['every'], direction):+.4f}; leftmost path up "
            f"{slope_from(top['left'], direction):+.4f}, down "
            f"{slope_from(bottom['left'], direction):+.4f}"
        )
        for d in STEPS:
            unit = d if direction == "r" else Q * d / 4
            up = fixed_power_limit(sides[f"{direction}+{d}"])
            down = fixed_power_limit(sides[f"{direction}-{d}"])
            pup = fixed_power_limit(sides[f"path {direction}+{d}"])
            pdown = fixed_power_limit(sides[f"path {direction}-{d}"])
            print(
                f"    moved by {unit:g}: measured up {up['limit'] / unit:+.4f} ± "
                f"{up['error'] / unit:.4f}, down {-down['limit'] / unit:+.4f} ± "
                f"{down['error'] / unit:.4f}; leftmost path up {pup['limit'] / unit:+.4f}, "
                f"down {-pdown['limit'] / unit:+.4f}"
            )
    print()
    print("what the best paths collect, per diagonal, beside the kind itself")
    print("  number   kind     leftmost   some      every")
    for k in range(12):
        print(
            f"  {k:>6}   {own[k]:.4f}   {density['left'][k]:.4f}     "
            f"{density['some'][k]:.4f}    {density['every'][k]:.4f}"
        )
    j = np.arange(TOP)
    print(
        f"  leftmost path's average {np.sum(j * density['left']):.4f} "
        f"(it tends to {(Q + math.sqrt(Q)) / (1 - Q):.4f})"
    )


# ----------------------------------------------------------------------------- part 2: Poisson
#
# Run with `python studies/geometric/look.py poisson`. Poisson numbers of mean LAMBDA, an
# unsolved world. Moving the mean moves the chance of j or less by minus the chance of j
# itself, so every cell, whatever its number, steps up with the same small chance: the
# theory's rate is just the number of cells per diagonal on some best path (and, by the
# exact identity, the sum of the numbers on cells where all best paths meet, over LAMBDA).

LAMBDA = 2.0
P_SIDES = (100, 200, 400, 800, 1600, 3200)
P_GRIDS = {100: 4000, 200: 2000, 400: 1000, 800: 500, 1600: 250, 3200: 60}
P_STREAM = 7311
P_STEPS = (0.1, 0.2, 0.4)  # the mean moved by this much either side


def poisson_table(mean: float) -> np.ndarray:
    kind = stats.poisson(mean)
    top = int(mean + 20.0 * math.sqrt(mean) + 30.0)  # far past any number drawn
    return kind.cdf(np.arange(top))


def poisson_levelled(w: np.ndarray, mean: float) -> float:
    rows, cols = w.shape
    best = best_totals(w)[-1, -1]
    return (best - (rows + cols - 1) * mean) / (math.sqrt(mean) * math.sqrt(rows * cols))


def poisson_slope(rate: float, reading: float) -> float:
    """The slope of the levelled limit per unit of the mean, from the rate at which the
    per-diagonal number on the best path moves, given the limit itself."""
    return (2.0 * rate - 2.0 - reading / (2.0 * math.sqrt(LAMBDA))) / math.sqrt(LAMBDA)


def poisson_grid(u: np.ndarray, side: int) -> dict:
    g = numbers(u, poisson_table(LAMBDA))
    totals = best_totals(g)
    path = leftmost(totals)
    lo, hi = len(path) // 4, len(path) - len(path) // 4
    cells = np.array(path[lo:hi])
    on_path = g[cells[:, 0], cells[:, 1]]
    some = on_some(g)
    diag = np.add.outer(np.arange(side), np.arange(side))
    middle = (diag >= lo) & (diag < hi)
    per_diag = np.bincount(diag[some & middle], minlength=2 * side - 1)
    every = some & middle & (per_diag[diag] == 1)
    n = hi - lo
    reading = poisson_levelled(g, LAMBDA)
    out = {
        "reading": reading,
        "some per diagonal": float((some & middle).sum()) / n,
        "every sum over mean": float(g[every].sum()) / n / LAMBDA,
        "path average": float(on_path.mean()),
    }
    out["theory some"] = poisson_slope(out["some per diagonal"], reading)
    out["theory every"] = poisson_slope(out["every sum over mean"], reading)
    out["theory both"] = (out["theory some"] + out["theory every"]) / 2.0
    out["theory left up"] = poisson_slope(1.0, reading)  # one path cell per diagonal
    out["theory left down"] = poisson_slope(out["path average"] / LAMBDA, reading)
    for d in P_STEPS:
        for name, mean in (("+", LAMBDA + d), ("-", LAMBDA - d)):
            out[f"{name}{d}"] = poisson_levelled(numbers(u, poisson_table(mean)), mean) - reading
    return out


def poisson_main() -> None:
    keys = None
    sides: dict = {}
    for side in P_SIDES:
        start = time.time()
        rows = [
            poisson_grid(generator(P_STREAM, seed, side, side).random((side, side)), side)
            for seed in range(1, P_GRIDS[side] + 1)
        ]
        keys = keys or list(rows[0])
        for k in keys:
            by_side([r[k] for r in rows], sides.setdefault(k, {}), side)
        print(f"side {side}: {P_GRIDS[side]} grids in {time.time() - start:.0f} s; cells on some "
              f"best path per diagonal {sides['some per diagonal'][side][0]:.4f}")  # fmt: skip
        sys.stdout.flush()
    print()
    print(f"Poisson numbers of mean {LAMBDA:g}, each measure carried to an endless grid [by side]")
    for k in keys:
        if k[0] in "+-":
            continue
        f = fixed_power_limit(sides[k])
        by = ", ".join(f"{sides[k][s][0]:+.4f}" for s in P_SIDES)
        print(f"  {k:22s} {f['limit']:+.4f} ± {f['error']:.4f}   [{by}]")
    print("measured slopes per unit of the mean, from shared grids (endless grid)")
    for d in P_STEPS:
        up, down = fixed_power_limit(sides[f"+{d}"]), fixed_power_limit(sides[f"-{d}"])
        central = (up["limit"] - down["limit"]) / (2 * d)
        u, ue, w, we = up["limit"] / d, up["error"] / d, -down["limit"] / d, down["error"] / d
        print(f"  moved by {d:g}: up {u:+.4f} ± {ue:.4f}, down {w:+.4f} ± {we:.4f}, "
              f"central {central:+.4f}")  # fmt: skip


if __name__ == "__main__":
    if sys.argv[1:] == ["poisson"]:
        poisson_main()
    elif sys.argv[1:] == ["both"]:
        main()
        print()
        poisson_main()
    else:
        main()
