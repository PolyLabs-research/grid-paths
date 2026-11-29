"""The world is checked three ways: against the plain cell-by-cell rule, against every path
listed out, and against what is known exactly of the solved kinds."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest

from gridpaths import KINDS, best_total, best_total_of, generator, kind, reading


def plain_rule(grid: np.ndarray) -> float:
    """The textbook rule, one cell at a time: the best total ending in a cell is its number
    plus the better of the cell to its left and the cell below."""
    rows, cols = grid.shape
    best = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            before = max(
                best[i - 1, j] if i else -math.inf,
                best[i, j - 1] if j else -math.inf,
            )
            best[i, j] = grid[i, j] + (before if i or j else 0.0)
    return float(best[-1, -1])


def every_path(grid: np.ndarray) -> float:
    """The best total by listing every right-and-up path (tiny grids only)."""
    rows, cols = grid.shape
    totals = []
    for ups in itertools.combinations(range(rows + cols - 2), rows - 1):
        i = j = 0
        total = grid[0, 0]
        for step in range(rows + cols - 2):
            if step in ups:
                i += 1
            else:
                j += 1
            total += grid[i, j]
        totals.append(total)
    return float(max(totals))


SHAPES = [(1, 1), (1, 7), (7, 1), (2, 2), (3, 5), (5, 3), (6, 6), (4, 9)]


@pytest.mark.parametrize("shape", SHAPES)
def test_matches_every_path_listed_out(shape):
    rng = np.random.default_rng(shape)
    for _ in range(20):
        grid = rng.normal(size=shape)
        assert best_total_of(grid) == pytest.approx(every_path(grid), abs=1e-12)


@pytest.mark.parametrize("shape", [(1, 40), (40, 1), (17, 23), (60, 60), (5, 200), (200, 5)])
def test_matches_the_plain_rule(shape):
    rng = np.random.default_rng(shape)
    for draw in (rng.normal, rng.exponential, lambda size: rng.integers(0, 2, size)):
        grid = np.asarray(draw(size=shape), dtype=float)
        assert best_total_of(grid) == pytest.approx(plain_rule(grid), abs=1e-9)


def test_shifting_and_scaling_the_numbers_shifts_and_scales_the_best_total():
    """Every path visits rows + cols - 1 cells, so this is exact for every grid: it is why a
    kind of number matters only through its shape."""
    rng = np.random.default_rng(7)
    for shape in [(1, 9), (12, 12), (30, 7), (7, 30)]:
        grid = rng.exponential(size=shape)
        cells = shape[0] + shape[1] - 1
        for shift, scale in [(0.0, 3.5), (-2.25, 1.0), (10.0, 0.01), (-1.0, 40.0)]:
            assert best_total_of(shift + scale * grid) == pytest.approx(
                cells * shift + scale * best_total_of(grid), rel=1e-12, abs=1e-9
            )


def test_turning_the_grid_over_changes_nothing():
    rng = np.random.default_rng(11)
    grid = rng.normal(size=(25, 40))
    assert best_total_of(grid.T) == pytest.approx(best_total_of(grid), abs=1e-9)


def test_all_numbers_equal():
    assert best_total_of(np.full((13, 21), 2.5)) == pytest.approx(2.5 * (13 + 21 - 1))


def test_rows_taken_one_at_a_time():
    rng = np.random.default_rng(3)
    grid = rng.normal(size=(30, 12))
    assert best_total(iter(grid), 12) == best_total_of(grid)
    with pytest.raises(ValueError):
        best_total(iter(grid), 11)
    with pytest.raises(ValueError):
        best_total(iter(()), 5)


@pytest.mark.parametrize(
    "name, settings",
    [
        ("exponential", {}),
        ("geometric", {"q": 0.3}),
        ("geometric", {"q": 0.8}),
        ("uniform", {}),
        ("gamma", {"shape": 0.5}),
        ("gamma", {"shape": 4.0}),
        ("bernoulli", {"p": 0.2}),
        ("bernoulli", {"p": 0.9}),
        ("normal", {}),
    ],
)
def test_levelled_numbers_have_average_0_and_spread_1(name, settings):
    """Against the kind's own exact average and spread. With 400,000 numbers the average is
    known to about 0.0016 and the spread to within a percent or so for every kind here; the
    bounds are several times that."""
    numbers = kind(name).levelled(np.random.default_rng(5), 400_000, **settings)
    assert abs(numbers.mean()) < 0.01
    assert abs(numbers.std() - 1.0) < 0.03


def test_the_kinds_are_what_they_say():
    rng = np.random.default_rng(9)
    geometric = KINDS["geometric"].draw(rng, 200_000, q=0.4)
    assert geometric.min() == 0 and np.all(geometric == np.round(geometric))
    assert np.mean(geometric == 0) == pytest.approx(0.6, abs=0.01)
    assert np.mean(geometric == 2) == pytest.approx(0.6 * 0.4**2, abs=0.01)
    coin = KINDS["bernoulli"].draw(rng, 200_000, p=0.3)
    assert set(np.unique(coin)) == {0.0, 1.0} and coin.mean() == pytest.approx(0.3, abs=0.01)
    uniform = KINDS["uniform"].draw(rng, 200_000)
    assert 0 <= uniform.min() and uniform.max() < 1
    # a gamma number of shape 1 is an exponential one: the same average, spread and skewness
    gamma = KINDS["gamma"].levelled(rng, 400_000, shape=1.0)
    exponential = KINDS["exponential"].levelled(rng, 400_000)
    assert np.mean(gamma**3) == pytest.approx(2.0, abs=0.15)
    assert np.mean(exponential**3) == pytest.approx(2.0, abs=0.15)


def test_settings_are_checked():
    with pytest.raises(ValueError):
        kind("no-such-kind")
    with pytest.raises(ValueError):
        reading("geometric", 5, 5, stream=1, seed=1)  # q is missing
    with pytest.raises(ValueError):
        reading("uniform", 5, 5, stream=1, seed=1, q=0.5)  # uniform takes none
    with pytest.raises(ValueError):
        reading("geometric", 5, 5, stream=1, seed=1, q=1.5)
    with pytest.raises(ValueError):
        reading("uniform", 0, 5, stream=1, seed=1)


def test_the_same_run_gives_the_same_grid():
    a = reading("uniform", 40, 60, stream=3, seed=8)
    assert reading("uniform", 40, 60, stream=3, seed=8) == a
    assert reading("uniform", 40, 60, stream=3, seed=9) != a
    assert reading("uniform", 40, 60, stream=4, seed=8) != a
    # the size is part of the stream: two sizes do not share their first numbers
    first = generator(3, 8, 40, 60).random(4)
    assert not np.allclose(first, generator(3, 8, 41, 60).random(4))


def test_a_reading_is_the_best_total_of_levelled_numbers_over_the_root_of_the_area():
    k = kind("gamma")
    rng = generator(2, 5, 8, 6)
    grid = np.array([k.levelled(rng, 6, shape=2.0) for _ in range(8)])
    assert reading("gamma", 8, 6, stream=2, seed=5, shape=2.0) == pytest.approx(
        plain_rule(grid) / math.sqrt(48)
    )


@pytest.mark.parametrize("name, settings", [("exponential", {}), ("geometric", {"q": 0.5})])
def test_the_solved_kinds_read_what_is_known_of_them(name, settings):
    """For exponential numbers the best total on an N by N grid is about
    4N - 1.7711 * 2**(4/3) * N**(1/3) (Johansson 2000; -1.7711 is the mean of the Tracy-Widom
    law), so the reading is about 2 + 1/N - 4.463 * N**(-2/3): 1.920 at N = 400. A geometric
    grid has the same limit, 2, and the same kind of shortfall with another constant, so it
    is held to a wider bound. Forty grids give the mean to about 0.007."""
    n = 400
    runs = [reading(name, n, n, stream=1, seed=s, **settings) for s in range(1, 41)]
    mean = float(np.mean(runs))
    if name == "exponential":
        expected = 2 + 1 / n - 1.7711 * 2 ** (4 / 3) * n ** (-2 / 3)
        assert mean == pytest.approx(expected, abs=0.03)
    assert 1.80 < mean < 2.0
