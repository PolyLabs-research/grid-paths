"""A world's limit, to first order, near the solved world.

**The argument.** Change the number in every cell of a grid a little. The best total changes,
to first order, by the sum of the changes along the best path: the path is already the best,
so moving it gains nothing at first order. So the limit of a world close to one we can solve
is fixed by which numbers the solved world's best path collects.

**In symbols.** Write a kind of number as a function of an exponential number E: its numbers
are Q(E), with Q the kind's quantile function on the exponential's scale. (E is then the
number's cumulative hazard.) The exponential kind is Q(E) = E. Level Q(E) to average 0 and
spread 1 and call it X. For a kind close to the exponential one,

    limit  =  2  +  2 * ( average of X over the numbers on the best path
                          -  average of X over size-biased exponential numbers ),

where the best path is the exponential world's and a size-biased number has density
E * exp(-E). The bracket is unchanged if Q is shifted or scaled, as it must be.

**What the best path collects.** In the exponential world the numbers on the best path of a
square grid are a mixture of a quarter single exponential numbers, a half sums of two and a
quarter sums of three: density (2 + 4x + x**2) * exp(-x) / 8, average 2, spread squared 5/2.
That is a theorem of Martin, Sly and Zhang (arXiv:2106.05242); this project found the same
form from its own grids before knowing of it (studies/collected). With it the formula above
needs no simulation:

    score  =  E[E**2 * X] / 4  -  E[E * X]      (E exponential, X = levelled Q(E)),

which is also half the average of Q's second derivative over sums of three exponential
numbers. So the score is above 0 when Q curves upward (a falling hazard) and below 0 when it
curves downward (a rising hazard): the hazard rule, near the solved world, in a formula.

**Other directions.** Their theorem gives the mixture for every direction of travel. For a
grid with rows over columns p, write rho = sqrt(p) / (1 + sqrt(p)); the weights on one, two
and three exponential numbers are then 1 - 2a - a*u, 2a and a*u, with a = rho * (1 - rho)
and u = 2 * sqrt(p) / (1 + p). Put through the same argument, the score of a kind in that
direction is its score on the square times 4a = 4 * sqrt(p) / (1 + sqrt(p))**2: the same for
a grid and the grid on its side, 1 on the square, and falling to 0 on a thin strip as four
times the square root of p. So near the solved world the limit leaves 2 at the strip as the
square root of the proportion.

**A bound that holds for every kind.** The best total is at least the total along any other
path, in particular along the path that is best for the exponential numbers the grid was made
from. So for every kind, near the exponential one or not, the limit is at least twice the
average of the levelled Q over the numbers on the exponential world's best path
(`lower_bound`). For a kind with a falling hazard that is close enough to the exponential
kind, this bound is itself above 2.

**What it is not.** It is first order. For kinds far from the exponential one it has the
right sign more often than not but the wrong size, and for coarse whole-number kinds, which
are staircases and never close to a straight line, it can have the wrong sign (the geometric
kinds read exactly 2 and score up to +0.17).
"""

from __future__ import annotations

import math

import numpy as np
from scipy import integrate, stats

WHOLE = ("geometric", "negative_binomial", "poisson", "bernoulli")


def mixture(proportion: float = 1.0) -> tuple[float, float, float]:
    """The shares of single exponential numbers, sums of two and sums of three among the
    numbers on the exponential world's best path, for a grid with rows over columns
    `proportion` (Martin, Sly and Zhang, the end of their section 4, with their rho written
    in terms of the proportion). On the square: a quarter, a half, a quarter."""
    if not proportion > 0:
        raise ValueError("a proportion is rows over columns, above 0")
    root = math.sqrt(proportion)
    a = root / (1.0 + root) ** 2
    u = 2.0 * root / (1.0 + proportion)
    return 1.0 - 2.0 * a - a * u, 2.0 * a, a * u


def direction_factor(proportion: float = 1.0) -> float:
    """What a kind's first-order score on the square is multiplied by in another direction:
    4 * sqrt(p) / (1 + sqrt(p))**2."""
    root = math.sqrt(proportion)
    return 4.0 * root / (1.0 + root) ** 2


def on_path_density(x, proportion: float = 1.0):
    """The density of the numbers on the exponential world's best path."""
    x = np.asarray(x, dtype=float)
    one, two, three = mixture(proportion)
    return (one + two * x + three * x**2 / 2.0) * np.exp(-x)


def on_path_excess(level, proportion: float = 1.0):
    """The average excess over `level` of the numbers on the best path: the average of
    max(T - level, 0)."""
    level = np.asarray(level, dtype=float)
    one, two, three = mixture(proportion)
    return np.exp(-level) * (
        one + two * (level + 2.0) + three * (level**2 / 2.0 + 2.0 * level + 3.0)
    )


def size_biased_excess(level):
    """The same for size-biased exponential numbers (density x * exp(-x))."""
    level = np.asarray(level, dtype=float)
    return np.exp(-level) * (2.0 + level)


def draw_on_path(rng: np.random.Generator, size: int) -> np.ndarray:
    """Numbers with the three-part form: one exponential number, plus two more, each with
    chance a half."""
    extra = rng.exponential(1.0, (2, size)) * (rng.random((2, size)) < 0.5)
    return rng.exponential(1.0, size) + extra.sum(axis=0)


def _frozen(name: str, **settings):
    table = {
        "exponential": lambda: stats.expon(),
        "geometric": lambda q: stats.geom(1.0 - q, loc=-1),
        "gamma": lambda shape: stats.gamma(shape),
        "normal": lambda: stats.norm(),
        "uniform": lambda: stats.uniform(),
        "triangular": lambda: stats.triang(0.5, loc=-1.0, scale=2.0),
        "logistic": lambda: stats.logistic(),
        "laplace": lambda: stats.laplace(),
        "lognormal": lambda sigma: stats.lognorm(sigma),
        "gumbel": lambda: stats.gumbel_r(),
        "half_normal": lambda: stats.halfnorm(),
        "beta": lambda a, b: stats.beta(a, b),
        "weibull": lambda c: stats.weibull_min(c),
        "lomax": lambda alpha: stats.lomax(alpha),
        "negative_binomial": lambda r, q: stats.nbinom(r, 1.0 - q),
        "poisson": lambda mean: stats.poisson(mean),
        "bernoulli": lambda p: stats.bernoulli(p),
        "student_t": lambda df: stats.t(df),
        "generalized_normal": lambda shape: stats.gennorm(shape),
        # scipy's kappa: the right tail has rate kappa and the left rate 1/kappa, as here
        "asymmetric_laplace": lambda kappa: stats.laplace_asymmetric(kappa),
    }
    if name not in table:
        raise ValueError(f"no quantile function is written down for the kind {name!r}")
    return table[name](**settings)


def quantile(name: str, **settings):
    """Q for a kind, levelled: the function that turns an exponential number E into a number
    of that kind (the number a fraction exp(-E) of the kind exceeds), shifted and scaled to
    average 0 and spread 1."""
    if name == "eased_exponential":
        bend = settings["bend"]
        mean, spread = 1.0 + bend / 2.0, math.sqrt(1.0 - bend / 2.0 + bend**2 / 12.0)
        return lambda e: (
            (np.asarray(e, float) + bend * np.exp(-np.asarray(e, float)) - mean) / spread
        )
    if name == "wavy_exponential":
        wave = settings["wave"]
        mean, spread = 1.0 + wave / 2.0, math.sqrt(1.0 + 0.15 * wave**2)
        return lambda e: (
            (np.asarray(e, float) + wave * np.sin(np.asarray(e, float)) - mean) / spread
        )
    if name == "mixed_exponential":
        return _mixed(**settings)
    if name == "two_piece":
        return _two_piece(**settings)
    kind = _frozen(name, **settings)
    mean, spread = float(kind.mean()), float(kind.std())
    return lambda e: (kind.isf(np.exp(-np.asarray(e, dtype=float))) - mean) / spread


def _two_piece(up: float, low: float, b: float):
    """The two-piece kind's quantile, levelled: above its median the upper half-kind's, below
    it the lower one's, mirrored and scaled by b."""
    from gridpaths.kinds import two_piece_moment

    mean = two_piece_moment(up, low, b, 1)
    spread = math.sqrt(two_piece_moment(up, low, b, 2) - mean**2)

    def half(code: int, tail):  # the half-kind's value exceeded with chance `tail`
        if code == 0:
            return 1.0 - tail
        if code == 1:
            return stats.norm.isf(tail / 2.0)
        if code == 3:
            return stats.t.isf(tail / 2.0, 5.0)
        if code == 4:
            return stats.gennorm.isf(tail / 2.0, 4.0)
        return -np.log(tail)

    def q(e):
        e = np.asarray(e, dtype=float)
        tail = np.exp(-e)  # the chance a number exceeds the quantile
        upper = half(int(up), np.minimum(2.0 * tail, 1.0))
        lower = -b * half(int(low), np.minimum(2.0 * (1.0 - tail), 1.0))
        return (np.where(tail <= 0.5, upper, lower) - mean) / spread

    return q


def _mixed(p: float, ratio: float):
    """A mixture of two exponentials has no quantile in closed form: a fine table instead."""
    x = np.linspace(0.0, 60.0 * max(ratio, 1.0), 400_001)
    e_of_x = -np.log(p * np.exp(-x / ratio) + (1.0 - p) * np.exp(-x))
    mean = p * ratio + (1.0 - p)
    spread = math.sqrt(2.0 * (p * ratio**2 + (1.0 - p)) - mean**2)
    return lambda e: (np.interp(np.asarray(e, dtype=float), e_of_x, x) - mean) / spread


def _average(name: str, settings: dict, weight) -> float:
    """The average of the levelled Q(E) with E drawn with density weight(E) * exp(-E), where
    `weight` is 1, E or E**2 / 2 (one, two or three exponential numbers summed). For a
    whole-number kind Q is a staircase and the average is an exact sum over its steps."""
    if name in WHOLE:
        kind = _frozen(name, **settings)
        mean, spread = float(kind.mean()), float(kind.std())
        above = {  # the chance that such an E exceeds t
            "one": lambda t: math.exp(-t),
            "two": lambda t: (t + 1.0) * math.exp(-t),
            "three": lambda t: (t * t / 2.0 + t + 1.0) * math.exp(-t),
        }[weight]
        total, k = 0.0, int(kind.ppf(1e-15))
        while True:
            reach, leave = float(kind.sf(k - 1)), float(kind.sf(k))
            if reach < 1e-30:
                return total
            start = above(-math.log(reach)) if reach < 1.0 else 1.0
            stop = above(-math.log(leave)) if leave > 0.0 else 0.0
            total += (k - mean) / spread * (start - stop)
            k += 1
    q = quantile(name, **settings)
    density = {
        "one": lambda e: math.exp(-e),
        "two": lambda e: e * math.exp(-e),
        "three": lambda e: e * e / 2.0 * math.exp(-e),
    }[weight]
    value, _ = integrate.quad(lambda e: float(q(e)) * density(e), 1e-12, 80.0, limit=800)
    return float(value)


def score(name: str, proportion: float = 1.0, **settings) -> float:
    """The kind's first-order score: its world's limit less 2, to first order, from the form
    of what the best path collects. On the square it is E[E**2 * X] / 4 - E[E * X], which is
    (average over sums of three) / 2 - (average over sums of two), X having average 0. In
    another direction it is that times `direction_factor`."""
    square = _average(name, settings, "three") / 2.0 - _average(name, settings, "two")
    return direction_factor(proportion) * square


def lower_bound(name: str, **settings) -> float:
    """A limit no world of this kind can read below, on the square: twice the average of the
    levelled Q over the numbers on the exponential world's best path. It holds for every
    kind, not only near the exponential one."""
    one, two, three = mixture(1.0)
    return 2.0 * (
        one * _average(name, settings, "one")
        + two * _average(name, settings, "two")
        + three * _average(name, settings, "three")
    )


def score_from(sample: np.ndarray, name: str, **settings) -> float:
    """The same from a sample of numbers actually collected on best paths, with no form
    assumed for them: twice (their average of X, less the size-biased average of X)."""
    q = quantile(name, **settings)
    return 2.0 * (float(np.mean(q(sample))) - _average(name, settings, "two"))
