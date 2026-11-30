"""Best paths that tie: the cells on some and on every best path, and the exact identity."""

from __future__ import annotations

import itertools

import numpy as np
import pytest

from gridpaths import ties
from gridpaths.geodesic import best_path, best_totals


def every_path(rows: int, cols: int):
    for moves in set(itertools.permutations("D" * (rows - 1) + "R" * (cols - 1))):
        i = j = 0
        cells = [(0, 0)]
        for m in moves:
            i, j = (i + 1, j) if m == "D" else (i, j + 1)
            cells.append((i, j))
        yield cells


def brute(grid: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Cells on some best path and on every best path, by listing every path."""
    best = best_totals(grid)[-1, -1]
    paths = [c for c in every_path(*grid.shape) if sum(grid[x] for x in c) == best]
    some = np.zeros(grid.shape, bool)
    every = np.ones(grid.shape, bool)
    for c in paths:
        mask = np.zeros(grid.shape, bool)
        for x in c:
            mask[x] = True
        some |= mask
        every &= mask
    return some, every


def test_some_and_every_match_every_path_listed_out():
    rng = np.random.default_rng(11)
    for _ in range(300):
        shape = tuple(rng.integers(1, 6, size=2))
        grid = rng.integers(0, 3, size=shape).astype(float)
        some, every = brute(grid)
        assert (ties.on_some(grid) == some).all()
        assert (ties.on_every(ties.on_some(grid)) == every).all()


def test_the_leftmost_best_path_lies_on_some_and_takes_every_unavoidable_cell():
    rng = np.random.default_rng(12)
    for _ in range(100):
        grid = rng.integers(0, 3, size=(7, 9)).astype(float)
        some = ties.on_some(grid)
        cells = set(best_path(grid))
        assert all(some[c] for c in cells)
        assert all(c in cells for c in zip(*np.nonzero(ties.on_every(some)), strict=True))


@pytest.mark.parametrize("chances", [(0.5, 0.3, 0.2), (0.2, 0.5, 0.3)])
def test_the_identity_holds_exactly(chances):
    """Over every grid of 2 by 3 cells holding 0, 1 or 2, weighted by its chance: the cells of
    number j + 1 on every best path are P(j + 1) / P(j) times the cells of number j on some
    best path, cell by cell."""
    p = np.array(chances)
    some = np.zeros((3, 2, 3))
    every = np.zeros((3, 2, 3))
    for values in itertools.product(range(3), repeat=6):
        grid = np.array(values, dtype=float).reshape(2, 3)
        weight = float(np.prod(p[list(values)]))
        s = ties.on_some(grid)
        e = ties.on_every(s)
        for j in range(3):
            some[j] += weight * (s & (grid == j))
            every[j] += weight * (e & (grid == j))
    for j in range(2):
        assert every[j + 1] == pytest.approx(p[j + 1] / p[j] * some[j], abs=1e-12)


def test_the_two_rates_agree_when_the_identity_holds():
    chance = np.array([0.5, 0.25, 0.125, 0.0625])
    some = np.array([0.3, 0.2, 0.1, 0.05])
    every = np.concatenate([[0.1], chance[1:] / chance[:-1] * some[:-1]])
    crossing = np.array([0.4, 0.3, 0.2, 0.1])
    up = float(np.sum(some[:3] * crossing[:3] / chance[:3]))
    assert ties.rate(some, every, crossing, chance) == pytest.approx(up)


def test_numbers_follow_the_table():
    cdf = np.array([0.5, 0.75, 0.875, 1.0])
    u = np.array([0.0, 0.49, 0.5, 0.74, 0.8, 0.99])
    assert list(ties.numbers(u, cdf)) == [0, 0, 1, 1, 2, 3]


def test_tallies_count_per_diagonal_in_the_middle():
    rng = np.random.default_rng(13)
    grid = rng.integers(0, 4, size=(40, 40)).astype(float)
    t = ties.tallies(grid, middle=0.5, top=8)
    assert t["left"].sum() == pytest.approx(1.0)  # one path cell to a diagonal
    assert t["some"].sum() >= 1.0 >= t["every"].sum()
