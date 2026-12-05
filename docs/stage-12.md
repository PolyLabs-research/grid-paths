# Stage 12: whole-number kinds read as their jittered partners

Written 2026-12-04. Study: `studies/whole`. Status: **registered, 8 of 8 predictions held.**
This is D13 (d).

*Corrected 2026-12-05, after an independent review (docs/review-2026-12-05.md):* how the
coarse kinds miss, one rounded figure, and how the scatter is stated. The verdict is
unchanged.

## In short

- **The hypothesis.** Take a whole-number kind W and add to each number an independent uniform
  number between 0 and 1. Rounding the result down gives W back exactly, so W is the rounded
  form of this continuous "jittered partner" W + U. Stage 6 found that rounding hardly moves
  the limit. So W should read as W + U, and stage 11's parabola gives that from the partner's
  skewness:

      s_j  =  k3 / (variance + 1/12)^(3/2),

  where k3 is W's third cumulant. Adding U adds 1/12 to the variance and nothing to the third
  cumulant. Nothing is fitted to the kind. The scope is kinds whose spread is at least 0.65
  of a step. That edge was set after looking.
- **It predicted six whole-number worlds never measured** (three Poisson, three negative
  binomial, from the square to 1 by 16). All six landed within 0.0034 of their partners'
  limits: 0.3 to 2.6 of the test's widened errors, against a bound of 3.
- **The kind's own skewness is the wrong ruler.** Used in the partner's place, it misses
  Poisson 0.7 by 0.021 and Poisson 0.5 by 0.028 (17 and 21 errors). Both controls held.
- **So "whole-number kinds read low" is the ruler.** A whole-number kind reads as the
  continuous kind it is the rounding of. Its own skewness overstates that kind's. This turns
  stage 6's reading into a formula with nothing fitted.
- **Not shown exact.** On raw errors the six give a chi-square of 3.4 per world: they
  scatter about 1.85 times as widely as the errors allow. Negative binomial (2, 0.4) is 3.1 raw errors above its partner. So the formula is
  close, to about 0.003, and not exact.

## The look (not registered)

`studies/whole/look.py` read every whole-number world on record against the parabola at its
own skewness and at its partner's:

- **Spread of 0.78 or more.** Twelve worlds: geometric q = 0.3 to 0.9, negative binomial
  (3, 0.5) and (1, 0.35), and Poisson 2 on the square, at 1 by 16 and at 1 by 32. The partner
  placed all twelve within 2.5 errors, a chi-square of 1.39 per world. Their own skewness
  missed Poisson 2 on the square by 6.1 errors and the geometric kinds by up to 16.
- **Spread of 0.56 or less.** Geometric q = 0.1 and 0.2, Poisson 0.15, negative binomial
  (2, 0.1) and the coins: the partner fails. The right-skewed ones read above it, by 5.6 to
  48 errors. The fair coin reads far below it: 0.10 below the bell curve on the square
  (−74 errors), and −17 and −10 errors at 1 by 16 and 1 by 32. The p = 0.8 coin, skewed to the
  left, reads below it too (−283 errors); it is the known flat edge.
- **Stage 6's rounded Weibull worlds** (c = 1.5, rounded down at 0.5, 1 and 1.5 spreads):
  at spreads of 2.01, 1.02 and 0.68 steps they sit 1.5, 0.5 and 1.1 errors from their
  partners, and 1.0, 7.2 and 12.7 from the parabola at their own skewness.

## The registered run

Six worlds, fresh streams 10,486 to 10,491, 200 grids at each side. The eight predictions were
committed and pushed first (commit eb22702). The loop read all six worlds. The run took 71
minutes at half of one core. The test's error combines the limit's and the parabola's,
widened by √1.39.

| World | Grid | Spread | Own skewness | Partner's | Found | Partner | Apart | Raw errors | Test's errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Poisson 0.7 | square | 0.84 | 1.195 | 1.010 | 1.8965 | 1.8947 | +0.0019 | +1.8 | 1.5 (held) |
| Poisson 1.5 | square | 1.22 | 0.816 | 0.753 | 1.8596 | 1.8599 | −0.0004 | −0.4 | 0.3 (held) |
| negative binomial (2, 0.4) | square | 1.49 | 1.565 | 1.481 | 1.9539 | 1.9505 | +0.0034 | +3.1 | 2.6 (held) |
| Poisson 0.5 | 1 by 4 | 0.71 | 1.414 | 1.122 | 1.9218 | 1.9204 | +0.0013 | +1.2 | 1.0 (held) |
| negative binomial (5, 0.3) | 1 by 8 | 1.75 | 1.061 | 1.020 | 1.9249 | 1.9224 | +0.0024 | +1.9 | 1.6 (held) |
| negative binomial (1.5, 0.5) | 1 by 16 | 1.73 | 1.732 | 1.662 | 1.9780 | 1.9807 | −0.0027 | −1.7 | 1.4 (held) |

**The controls**, which had to miss: the parabola at the kind's own skewness gives 1.9179 for
Poisson 0.7 (17.2 of the test's errors away) and 1.9501 for Poisson 0.5 at 1 by 4 (21.4 away).
Both held.

*Added 2026-12-05, after the second review:* the Poisson 0.5 world at 1 by 4, both its claim and
its control, was predicted from the bell curve's limit at 1 by 4. The loop's own held-out test
did not pass there in stage 3, so it did not read a limit. The limit with the power fixed lies
smoothly between its neighbours (docs/law.md).

Poisson 0.5 was the claim most likely to fail, being nearest the edge of the scope. It held
at 1.0. The closest call was negative binomial (2, 0.4), at 2.6 against the bound of 3.

## What it does and does not show

**It shows** that whole-number kinds of spread 0.71 and up follow the parabola once their
skewness is measured on the continuous kind they round from. That holds in all four
directions tested, from the square to 1 by 16, with nothing fitted to them. It was within about 0.003 for six kinds,
where the kind's own skewness misses by up to 0.028. With stage 6 it gives a plain account
of why whole-number kinds seemed to read low (stage 2b): the ruler was wrong, not the kinds.

**It does not show** that the formula is exact. On raw errors the six give a chi-square of
20.6 over 6 (3.4 per world). A spread that wide comes up about 1 time in 460 if the formula
and the errors were both exact. Some of that is the parabola's own inexactness, which stage 11
found too, and some may be the jitter. It does not reach coarse kinds (spread 0.56 or less),
where the partner fails, or kinds of no skew, where the tails matter (stage 13). The edge at
0.65 was set after looking and was tested only by one world near it. It proves nothing.

## Checked another way

`lab verify studies/whole` passes, with the two usual warnings. The partner's skewness is exact
algebra (the uniform's cumulants). The predictions use only the bell curve's limits on record
and stage 4's first-order line. No second implementation of the measurement was made.
