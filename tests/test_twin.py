"""The grid and its matrix twin are different code for the same distribution (the exponential
world only). They are compared on the average and the spread of the best total, at sizes small
enough for thousands of grids."""

from __future__ import annotations

import numpy as np
import pytest

from gridpaths import generator, kind
from gridpaths.twin import twin_best_total, twin_reading
from gridpaths.world import best_total


def grid_totals(rows: int, cols: int, runs: int, stream: int) -> np.ndarray:
    k = kind("exponential")
    out = []
    for seed in range(1, runs + 1):
        rng = generator(stream, seed, rows, cols)
        out.append(best_total((k.draw(rng, cols) for _ in range(rows)), cols))
    return np.array(out)


def twin_totals(rows: int, cols: int, runs: int, stream: int) -> np.ndarray:
    rng = generator(stream, 0, rows, cols)
    return np.array([twin_best_total(rows, cols, rng) for _ in range(runs)])


def test_one_cell_is_one_exponential_number():
    totals = twin_totals(1, 1, 200_000, stream=21)
    assert totals.mean() == pytest.approx(1.0, abs=0.01)
    assert totals.std() == pytest.approx(1.0, abs=0.01)
    assert np.mean(totals > 2.0) == pytest.approx(np.exp(-2.0), abs=0.004)


def test_a_single_row_is_a_sum():
    """One row of n cells has only one path: the total is a sum of n exponential numbers."""
    totals = twin_totals(1, 12, 100_000, stream=22)
    assert totals.mean() == pytest.approx(12.0, abs=0.05)
    assert totals.var() == pytest.approx(12.0, abs=0.25)
    assert twin_totals(12, 1, 50_000, stream=23).mean() == pytest.approx(12.0, abs=0.07)


@pytest.mark.parametrize("rows, cols", [(2, 2), (3, 7), (20, 20), (15, 60), (80, 80)])
def test_the_grid_and_the_twin_agree(rows, cols):
    """4,000 grids against 40,000 twin draws. The bound on the averages is five standard
    errors of their difference, and the spreads must agree within 6% (the spread of 4,000
    draws is known to about 1.2%)."""
    grid = grid_totals(rows, cols, 4_000, stream=24)
    twin = twin_totals(rows, cols, 40_000, stream=25)
    se = np.hypot(grid.std(ddof=1) / np.sqrt(grid.size), twin.std(ddof=1) / np.sqrt(twin.size))
    assert abs(grid.mean() - twin.mean()) < 5 * se
    assert grid.std(ddof=1) == pytest.approx(twin.std(ddof=1), rel=0.06)


def test_the_twin_reads_what_is_known_of_large_grids():
    """About 2 + 1/N - 4.463 * N**(-2/3) on an N by N grid (see tests/test_world.py)."""
    n = 3_000
    runs = np.array([twin_reading(n, n, stream=26, seed=s) for s in range(1, 401)])
    expected = 2 + 1 / n - 1.7711 * 2 ** (4 / 3) * n ** (-2 / 3)
    assert runs.mean() == pytest.approx(expected, abs=0.003)
    assert runs.std(ddof=1) * n ** (2 / 3) == pytest.approx(0.9018 * 2 ** (4 / 3), rel=0.12)


def test_the_same_run_gives_the_same_draw():
    assert twin_reading(50, 70, stream=3, seed=4) == twin_reading(50, 70, stream=3, seed=4)
    assert twin_reading(50, 70, stream=3, seed=5) != twin_reading(50, 70, stream=3, seed=4)
