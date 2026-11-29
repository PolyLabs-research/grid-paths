"""An exact twin of the exponential world, built without any grid.

For exponential numbers the best total of a grid has exactly the distribution of the largest
eigenvalue of a random matrix: if A is a rows-by-cols array of complex Gaussian numbers
(average 0, average squared size 1), the best total on a rows-by-cols exponential grid is
distributed as the largest eigenvalue of A* A (Johansson 2000, Proposition 1.4). And that
eigenvalue can be drawn from a matrix with only two diagonals of chi-distributed numbers
(Dumitriu and Edelman 2002), which costs a few passes over one row where the grid costs
rows * cols cells.

This is used for two things, and only in the exponential world:

- a second implementation: the grid and the twin are different code and must agree in
  distribution (tests/test_twin.py);
- sizing a test cheaply: what a question about the exponential world would give can be worked
  out from the twin before any grid is run.

It says nothing about any other kind of number: no such identity is known for them.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.linalg import eigvalsh_tridiagonal

from gridpaths.world import generator


def twin_best_total(rows: int, cols: int, rng: np.random.Generator) -> float:
    """One draw of the best total of a rows-by-cols exponential grid, from its matrix twin."""
    small, large = sorted((int(rows), int(cols)))
    if small < 1:
        raise ValueError("a grid has at least one row and one column")
    # B has chi numbers with 2*(large - i) degrees of freedom on its diagonal (i = 0..small-1)
    # and 2*(small - 1 - i) below it (i = 0..small-2); B B^T has the eigenvalues of a complex
    # Wishart matrix whose entries have average squared size 2, hence the division by 2.
    i = np.arange(small)
    diagonal = np.sqrt(rng.chisquare(2.0 * (large - i)))
    if small == 1:
        return float(diagonal[0] ** 2 / 2.0)
    below = np.sqrt(rng.chisquare(2.0 * (small - 1 - i[:-1])))
    d = diagonal**2
    d[1:] += below**2
    e = diagonal[:-1] * below
    top = eigvalsh_tridiagonal(d, e, select="i", select_range=(small - 1, small - 1))
    return float(top[0] / 2.0)


def twin_reading(rows: int, cols: int, stream: int, seed: int) -> float:
    """What `reading("exponential", rows, cols, ...)` is a draw of, drawn from the twin: the
    best total with the numbers levelled (exponential numbers have average 1 and spread 1,
    and every path visits rows + cols - 1 cells), over the square root of the area."""
    rng = generator(stream, seed, rows, cols)
    total = twin_best_total(rows, cols, rng) - (rows + cols - 1)
    return total / math.sqrt(rows * cols)
