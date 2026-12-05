# Stage 15: one measure of the far tail for the square

Written 2026-12-05. Study: `studies/tail-measure`. Status: **registered, 5 of 8 predictions
held, 3 failed.** This is D14 (b).

## In short

- **The hypothesis.** On the square, a continuous kind of skewness s reads stage 14's cubic
  plus a tail term:

      0.0053 (s − 1.33)²  [ M(kind) − M(gamma kind of skewness s) ],

  with M the average of the largest of 1,024 levelled numbers. The far tail would matter at
  both ends of the skewness range and not near 1.33. On the record it placed all 29 non-gamma
  square worlds at a chi-square of 47.5, against 837 with no term. The measure, the shape and
  both constants were chosen after seeing them, among about forty variants.
- **It held for four of the six fresh kinds:**
  - the generalized normal of shape 8 (0.7 of the test's errors);
  - Weibull 0.7 at skewness 3.50 (0.1);
  - beta (1, 2) (2.4);
  - lognormal 0.75 at skewness 3.26 (2.9, near the bound of 3).
- **It failed for two kinds and for one control.**
  - Student's t (5), whose tails thin as a power, read 0.0082 above it (3.8 errors). Every
    measure tried so far undercounts power tails at skewness 0.
  - The asymmetric Laplace at skewness 1.28 read 0.0045 below the cubic, where the
    hypothesis says the tails do not matter (3.0 errors, over the bound by a hair).
  - The control for the lognormal failed. The cubic alone is only 1.6 errors from it, so the
    term was not needed there: the lognormal kept 0.36 of it.
- **On raw errors the six give a chi-square of 11.2 per world.** The form is a rough
  description, not a law. What it gets right is the direction at both ends. Its sizes are
  wrong by kind: about right for Weibull and the generalized normal, too small for Student's
  t, and too large for the lognormal.

## The look (not registered)

`studies/tail-measure/look.py`. The 29 continuous square worlds on record that are not gamma
kinds were each set against stage 14's cubic. These are the worlds of `gridpaths.onrecord`
plus the square worlds of stages 13 and 14's runs. Several candidate measures of the tails
were each taken as the excess over the gamma kind of the same skewness. One constant fitted
none of them over all 29: the best, the largest of 256, left a chi-square of 164. The reason
was visible: the 13 worlds in the middle (skewness 0.3 to 2.4) read on the cubic whatever
their tails (19 with no term), while the ends moved. With the term made to vanish at one
middle skewness, the largest of 1,024 did best (47.5). The others, with the same shape:

| Measure | Chi-square |
| --- | --- |
| the largest of 1,024 | 47.5 |
| the largest of 256 | 56.6 |
| the largest of 4,096 | 59.2 |
| the kurtosis | 119.7 |
| the first-order score | 122.0 |

The script prints all of these. The other variants tried, the smallest of n, other n and a
|s − s0| shape, were in a scratch script not kept; none did better. The new measure is in the
code as `gridpaths.properties.expected_largest`. It is checked exactly against the exponential
kind (H_n − 1), against `max_of_two`, and against a sample of Student's t.

## The registered run

Six square worlds, fresh streams 10,504 to 10,509, 200 grids at each side. The eight
predictions were committed and pushed first (commit cf39015). The loop read all six worlds.
The run took 55 minutes at half of one core. The test's error combines the limit's, the
cubic's and the two fitted constants' (their covariance), widened by √(47.5/27):

| World | Skewness | Found | Hypothesis | Cubic alone | Apart | Raw errors | Test's errors |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Student's t (5) | 0 | 1.7688 | 1.7606 | 1.7404 | +0.0082 | +5.1 | 3.8 (**failed**) |
| generalized normal, shape 8 | 0 | 1.7282 | 1.7294 | 1.7404 | −0.0012 | −0.9 | 0.7 (held) |
| asymmetric Laplace, kappa 0.7 | 1.28 | 1.9245 | 1.9290 | 1.9290 | −0.0045 | −4.0 | 3.0 (**failed**) |
| beta (1, 2) | 0.57 | 1.8336 | 1.8303 | 1.8349 | +0.0032 | +3.2 | 2.4 (held) |
| lognormal, sigma 0.75 | 3.26 | 2.0838 | 2.0938 | 2.0781 | −0.0101 | −3.9 | 2.9 (held) |
| Weibull, c 0.7 | 3.50 | 2.0959 | 2.0963 | 2.0877 | −0.0004 | −0.2 | 0.1 (held) |

**The controls**, which had to miss:
- the cubic alone, for Student's t (5), is 13.3 of the test's errors away: held;
- the cubic alone, for the lognormal, is 1.6 errors away: **failed**.

The claims named most likely to fail were Student's t and the lognormal. Student's t failed.
The lognormal held its own claim but failed its control, which means the test could not tell
the hypothesis from the cubic alone there. The asymmetric Laplace, in the middle, was not
named and failed.

## After the verdict (not registered)

`studies/tail-measure/after.py`. The share of the hypothesis's tail term that each fresh world
showed against the cubic:

| World | Term | Seen | Share |
| --- | --- | --- | --- |
| Student's t (5) | +0.0203 | +0.0285 | 1.40 |
| generalized normal 8 | −0.0110 | −0.0121 | 1.10 |
| beta (1, 2) | −0.0045 | −0.0013 | 0.29 |
| lognormal 0.75 | +0.0157 | +0.0057 | 0.36 |
| Weibull 0.7 | +0.0086 | +0.0082 | 0.96 |
| asymmetric Laplace 0.7 | +0.0000 | −0.0045 | — |

So the measure has the right sign wherever the term is large. But kinds with power or
lognormal tails are miscounted: Student's t undercounted at skewness 0, the lognormal
overcounted above 3. The record's Lomax 8 was overcounted the same way (−2.3 errors). The
largest of 1,024 reaches far into such tails, and the limit does not follow it there.

**The middle is not tail-blind after all.** The asymmetric Laplace at skewness 1.28 has an
exponential tail below as well as above. It reaches further below the gamma kind than any
middle kind on record: its expected smallest of 64 is 0.67 spreads lower. It reads 0.0045
below the cubic. The kinds on record in the middle reach at most 0.25 lower, and read within
2.1 errors of the cubic. One world suggests that a long lower tail pulls the limit down. That
is a guess from one world.

## What it does and does not show

**It shows** that at both ends of the skewness range a measure of the upper far tail predicts
the direction of the tails' effect on the square, and roughly its size for kinds with light or
stretched-exponential tails. That held for the generalized normal and Weibull 0.7, within 0.2
to 0.9 raw errors. It also shows that no single such measure carries power tails, lognormal
tails and the rest together. And the claim that the tails do not matter in the middle is
refuted for a kind with a long lower tail.

**It does not show** a law for the tails on the square. The registered form missed by 11.2
raw chi-square per world, failed two of six kinds and one of two controls. The lower-tail
reading is one world. It proves nothing.

## Checked another way

`lab verify studies/tail-measure` passes, with the two usual warnings. The measure was
checked exactly before the run (tests/test_properties.py). Every figure in this write-up comes
from look.py, after.py or the run's record, which read the whole record through
`gridpaths.onrecord` and the runs' own records (the rule set after the review of
2026-12-05).
