"""A world's limit read from its runs with the power of the approach fixed.

The loop reads a limit by fitting a level approached as a power of the side, with the power
left free (`gridpaths.asking`). That asks the data for three numbers, and the limit comes out
good to about 0.007 with stage 0's design. In every world measured the power has come out
near -2/3, the value proved for the solved worlds. If the power is taken as known, the mean
reading at side N is

    limit + a * N**(-2/3) + d / N

(the second term is the next one the solved world is known to have), which is a straight-line
fit in the three constants, with an exact error. On the solved world's twin that limit is
good to about 0.0017 and its error is honest (studies/errors).

What it rests on. The fit cannot tell whether the power is right: a world approaching its
limit with another power fits this form just as well, and its limit comes out wrong (by about
one of its errors if the power were -0.60, two if -0.55; studies/errors/look.py). So the
limit is as good as the assumption. The assumption can be checked from numbers this fit does
not use: where the shortfall goes as N**(-2/3), so does the spread of the readings from grid
to grid (`spread_power`).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

POWER = -2.0 / 3.0


def by_side(records) -> dict[int, tuple[float, float, int]]:
    """{side: (mean reading, its standard error, runs)} from run records {"x", "y"}."""
    runs: dict[int, list[float]] = {}
    for r in records:
        if r.get("y") is not None:
            runs.setdefault(int(r["x"]), []).append(r["y"])
    return {
        side: (float(np.mean(y)), float(np.std(y, ddof=1) / np.sqrt(len(y))), len(y))
        for side, y in sorted(runs.items())
    }


def records_of(lab: str | Path, qid: str) -> list[dict]:
    """Every run the loop recorded for the question `qid` in the lab folder `lab`."""
    files = sorted((Path(lab) / "records").glob(f"{qid}-*.jsonl"))
    if not files:
        raise FileNotFoundError(f"no records for {qid} in {lab}")
    return [json.loads(line) for line in files[-1].read_text().splitlines()]


def fixed_power_limit(sides: dict, least: int = 0, next_term: bool = True) -> dict:
    """The limit with the power of the approach fixed at -2/3: the constant of a weighted
    straight-line fit of the mean reading on N**(-2/3) and (when `next_term`) 1/N, over the
    sides of at least `least`. Each mean is weighted by its own standard error. Returns the
    limit, its error (exact for a straight-line fit with known errors), and the fit's
    chi-square and degrees of freedom."""
    use = [(n, m, e) for n, (m, e, _) in sides.items() if n >= least]
    n = np.array([u[0] for u in use], dtype=float)
    y = np.array([u[1] for u in use])
    e = np.array([u[2] for u in use])
    columns = [np.ones_like(n), n**POWER] + ([1.0 / n] if next_term else [])
    if len(use) <= len(columns):
        raise ValueError(f"{len(use)} sides cannot fix {len(columns)} constants")
    design = np.stack(columns, axis=1) / e[:, None]
    covariance = np.linalg.inv(design.T @ design)
    constants = covariance @ design.T @ (y / e)
    chi2 = float(np.sum((design @ constants - y / e) ** 2))
    return {
        "limit": float(constants[0]),
        "error": float(np.sqrt(covariance[0, 0])),
        "chi2": chi2,
        "dof": len(use) - len(columns),
    }


def spread_power(sides: dict) -> tuple[float, float]:
    """The power with which the spread of the readings shrinks as the side grows: the slope of
    log(spread of the runs at a side) against log(side), and its error. The spread of n runs
    is known to a fraction 1/sqrt(2(n - 1)) of itself."""
    n = np.array(list(sides), dtype=float)
    spread = np.array([e * np.sqrt(k) for _, e, k in sides.values()])
    error = np.array([1.0 / np.sqrt(2.0 * (k - 1)) for _, _, k in sides.values()])
    design = np.stack([np.ones_like(n), np.log(n)], axis=1) / error[:, None]
    covariance = np.linalg.inv(design.T @ design)
    constants = covariance @ design.T @ (np.log(spread) / error)
    return float(constants[1]), float(np.sqrt(covariance[1, 1]))
