"""The best path itself: against every path listed out, and against the best total."""

from __future__ import annotations

import itertools

import numpy as np
import pytest

from gridpaths.geodesic import best_path, best_totals, collected
from gridpaths.world import best_total_of


def every_path(rows: int, cols: int):
    for ups in itertools.combinations(range(rows + cols - 2), rows - 1):
        i = j = 0
        path = [(0, 0)]
        for step in range(rows + cols - 2):
            if step in ups:
                i += 1
            else:
                j += 1
            path.append((i, j))
        yield path


@pytest.mark.parametrize("shape", [(1, 1), (1, 6), (6, 1), (3, 4), (5, 5), (4, 7)])
def test_the_best_path_is_the_best_of_all_paths(shape):
    rng = np.random.default_rng(shape)
    for _ in range(20):
        grid = rng.exponential(size=shape)
        totals = {tuple(p): sum(grid[c] for c in p) for p in every_path(*shape)}
        best = max(totals, key=totals.get)
        assert tuple(best_path(grid)) == best
        assert collected(grid).sum() == pytest.approx(totals[best])


def test_the_path_is_a_right_and_up_path_whose_total_is_the_best_total():
    rng = np.random.default_rng(8)
    grid = rng.normal(size=(60, 90))
    path = best_path(grid)
    assert path[0] == (0, 0) and path[-1] == (59, 89) and len(path) == 60 + 90 - 1
    for (a, b), (c, d) in zip(path, path[1:], strict=False):
        assert (c - a, d - b) in {(1, 0), (0, 1)}
    assert collected(grid).sum() == pytest.approx(best_total_of(grid))
    assert best_totals(grid)[-1, -1] == pytest.approx(best_total_of(grid))


def test_the_middle_of_the_path():
    rng = np.random.default_rng(9)
    grid = rng.exponential(size=(50, 50))
    whole, half = collected(grid), collected(grid, middle=0.5)
    assert len(whole) == 99 and len(half) in (49, 50, 51)
    assert (
        half.tolist() == whole[len(whole) // 4 + 1 :][: len(half)].tolist()
        or np.isin(half, whole).all()
    )


def test_a_best_path_collects_larger_numbers_than_the_grid_holds():
    rng = np.random.default_rng(10)
    on_path = np.concatenate([collected(rng.exponential(size=(200, 200))) for _ in range(20)])
    assert 1.7 < on_path.mean() < 2.0  # about 2 on a large grid, where the grid's average is 1
