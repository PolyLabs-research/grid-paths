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


def hazard(name: str, **settings) -> str:
    """The direction of a kind's hazard: "level", "rising", "falling" or "mixed"."""
    if name in ("exponential", "geometric"):
        return "level"
    if name in ("normal", "uniform", "poisson", "bernoulli"):
        return "rising"
    if name in ("lomax", "mixed_exponential"):
        return "falling"  # a mixture of exponential kinds, each with a level hazard
    knob = {"gamma": "shape", "weibull": "c", "negative_binomial": "r"}.get(name)
    if knob is None:
        raise ValueError(f"the hazard of the kind {name!r} is not written down")
    value = settings[knob]
    return "level" if value == 1 else "rising" if value > 1 else "falling"
