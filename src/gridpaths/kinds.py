"""The kinds of random number a grid can hold.

A kind is a probability distribution with a known average and spread, so that its numbers can
be levelled exactly (shifted to average 0 and scaled to spread 1; see `world`). Each cell of a
grid holds one number of the grid's kind, drawn independently of every other cell.

The shape of the world is known exactly for two kinds, `exponential` and `geometric`
(`solved` below). For every other kind it is an open problem.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Kind:
    name: str
    about: str
    draw: Callable[..., np.ndarray]  # draw(rng, size, **settings) -> numbers, not yet levelled
    mean: Callable[..., float]  # the exact average, from the settings
    spread: Callable[..., float]  # the exact standard deviation
    settings: tuple[str, ...] = ()  # the names of its settings, all required
    solved: bool = False  # the world's shape is known exactly for this kind

    def check(self, settings: dict) -> dict:
        if set(settings) != set(self.settings):
            raise ValueError(
                f"{self.name} takes settings {list(self.settings)}, not {sorted(settings)}"
            )
        return settings

    def levelled(self, rng: np.random.Generator, size: int, **settings) -> np.ndarray:
        """`size` numbers of this kind, shifted to average 0 and scaled to spread 1."""
        raw = self.draw(rng, size, **settings)
        return (raw - self.mean(**settings)) / self.spread(**settings)


def _need(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _geometric(rng, size, q):
    _need(0 < q < 1, "geometric: q must be between 0 and 1")
    # numpy counts trials up to the first success (1, 2, ...); this kind counts the failures
    # before it (0, 1, ...), each failure having probability q
    return rng.geometric(1.0 - q, size) - 1.0


def _gamma(rng, size, shape):
    _need(shape > 0, "gamma: shape must be positive")
    return rng.gamma(shape, 1.0, size)


def _bernoulli(rng, size, p):
    _need(0 < p < 1, "bernoulli: p must be between 0 and 1")
    return (rng.random(size) < p).astype(float)


def _weibull(rng, size, c):
    _need(c > 0, "weibull: c must be positive")
    return rng.weibull(c, size)


def _weibull_mean(c):
    return math.gamma(1.0 + 1.0 / c)


def _weibull_spread(c):
    return math.sqrt(math.gamma(1.0 + 2.0 / c) - math.gamma(1.0 + 1.0 / c) ** 2)


def _lomax(rng, size, alpha):
    _need(alpha > 2, "lomax: alpha must be above 2, or the spread is not finite")
    return rng.pareto(alpha, size)  # numpy's "pareto" is this kind: density on w > 0


def _mixed(rng, size, p, ratio):
    _need(0 < p < 1 and ratio > 0, "mixed_exponential: p between 0 and 1, ratio positive")
    return rng.exponential(1.0, size) * np.where(rng.random(size) < p, ratio, 1.0)


def _mixed_mean(p, ratio):
    return p * ratio + (1.0 - p)


def _mixed_spread(p, ratio):
    return math.sqrt(2.0 * (p * ratio**2 + (1.0 - p)) - _mixed_mean(p, ratio) ** 2)


def _negative_binomial(rng, size, r, q):
    _need(r > 0 and 0 < q < 1, "negative_binomial: r positive, q between 0 and 1")
    # numpy counts the failures before the r-th success, each trial succeeding with chance p;
    # here q is the chance of a failure, as for the geometric kind (which is r = 1)
    return rng.negative_binomial(r, 1.0 - q, size).astype(float)


def _lognormal(rng, size, sigma):
    _need(sigma > 0, "lognormal: sigma must be positive")
    return rng.lognormal(0.0, sigma, size)


def _beta(rng, size, a, b):
    _need(a > 0 and b > 0, "beta: a and b must be positive")
    return rng.beta(a, b, size)


def _eased(rng, size, bend):
    _need(abs(bend) < 1, "eased_exponential: bend must be between -1 and 1")
    e = rng.exponential(1.0, size)
    return e + bend * np.exp(-e)


def _wavy(rng, size, wave):
    _need(abs(wave) < 1, "wavy_exponential: wave must be between -1 and 1")
    e = rng.exponential(1.0, size)
    return e + wave * np.sin(e)


def _student_t(rng, size, df):
    _need(df > 4, "student_t: df must be above 4, or the kurtosis is not finite")
    return rng.standard_t(df, size)


def _generalized_normal(rng, size, shape):
    _need(shape > 0, "generalized_normal: shape must be positive")
    # |X|**shape is a gamma number of shape 1/shape, and the sign is a fair coin
    magnitude = rng.gamma(1.0 / shape, 1.0, size) ** (1.0 / shape)
    return np.where(rng.random(size) < 0.5, -magnitude, magnitude)


def _asymmetric_laplace(rng, size, kappa):
    _need(kappa > 0, "asymmetric_laplace: kappa must be positive")
    # the difference of two exponential numbers, of averages 1/kappa and kappa
    return rng.exponential(1.0 / kappa, size) - rng.exponential(kappa, size)


# The two-piece kind: a fair coin chooses the upper piece (a "half-kind" of scale 1, above 0)
# or the lower one (a half-kind of scale b, mirrored below 0). The half-kinds, by code:
# 0 uniform on (0, 1), 1 the size of a bell-curve number, 2 an exponential number, 3 the size
# of a Student's t number with 5 degrees of freedom (a power tail), 4 the size of a generalized
# normal number of shape 4 (density exp(-w**4): lighter than the bell curve).
HALVES = {0: "uniform", 1: "half-normal", 2: "exponential", 3: "half-t5", 4: "half-gennorm4"}


def half_moment(code: int, k: int) -> float:
    """The k-th moment of a half-kind of scale 1."""
    if code == 0:
        return 1.0 / (k + 1.0)
    if code == 1:
        return 2.0 ** (k / 2.0) * math.gamma((k + 1.0) / 2.0) / math.sqrt(math.pi)
    if code == 2:
        return float(math.factorial(k))
    if code == 3:  # finite for k below 5
        nu = 5.0
        return (nu ** (k / 2.0) * math.gamma((k + 1.0) / 2.0) * math.gamma((nu - k) / 2.0)
                / (math.sqrt(math.pi) * math.gamma(nu / 2.0)))  # fmt: skip
    if code == 4:
        return math.gamma((k + 1.0) / 4.0) / math.gamma(0.25)
    raise ValueError(f"no half-kind {code}")


def _half(rng, size, code):
    if code == 0:
        return rng.random(size)
    if code == 1:
        return np.abs(rng.standard_normal(size))
    if code == 3:
        return np.abs(rng.standard_t(5.0, size))
    if code == 4:
        return rng.gamma(0.25, 1.0, size) ** 0.25
    return rng.exponential(1.0, size)


def two_piece_moment(up, low, b, k: int) -> float:
    """The k-th raw moment of a two-piece number."""
    return 0.5 * (half_moment(int(up), k) + (-b) ** k * half_moment(int(low), k))


def _two_piece(rng, size, up, low, b):
    _need(int(up) in HALVES and int(low) in HALVES and b > 0,
          "two_piece: up and low are 0, 1 or 2 and b is positive")  # fmt: skip
    upper = _half(rng, size, int(up))
    lower = -b * _half(rng, size, int(low))
    return np.where(rng.random(size) < 0.5, upper, lower)


def _poisson(rng, size, mean):
    _need(mean > 0, "poisson: mean must be positive")
    return rng.poisson(mean, size).astype(float)


KINDS: dict[str, Kind] = {
    k.name: k
    for k in (
        Kind(
            "exponential",
            "waiting times: density exp(-w) for w > 0",
            draw=lambda rng, size: rng.exponential(1.0, size),
            mean=lambda: 1.0,
            spread=lambda: 1.0,
            solved=True,
        ),
        Kind(
            "geometric",
            "whole numbers 0, 1, 2, ...: the chance of k is (1 - q) * q**k",
            draw=_geometric,
            mean=lambda q: q / (1.0 - q),
            spread=lambda q: math.sqrt(q) / (1.0 - q),
            settings=("q",),
            solved=True,
        ),
        Kind(
            "uniform",
            "every value between 0 and 1 equally likely",
            draw=lambda rng, size: rng.random(size),
            mean=lambda: 0.5,
            spread=lambda: 1.0 / math.sqrt(12.0),
        ),
        Kind(
            "gamma",
            "density w**(shape - 1) * exp(-w); shape 1 is the exponential kind",
            draw=_gamma,
            mean=lambda shape: float(shape),
            spread=lambda shape: math.sqrt(shape),
            settings=("shape",),
        ),
        Kind(
            "bernoulli",
            "a coin: 1 with chance p, otherwise 0",
            draw=_bernoulli,
            mean=lambda p: float(p),
            spread=lambda p: math.sqrt(p * (1.0 - p)),
            settings=("p",),
        ),
        Kind(
            "normal",
            "the bell curve",
            draw=lambda rng, size: rng.standard_normal(size),
            mean=lambda: 0.0,
            spread=lambda: 1.0,
        ),
        Kind(
            "weibull",
            "the chance of exceeding w is exp(-w**c); c = 1 is the exponential kind",
            draw=_weibull,
            mean=_weibull_mean,
            spread=_weibull_spread,
            settings=("c",),
        ),
        Kind(
            "lomax",
            "the chance of exceeding w is (1 + w)**-alpha: a tail that thins as a power",
            draw=_lomax,
            mean=lambda alpha: 1.0 / (alpha - 1.0),
            spread=lambda alpha: math.sqrt(alpha / (alpha - 2.0)) / (alpha - 1.0),
            settings=("alpha",),
        ),
        Kind(
            "mixed_exponential",
            "exponential with average `ratio` with chance p, otherwise with average 1",
            draw=_mixed,
            mean=_mixed_mean,
            spread=_mixed_spread,
            settings=("p", "ratio"),
        ),
        Kind(
            "negative_binomial",
            "failures before the r-th success, each trial failing with chance q; r = 1 is "
            "the geometric kind",
            draw=_negative_binomial,
            mean=lambda r, q: r * q / (1.0 - q),
            spread=lambda r, q: math.sqrt(r * q) / (1.0 - q),
            settings=("r", "q"),
        ),
        Kind(
            "triangular",
            "between -1 and 1, likeliest at 0, thinning in straight lines to the ends",
            draw=lambda rng, size: rng.triangular(-1.0, 0.0, 1.0, size),
            mean=lambda: 0.0,
            spread=lambda: 1.0 / math.sqrt(6.0),
        ),
        Kind(
            "logistic",
            "bell-shaped with heavier tails: the chance of exceeding w is 1/(1 + exp(w))",
            draw=lambda rng, size: rng.logistic(0.0, 1.0, size),
            mean=lambda: 0.0,
            spread=lambda: math.pi / math.sqrt(3.0),
        ),
        Kind(
            "laplace",
            "two exponential tails back to back: density exp(-|w|)/2",
            draw=lambda rng, size: rng.laplace(0.0, 1.0, size),
            mean=lambda: 0.0,
            spread=lambda: math.sqrt(2.0),
        ),
        Kind(
            "lognormal",
            "the exponential of a bell-curve number of spread sigma",
            draw=_lognormal,
            mean=lambda sigma: math.exp(sigma**2 / 2.0),
            spread=lambda sigma: math.sqrt((math.exp(sigma**2) - 1.0) * math.exp(sigma**2)),
            settings=("sigma",),
        ),
        Kind(
            "gumbel",
            "the largest of many: the chance of staying under w is exp(-exp(-w))",
            draw=lambda rng, size: rng.gumbel(0.0, 1.0, size),
            mean=lambda: 0.5772156649015329,
            spread=lambda: math.pi / math.sqrt(6.0),
        ),
        Kind(
            "half_normal",
            "the size of a bell-curve number, without its sign",
            draw=lambda rng, size: np.abs(rng.standard_normal(size)),
            mean=lambda: math.sqrt(2.0 / math.pi),
            spread=lambda: math.sqrt(1.0 - 2.0 / math.pi),
        ),
        Kind(
            "beta",
            "between 0 and 1: density w**(a - 1) * (1 - w)**(b - 1)",
            draw=_beta,
            mean=lambda a, b: a / (a + b),
            spread=lambda a, b: math.sqrt(a * b / (a + b + 1.0)) / (a + b),
            settings=("a", "b"),
        ),
        # Two kinds made by bending the exponential kind a little, for testing what a small
        # departure from it does (gridpaths.firstorder). E is an exponential number.
        Kind(
            "eased_exponential",
            "E + bend * exp(-E): the exponential kind with its small numbers pushed up "
            "(bend > 0, a falling hazard) or down (bend < 0, a rising one)",
            draw=_eased,
            mean=lambda bend: 1.0 + bend / 2.0,
            spread=lambda bend: math.sqrt(1.0 - bend / 2.0 + bend**2 / 12.0),
            settings=("bend",),
        ),
        Kind(
            "wavy_exponential",
            "E + wave * sin(E): the exponential kind with a ripple, whose hazard rises and "
            "falls by turns",
            draw=_wavy,
            mean=lambda wave: 1.0 + wave / 2.0,
            spread=lambda wave: math.sqrt(1.0 + 0.15 * wave**2),
            settings=("wave",),
        ),
        Kind(
            "student_t",
            "symmetric, with tails that thin as a power: the chance of exceeding w falls as "
            "w**-df; heavier-tailed than any other symmetric kind here",
            draw=_student_t,
            mean=lambda df: 0.0,
            spread=lambda df: math.sqrt(df / (df - 2.0)),
            settings=("df",),
        ),
        Kind(
            "generalized_normal",
            "symmetric, density exp(-|w|**shape): shape 1 is the laplace kind, 2 the bell "
            "curve, and as the shape grows it tends to the uniform kind",
            draw=_generalized_normal,
            mean=lambda shape: 0.0,
            spread=lambda shape: math.sqrt(math.gamma(3.0 / shape) / math.gamma(1.0 / shape)),
            settings=("shape",),
        ),
        Kind(
            "asymmetric_laplace",
            "two exponential tails back to back, the right one of average 1/kappa and the "
            "left of average kappa: kappa 1 is the laplace kind, and below 1 it leans right",
            draw=_asymmetric_laplace,
            mean=lambda kappa: 1.0 / kappa - kappa,
            spread=lambda kappa: math.sqrt(kappa**-2 + kappa**2),
            settings=("kappa",),
        ),
        Kind(
            "two_piece",
            "a fair coin chooses an upper half-kind of scale 1 or a lower one of scale b, "
            "mirrored below 0 (codes 0 uniform, 1 half-normal, 2 exponential, 3 half Student's "
            "t (5), 4 half generalized normal of shape 4): built to set "
            "the two tails apart, so that a kind and its mirror image can be compared",
            draw=_two_piece,
            mean=lambda up, low, b: two_piece_moment(up, low, b, 1),
            spread=lambda up, low, b: math.sqrt(
                two_piece_moment(up, low, b, 2) - two_piece_moment(up, low, b, 1) ** 2
            ),
            settings=("up", "low", "b"),
        ),
        Kind(
            "poisson",
            "counts of rare events: whole numbers with the given average",
            draw=_poisson,
            mean=lambda mean: float(mean),
            spread=lambda mean: math.sqrt(mean),
            settings=("mean",),
        ),
    )
}


def kind(name: str) -> Kind:
    try:
        return KINDS[name]
    except KeyError:
        raise ValueError(f"no kind {name!r}; known: {', '.join(KINDS)}") from None
