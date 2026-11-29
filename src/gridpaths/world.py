"""The world: a grid of random numbers, and the best total a path can collect crossing it.

A grid has `rows` rows and `cols` columns, and every cell holds a number. A path starts in one
corner cell and ends in the opposite one, moving one cell at a time, only right or only up. Its
total is the sum of the numbers in the cells it visits, both corners included. The **best
total** is the largest total any such path has.

Two facts make the world easy to measure.

**Every path visits the same number of cells**, rows + cols - 1. So adding a constant to every
number adds the same amount to every path's total, and multiplying every number by a positive
constant multiplies every total by it: the best path stays the best. That is exact, for every
grid (tests/test_world.py). It means a kind of number matters only through its shape, and the
numbers can be **levelled** first: shifted to average 0 and scaled to spread 1.

**The reading.** For levelled numbers the best total grows like the square root of the grid's
area. The reading of a grid is its best total, with levelled numbers, divided by
sqrt(rows * cols). As the grid grows with its proportions fixed, the reading settles to a
number that depends on the kind of number and on the proportions (the direction of travel).
For the two solved kinds, exponential and geometric, it settles to exactly 2 in every
direction (Rost 1981; Johansson 2000). For every kind with a finite spread it settles to 2 as
the grid becomes a thin strip (Martin 2004). What it settles to elsewhere, for any other kind,
is the open problem.

In terms of the usual statement: if the best total with unlevelled numbers of average m and
spread s grows as N * g(x, y) on a grid of x*N rows by y*N columns, the reading settles to
(g(x, y) - m * (x + y)) / (s * sqrt(x * y)). The solved shapes are g = m*(x + y) + 2*s*sqrt(x*y).
"""

from __future__ import annotations

import math

import numpy as np

from gridpaths.kinds import kind


def best_total_of(grid) -> float:
    """The best total over right-and-up paths across a grid given as an array (rows by cols)."""
    grid = np.asarray(grid, dtype=float)
    if grid.ndim != 2 or grid.size == 0:
        raise ValueError("a grid has rows and columns, at least one of each")
    return best_total(iter(grid), grid.shape[1])


def best_total(rows, cols: int) -> float:
    """The best total, taking the grid one row at a time (`rows` yields arrays of `cols` numbers).

    Only one row of best totals is kept, so a large grid needs little memory. If `best[j]` is
    the best total of a path ending in column j of the row above, a path ending in column j of
    this row came up from some column k <= j and then ran right from k to j:

        new[j] = max over k <= j of ( best[k] + w[k] + ... + w[j] )
               = cum[j] + max over k <= j of ( best[k] - cum[k] + w[k] )

    where cum is the running sum of the row. The inner maximum is a running maximum, so each
    row costs a handful of passes over it. tests/test_world.py checks this against the plain
    cell-by-cell rule and against every path listed out.
    """
    best = None
    for w in rows:
        w = np.asarray(w, dtype=float)
        if w.shape != (cols,):
            raise ValueError(f"a row of {cols} numbers was expected, got shape {w.shape}")
        cum = np.cumsum(w)
        if best is None:
            best = cum  # the first row: the only way is along it
        else:
            best = cum + np.maximum.accumulate(best - cum + w)
    if best is None:
        raise ValueError("a grid has at least one row")
    return float(best[-1])


def generator(stream: int, seed: int, *more: int) -> np.random.Generator:
    """The random numbers of one run: a stream of its own for every (stream, seed, more...).

    `stream` names what the run is for (a look, or one question put on the record), `seed` the
    run within it, and `more` whatever else tells runs apart (the grid's size). Streams 1 to
    10,000 are for looks; a question on the record claims fresh ones (`lab seeds claim`).
    """
    return np.random.default_rng([int(stream), int(seed), *(int(m) for m in more)])


def reading(name: str, rows: int, cols: int, stream: int, seed: int, **settings) -> float:
    """The reading of one fresh grid: its best total with levelled numbers of the kind `name`,
    divided by sqrt(rows * cols). The same arguments always give the same grid."""
    rows, cols = int(rows), int(cols)
    if rows < 1 or cols < 1:
        raise ValueError("a grid has at least one row and one column")
    k = kind(name)
    k.check(settings)
    rng = generator(stream, seed, rows, cols)
    total = best_total((k.levelled(rng, cols, **settings) for _ in range(rows)), cols)
    return total / math.sqrt(rows * cols)
