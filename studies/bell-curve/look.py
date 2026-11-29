"""
A first look: the bell-curve world, roughly. Exploratory: it claims nothing.

    python studies/bell-curve/look.py

**What is asked.** Gamma numbers become bell-curve (normal) numbers as their shape grows. So a
law for how the limit of the reading depends on the gamma shape says something about the
bell-curve world: if the law levels off, its level is that world's limit. Before the gamma
family was asked on the record (questions/gamma.py), a rough glimpse was taken of the family
and of two worlds outside it.

**What is read.** For each world, the average reading of 40 square grids of side 300 and of
side 1,200, on look stream 5, and from the two a rough limit, *assuming* the reading
approaches its limit as the side to the power -2/3 (true of the solved worlds; unproved
elsewhere). The loop is not used, nothing is held out, and the error given is only the
scatter of the grids.

**What it showed** (2026-11-29, run once, before any of the family's streams was read).

| World | Rough limit |
| --- | --- |
| gamma, shape 0.25 | 2.113 ± 0.011 |
| gamma, shape 0.5 | 2.060 ± 0.009 |
| gamma, shape 1 (solved: exactly 2) | 2.004 ± 0.007 |
| gamma, shape 2 | 1.939 ± 0.007 |
| gamma, shape 4 | 1.903 ± 0.006 |
| gamma, shape 8 | 1.866 ± 0.005 |
| gamma, shape 16 | 1.830 ± 0.005 |
| gamma, shape 32 | 1.812 ± 0.005 |
| bell curve | 1.747 ± 0.004 |
| uniform | 1.723 ± 0.004 |

The limit falls steadily as the shape grows, and the bell-curve world sits below the whole
family, as it should if the family tends to it.

What is worth putting on the record, now that the loop has found a law for the family
(docs/stage-1.md): the law's level, 1.684 ± 0.024, against the bell-curve world measured
properly. The rough number above is 2.6 of the level's errors higher, so this look expects
that test to fail. What would count against that expectation: a limit read by the loop, on a
fresh stream, inside the law's interval.
"""

from __future__ import annotations

import numpy as np

from gridpaths import reading

SMALL, LARGE, GRIDS, STREAM = 300, 1200, 40, 5


def rough_limit(name: str, **settings) -> tuple[float, float]:
    """A limit from two sizes, the power of the approach assumed to be -2/3."""
    weight = LARGE ** (-2 / 3) / (SMALL ** (-2 / 3) - LARGE ** (-2 / 3))
    seeds = range(1, GRIDS + 1)
    small = np.array([reading(name, SMALL, SMALL, STREAM, s, **settings) for s in seeds])
    large = np.array([reading(name, LARGE, LARGE, STREAM, s, **settings) for s in seeds])
    limit = large.mean() + (large.mean() - small.mean()) * weight
    error = np.hypot(large.std(ddof=1) * (1 + weight), small.std(ddof=1) * weight)
    return float(limit), float(error / np.sqrt(GRIDS))


def main() -> None:
    for shape in (0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0):
        limit, error = rough_limit("gamma", shape=shape)
        print(f"gamma, shape {shape:5.2f}   {limit:.3f} ± {error:.3f}", flush=True)
    for name in ("normal", "uniform"):
        limit, error = rough_limit(name)
        print(f"{name:20s} {limit:.3f} ± {error:.3f}", flush=True)


if __name__ == "__main__":
    main()
