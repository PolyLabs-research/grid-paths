"""
A first look: what was wrong with the form studies/shape registered. Exploratory.

    python studies/shape-turned/look.py

**What is asked.** studies/shape registered a fit of each world's limits against the grid's
proportion (rows over columns): a level approached as a power of the proportion, whose level
is what the world reads on a thin strip. While its run was going I saw what I should have
seen before: a grid turned on its side is the same world, so the limit at proportion p is
the limit at 1/p. Against the logarithm of the proportion the curve is therefore symmetric
about the square and flat there, and no power of the proportion is flat there.

**What is read.** No grid. Made-up limits at the study's eleven proportions that are
symmetric in that way and head for 2 on the strip, with the study's errors; the registered
form is fitted to them.

**What it showed** (2026-11-30). For made-up limits 2 - 0.26 * u**g, with u as below and g of
0.5, 0.7 and 1, the registered fit gives a power of 0.000 and a level of about 530 ± 70,000.
It cannot place the level at all. So the registered claims E1 to E3 (the level is within
three errors of 2) will hold whatever the truth is, because the error is enormous. A claim
that cannot fail is not a test.

Fitted against u (below) instead, the same made-up limits give the level back as 2.0000, with
an error of 0.009 when the power is 1, 0.019 when it is 0.7 and 0.036 when it is 0.5. So with
proportions down to 1/32 the level on the strip can be placed to a few hundredths and no
better: far better than not at all, but a blunt test of a theorem.

**The form that respects the symmetry.** In the solved worlds the proportions enter the best
total only through rows + columns and the square root of rows * columns. Their ratio,

    u = 2 * sqrt(rows * columns) / (rows + columns) = 2 * sqrt(p) / (1 + p),

is the same for p and 1/p, is 1 for a square, and falls to 0 for a strip, where it is close
to 2 * sqrt(p). The amended fit is a level approached as a power of u:
limit = c + a * u**b. Its level c is still what the world reads on a thin strip, and near the
strip the limit leaves 2 as the proportion to the power b/2.

What is worth putting on the record (study.py): the amended fit, with a claim that it does
place the level, a claim that the level is 2, and a claim that the form fits. What had been
seen when it was registered is in the study.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import curve_fit

PROPORTIONS = [1.0] + [2.0 ** (-k / 2) for k in range(1, 11)]


def turned(proportion):
    """u: the same for a grid and the grid on its side; 1 for a square, 0 for a strip."""
    proportion = np.asarray(proportion, dtype=float)
    return 2.0 * np.sqrt(proportion) / (1.0 + proportion)


def level_power(x, c, a, b):
    return c + a * np.power(x, b)


def main() -> None:
    p = np.array(PROPORTIONS)
    error = np.full(p.size, 0.0015)
    for g in (0.5, 0.7, 1.0):
        y = 2.0 - 0.26 * turned(p) ** g
        for name, x in (("the proportion (as registered)", p), ("u (amended)", turned(p))):
            constants, covariance = curve_fit(
                level_power, x, y, p0=(2.0, -0.26, 0.5), sigma=error, absolute_sigma=True,
                maxfev=20000,
            )  # fmt: skip
            print(
                f"true power of u {g}: fitted against {name:31s} level {constants[0]:10.4f} "
                f"± {np.sqrt(covariance[0, 0]):.4f}, power {constants[2]:.3f}"
            )


if __name__ == "__main__":
    main()
