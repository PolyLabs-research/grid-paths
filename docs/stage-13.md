# Stage 13: the tails at skewness 0 on the square

Written 2026-12-04. Study: `studies/tails`. Status: **registered, 3 of 6 predictions held, 3
failed.** This is D13 (b).

*Corrected 2026-12-05, after an independent review (docs/review-2026-12-05.md):* the
rule's scope, which tails were tested fresh, one label, and the cut behind "sizable". The
verdicts are unchanged.

## In short

- **The hypothesis had two parts.** (1) On the square, a kind of no skew reads the bell
  curve's limit plus 0.2354 times the excess of its first-order score over the bell curve's
  (the score of stage 4, gridpaths.firstorder). (2) For skewed kinds the same term fades
  fast: by skewness 0.22, less than half of it would be left.
- **Part (1) held for the two light-tailed kinds and failed for the power-tailed one.**
  - Beta (2, 2), bounded: 1.7308 against the rule's 1.7308 (0.04 errors apart).
  - Generalized normal of shape 4: 1.7316 against 1.7324 (0.5 errors).
  - Student's t with 6 degrees of freedom, whose tails thin as a power: 1.7584 against the
    rule's 1.7522. That is 3.6 of the test's errors over a bound of 3, so it **failed**. It
    reads above the bell curve, as the rule says, by half as much again.
  - The control held: Student's t is 10.5 errors from the bell curve itself, so the rule is
    needed.
- **Part (2) failed.** The term does not fade fast:
  - the asymmetric Laplace at skewness 0.217 kept 0.87 of it;
  - beta (1, 1.3) at 0.222 kept 0.51, against a bound of 0.5, so it **failed** by a hair;
  - beta (1, 1.15) at 0.120, measured with no prediction, kept 0.72.
- **So:** at skewness 0 the first-order score's excess placed the two fresh light-tailed
  kinds (a bounded beta and exp(−w⁴)) to within about 0.001, and it undercounts power tails.
  Kinds with exponential tails (logistic, Laplace) were in the fit, not tested fresh. After the
  verdict (exploratory), the term seems to fade gradually as the skewness grows, not
  abruptly. The look's reading of a fast fade came from kinds with small excesses, compared
  against a parabola that runs a little low there.

## The look (not registered)

`studies/tails/look.py`. At skewness 0 on the square four kinds were on record (uniform,
triangular, logistic, Laplace). Their distance from the bell curve was 0.2354 ± 0.0153 times
their first-order score's distance from the bell curve's score: a chi-square of 3.4 over 3,
residuals −0.1, +1.5, +1.0 and +0.1 errors. Kurtosis in the score's place failed (31.9 over
3). Above skewness 0.17 the kinds on record whose term is at least 0.0024 showed little of the term
against stage 11's parabola. The shares were −0.3 (Weibull 3), 0.2 (beta (3, 4.91)), −0.3
(beta (2, 5)) and −0.9 (half-normal). Splitting the score into lower and upper parts did not
mend that. The look read this as a fast fade, and said that where between 0 and 0.17 it fades
was not seen. The kinds with smaller terms, which the look also printed, were left out of
that reading: lognormal 0.31 (share +1.3), Weibull 1.5 (−1.9) and Gumbel (+0.1). Their
shares carry errors as large as themselves.

## The registered run

Six worlds on the square, fresh streams 10,492 to 10,497, 200 grids at each side. The
predictions were committed and pushed first (commit 7afb3df), with two new kinds added for it:
the generalized normal (density exp(−|w|^shape)) and the asymmetric Laplace (two exponential
tails of different lengths). The loop read all six worlds. The run took 50 minutes at half of
one core.

**Kinds of no skew**, against the rule (test's errors widened by √(3.4/3)):

| World | Score excess | Rule | Found | Apart | Raw errors | Test's errors |
| --- | --- | --- | --- | --- | --- | --- |
| beta (2, 2) | −0.0406 | 1.7308 | 1.7308 | 0.0000 | 0.0 | 0.04 (held) |
| generalized normal, shape 4 | −0.0340 | 1.7324 | 1.7316 | −0.0008 | −0.5 | 0.5 (held) |
| Student's t (6) | +0.0503 | 1.7522 | 1.7584 | +0.0062 | +3.8 | 3.6 (**failed**) |

The control C, which had to miss: Student's t (6) against the bell curve's 1.7404 alone is
10.5 of the same errors away. It held.

**Skewed kinds**, the share of the term left against stage 11's parabola:

| World | Skewness | The full term | Found − parabola | Share | Claim |
| --- | --- | --- | --- | --- | --- |
| asymmetric Laplace, kappa 0.95 | 0.217 | +0.0143 | +0.0125 | 0.87 ± 0.09 | at most 0.5: **failed** |
| beta (1, 1.3) | 0.222 | −0.0133 | −0.0069 | 0.51 ± 0.08 | at most 0.5: **failed** |
| beta (1, 1.15) | 0.120 | −0.0141 | −0.0102 | 0.72 ± 0.08 | none (measured only) |

The claims named most likely to fail were the fade claims and Student's t, and those are the
three that failed.

## After the verdict (not registered)

`studies/tails/after.py` sets every kind with a sizable term beside two baselines: stage 11's
parabola, and the cubic of stage 14 (`studies/above-two`, fitted on the record before this run),
which sits up to 0.002 higher between skewness 0 and 2.

| World | Skewness | Share vs parabola | Share vs cubic | ± |
| --- | --- | --- | --- | --- |
| beta (1, 1.15) | 0.12 | 0.72 | 0.78 | 0.08 |
| Weibull 3 | 0.17 | −0.29 | 0.16 | 0.60 |
| asymmetric Laplace 0.95 | 0.22 | 0.87 | 0.78 | 0.09 |
| beta (1, 1.3) | 0.22 | 0.51 | 0.62 | 0.08 |
| beta (3, 4.91) | 0.30 | 0.19 | 0.52 | 0.21 |
| beta (2, 5) | 0.60 | −0.27 | 0.19 | 0.27 |
| half-normal | 1.00 | −0.94 | −0.25 | 0.51 |

Against the cubic the share falls smoothly: about 0.8 near skewness 0.1 to 0.2, 0.5 at 0.3,
0.2 at 0.6, and near 0 by 1. Something like 1 − s/0.6 or exp(−s/0.4) would describe it. That
is a guess, made after the data. The heavy-tailed kind keeps a little more of the term than
the bounded ones at the same skewness.

On Student's t: its score excess (+0.050) is smaller than Laplace's (+0.066), yet it reads
higher (+0.018 against +0.016 above the bell curve). Its tails thin as a power, Laplace's as an
exponential, and the score weighs the far tail too lightly to tell them apart. The same
direction shows on the square elsewhere: Lomax 8, whose tail also thins as a power, is one of
the two largest misses above the cubic in stage 14's look (+2.4 errors, reading high). On thin
grids heavy tails go the other way (stage 8: they leave 2 more slowly), so the tail effect
changes sign somewhere between the square and thin grids. Where it does was not measured.

## What it does and does not show

**It shows** that at skewness 0 on the square, the two fresh light-tailed kinds read the bell
curve's limit plus 0.235 times their first-order score's excess. Those were a bounded beta
and the generalized normal of shape 4, from two new families. That held to within 0.001, and
the beta matched to four decimals. Kinds with exponential tails were in the fit, not tested. It
also shows the tail term is still mostly there at skewness 0.12 to 0.22, refuting the fast
fade the look suggested.

**It does not show** a rule for power tails, where the score falls short (Student's t (6) by
0.006), or how the term fades. The fade seen after the verdict is a guess fitted to seven
points, three of them from this run. It proves nothing.

## Checked another way

`lab verify studies/tails` passes, with the two usual warnings. The new kinds were checked
against large samples of themselves (average, spread, skewness and kurtosis), and against the
kinds they meet: the generalized normal of shape 1 is Laplace and of shape 2 the bell curve,
and the asymmetric Laplace of kappa 1 is Laplace (tests/test_properties.py). Their
first-order scores were computed twice: with scipy's own distributions before the code was
added, and with the code after. They agree.
