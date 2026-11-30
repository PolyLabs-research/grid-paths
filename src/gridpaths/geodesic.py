"""The numbers the best path collects.

`best_path` finds the best right-and-up path itself, not only its total, by keeping every
cell's best total and walking back from the far corner. In the exponential world this gives
the kind of number a best path is made of, which is not the kind the grid is made of: the
path seeks out large numbers.
"""

from __future__ import annotations

import numpy as np


def best_totals(grid: np.ndarray) -> np.ndarray:
    """The best total of a path ending in each cell (the whole table `world.best_total`
    keeps one row of)."""
    grid = np.asarray(grid, dtype=float)
    out = np.empty_like(grid)
    out[0] = np.cumsum(grid[0])
    for i in range(1, grid.shape[0]):
        cum = np.cumsum(grid[i])
        out[i] = cum + np.maximum.accumulate(out[i - 1] - cum + grid[i])
    return out


def best_path(grid: np.ndarray) -> list[tuple[int, int]]:
    """The cells of a best path, from the first corner to the last. Where two paths tie (which
    numbers drawn from a continuous kind never do) the one that came from the left is taken."""
    totals = best_totals(grid)
    i, j = grid.shape[0] - 1, grid.shape[1] - 1
    path = [(i, j)]
    while i or j:
        if i == 0 or (j > 0 and totals[i, j - 1] >= totals[i - 1, j]):
            j -= 1
        else:
            i -= 1
        path.append((i, j))
    return path[::-1]


def collected(grid: np.ndarray, middle: float = 1.0) -> np.ndarray:
    """The numbers in the cells of a best path, in order. With `middle` below 1, only the
    middle part of the path (that fraction of it), away from the two corners, where a path
    has less choice."""
    grid = np.asarray(grid, dtype=float)
    path = best_path(grid)
    drop = int(round(len(path) * (1.0 - middle) / 2.0))
    cells = path[drop : len(path) - drop] if drop else path
    return np.array([grid[i, j] for i, j in cells])
