# Stage 3, continued: thinner grids, and whether kinds meet

Written 2026-11-30. Study: `studies/strip`. Status: **registered, 12 of 17 predictions held.**
This is D5 (3).

Stage 3 measured three unsolved worlds from the square to 1 by 32 and could not say how the
limit leaves 2 at the strip. This took two of them down to 1 by 181, and asked two questions
stage 3 had raised: do kinds with the same skewness come to read the same as the grid thins,
and is a skewed kind's curve the bell-curve world's, rescaled?

## In short

- **Continuous kinds with no skew read the same on thin grids.** The bell-curve and uniform
  worlds, 0.015 apart on the square, stay within 1.3 errors of each other at all five new
  proportions down to 1 by 181. Laplace numbers, 0.016 above the bell curve on the square,
  read as uniform numbers do at 1 by 16 and 1 by 32, within half an error. What tails add to
  a limit on the square is gone on a thin grid.
- **A fair coin does not join them.** It is 0.10 below the bell curve on the square and still
  0.041 below at 1 by 16 and 0.029 below at 1 by 32. It is closing, far more slowly. The
  registration named this as the claim most likely to fail.
- **The limit keeps rising toward 2**: 1.943 for the bell curve and 1.938 for uniform numbers
  at 1 by 181, from 1.740 and 1.725 on the square.
- **A skewed kind's oblong limits follow from the bell curve's.** Gamma numbers of shape 2
  read 1.9488 and 1.9647 at 1 by 2.83 and 1 by 16; the bell-curve world's curve, rescaled by
  where gamma 2 sits on the square, said 1.9483 and 1.9674.
- **The power form is wrong near the strip.** With the thinner grids the fit of
  `studies/shape-turned` now places the thin-strip level, and places it above 2: 2.053 ± 0.010
  for the bell curve and 2.023 ± 0.007 for uniform numbers. The level is 2, by theorem. So
  the limit does not approach the strip as one power of that variable all the way.

Seen after the verdict, so not registered: divided by a factor that comes from the solved
world, the distance from 2 is nearly constant on thin grids, the same for both worlds. That
would mean the limit leaves 2 as the square root of the proportion.

## What was run

Twenty-two worlds on fresh streams 10,388 to 10,409, each asked through the loop (which read
all of them) and read with the power fixed. The bell-curve and uniform worlds had 200 grids
at each side, twice the usual. The seventeen predictions were committed and pushed before
the run (commit 7d29ffc). Cost: 69 minutes at half of one core.

| Rows over columns | Bell curve | Uniform | Apart, in combined errors |
| --- | --- | --- | --- |
| 1/45 | 1.8986 ± 0.0017 | 1.9009 ± 0.0018 | 0.9 |
| 1/64 | 1.9149 ± 0.0020 | 1.9140 ± 0.0020 | 0.3 |
| 1/91 | 1.9225 ± 0.0021 | 1.9241 ± 0.0021 | 0.5 |
| 1/128 | 1.9330 ± 0.0024 | 1.9340 ± 0.0025 | 0.3 |
| 1/181 | 1.9431 ± 0.0028 | 1.9379 ± 0.0027 | 1.3 |

Solved worlds on the thinnest grids: exponential at 1/128, 2.0017 ± 0.0027; geometric
(q = 0.5) at 1/181, 1.9965 ± 0.0031.

| Kind | At 1/16 | At 1/32 |
| --- | --- | --- |
| uniform (stage 3) | 1.8488 ± 0.0017 | 1.8813 ± 0.0022 |
| laplace | 1.8474 ± 0.0020 | 1.8797 ± 0.0022 |
| fair coin | 1.8075 ± 0.0017 | 1.8519 ± 0.0023 |
| gamma, shape 8 | 1.9164 ± 0.0020 | 1.9304 ± 0.0024 |
| poisson, average 2 | 1.9036 ± 0.0020 | 1.9280 ± 0.0023 |

## The predictions

| | Prediction | Measured | |
| --- | --- | --- | --- |
| S1 | neither solved thin world is more than 3 errors from 2 | worst 1.1 | held |
| T1, T2 | each world's limit goes on rising through the five new proportions | rank correlation -1 in both | held |
| T3 | no new direction reads above 2 by two errors | 0 of 10 | held |
| T4 | the two worlds differ by no more than 3 combined errors at any new proportion | worst 1.3 | held |
| T5, T6 | the fit places the thin-strip level to 0.05 or better | ± 0.010 and ± 0.007 | held |
| T7 | bell curve: that level is within 3 errors of 2 | 2.053, 5.2 errors | **failed** |
| T8 | uniform: the same | 2.023, 3.5 errors | **failed** |
| M1, M2 | laplace reads as uniform does at 1/16 and 1/32 | 0.5 and 0.5 errors apart | held |
| M3 | the fair coin reads as uniform does at 1/16 | 17 errors apart | **failed** |
| M4 | and at 1/32 | 9 errors apart | **failed** |
| M5 | poisson (average 2) reads as gamma (shape 8) does at 1/16 | 4.5 errors apart | **failed** |
| M6 | and at 1/32 | 0.7 errors apart | held |
| X1, X2 | gamma (shape 2) at 1/2.83 and 1/16 within 0.008 of the rescaled bell curve | 0.0005 and 0.0027 | held |

## What the failures say

**T7 and T8** are failures of my form, not of the theorem. A level approached as one power of
u (the variable that is the same for a grid on its side) fitted stage 3's limits well, and
with thinner grids its level is fixed to a hundredth and is above 2. Holding the level at 2
the same form now fits badly (a chi-square of 5.1 per degree of freedom for the bell curve
and 2.4 for uniform numbers). The curve bends on the way to the strip.

**M3 and M4.** The fair coin is a whole-number kind, and every whole-number kind measured
reads below continuous kinds of its skewness. That difference survives thinning much longer
than the difference tails make: uniform and laplace numbers, 0.031 apart on the square, are
0.0015 apart by 1 by 16; the coin, 0.086 below uniform numbers on the square, is still 0.041
below.

**M5** I do not understand. Poisson and gamma numbers of one skewness are 0.0073 apart on
the square, 0.0129 at 1 by 16 and 0.0024 at 1 by 32. A gap that grows and then shrinks is
not what either idea says, and one of the two limits at 1 by 16 may simply be 3 errors out.
It would take a repeat to say.

## Read after the verdict, so not registered

Martin, Sly and Zhang's theorem on what the best path collects, put through the first-order
argument of [stage-4.md](stage-4.md), says that for a kind near the exponential one the
limit's distance from 2 in a direction is its distance on the square times a factor
v = 4 × √p / (1 + √p)², for rows over columns p. The bell-curve and uniform worlds are not
near the exponential kind. Even so, dividing their distance from 2 by that factor gives:

| Rows over columns | Factor v | Bell curve: (2 − limit) / v | Uniform: (2 − limit) / v |
| --- | --- | --- | --- |
| 1 | 1.000 | 0.2596 | 0.2746 |
| 1/4 | 0.889 | 0.2517 | 0.2628 |
| 1/16 | 0.640 | 0.2360 | 0.2362 |
| 1/32 | 0.511 | 0.2323 | 0.2325 |
| 1/64 | 0.395 | 0.2153 ± 0.0050 | 0.2177 ± 0.0049 |
| 1/128 | 0.299 | 0.2244 ± 0.0079 | 0.2211 ± 0.0083 |
| 1/181 | 0.258 | 0.2209 ± 0.0110 | 0.2409 ± 0.0104 |

It falls from 0.26 and 0.27 on the square and settles near 0.22, the same in both worlds,
from about 1 by 45 on (the five thinnest average 0.2225 and 0.2207). If that holds, then on
thin grids these worlds read 2 − 0.22 × v, and since v is close to 4 × √p there, the limit
leaves 2 as the square root of the proportion, about 0.9 × √p below it. That is a reading of
sixteen numbers after the fact, with a factor taken from a theory about other kinds. The
factor was worked out before this study's run finished, and was not committed before it.

## Checked another way

`lab verify` passes. The two solved thin worlds are a check against a theorem. Not checked:
the claim M5 failed on has not been repeated.
