"""Properties of a kind of number that might decide its world's reading.

Each is a property of the kind's shape: it does not change when the numbers are shifted or
scaled, so it is the same for the levelled numbers as for the raw ones.

    skewness       how lopsided: the average cube of the levelled numbers
    kurtosis       how heavy the tails: their average fourth power, less 3 (the bell curve's)
    max_of_two     the average of the larger of two levelled numbers. In the sister problem,
                   where the path seeks the smallest total, the expected smallest of four
                   draws nearly decides the answer (Alm and Deijfen 2015); a right-and-up path
                   chooses between two cells at each step, so this is that idea carried over

and one that is not a number:

    hazard         whether a number that has already reached w is more or less likely to stop
                   near w as w grows. "level": it makes no difference (the kind has no memory;
                   exponential and geometric numbers, the two solved kinds, and only they).
                   "rising": the longer it has lasted the sooner it stops (a thinner upper
                   tail than the exponential's). "falling": the longer it has lasted the
                   longer it goes on (a fatter one). "mixed": neither throughout.

The exact values are standard results; tests/test_properties.py checks each against a large
sample of the kind.
"""

from __future__ import annotations

import math


def _gamma_max_of_two(shape: float) -> float:
    # E|X1 - X2| for gamma numbers is 2 * Gamma(shape + 1/2) / (sqrt(pi) * Gamma(shape)); the
    # larger of two exceeds the average by half of that; and the spread is sqrt(shape)
    log_ratio = math.lgamma(shape + 0.5) - math.lgamma(shape)
    return math.exp(log_ratio) / math.sqrt(math.pi * shape)


def properties(name: str, **settings) -> dict:
    """{"skewness", "kurtosis", "max_of_two", "hazard"} for a kind, exactly."""
    if name == "exponential":
        return {"skewness": 2.0, "kurtosis": 6.0, "max_of_two": 0.5, "hazard": "level"}
    if name == "geometric":
        q = settings["q"]
        return {
            "skewness": (1.0 + q) / math.sqrt(q),
            "kurtosis": 6.0 + (1.0 - q) ** 2 / q,
            "max_of_two": math.sqrt(q) / (1.0 + q),
            "hazard": "level",
        }
    if name == "gamma":
        shape = settings["shape"]
        hazard = "level" if shape == 1 else "rising" if shape > 1 else "falling"
        return {
            "skewness": 2.0 / math.sqrt(shape),
            "kurtosis": 6.0 / shape,
            "max_of_two": _gamma_max_of_two(shape),
            "hazard": hazard,
        }
    if name == "normal":
        return {
            "skewness": 0.0,
            "kurtosis": 0.0,
            "max_of_two": 1.0 / math.sqrt(math.pi),
            "hazard": "rising",
        }
    if name == "uniform":
        return {
            "skewness": 0.0,
            "kurtosis": -1.2,
            "max_of_two": 1.0 / math.sqrt(3.0),
            "hazard": "rising",
        }
    raise ValueError(f"no exact properties are written down for the kind {name!r}")


def _two_piece_shape(settings: dict) -> tuple[float, float]:
    """(skewness, kurtosis less 3) of a two-piece kind, from its raw moments."""
    from gridpaths.kinds import two_piece_moment

    up, low, b = settings["up"], settings["low"], settings["b"]
    m1, m2, m3, m4 = (two_piece_moment(up, low, b, k) for k in (1, 2, 3, 4))
    var = m2 - m1**2
    third = m3 - 3 * m1 * m2 + 2 * m1**3
    fourth = m4 - 4 * m1 * m3 + 6 * m1**2 * m2 - 3 * m1**4
    return third / var**1.5, fourth / var**2 - 3.0


def _bent_moment(name: str, settings: dict, power: int) -> float:
    """The average of the levelled number to a power, for the two kinds made by bending the
    exponential kind: an integral over the exponential number they are made from."""
    from scipy import integrate

    from gridpaths.firstorder import quantile

    q = quantile(name, **settings)
    value, _ = integrate.quad(lambda e: float(q(e)) ** power * math.exp(-e), 0.0, 80.0, limit=400)
    return float(value)


def kurtosis(name: str, **settings) -> float:
    """The kurtosis (less the bell curve's 3) of a kind, exactly, for the kinds where it is
    written down here."""
    if name in ("eased_exponential", "wavy_exponential"):
        return _bent_moment(name, settings, 4) - 3.0
    if name in ("exponential", "geometric", "gamma", "normal", "uniform"):
        return properties(name, **settings)["kurtosis"]
    table = {"triangular": -0.6, "logistic": 1.2, "laplace": 3.0, "gumbel": 2.4}
    if name in table:
        return table[name]
    if name == "half_normal":
        return 8.0 * (math.pi - 3.0) / (math.pi - 2.0) ** 2
    if name == "student_t":
        return 6.0 / (settings["df"] - 4.0)
    if name == "generalized_normal":
        b = settings["shape"]
        g = math.gamma
        return g(5.0 / b) * g(1.0 / b) / g(3.0 / b) ** 2 - 3.0
    if name == "asymmetric_laplace":
        k = settings["kappa"]
        return 6.0 * (k**-4 + k**4) / (k**-2 + k**2) ** 2
    if name == "two_piece":
        return _two_piece_shape(settings)[1]
    if name == "bernoulli":
        p = settings["p"]
        return (1.0 - 6.0 * p * (1.0 - p)) / (p * (1.0 - p))
    if name == "poisson":
        return 1.0 / settings["mean"]
    if name == "negative_binomial":
        r, q = settings["r"], settings["q"]
        return 6.0 / r + (1.0 - q) ** 2 / (r * q)
    if name == "lognormal":
        w = math.exp(settings["sigma"] ** 2)
        return w**4 + 2.0 * w**3 + 3.0 * w**2 - 6.0
    if name == "beta":
        a, b = settings["a"], settings["b"]
        top = 6.0 * ((a - b) ** 2 * (a + b + 1.0) - a * b * (a + b + 2.0))
        return top / (a * b * (a + b + 2.0) * (a + b + 3.0))
    if name == "lomax":
        alpha = settings["alpha"]
        if alpha <= 4:
            raise ValueError("lomax: the kurtosis is finite only for alpha above 4")
        top = 6.0 * (alpha**3 + alpha**2 - 6.0 * alpha - 2.0)
        return top / (alpha * (alpha - 3.0) * (alpha - 4.0))
    if name == "weibull":
        c = settings["c"]
        m1, m2, m3, m4 = (math.gamma(1.0 + i / c) for i in (1, 2, 3, 4))
    elif name == "mixed_exponential":
        p, ratio = settings["p"], settings["ratio"]
        m1, m2, m3, m4 = (math.factorial(n) * (p * ratio**n + (1.0 - p)) for n in (1, 2, 3, 4))
    else:
        raise ValueError(f"the kurtosis of the kind {name!r} is not written down")
    variance = m2 - m1**2
    fourth = m4 - 4.0 * m1 * m3 + 6.0 * m1**2 * m2 - 3.0 * m1**4
    return fourth / variance**2 - 3.0


def skewness(name: str, **settings) -> float:
    """The skewness of any kind in `gridpaths.kinds`, exactly."""
    if name in ("eased_exponential", "wavy_exponential"):
        return _bent_moment(name, settings, 3)
    if name in ("exponential", "geometric", "gamma", "normal", "uniform"):
        return properties(name, **settings)["skewness"]
    if name in ("triangular", "logistic", "laplace", "student_t", "generalized_normal"):
        return 0.0
    if name == "asymmetric_laplace":
        k = settings["kappa"]
        return 2.0 * (k**-3 - k**3) / (k**-2 + k**2) ** 1.5
    if name == "two_piece":
        return _two_piece_shape(settings)[0]
    if name == "gumbel":
        return 12.0 * math.sqrt(6.0) * 1.2020569031595942 / math.pi**3  # with zeta(3)
    if name == "half_normal":
        return math.sqrt(2.0) * (4.0 - math.pi) / (math.pi - 2.0) ** 1.5
    if name == "lognormal":
        w = math.exp(settings["sigma"] ** 2)
        return (w + 2.0) * math.sqrt(w - 1.0)
    if name == "beta":
        a, b = settings["a"], settings["b"]
        return 2.0 * (b - a) * math.sqrt(a + b + 1.0) / ((a + b + 2.0) * math.sqrt(a * b))
    if name == "bernoulli":
        p = settings["p"]
        return (1.0 - 2.0 * p) / math.sqrt(p * (1.0 - p))
    if name == "poisson":
        return 1.0 / math.sqrt(settings["mean"])
    if name == "negative_binomial":
        r, q = settings["r"], settings["q"]
        return (1.0 + q) / math.sqrt(r * q)
    if name == "lomax":
        alpha = settings["alpha"]
        if alpha <= 3:
            raise ValueError("lomax: the skewness is finite only for alpha above 3")
        return 2.0 * (1.0 + alpha) / (alpha - 3.0) * math.sqrt((alpha - 2.0) / alpha)
    if name == "weibull":
        c = settings["c"]
        m1, m2, m3 = (math.gamma(1.0 + i / c) for i in (1, 2, 3))
    elif name == "mixed_exponential":
        p, ratio = settings["p"], settings["ratio"]
        # the n-th moment of an exponential number of average t is n! * t**n
        m1, m2, m3 = (math.factorial(n) * (p * ratio**n + (1.0 - p)) for n in (1, 2, 3))
    else:
        raise ValueError(f"the skewness of the kind {name!r} is not written down")
    return (m3 - 3.0 * m1 * m2 + 2.0 * m1**3) / (m2 - m1**2) ** 1.5


def hazard(name: str, **settings) -> str:
    """The direction of a kind's hazard: "level", "rising", "falling" or "mixed"."""
    if name in ("exponential", "geometric"):
        return "level"
    if name in ("normal", "uniform", "poisson", "bernoulli", "triangular", "logistic", "gumbel",
                "half_normal"):  # fmt: skip
        return "rising"
    if name in ("laplace", "asymmetric_laplace"):
        return "rising"  # it rises up to 0 and is level from there on: it never falls
    if name == "two_piece":
        return "mixed"  # its density jumps at 0, so its hazard does not move one way
    if name == "generalized_normal":
        # a density whose logarithm is concave (shape 1 or more) has a rising hazard; below
        # 1 the hazard falls far out
        return "rising" if settings["shape"] >= 1 else "mixed"
    if name == "lognormal":
        return "mixed"  # it rises and then falls
    if name == "student_t":
        return "mixed"  # it rises, then falls as (df + 1) / w far out
    if name == "wavy_exponential":
        return "mixed" if settings["wave"] else "level"  # it rises and falls by turns
    if name == "eased_exponential":
        bend = settings["bend"]
        return "level" if bend == 0 else "falling" if bend > 0 else "rising"
    if name == "beta":
        # a density on an interval whose logarithm is concave has a rising hazard
        return "rising" if settings["a"] >= 1 and settings["b"] >= 1 else "mixed"
    if name in ("lomax", "mixed_exponential"):
        return "falling"  # a mixture of exponential kinds, each with a level hazard
    knob = {"gamma": "shape", "weibull": "c", "negative_binomial": "r"}.get(name)
    if knob is None:
        raise ValueError(f"the hazard of the kind {name!r} is not written down")
    value = settings[knob]
    return "level" if value == 1 else "rising" if value > 1 else "falling"


def expected_largest(name: str, n: int, **settings) -> float:
    """The average of the largest of n levelled numbers of a kind: a measure of how far its
    upper tail reaches, the further the larger n is. With U uniform, the largest of n has the
    chance n u**(n - 1) du of sitting at the kind's quantile u; written over the exponential
    number E with u = 1 - exp(-E), as `gridpaths.firstorder.quantile` takes it. For the
    exponential kind it is H_n - 1 exactly (H_n the n-th harmonic number)."""
    from scipy import integrate

    from gridpaths.firstorder import quantile

    q = quantile(name, **settings)

    def weight(e: float) -> float:
        return n * math.exp((n - 1) * math.log1p(-math.exp(-e)) - e)

    middle = math.log(n)  # the largest of n sits near E = ln n
    low = max(1e-9, middle - 12.0)
    head, _ = integrate.quad(lambda e: float(q(e)) * weight(e), 1e-9, low, limit=400)
    body, _ = integrate.quad(
        lambda e: float(q(e)) * weight(e), low, middle + 40.0, limit=800, points=[middle]
    )
    return float(head + body)
