"""The fixed-power limit on made-up runs whose limit is known."""

from __future__ import annotations

import numpy as np
import pytest

from gridpaths.limits import by_side, fixed_power_limit, spread_power

SIDES = (100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800)


def made_up(rng, limit, a, d, runs=100, spread=2.27, power=-2 / 3):
    """Runs whose mean at side N is limit + a*N**power + d/N and whose spread is
    spread*N**(-2/3)."""
    return [
        {"x": n, "y": limit + a * n**power + d / n + rng.normal(0, spread * n ** (-2 / 3))}
        for n in SIDES
        for _ in range(runs)
    ]


def test_runs_are_gathered_by_side():
    runs = [(4, 1.0), (4, 3.0), (9, 5.0), (9, None), (9, 7.0)]
    sides = by_side({"x": x, "y": y} for x, y in runs)
    assert list(sides) == [4, 9]
    assert sides[4] == (2.0, pytest.approx(1.0), 2) and sides[9][0] == 6.0 and sides[9][2] == 2


def test_the_limit_and_its_error_are_right_when_the_form_is():
    rng = np.random.default_rng(3)
    fits = [fixed_power_limit(by_side(made_up(rng, 1.8, -4.0, 1.5))) for _ in range(300)]
    limits = np.array([f["limit"] for f in fits])
    errors = np.array([f["error"] for f in fits])
    assert limits.mean() == pytest.approx(1.8, abs=4 * limits.std() / np.sqrt(300))
    assert limits.std(ddof=1) == pytest.approx(errors.mean(), rel=0.15)
    assert np.mean([f["chi2"] / f["dof"] for f in fits]) == pytest.approx(1.0, abs=0.15)
    assert fits[0]["dof"] == len(SIDES) - 3


def test_without_the_next_term_a_term_in_one_over_the_side_biases_the_limit():
    rng = np.random.default_rng(5)
    with_it, without = [], []
    for _ in range(100):
        sides = by_side(made_up(rng, 2.0, -4.46, 1.0))
        with_it.append(fixed_power_limit(sides)["limit"])
        without.append(fixed_power_limit(sides, next_term=False)["limit"])
    assert abs(np.mean(with_it) - 2.0) < 0.0006
    assert np.mean(without) < 2.0 - 0.0004


def test_a_wrong_power_fits_as_well_and_moves_the_limit():
    """The blind spot, kept in view: runs approaching 2 with power -0.55 fit the fixed-power
    form with no complaint, and the limit comes out low."""
    rng = np.random.default_rng(7)
    amplitude = -4.46 * 1000 ** (-2 / 3) / 1000**-0.55
    fits = [
        fixed_power_limit(by_side(made_up(rng, 2.0, amplitude, 0.0, power=-0.55)))
        for _ in range(100)
    ]
    assert np.mean([f["chi2"] / f["dof"] for f in fits]) < 1.3
    assert np.mean([f["limit"] for f in fits]) < 2.0 - 0.002


def test_the_spread_shrinks_with_the_power_it_was_given():
    rng = np.random.default_rng(11)
    power, error = spread_power(by_side(made_up(rng, 2.0, -4.46, 1.0)))
    assert power == pytest.approx(-2 / 3, abs=4 * error)
    assert 0.01 < error < 0.03
    with pytest.raises(ValueError):
        fixed_power_limit({100: (1.9, 0.01, 10), 200: (1.95, 0.01, 10), 400: (1.97, 0.01, 10)})
