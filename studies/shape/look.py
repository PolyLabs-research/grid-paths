"""
A first look: can the limit be read on grids that are not square? Exploratory.

    python studies/shape/look.py

**What is asked.** Stage 3 of docs/plan.md, D4 (b): the shape proper. In one unsolved world,
how does the limit of the reading depend on the grid's proportions, from the square to the
thin strip, where it is proved to be 2 for every kind (Martin 2004)? Every limit so far has
been read on square grids. Before a limit is read on an oblong one, the instrument is tried
where the answer is known: the solved worlds read 2 in every direction.

**What is read.** The exponential world's twin can be drawn for any rows and columns. For
three proportions (rows over columns of 1/4, 1/16 and 1/64), 100 draws each on look streams,
each draw 100 runs at each of the usual twelve sides, where the "side" of an oblong grid is
the side of the square of the same area. The limit is read with the power fixed
(`gridpaths.limits`), and the power of the spread is read beside it.

**What it showed** (2026-11-30).

| Rows over columns | Rows at side 100 | Average | Spread | Stated error | Misses (rms) | Spread's power |
| --- | --- | --- | --- | --- | --- | --- |
| 1/4 | 50 | 2.0001 | 0.0019 | 0.0018 | 1.03 | -0.660 |
| 1/16 | 25 | 2.0004 | 0.0020 | 0.0022 | 0.93 | -0.663 |
| 1/64 | 12 | 2.0000 | 0.0031 | 0.0031 | 0.98 | -0.666 |

The limit reads 2 with an honest error at every proportion tried, down to grids 64 times as
wide as they are tall, and the error grows only from 0.0018 to 0.0031.

What is worth putting on the record (study.py): the same on real grids for three solved
oblong worlds; then two unsolved worlds, one on each side of 2, across ten proportions.
What would count against it: a solved oblong world that does not read 2; an unsolved world
on the wrong side of 2 in some direction; or limits that do not head for 2 as the grid
thins.
"""

from __future__ import annotations

import math

import numpy as np

from gridpaths.limits import by_side, fixed_power_limit, spread_power
from gridpaths.twin import twin_reading

SIDES = (100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800)


def oblong(side: int, proportion: float) -> tuple[int, int]:
    """Rows and columns of the grid of this proportion with the area of a square of `side`."""
    root = math.sqrt(proportion)
    return max(1, round(side * root)), max(1, round(side / root))


def main() -> None:
    for proportion in (1 / 4, 1 / 16, 1 / 64):
        fits, powers = [], []
        for r in range(100):
            stream = 5001 + r + int(1000 * proportion)
            sides = by_side(
                {"x": side, "y": twin_reading(*oblong(side, proportion), stream, seed)}
                for side in SIDES
                for seed in range(1, 101)
            )
            fits.append(fixed_power_limit(sides))
            powers.append(spread_power(sides)[0])
        limits = np.array([f["limit"] for f in fits])
        errors = np.array([f["error"] for f in fits])
        miss = (limits - 2.0) / errors
        print(
            f"rows over columns {proportion:.4f}: limits average {limits.mean():.4f}, spread "
            f"{limits.std(ddof=1):.4f}, stated error {errors.mean():.4f}, misses rms "
            f"{np.sqrt(np.mean(miss**2)):.2f}, power of the spread {np.mean(powers):.3f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
