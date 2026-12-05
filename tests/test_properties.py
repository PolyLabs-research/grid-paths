"""Each exact property against a large sample of its kind, and each new kind against its own
stated average and spread."""

from __future__ import annotations

import numpy as np
import pytest

from gridpaths import kind
from gridpaths.properties import expected_largest, hazard, kurtosis, properties, skewness

CASES = [
    ("exponential", {}),
    ("geometric", {"q": 0.2}),
    ("geometric", {"q": 0.7}),
    ("gamma", {"shape": 0.5}),
    ("gamma", {"shape": 4.0}),
    ("normal", {}),
    ("uniform", {}),
]


@pytest.mark.parametrize("name, settings", CASES)
def test_exact_properties_match_a_large_sample(name, settings):
    rng = np.random.default_rng(17)
    k = kind(name)
    a = k.levelled(rng, 2_000_000, **settings)
    b = k.levelled(rng, 2_000_000, **settings)
    exact = properties(name, **settings)
    # the bounds are several standard errors of each sample average at this size
    assert np.mean(a**3) == pytest.approx(exact["skewness"], abs=0.06)
    assert np.mean(a**4) - 3.0 == pytest.approx(exact["kurtosis"], abs=0.5)
    assert np.mean(np.maximum(a, b)) == pytest.approx(exact["max_of_two"], abs=0.003)


@pytest.mark.parametrize(
    "name, settings",
    [
        ("weibull", {"c": 0.75}),
        ("weibull", {"c": 3.0}),
        ("lomax", {"alpha": 8.0}),
        ("mixed_exponential", {"p": 0.5, "ratio": 4.0}),
        ("negative_binomial", {"r": 0.5, "q": 0.5}),
        ("negative_binomial", {"r": 3.0, "q": 0.5}),
        ("poisson", {"mean": 2.0}),
    ],
)
def test_the_new_kinds_have_the_average_and_spread_they_state(name, settings):
    numbers = kind(name).levelled(np.random.default_rng(23), 1_000_000, **settings)
    assert abs(numbers.mean()) < 0.01
    assert abs(numbers.std() - 1.0) < 0.03


def test_the_kinds_with_a_knob_through_a_solved_kind_meet_it_there():
    """Weibull numbers with c = 1 are exponential, and negative binomial numbers with r = 1
    are geometric: the same distribution, so the same share above any level."""
    rng = np.random.default_rng(29)
    weibull = kind("weibull").draw(rng, 500_000, c=1.0)
    assert np.mean(weibull > 1.5) == pytest.approx(np.exp(-1.5), abs=0.003)
    negative = kind("negative_binomial").draw(rng, 500_000, r=1.0, q=0.4)
    geometric = kind("geometric").draw(rng, 500_000, q=0.4)
    for level in (0, 1, 3):
        assert np.mean(negative > level) == pytest.approx(np.mean(geometric > level), abs=0.004)


def test_hazard_directions():
    assert hazard("exponential") == "level" and hazard("geometric", q=0.3) == "level"
    assert hazard("gamma", shape=0.5) == "falling" and hazard("gamma", shape=2.0) == "rising"
    assert hazard("weibull", c=0.7) == "falling" and hazard("weibull", c=1.5) == "rising"
    assert hazard("negative_binomial", r=0.5, q=0.5) == "falling"
    assert hazard("negative_binomial", r=1, q=0.5) == "level"
    assert hazard("negative_binomial", r=3, q=0.5) == "rising"
    assert hazard("lomax", alpha=8) == "falling"
    assert hazard("mixed_exponential", p=0.5, ratio=4) == "falling"
    assert hazard("normal") == "rising" and hazard("poisson", mean=2) == "rising"
    with pytest.raises(ValueError):
        hazard("no-such-kind")


def test_falling_and_rising_are_what_the_samples_show():
    """A direct check of the direction on samples: the share of numbers that, having passed
    one level, also pass the next equal step. It rises with the level for a falling hazard,
    falls for a rising one, and stays put for a level one."""
    rng = np.random.default_rng(31)

    def survival_ratios(name, **settings):
        x = kind(name).draw(rng, 4_000_000, **settings)
        step = np.quantile(x, 0.5)
        share = [np.mean(x > i * step) for i in range(4)]
        return [share[i + 1] / share[i] for i in range(3)]

    falling = survival_ratios("weibull", c=0.7)
    rising = survival_ratios("weibull", c=1.5)
    level = survival_ratios("exponential")
    assert falling[0] < falling[1] < falling[2]
    assert rising[0] > rising[1] > rising[2]
    assert level[0] == pytest.approx(level[2], abs=0.01)
    mixed = survival_ratios("mixed_exponential", p=0.5, ratio=4.0)
    assert mixed[0] < mixed[1] < mixed[2]
    lomax = survival_ratios("lomax", alpha=8.0)
    assert lomax[0] < lomax[1] < lomax[2]


@pytest.mark.parametrize(
    "name, settings",
    [
        ("weibull", {"c": 0.8}),
        ("weibull", {"c": 3.0}),
        ("lomax", {"alpha": 8.0}),
        ("mixed_exponential", {"p": 0.5, "ratio": 4.0}),
        ("negative_binomial", {"r": 0.5, "q": 0.5}),
        ("negative_binomial", {"r": 3.0, "q": 0.5}),
        ("poisson", {"mean": 2.0}),
        ("bernoulli", {"p": 0.2}),
        ("gamma", {"shape": 2.0}),
    ],
)
def test_exact_skewness_matches_a_large_sample(name, settings):
    """Four million numbers give the skewness to a few hundredths for these kinds; the lomax
    kind's power-law tail makes its sample skewness the roughest, hence its wider bound."""
    numbers = kind(name).levelled(np.random.default_rng(37), 4_000_000, **settings)
    bound = 0.4 if name == "lomax" else 0.05
    assert np.mean(numbers**3) == pytest.approx(skewness(name, **settings), abs=bound)


NEWER = [
    ("triangular", {}),
    ("logistic", {}),
    ("laplace", {}),
    ("lognormal", {"sigma": 0.5}),
    ("gumbel", {}),
    ("half_normal", {}),
    ("beta", {"a": 2.0, "b": 5.0}),
    ("beta", {"a": 5.0, "b": 2.0}),
    ("bernoulli", {"p": 0.1}),
    ("poisson", {"mean": 0.15}),
    ("negative_binomial", {"r": 2.0, "q": 0.1}),
    ("weibull", {"c": 1.5}),
    ("mixed_exponential", {"p": 0.5, "ratio": 4.0}),
    ("eased_exponential", {"bend": 0.4}),
    ("eased_exponential", {"bend": -0.4}),
    ("wavy_exponential", {"wave": 0.25}),
    ("student_t", {"df": 10.0}),  # df above 8, so that the sample kurtosis settles
    ("generalized_normal", {"shape": 1.5}),
    ("generalized_normal", {"shape": 4.0}),
    ("asymmetric_laplace", {"kappa": 0.95}),
    ("asymmetric_laplace", {"kappa": 0.8}),
    ("two_piece", {"up": 2.0, "low": 0.0, "b": 4.1479}),
    ("two_piece", {"up": 1.0, "low": 2.0, "b": 0.55211}),
    ("two_piece", {"up": 2.0, "low": 2.0, "b": 0.50908}),
    ("two_piece", {"up": 4.0, "low": 2.0, "b": 0.27402}),
    ("two_piece", {"up": 2.0, "low": 4.0, "b": 3.64938}),
]


@pytest.mark.parametrize("name, settings", NEWER)
def test_average_spread_skewness_and_kurtosis_match_a_large_sample(name, settings):
    """Four million numbers. The bounds are several standard errors of each sample moment for
    these kinds; the lognormal and the sparse whole-number kinds have the roughest fourth
    moments, hence the bounds that scale with the kurtosis itself."""
    numbers = kind(name).levelled(np.random.default_rng(43), 4_000_000, **settings)
    assert abs(numbers.mean()) < 0.005
    assert abs(numbers.std() - 1.0) < 0.01
    assert np.mean(numbers**3) == pytest.approx(skewness(name, **settings), abs=0.05)
    exact = kurtosis(name, **settings)
    assert np.mean(numbers**4) - 3.0 == pytest.approx(exact, abs=0.05 + 0.05 * abs(exact))


def test_hazard_directions_of_the_newer_kinds():
    for name in ("triangular", "logistic", "laplace", "gumbel", "half_normal"):
        assert hazard(name) == "rising"
    assert hazard("beta", a=2, b=5) == "rising" and hazard("beta", a=0.5, b=0.5) == "mixed"
    assert hazard("lognormal", sigma=0.5) == "mixed"
    assert hazard("student_t", df=5) == "mixed"
    assert hazard("generalized_normal", shape=4) == "rising"
    assert hazard("generalized_normal", shape=0.5) == "mixed"
    assert hazard("asymmetric_laplace", kappa=0.9) == "rising"


def test_the_two_laplace_families_meet_their_known_members():
    """The generalized normal of shape 1 is the laplace kind and of shape 2 the bell curve; the
    asymmetric laplace of kappa 1 is the laplace kind. Levelled, each has the same share above
    a level as the kind it meets."""
    rng = np.random.default_rng(47)
    shares = {}
    for name, settings in (("generalized_normal", {"shape": 1.0}), ("laplace", {}),
                           ("asymmetric_laplace", {"kappa": 1.0}),
                           ("generalized_normal", {"shape": 2.0}), ("normal", {})):  # fmt: skip
        numbers = kind(name).levelled(rng, 1_000_000, **settings)
        shares[name, tuple(settings.items())] = np.mean(numbers > 1.0)
    laplace = shares["laplace", ()]
    assert shares["generalized_normal", (("shape", 1.0),)] == pytest.approx(laplace, abs=0.002)
    assert shares["asymmetric_laplace", (("kappa", 1.0),)] == pytest.approx(laplace, abs=0.002)
    bell = shares["normal", ()]
    assert shares["generalized_normal", (("shape", 2.0),)] == pytest.approx(bell, abs=0.002)


def test_the_bent_exponential_kinds():
    assert hazard("eased_exponential", bend=0.4) == "falling"
    assert hazard("eased_exponential", bend=-0.4) == "rising"
    assert hazard("wavy_exponential", wave=0.25) == "mixed"
    with pytest.raises(ValueError):
        kind("eased_exponential").draw(np.random.default_rng(1), 5, bend=1.5)
    # every number of a bent kind grows with the exponential number it is made from
    e = np.linspace(0.0, 30.0, 3001)
    for bend in (0.9, -0.9):
        assert np.all(np.diff(e + bend * np.exp(-e)) > 0)
    for wave in (0.9, -0.9):
        assert np.all(np.diff(e + wave * np.sin(e)) > 0)


def test_expected_largest():
    """The exponential kind's largest of n, levelled, is H_n - 1; the largest of two matches
    `properties`; and a sample of the largest of 16 agrees for a kind with a power tail."""
    for n in (2, 16, 1024):
        harmonic = sum(1.0 / i for i in range(1, n + 1))
        assert expected_largest("exponential", n) == pytest.approx(harmonic - 1.0, abs=1e-6)
    for name, settings in (("gamma", {"shape": 4.0}), ("normal", {}), ("uniform", {})):
        exact = properties(name, **settings)["max_of_two"]
        assert expected_largest(name, 2, **settings) == pytest.approx(exact, abs=1e-6)
    numbers = kind("student_t").levelled(np.random.default_rng(53), (200_000, 16), df=5.0)
    sample = numbers.max(axis=1).mean()
    assert expected_largest("student_t", 16, df=5.0) == pytest.approx(sample, abs=0.01)


def test_a_two_piece_kind_and_its_mirror_image():
    """-X for a two-piece X is the two-piece kind with its halves swapped and scale 1/b: the
    same spread and kurtosis, the opposite skewness; and its largest of n is X's smallest."""
    a = {"up": 2.0, "low": 0.0, "b": 3.0}
    m = {"up": 0.0, "low": 2.0, "b": 1.0 / 3.0}
    assert skewness("two_piece", **m) == pytest.approx(-skewness("two_piece", **a), abs=1e-12)
    assert kurtosis("two_piece", **m) == pytest.approx(kurtosis("two_piece", **a), abs=1e-12)
    numbers = kind("two_piece").levelled(np.random.default_rng(59), (200_000, 16), **a)
    assert expected_largest("two_piece", 16, **m) == pytest.approx(
        -numbers.min(axis=1).mean(), abs=0.01
    )
    # with both halves exponential and b = 1 it is the laplace kind
    both = kind("two_piece").levelled(np.random.default_rng(61), 1_000_000, up=2, low=2, b=1.0)
    laplace = kind("laplace").levelled(np.random.default_rng(67), 1_000_000)
    assert np.mean(both > 1.0) == pytest.approx(np.mean(laplace > 1.0), abs=0.002)


def test_the_half_kinds_with_a_power_tail_and_a_light_one():
    """Half-kinds 3 (Student's t (5)) and 4 (generalized normal of shape 4): their exact
    moments and quantiles against samples. The power tail's sample kurtosis settles too slowly
    for the moment test above, so its largest of 16 is checked instead."""
    from gridpaths.kinds import half_moment

    rng = np.random.default_rng(71)
    t5 = np.abs(rng.standard_t(5.0, 4_000_000))
    assert np.mean(t5) == pytest.approx(half_moment(3, 1), abs=0.003)
    assert np.mean(t5**2) == pytest.approx(half_moment(3, 2), abs=0.01)
    g4 = rng.gamma(0.25, 1.0, 4_000_000) ** 0.25
    for k in (1, 2, 3, 4):
        assert np.mean(g4**k) == pytest.approx(half_moment(4, k), rel=0.003)
    settings = {"up": 3.0, "low": 0.0, "b": 3.7467}
    numbers = kind("two_piece").levelled(np.random.default_rng(73), (200_000, 16), **settings)
    assert expected_largest("two_piece", 16, **settings) == pytest.approx(
        numbers.max(axis=1).mean(), abs=0.01
    )
