# Stage 11: one parabola in the skewness, in every direction

Written 2026-12-04. Study: `studies/parabola`. Status: **registered, 8 of 8 predictions
held.** This is D12: "I dont think we should ask why it fits, i think we should propose a
hypothesis".

*Corrected 2026-12-05, after an independent review (docs/review-2026-12-05.md).* Four
corrections are marked below:
- the look's count and chi-square;
- the scope near skewness 0, which stage 13 contradicted;
- the reading above skewness 2;
- the run's length (35 minutes, not 36).

The verdict is unchanged.

## In short

- **The hypothesis.** For a continuous kind of number with skewness s between 0 and 2, on a
  grid whose rows are a proportion p of its columns, the limit is

      limit  =  2 − v(p) [ (2 − s)/12  +  b(p) (2 − s)² ],     v(p) = 4√p / (1 + √p)².

  The first term is stage 4's first-order theory, exact at s = 2 (the exponential world).
  The second is a curvature b(p) that depends on the direction alone. It is not fitted to
  any kind: it is read off the bell curve (s = 0) at the same proportion. It is 0.0233 on the
  square, 0.0195 at 1 by 8, 0.0173 at 1 by 16, and on thin grids about 1/72. There the
  hypothesis becomes (2 − s)(8 − s)/72, stage 10's fit with its constant set to 1/72.
- **It predicted six worlds never measured**, before any of them existed. These were a
  lognormal and a bounded beta on the square, a Weibull at 1 by 8, a lognormal at 1 by 5.66,
  a gamma at 1 by 16 and a half-normal at 1 by 22.6. All six landed within 0.004 of it: 0.4
  to 2.0 of the test's errors, against a bound of 3. Both controls missed as they had to,
  so the curvature is needed and it does depend on the direction.
- **So to the precision here** the limit of a continuous kind follows from two things: its
  skewness and the bell curve's limit in the same direction. The registered worlds had
  skewness 0.25 to 1.25. *Corrected:* this is so for kinds whose tails are like the gamma
  family's. Stage 13 found kinds of skewness 0.12 to 0.22 with tails unlike gamma's that sit
  up to 0.0125 off the parabola, so "skewness 0 to 2" overstated the scope.
- **But it is not shown to be exact.** On the test's raw errors (before the widening that was
  registered) the six worlds give a chi-square of 2.3 per world: they scatter about 1.5
  times as widely as the errors alone would say.
  Their signs are mixed, with no pattern by direction or skewness. It is good to about 0.003
  in the limit.

## The hypothesis and the look (not registered)

Stage 10 found that on thin grids the rate at which the limit leaves 2 is a parabola in the
skewness: (2 − s)/12 + 0.0144 (2 − s)². On the square, stage 2b's curve of the limit
against skewness had the same look, and stage 4 gave its slope at s = 2. The guess was
that every direction has such a parabola, with a straight part fixed by theory and a
curvature fixed by one reference kind. The reference kind was the bell curve, because it
had been measured in every direction (stage 3).

The curvature in each direction, b(p) = ((2 − bell limit) / v(p) − 1/6) / 4, from the bell
curve's limits on record (`studies/parabola/look.py`):

| Proportion | 1 | 1/1.41 | 1/2 | 1/2.83 | 1/4 | 1/5.66 | 1/8 | 1/11.3 | 1/16 | 1/22.6 | 1/32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b(p) | 0.02325 | 0.02288 | 0.02253 | 0.02227 | 0.02125 | 0.02070 | 0.01953 | 0.01853 | 0.01733 | 0.01603 | 0.01641 |
| ± | 0.00026 | 0.00026 | 0.00027 | 0.00032 | 0.00035 | 0.00040 | 0.00047 | 0.00057 | 0.00069 | 0.00088 | 0.00102 |

Against the continuous worlds on record with skewness 0.17 to 2, with nothing fitted beyond
the bell curve, the look reported that the formula placed 37 worlds within 2.6 errors, with
a chi-square of 1.53 per world.

*Corrected 2026-12-05.* The code that made that count was never committed, and the count
cannot be made again from the record. Read again with `gridpaths.onrecord`, the record before
this run holds 33 such worlds at the proportions where the bell curve was read:
- the chi-square is 1.82 per world;
- the residuals on the square average +0.84 errors;
- the largest miss is gamma of shape 13.4 (skewness 0.55) on the square, at +4.0 errors,
  with gamma 3.4 at +2.8.

Leaving out the six square gamma worlds of stage 4b gives 27 worlds at 1.22 per world, which
suggests the look missed them. So "the whole gamma family on the square" was wrong. The
registered widening, √1.53, was narrower than √1.82 would have been. That made the test
stricter, so the verdict stands. The worlds the look named were:

- the gamma family on the square (all but one within 2.8 errors; shape 13.4 at +4.0);
- Weibull, Gumbel, half-normal, lognormal and beta (2, 5) on the square;
- the near-exponential kinds of stage 4;
- gamma 2 at 1 by 2.83 and 1 by 16, and gamma 8 at 1 by 16 and 1 by 32;
- the eased kind at 1 by 4 and 1 by 16;
- every thin-grid world of stages 9 and 10.

It leaves out one known edge. At skewness exactly 0 on the square the tails move the limit
(stage 2b): uniform numbers sit 10.7 errors below the formula, triangular 3.1 below,
logistic 6.0 above, Laplace 9.6 above. On thin grids this is gone for light tails and leaves
about 7% for heavy ones (stage 8). The hypothesis was stated without that edge.

## The registered run

Six worlds, each a kind, skewness and proportion not on the record, all at proportions where
the bell curve was read. Fresh streams 10,480 to 10,485, 200 grids at each side. The eight
predictions were committed and pushed first (commit a11dfbe). The loop read all six worlds
and each limit was read with the power fixed. Cost: 35 minutes at half of one core.

The test's error for each world combines the limit's error with the hypothesis's own error
(from the bell curve's). It was then widened by √1.53, the look's excess scatter. The bound
was three of those errors.

| World | Skewness | Proportion | Found | Hypothesis | Apart | Raw errors | Test's errors |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lognormal (σ 0.314) | 1 | 1 | 1.8950 | 1.8934 | +0.0016 | +1.6 | 1.3 (held) |
| beta (3, 4.91), bounded | 0.3 | 1 | 1.7902 | 1.7912 | −0.0010 | −0.9 | 0.7 (held) |
| Weibull (c 1.836) | 0.75 | 1/8 | 1.8993 | 1.8960 | +0.0033 | +2.4 | 2.0 (held) |
| lognormal (σ 0.382) | 1.25 | 1/5.66 | 1.9364 | 1.9382 | −0.0018 | −1.5 | 1.2 (held) |
| gamma (shape 64) | 0.25 | 1/16 | 1.8718 | 1.8727 | −0.0009 | −0.5 | 0.4 (held) |
| half-normal | 0.995 | 1/22.6 | 1.9450 | 1.9426 | +0.0024 | +1.4 | 1.2 (held) |

**The controls**, both of which had to miss:

- C: for the gamma world at 1 by 16, the first-order line alone ((2 − s)/12, no curvature)
  gives 1.9067, 14.8 of the test's errors from the measured 1.8718. It missed by at least 3,
  so the claim held.
- D: for the same world, the square's curvature (0.02325) in place of 1 by 16's (0.01733)
  gives 1.8611, 4.5 errors off. It missed by at least 2, so the claim held. So a curvature
  that stays the same in every direction is ruled out at this world.

The claims most likely to fail were stated in advance as the beta world and the lognormal
world on the square. The beta world held most comfortably of the six (0.7). That is worth
noting: at skewness 0, bounded kinds sit well below the formula (the uniform), but a
bounded kind at skewness 0.3 does not.

## What it does and does not show

**It shows** that one formula, made from the first-order theory and the bell curve's limits,
predicted the limit of six continuous kinds of skewness 0.25 to 1.25, in directions from the
square to 1 by 22.6, to within about 0.003. That includes a bounded kind and two lognormal kinds,
whose right tails are heavier than the gamma family's. It also includes one direction
(1 by 5.66) where no kind in scope but the bell curve had been measured. Nothing was fitted to any of the six kinds. With it, the whole picture of stages
2b, 3, 4, 9 and 10 for such kinds is one statement: skewness and direction set the limit,
and the bell curve sets the curvature.

**It does not show** that the formula is exact. On raw errors the six worlds have a
chi-square of 13.8 over 6, or 2.3 per world. That is above the 1.53 the widening allowed for.
Results that wide or wider come up about one time in 30 if the formula were exact and the
errors honest. So the reading is "close, to about 0.003", not "the law". Four other things
are not shown:

- Why the curvature depends on the direction as it does, or why the bell curve should be
  the reference.
- Above skewness 2: the parabola is not tested there, except on thin grids (stage 10, to
  skewness 3).
- Whole-number kinds, which this does not cover.
- Skewness exactly 0 on the square, where the tails decide. *Corrected:* near 0 as well.
  Stage 13 found the tails still move the limit at skewness 0.12 to 0.22.

It proves nothing.

## After the verdict: above skewness 2 (not registered)

The hypothesis was stated for skewness 0 to 2. Afterwards I read the continuous worlds on
record above 2 against it, unchanged (`studies/parabola/after.py`). This is exploratory.

On the square the worlds above skewness 2.5 sit above the parabola, by more as the skewness
grows:

| World | Skewness | Found − formula | Errors |
| --- | --- | --- | --- |
| gamma 0.71 | 2.38 | +0.004 | +2.1 |
| mixed exponential | 2.80 | +0.004 | +2.1 |
| Weibull 0.8 | 2.81 | +0.009 | +4.9 |
| gamma 0.5 | 2.83 | +0.005 | +2.5 |
| Lomax 8 | 3.12 | +0.013 | +5.8 |
| gamma 0.354 | 3.36 | +0.013 | +6.0 |

Gamma 0.354 sits above it in every direction measured in stage 3. The gap is 0.013 on the
square, about 0.010 out to 1 by 5.66, and 0.005 at 1 by 22.6 and 1 by 32 (1.6 errors there).
*Corrected 2026-12-05.* `after.py` read only part of the record. The worlds it did not read
are stage 4's and stage 4b's: wavy exponential −0.25, Weibull 0.9, gamma 0.85, eased
exponential 0.4, gamma 0.6 and gamma 0.424. Across all 25 continuous worlds on record above
skewness 2:
- 22 sit above the parabola;
- above 2.5, all 16 do, by 1.6 to 6.5 errors;
- between 2 and 2.4 they straddle it: wavy exponential −0.25 at −1.6, Weibull 0.9 at 0.0 on
  the square and −1.3 at 1 by 4, gamma 0.85 at −0.2.

So above about 2.5 the square's curve bends less than the parabola, as stage 2b's "levels
off" said.
The gap shrinks as the grid thins. That fits stage 10, where the thin form held to skewness
3 with its gamma point there a little high. The parabola's scope of 0 to 2 is therefore a real
edge on the square, not just a caution.

## Checked another way

`lab verify studies/parabola` passes, with the same two warnings as every earlier study: the
registration was written before its commit, and the study names no rerun. The curvature was
fixed from the bell curve's limits on record (stages 1 and 3), before any of the six worlds
existed. The straight term is stage 4's theory, not a fit. No second implementation of the
measurements was made. The limits come from the same instrument as every other stage,
which was checked on the solved worlds (stage 0).
