# Stage 14: above skewness 2, one cubic term

Written 2026-12-04. Study: `studies/above-two`. Status: **registered, 5 of 7 predictions held,
2 failed.** This is D13 (c).

## In short

- **The hypothesis.** Add one cubic term to stage 11's parabola, the same in every direction
  apart from the direction factor, and keep the curve through the bell curve at skewness 0:

      limit  =  2 − v(p) [ (2 − s)/12 + b(p)(2 − s)² + e (2 − s)³ ],
      b(p)   =  ((2 − bell limit) / v(p) − 1/6 − 8e) / 4,      e = 0.00191.

  The constant e was fitted once on the record. Over 64 continuous worlds of skewness 0.17
  to 3.4, in every direction where the bell curve was read, it took the chi-square from 383
  (the parabola) to 84. It improved the fit below skewness 2 as well as above.
- **Off the square it held: four of four.** Lognormal at 1 by 2, Lomax at 1 by 4, gamma at
  1 by 8 and the eased exponential at 1 by 16 all landed within 0.002 of it. The parabola
  misses three of the four by 3.0 to 3.7 raw errors.
- **On the square it failed: two of two.** Weibull 0.75 (skewness 3.12) read 0.0073 above it,
  3.9 of the test's errors over a bound of 3. The mixed exponential (0.2, 3; skewness 3.58,
  beyond any world on record) read 0.0107 above it, 4.7 errors. The control held: the
  parabola misses the mixed exponential by 12.1 errors, so the cubic is much the nearer of
  the two.
- **What the failures share** (after the verdict, not registered). On the square, the kinds
  that read above the cubic have a far tail heavier than the gamma kind of the same
  skewness. Gamma kinds themselves sit on it up to skewness 3.36. This is the same direction
  as the tails at skewness 0 (stage 13): at a given skewness, heavier far tails read higher on
  the square. Skewness alone, even with a cubic, does not settle the square above 2.

## The look (not registered)

`studies/above-two/look.py`. After stage 11's verdict every continuous world above skewness 2
sat above the parabola, by up to 0.013 on the square and less on thin grids
(`studies/parabola/after.py`). The cubic was fitted to all 64 continuous worlds on record of
skewness 0.17 to 3.4, at every proportion where the bell curve was read. It gave
e = 0.00191 ± 0.00011:

- the chi-square fell from 382.7 to 83.9 over the 64 worlds (1.33 per degree of freedom);
- above 2 it fell from 308.7 to 34.3 over 25 worlds;
- between 0.17 and 2 it fell from 74.0 to 49.6 over 39 worlds.

Gamma numbers of skewness 3.36 sat within 1.4 errors in all eleven directions. The largest
misses left were Weibull 0.8 (+2.9 errors) and Lomax 8 (+2.4), both on the square and both
reading high. The best rival, a second curvature used only above 2, did worse (109.8).

## The registered run

Six worlds, fresh streams 10,498 to 10,503, 200 grids at each side. The seven predictions were
committed and pushed first (commit 7afb3df). The loop read all six worlds. The run took 30
minutes at half of one core. It was meant to follow stage 13's run in the same process, but
the study refused to start from a tree holding stage 13's uncommitted ledger, as it should. It
ran once that was committed, and no stream was touched before then.

The test's error combines the limit's and the cubic's (from the bell curve's and e's), widened
by √(83.9/63):

| World | Skewness | Grid | Found | Cubic | Apart | Raw errors | Test's errors | Parabola |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Weibull 0.75 | 3.12 | square | 2.0790 | 2.0717 | +0.0073 | +4.5 | 3.9 (**failed**) | 2.0642 |
| lognormal 0.7 | 2.89 | 1 by 2 | 2.0603 | 2.0588 | +0.0015 | +0.9 | 0.8 (held) | 2.0546 |
| Lomax 10 | 2.81 | 1 by 4 | 2.0528 | 2.0508 | +0.0020 | +1.4 | 1.2 (held) | 2.0477 |
| gamma 0.4 | 3.16 | 1 by 8 | 2.0596 | 2.0607 | −0.0011 | −0.6 | 0.5 (held) | 2.0544 |
| mixed exponential (0.2, 3) | 3.58 | square | 2.1012 | 2.0905 | +0.0107 | +5.4 | 4.7 (**failed**) | 2.0736 |
| eased exponential 0.8 | 2.75 | 1 by 16 | 2.0337 | 2.0357 | −0.0020 | −1.1 | 1.0 (held) | 2.0338 |

The control P, which had to miss: the parabola's 2.0736 for the mixed exponential is 12.1 of
the same errors away. It held.

I named the mixed exponential most likely to fail, because it lies beyond the record. It
failed, and so did Weibull 0.75, which lies within the record's range. Lomax, the other one
I named, held.

## After the verdict (not registered)

`studies/above-two/after.py` sets every continuous square world above skewness 2 beside the
cubic, with how its tails differ from the gamma kind of the same skewness:

| World | Skewness | Above the cubic | Errors | Kurtosis excess over gamma |
| --- | --- | --- | --- | --- |
| Weibull 0.8 | 2.81 | +0.0051 | +2.9 | +0.86 |
| Lomax 8 | 3.12 | +0.0054 | +2.4 | +5.15 |
| Weibull 0.75 (run) | 3.12 | +0.0073 | +4.5 | +1.37 |
| mixed exponential (0.2, 3) (run) | 3.58 | +0.0107 | +5.4 | +1.58 |
| mixed exponential (0.5, 4) | 2.80 | +0.0008 | +0.4 | −0.46 |
| wavy exponential −0.25 | 2.37 | −0.0025 | −2.1 | −0.90 |
| gamma, seven worlds 2.17 to 3.36 | | −0.0003 to +0.0034 | −0.3 to +1.8 | 0 |

Kinds with heavier far tails than gamma's read high, and lighter ones low. The first-order
score's excess goes the wrong way here. Those kinds' scores are below the gamma kind's, so a
share fitted to them comes out at −0.56 (the chi-square falls from 68.7 to 16.8 over 8). That
is the opposite sign to the +0.235 that held at skewness 0. Kurtosis orders them better but
not cleanly: Lomax 8 has the largest excess and is not the largest miss. Off the square the
same kinds sit close to the cubic, as the four held claims show, so the tail effect is
strongest on the square.

## What it does and does not show

**It shows** that one cubic term carries the limit above skewness 2 off the square, from 1 by
2 to 1 by 16, for four kinds of four families, with one constant fitted on the record. On the
square it carries gamma kinds, but not kinds whose far tails are heavier than gamma's. With
stage 13 it points to one effect on the square, at skewness 0 and above 2 alike: at a given
skewness, heavier far tails read higher.

**It does not show** a measure of the tails that works on the square. Neither the first-order
score nor the kurtosis does. It does not show the cubic is right below skewness 2 either:
the look's improvement there is a fit, not a test (though stage 12's whole-number worlds sit
slightly nearer the cubic than the parabola: a chi-square of 16.3 against 20.6 over six). It
proves nothing.

## Checked another way

`lab verify studies/above-two` passes, with the two usual warnings. Every limit in the run was
read by the loop. The cubic was fixed on the record before any of the six worlds existed.
No second implementation of the measurement was made.
