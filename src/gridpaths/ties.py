"""Best paths that tie, in worlds of whole numbers.

In a world of whole numbers many right-and-up paths share the best total, so "the best path"
is not one path. Two sets of cells stand in for it:

- the cells on SOME best path (their union), and
- the cells on EVERY best path: those a best path cannot avoid, which are exactly the cells
  that are the only best-path cell on their anti-diagonal (every path visits each
  anti-diagonal once).

**The slope of the limit.** Move a whole-number kind a little along a family, so that the
chance F(j) of a number j or less falls by c_j per unit of the family's knob, with every
cell's uniform number kept. Cells near the top of each class step up by one. A step up on a
cell that lies on some best path raises the best total by one; anywhere else it raises
nothing. So, to first order, the best total per anti-diagonal rises at the rate

    rate  =  sum over j of  (cells of number j on some best path, per diagonal) * c_j / P(j),

provided the cells that step are few and far apart, which they are for a small move. Moving
the other way, a step down costs one only on a cell that every best path uses, giving the
rate from those cells at the bottom of each class,

    sum over j of  (cells of number j + 1 on every best path, per diagonal) * c_j / P(j + 1).

**The two are the same number** (`exact identity`, below). Raise a cell of number j that lies
on some best path by one: the best total rises by one, and every best path of the new grid
passes through that cell. Lower it again and it lies on some best path. So grids with such a
cell of number j and grids with an unavoidable cell of number j + 1 at the same place match
one to one, and their chances differ by P(j + 1) / P(j). On average, at any size,

    (cells of number j + 1 on every best path)  =  P(j + 1) / P(j)  *  (cells of number j on
                                                                      some best path).

So the tie-aware argument gives one slope from either side: no corner.
"""

from __future__ import annotations

import numpy as np

from gridpaths.geodesic import best_path, best_totals


def numbers(u: np.ndarray, cdf: np.ndarray) -> np.ndarray:
    """Whole numbers with these uniform numbers: the number j with F(j - 1) <= u < F(j)
    (the quantile coupling). `cdf` holds F(0), F(1), ... far enough out."""
    return np.searchsorted(cdf, u, side="right").astype(float)


def on_some(grid: np.ndarray) -> np.ndarray:
    """Which cells lie on some best path: the best total to the cell and from it add up to
    the grid's best total."""
    grid = np.asarray(grid, dtype=float)
    forward = best_totals(grid)
    backward = best_totals(grid[::-1, ::-1])[::-1, ::-1]
    return forward + backward - grid == forward[-1, -1]


def diagonals(shape: tuple[int, int]) -> np.ndarray:
    """The anti-diagonal of each cell: its row plus its column."""
    return np.add.outer(np.arange(shape[0]), np.arange(shape[1]))


def on_every(some: np.ndarray) -> np.ndarray:
    """Which cells every best path passes: those alone on their anti-diagonal among the cells
    on some best path."""
    diag = diagonals(some.shape)
    count = np.bincount(diag[some], minlength=sum(some.shape) - 1)
    return some & (count[diag] == 1)


def tallies(grid: np.ndarray, middle: float = 0.5, top: int = 64) -> dict:
    """Per anti-diagonal, over the middle part of the grid's anti-diagonals (that fraction of
    them, away from the corners): how many cells of each number 0 to top - 1 lie on some best
    path, on every best path, and on the leftmost best path (`geodesic.best_path`)."""
    grid = np.asarray(grid, dtype=float)
    n = sum(grid.shape) - 1
    drop = int(round(n * (1.0 - middle) / 2.0))
    lo, hi = drop, n - drop
    diag = diagonals(grid.shape)
    inside = (diag >= lo) & (diag < hi)
    some = on_some(grid)
    every = on_every(some)
    path = np.array(best_path(grid))
    keep = (path.sum(axis=1) >= lo) & (path.sum(axis=1) < hi)
    on_path = grid[path[keep, 0], path[keep, 1]]

    def count(values: np.ndarray) -> np.ndarray:
        clipped = np.minimum(values, top - 1).astype(int)
        return np.bincount(clipped, minlength=top)[:top] / (hi - lo)

    return {
        "some": count(grid[some & inside]),
        "every": count(grid[every & inside]),
        "left": count(on_path),
        "diagonals": hi - lo,
    }


def rate(some: np.ndarray, every: np.ndarray, crossing: np.ndarray, chance: np.ndarray) -> float:
    """The tie-aware rate at which the best total per anti-diagonal moves: the average of the
    two forms above, which have one expectation and are less noisy together (a cluster of
    tied cells raises one and lowers the other). `crossing` is c_j, `chance` is P(j), both
    for j = 0, 1, ...; `some` and `every` are per-diagonal tallies of the same length."""
    j = min(len(some), len(crossing), len(chance)) - 1
    up = float(np.sum(some[:j] * crossing[:j] / chance[:j]))
    down = float(np.sum(every[1 : j + 1] * crossing[:j] / chance[1 : j + 1]))
    return (up + down) / 2.0


def path_rates(left: np.ndarray, crossing: np.ndarray, chance: np.ndarray) -> tuple[float, float]:
    """The same two forms over the leftmost best path alone: what one best path gains as the
    numbers step up, and loses as they step down. They bracket the slope and are not it."""
    j = min(len(left), len(crossing), len(chance)) - 1
    up = float(np.sum(left[:j] * crossing[:j] / chance[:j]))
    down = float(np.sum(left[1 : j + 1] * crossing[:j] / chance[1 : j + 1]))
    return up, down


def slope(
    per_diagonal: float, limit: float, d_mean: float, d_spread: float, spread: float
) -> float:
    """The slope of the levelled limit along the family, from the rate at which the best total
    per anti-diagonal moves, on a square grid: the levelled limit is
    (g - 2 * mean) / spread, with g twice the best path's number per diagonal."""
    return (2.0 * per_diagonal - 2.0 * d_mean - limit * d_spread) / spread
