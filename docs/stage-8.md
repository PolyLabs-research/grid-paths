# Stage 8: heavy tails at the thin end

Written 2026-12-01. Study: `studies/thin-tails`. Status: **registered, 5 of 5 predictions
held.** This is D9's first item.

Stage 7 found that continuous kinds of no skew leave 2 on thin grids at nearly one rate,
(2 − limit) / v(p) ≈ 0.2216 with v(p) = 4√p / (1 + √p)², except laplace numbers at 1 by 128,
which gave 0.258, 4.2 errors off. Was that a fluctuation, the fit straining on grids only a
few rows tall, or heavy tails slowing the approach?

## In short

- **Not the fit straining.** Refitting stage 7's laplace world without its smallest grids
  left the value where it was (0.258 to 0.276).
- **Partly chance.** The same world on fresh grids gave 0.235 ± 0.008.
- **No lag that grows as the grid thins.** Laplace's values from 1 by 64 to 1 by 181 show no
  trend (registered: 1 by 181 within 0.7 combined errors of 1 by 64, held).
- **But a small, steady excess for heavy tails** (registered, held). On fresh grids,
  laplace's values pooled are 0.239 ± 0.005 and Student's t (5 degrees of freedom), whose
  tails are heavier still, 0.237 ± 0.005: 3.5 and 3.0 errors above 0.2216. Together they are
  2.7 combined errors above the bell curve on the same grids, which sits on 0.2216 (0.223,
  the control).

So on thin grids the limit leaves 2 as the square root of the proportion for every
continuous kind of no skew measured, at a rate that is nearly universal: about 0.222 times
the direction factor for light tails and about 0.238 for heavy ones, some 7% more. Stage 7's
failure was this excess, made larger by chance at one point.

## The look (not registered)

Refits of stage 7's laplace world without its smallest grids: 0.258, 0.259, 0.260, 0.247,
0.276 as sides below 200, 400, 800 and 1,200 are dropped. Then, on look streams:

| World | (2 − limit) / v | From 0.2216 |
| --- | --- | --- |
| laplace 1 by 128, again | 0.235 ± 0.008 | +1.7 errors |
| laplace 1 by 90.5 | 0.231 ± 0.006 | +1.5 |
| laplace 1 by 181 | 0.239 ± 0.010 | +1.7 |
| logistic 1 by 181 | 0.218 ± 0.011 | −0.3 |
| Student's t (5) 1 by 128 | 0.239 ± 0.008 | +2.1 |

Laplace's five thin values to that point pooled to 0.2355 ± 0.0031, 3.9 errors above 0.2216.

## The registered run

Six worlds on fresh streams 10,457 to 10,462, five predictions committed and pushed first
(commit b151236). The loop read all six. Cost: 35 minutes at half of one core.

| Kind | 1 by 64 | 1 by 181 | Pooled | |
| --- | --- | --- | --- | --- |
| laplace | 0.240 ± 0.005 | 0.232 ± 0.011 | 0.239 ± 0.005 | H_lap: 3.5 errors above 0.2216, held |
| Student's t (5) | 0.236 ± 0.005 | 0.241 ± 0.011 | 0.237 ± 0.005 | H_t: 3.0 errors above, held |
| bell curve | 0.227 ± 0.005 | 0.205 ± 0.011 | 0.223 ± 0.005 | L (control): 0.3 errors from 0.2216, held |

- D: the four heavy values pooled, 0.238, above the bell curve's pooled 0.223 by 2.7 combined
  errors (bound 2): held.
- G: laplace at 1 by 181 within 0.7 combined errors of 1 by 64: held.

## What it does and does not show

**It shows** that stage 7's one failure was not the instrument and not a growing lag, but a
small real dependence of the thin-grid rate on the tails, of about 7%, added to chance. With
it, the thin end has a simple description: the limit leaves 2 as 0.22 to 0.24 times
4√p / (1 + √p)², the lower end for light tails.

**It does not show** how the rate depends on the tails in general (two heavy kinds, both
symmetric), or anything for skewed kinds on thin grids. It proves nothing.

## Checked another way

`lab verify` passes. The control kind (the bell curve) reproduces the constant it came from on
fresh grids. The refits without the smallest grids check the extrapolation on the world in
question. Not checked: a kind with tails heavier than Student's t (5); a solved world on
grids this thin with this design was checked in stages 3b and 7 and read 2.
