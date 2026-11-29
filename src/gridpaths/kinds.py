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
    )
}


def kind(name: str) -> Kind:
    try:
        return KINDS[name]
    except KeyError:
        raise ValueError(f"no kind {name!r}; known: {', '.join(KINDS)}") from None
