# Stage 9: skewed kinds on thin grids

Written 2026-12-02. Study: `studies/thin-skew`. Status: **registered, 4 of 4 predictions
held.** This is one of D10's open edges.

On thin grids the light-tailed kinds of no skew leave 2 at one rate, (2 − limit) / v(p) of
about 0.222 with v(p) = 4√p / (1 + √p)² (stages 3b, 7, 8), though on the square they differ.
Is that a property of skewness 0, or do kinds of any one skewness meet on thin grids?

## In short

- **Kinds of one skewness meet on thin grids.** At skewness 1 (look) gamma, Weibull and
  lognormal numbers read 0.084 to 0.114 at 1 by 64 and 1 by 128, each pair within about two
  errors. At skewness 0.5 (registered, fresh grids) the same three read 0.166, 0.166 and
  0.168 at 1 by 64 (worst pair 0.2 errors) and agree within 1.5 errors at 1 by 128: held.
- **A whole-number kind joins them.** Poisson numbers of average 4 (skewness 0.5) read 0.155
  at 1 by 128, against 0.156 for the three continuous kinds there (0.1 errors): held. So did
  poisson of average 2 with gamma of shape 8 (skewness 0.707) in stage 7. The fair coin, the
  coarsest whole-number kind, did not join the kinds of no skew in stage 3b.
- **The thin value sits below the square's, by less as the skewness rises.** At skewness 0.5
  the three pool to 0.164 ± 0.003 on thin grids against 0.1765 on the square, 4.6 errors
  below: held. The drift from square to thin is about 0.04 at skewness 0, 0.013 at 0.5,
  about 0.006 at 1 (look) and none near 2, where stage 4's first-order theory says the value
  does not depend on the proportion at all.

So on thin grids the limit leaves 2 at a rate set, to the precision here, by the kind's
skewness (and, at skewness 0, slightly by its tails, stage 8): about 0.222 at skewness 0,
0.164 at 0.5, 0.10 at 1, 0 at 2 (the exponential kind), −0.09 at 3.36.

## A guess that failed (not registered)

At skewness 0 the thin value, 0.2216 ± 0.0018, is within a third of an error of 2/9, and at
skewness 2 it is 0. A straight line through them, (2 − skewness)/9, also fits skewness 0.5
(0.167 against 0.164) but not skewness 1 (0.111 against about 0.100, 4 errors) or 3.36 (−0.151
against −0.09). It is set aside; the thin value is a smooth curve in the skewness, not that
line.

## The look (not registered)

| Kind (skewness 1) | 1 by 64 | 1 by 128 |
| --- | --- | --- |
| gamma (shape 4) | 0.102 ± 0.005 | 0.114 ± 0.008 |
| Weibull (c = 1.564) | 0.096 ± 0.005 | 0.084 ± 0.009 |
| lognormal (σ = 0.314) | 0.103 ± 0.005 | 0.096 ± 0.009 |

On the square, kinds of skewness 1 stand at about 0.105 (gamma 4: 0.107).

## The registered run

Seven worlds on fresh streams 10,463 to 10,469, four predictions committed and pushed first
(commit c060529). The loop read all seven. Cost: 67 minutes at half of one core.

| Kind (skewness 0.5) | 1 by 64 | 1 by 128 |
| --- | --- | --- |
| gamma (shape 16) | 0.166 ± 0.005 | 0.156 ± 0.009 |
| Weibull (c = 2.2156) | 0.166 ± 0.005 | 0.164 ± 0.009 |
| lognormal (σ = 0.16405) | 0.168 ± 0.005 | 0.146 ± 0.009 |
| poisson (average 4) | | 0.155 ± 0.008 |

| Claim | Measured | |
| --- | --- | --- |
| M64: the three continuous kinds read the same at 1 by 64 | worst pair 0.2 errors | held |
| M128: the same at 1 by 128 | worst pair 1.5 errors | held |
| B: their six values pooled below the square value 0.1765 by at least two errors | 0.1636 ± 0.0025, 4.6 errors below | held |
| P: poisson (average 4) at 1 by 128 reads as the three there | 0.155 against 0.156, 0.1 errors | held |

## What it does and does not show

**It shows** that on thin grids kinds of one skewness leave 2 at one rate, continuous ones
and at least the finer whole-number ones alike, at skewness 0, 0.5 and (look) 1; and that the
thin rate sits below the square's by an amount that shrinks as the skewness rises toward 2.

**It does not show** a formula for the thin rate as a function of skewness (the straight-line
guess failed), or that the coarsest whole-number kinds join (the fair coin does not, at the
proportions measured). It proves nothing.

## Checked another way

`lab verify` passes. Three families with different tails and hazards (gamma and Weibull
rising, lognormal mixed) at each skewness. Not checked: skewness above 1 on grids thinner than
1 by 32.
