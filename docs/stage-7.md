# Stage 7: how the limit leaves 2 on thin grids

Written 2026-12-01. Study: `studies/thin`. Status: **registered, 9 of 11 predictions
held.** This is D6 (c), agreed in D8.

On a thin strip every kind reads 2 (a theorem). Stage 3b found, after its verdict, that the
bell-curve and uniform worlds approach it the same way: their distance from 2, divided by
the direction factor v(p) = 4√p / (1 + √p)² of stage 4, settles on one constant, 0.2216 ±
0.0018, from 1 by 45 to 1 by 181. That would mean the limit leaves 2 as the square root of
the proportion, by the same amount for every continuous kind of no skew. This stage tested
that on three kinds never put on thin grids, and repeated the one claim of stage 3b I could
not account for.

## In short

- **Roughly one constant, not cleanly.** Five of the six new values lie within 1.5 errors
  of 0.2216: logistic numbers 0.229 and 0.221 at 1 by 64 and 1 by 128, triangular 0.224 and
  0.230, laplace 0.229 at 1 by 64. Pooled, all six give 0.2297 ± 0.0024, 2.7 errors above
  0.2216, inside the bound of 3.
- **Laplace numbers at 1 by 128 fall behind.** They give 0.258 ± 0.008, **4.2 errors off:
  failed**. So the three kinds do not read the same at 1 by 128 (laplace against logistic,
  3.1 errors: **failed**); at 1 by 64 they do (0.8 errors). Laplace numbers have the
  heaviest tails of the three.
- **Stage 3b's unexplained miss did not repeat.** Poisson numbers of average 2 and gamma
  numbers of shape 8, 4.5 errors apart at 1 by 16 in stage 3b, now read 1.9096 and 1.9128,
  1.2 errors apart: held. The first gap was most likely chance.
- **The control held**: the exponential world at 1 by 128 reads 2.0041 ± 0.0028.

## The registered run

Nine worlds on fresh streams 10,444 to 10,452; eleven predictions committed and pushed first
(commit b2d5e9b). The loop read all nine. Cost: 35 minutes at half of one core.

| Kind | 1 by 64: limit | (2 − limit)/v | 1 by 128: limit | (2 − limit)/v |
| --- | --- | --- | --- | --- |
| logistic | 1.9094 ± 0.0019 | 0.229 ± 0.005 (1.5 errors, held) | 1.9340 ± 0.0025 | 0.221 ± 0.008 (0.1, held) |
| triangular | 1.9116 ± 0.0019 | 0.224 ± 0.005 (0.4, held) | 1.9312 ± 0.0024 | 0.230 ± 0.008 (1.1, held) |
| laplace | 1.9094 ± 0.0020 | 0.229 ± 0.005 (1.5, held) | 1.9230 ± 0.0025 | 0.258 ± 0.008 (4.2, **failed**) |

v is 0.3951 at 1 by 64 and 0.2985 at 1 by 128. "Errors" count the value's and the
constant's together.

| Claim | Measured | |
| --- | --- | --- |
| P: the six pooled within 3 errors of 0.2216 | 0.2297 ± 0.0024, 2.7 errors | held |
| E64: the three read the same at 1 by 64 | worst pair 0.8 errors | held |
| E128: the same at 1 by 128 | worst pair 3.1 errors | **failed** |
| M: repeat of M5, poisson and gamma at 1 by 16 | 1.2 errors | held |
| S: the exponential at 1 by 128 reads 2 | 1.5 errors | held |

## Read after the verdict, so not registered

- From 1 by 64 to 1 by 128 the logistic and triangular limits rose by 0.025 and 0.020, and
  the laplace limit by 0.014. On the square laplace numbers read highest of the three
  (1.7561 against 1.7494 and 1.7359); by 1 by 64 the three are level; by 1 by 128 laplace is
  lowest. Its tails seem to slow its approach to 2. Whether that is so, or the laplace value
  at 1 by 128 is a large fluctuation or the extrapolation straining (the smallest grids at
  1 by 128 are few rows tall), these runs cannot say.
- Taken with stage 3b, sixteen thin worlds of five kinds of no skew give values from 0.215
  to 0.258; without the one laplace value, 0.215 to 0.241. The square-root departure from 2
  holds as an approximate description; a single shared constant holds at 1 by 64 and
  needs qualifying at 1 by 128.

## What it does and does not show

**It shows** that continuous kinds of no skew approach 2 on thin grids at nearly the same
rate, 0.22 to 0.23 times the direction factor, with the heavy-tailed laplace kind lagging at
the thinnest grid measured; and that stage 3b's one unexplained failure does not repeat.

**It does not show** an exact constant, or why tails would matter at the thin end. It says
nothing about skewed kinds on thin grids.

## Checked another way

`lab verify` passes. The control is a check against a theorem at the thinnest proportion
used. Not checked: whether the extrapolation at 1 by 128 is as honest for heavy-tailed kinds
as for the solved ones it was sized on (stage 3b's look used the exponential twin).
