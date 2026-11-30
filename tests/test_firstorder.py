"""The first-order score: its closed form against the definition it comes from."""

from __future__ import annotations

import numpy as np
import pytest

from gridpaths import firstorder as fo


def test_the_three_part_form_is_a_density_with_average_2_and_spread_squared_two_and_a_half():
    x = np.linspace(0.0, 80.0, 800_001)
    density = fo.on_path_density(x)
    assert np.trapezoid(density, x) == pytest.approx(1.0, abs=1e-8)
    assert np.trapezoid(x * density, x) == pytest.approx(2.0, abs=1e-7)
    assert np.trapezoid((x - 2.0) ** 2 * density, x) == pytest.approx(2.5, abs=1e-6)
    draws = fo.draw_on_path(np.random.default_rng(1), 2_000_000)
    assert draws.mean() == pytest.approx(2.0, abs=0.005)
    assert draws.var() == pytest.approx(2.5, abs=0.02)
    for level in (0.5, 2.0, 5.0):
        excess = np.maximum(draws - level, 0.0).mean()
        assert excess == pytest.approx(float(fo.on_path_excess(level)), abs=0.004)


def test_the_best_path_exceeds_size_biased_numbers_at_every_level():
    """What makes the hazard rule true to first order: the gap is level**2 * exp(-level) / 8."""
    levels = np.linspace(0.0, 30.0, 301)
    gap = fo.on_path_excess(levels) - fo.size_biased_excess(levels)
    assert np.all(gap >= 0.0)
    assert gap == pytest.approx(levels**2 * np.exp(-levels) / 8.0)


def test_the_exponential_kind_scores_nothing_and_fine_staircases_nearly_nothing():
    assert fo.score("exponential") == pytest.approx(0.0, abs=1e-8)
    assert abs(fo.score("geometric", q=0.95)) < 0.001
    assert fo.score("geometric", q=0.5) > 0.01  # a coarse staircase is not near a line


@pytest.mark.parametrize(
    "name, settings",
    [
        ("gamma", {"shape": 0.7}),
        ("weibull", {"c": 1.5}),
        ("normal", {}),
        ("eased_exponential", {"bend": 0.4}),
        ("wavy_exponential", {"wave": -0.25}),
        ("poisson", {"mean": 2.0}),
        ("mixed_exponential", {"p": 0.5, "ratio": 4.0}),
    ],
)
def test_the_closed_form_is_the_definition_with_the_three_part_form_put_in(name, settings):
    """2 * (average on the path - size-biased average), with numbers drawn from the form."""
    draws = fo.draw_on_path(np.random.default_rng(7), 4_000_000)
    assert fo.score_from(draws, name, **settings) == pytest.approx(
        fo.score(name, **settings), abs=0.004
    )


def test_the_sign_follows_the_way_the_quantile_function_curves():
    assert fo.score("gamma", shape=0.8) > 0 > fo.score("gamma", shape=1.3)  # falling, rising
    assert fo.score("weibull", c=0.9) > 0 > fo.score("weibull", c=1.1)
    assert fo.score("eased_exponential", bend=0.4) > 0 > fo.score("eased_exponential", bend=-0.4)
    # a hazard that neither rises nor falls, and still a definite score either way
    assert fo.score("wavy_exponential", wave=-0.25) > 0 > fo.score("wavy_exponential", wave=0.25)


def test_the_levelled_quantile_function_has_average_0_and_spread_1():
    e = np.random.default_rng(3).exponential(1.0, 2_000_000)
    for name, settings in (("gamma", {"shape": 2.0}), ("eased_exponential", {"bend": -0.4}),
                           ("wavy_exponential", {"wave": 0.25}), ("geometric", {"q": 0.3}),
                           ("mixed_exponential", {"p": 0.5, "ratio": 4.0})):  # fmt: skip
        x = fo.quantile(name, **settings)(e)
        assert abs(x.mean()) < 0.004 and abs(x.std() - 1.0) < 0.004
    with pytest.raises(ValueError):
        fo.quantile("no-such-kind")


def test_other_directions():
    """The mixture for a grid that is not square: its shares sum to 1, its average is what the
    solved shape requires (1 + u), it is the same for a grid and the grid on its side, and the
    score scales by 4 * sqrt(p) / (1 + sqrt(p))**2."""
    for p in (1.0, 0.25, 1 / 16, 4.0, 1 / 256):
        one, two, three = fo.mixture(p)
        assert one + two + three == pytest.approx(1.0) and min(one, two, three) > 0
        u = 2.0 * np.sqrt(p) / (1.0 + p)
        assert one + 2 * two + 3 * three == pytest.approx(1.0 + u)
        assert fo.mixture(1.0 / p) == pytest.approx(fo.mixture(p))
        assert float(fo.on_path_excess(0.0, p)) == pytest.approx(1.0 + u)
    assert fo.mixture(1.0) == pytest.approx((0.25, 0.5, 0.25))
    assert fo.direction_factor(1.0) == 1.0 and fo.direction_factor(0.25) == pytest.approx(8 / 9)
    assert fo.score("gamma", proportion=0.25, shape=0.8) == pytest.approx(
        8 / 9 * fo.score("gamma", shape=0.8)
    )


def test_the_score_in_another_direction_is_the_argument_carried_through():
    """Not only the closed form: the definition, with that direction's mixture put in. For a
    kind X = E + eps * phi the limit less 2 is, to first order,
    (2 / u) * (average of X' on the path - average over single numbers
               - u * (average over sums of two - average over single numbers)),
    X' being Q(E) levelled."""
    name, settings = "weibull", {"c": 0.9}
    avg = {k: fo._average(name, settings, k) for k in ("one", "two", "three")}
    for p in (0.25, 1 / 16):
        one, two, three = fo.mixture(p)
        u = 2.0 * np.sqrt(p) / (1.0 + p)
        on_path = one * avg["one"] + two * avg["two"] + three * avg["three"]
        carried = (2.0 / u) * (on_path - avg["one"] - u * (avg["two"] - avg["one"]))
        assert carried == pytest.approx(fo.score(name, proportion=p, **settings), abs=1e-9)


def test_the_bound_that_holds_for_every_kind():
    assert fo.lower_bound("exponential") == pytest.approx(2.0, abs=1e-8)
    # near the exponential kind it is the score plus 2, less a second-order amount
    for name, settings in (("gamma", {"shape": 0.85}), ("weibull", {"c": 1.12})):
        gap = 2.0 + fo.score(name, **settings) - fo.lower_bound(name, **settings)
        assert 0.0 < gap < 0.01
    # a falling hazard close to the exponential kind: the bound is already above 2
    assert fo.lower_bound("gamma", shape=0.85) > 2.0
    assert fo.lower_bound("weibull", c=0.9) > 2.0
