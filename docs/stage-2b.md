# Stage 2, continued: the hazard rule where it is least safe, and what skewness leaves out

Written 2026-11-30. Study: `studies/rivals`. Status: **registered, 16 of 18 predictions held.**
The two that failed were ones the registration said could not all hold. This is D4 (a).

Limits here are read with the power fixed ([errors.md](errors.md)), so their errors are
about 0.001 to 0.002, a quarter of what they were in stage 2.

## In short

- **The hazard rule held where it could have broken.** Only sparse whole-number kinds have a
  rising hazard together with a skewness above 2, and for them the gamma family's curve says
  "above 2" while the hazard rule says "below". A search of the literature found the sign
  undecided for sparse coins. All four such kinds read clearly below 2.
- **Two worlds with published answers came out right.** A fair coin reads 1.6394 ± 0.0009;
  simulations published in 1993 put it between 1.60 and 1.70. A coin with p = 0.8, whose
  limit is known to be exactly 1, reads 1.0000 ± 0.0001.
- **For continuous kinds that lean to the right, skewness predicts the limit to 0.003.** Four
  kinds placed on the gamma family's curve before they were measured landed 0.0005, 0.0007,
  0.0026 and 0.0007 from it. The limits themselves range over 0.35.
- **At skewness 0 the tails decide.** Five kinds with no skew read in the order of their
  tails, from 1.7254 (uniform) to 1.7561 (laplace), the bell curve in the middle. So skewness
  is not the whole story even for continuous kinds.
- **Whole-number kinds read lower than continuous kinds of the same skewness**, by 0.06 to
  0.12 for the sparse ones.

## What was run

Fifteen kinds that this project had not put on a grid, on fresh streams 10,340 to 10,354.
Each was asked for its limit through the loop, which read all fifteen, and then read with the
power fixed from the same runs. The eighteen predictions were committed and pushed before the
run (commit 9595f00). Cost: 39 minutes at half of one core.

| | Kind | Hazard | Skewness | Limit | Gamma curve there | Apart |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | coin, p = 0.1 | rising | 2.67 | 1.9342 ± 0.0018 | 2.0492 | -0.1150 |
| P2 | coin, p = 0.03 | rising | 5.51 | 1.9794 ± 0.0025 | beyond the curve | |
| P3 | poisson, average 0.15 | rising | 2.58 | 1.9571 ± 0.0018 | 2.0445 | -0.0874 |
| P4 | negative binomial, r = 2, q = 0.1 | rising | 2.46 | 1.9776 ± 0.0018 | 2.0374 | -0.0598 |
| B1 | fair coin | rising | 0 | 1.6394 ± 0.0009 | 1.7404 | -0.1009 |
| B2 | coin, p = 0.8 | rising | -1.50 | 1.0000 ± 0.0001 | beyond the curve | |
| Q1 | uniform | rising | 0 | 1.7254 ± 0.0009 | 1.7404 | -0.0149 |
| Q2 | triangular | rising | 0 | 1.7359 ± 0.0010 | 1.7404 | -0.0045 |
| | bell curve (stage 1) | rising | 0 | 1.7404 ± 0.0011 | 1.7404 | |
| Q3 | logistic | rising | 0 | 1.7494 ± 0.0011 | 1.7404 | +0.0091 |
| Q4 | laplace | rising | 0 | 1.7561 ± 0.0013 | 1.7404 | +0.0157 |
| C1 | lognormal, sigma = 0.5 | rises, then falls | 1.75 | 1.9787 ± 0.0017 | 1.9782 | +0.0005 |
| C2 | gumbel | rising | 1.14 | 1.9113 ± 0.0014 | 1.9120 | -0.0007 |
| C3 | half-normal | rising | 1.00 | 1.8954 ± 0.0014 | 1.8928 | +0.0026 |
| C4 | beta (2, 5) | rising | 0.60 | 1.8385 ± 0.0012 | 1.8393 | -0.0007 |
| C5 | beta (5, 2) | rising | -0.60 | 1.6101 ± 0.0008 | beyond the curve | |

The curve is the bell curve and the fourteen gamma worlds of stage 1, read sharply and joined
in skewness by a smooth curve through the points.

## The predictions

| | Prediction | Bound | Measured | |
| --- | --- | --- | --- | --- |
| P1 | coin, p = 0.1: below 2 by at least two errors | at most -2 | -37 errors | held |
| P2 | coin, p = 0.03 | at most -2 | -8.1 | held |
| P3 | poisson, average 0.15 | at most -2 | -24 | held |
| P4 | negative binomial, r = 2, q = 0.1 | at most -2 | -12.5 | held |
| W | no rising kind above 2 by two errors | 0 | 0 of 14 | held |
| B1 | the fair coin reads between 1.60 and 1.70 | 1.60 to 1.70 | 1.6394 | held |
| B2 | the p = 0.8 coin reads within 0.005 of 1 | at most 0.005 | under 0.0001 | held |
| T1 | at skewness 0 the limits are in the order of the tails | in order | in order | held |
| T2 | laplace reads at least 0.02 above uniform | at least 0.02 | 0.0307 | held |
| KQ1 | uniform within 0.010 of the bell curve | at most 0.010 | 0.0149 | **failed** |
| KQ2 | triangular | at most 0.010 | 0.0045 | held |
| KQ3 | logistic | at most 0.010 | 0.0091 | held |
| KQ4 | laplace | at most 0.010 | 0.0157 | **failed** |
| KC1 | lognormal within 0.010 of the curve | at most 0.010 | 0.0005 | held |
| KC2 | gumbel | at most 0.010 | 0.0007 | held |
| KC3 | half-normal | at most 0.010 | 0.0026 | held |
| KC4 | beta (2, 5) | at most 0.010 | 0.0007 | held |
| C5 | beta (5, 2) reads below the bell curve by two errors | at least 2 | 98 | held |

The registration said the T and KQ claims could not all hold: if tails matter by 0.02 at
skewness 0, some kind there is more than 0.010 from the bell curve. It expected uniform
numbers to be the one. Laplace numbers were as well.

## What it shows

**The hazard rule** now stands on 36 worlds with a rising or falling hazard, all on the
predicted side of 2: seven falling and 29 rising, from fifteen families. The four added here
are the ones chosen to break it. Sixteen worlds without memory all read 2. It is still a
conjecture, and the literature search found nothing that proves or states it
([literature.md](literature.md)).

**The simulator agrees with the two answers that exist outside the solved class.** That is
the first check of this project's numbers against anyone else's.

**Skewness, for continuous kinds that lean right.** Nine such kinds from seven families now sit
within 0.005 of the gamma family's curve, four of them predicted in advance to 0.003. Taken
with the gamma family itself that is one curve through 23 kinds and the bell curve.

**What skewness leaves out.**

- *Tails, at skewness 0.* 0.031 between the lightest and heaviest tails tried.
- *Whether the numbers are whole.* Every whole-number kind reads below the curve, and the
  kinds without memory are the plainest case: geometric numbers read 2 at any skewness.
- *Leaning left.* The one left-leaning kind, beta (5, 2), reads 1.6101: the limit goes on
  falling below skewness 0, and steeply.

## Read after the verdict, so not registered

- The four kinds on the curve have tails unlike a gamma kind of the same skewness (lognormal
  heavier, half-normal and beta lighter), yet they sit within 0.003 of it. At skewness 0 the
  same difference in tails moves the limit by 0.01 or more. So "tails" as measured by
  kurtosis is not the second property, or not everywhere. What the second property is, is
  open.
- Lognormal numbers have a hazard that rises and then falls, so the hazard rule says nothing
  of them. They read below 2, the side their skewness (1.75, under 2) would suggest.
- The loop's own limits for these fifteen worlds agree with the sharper ones within its
  stated errors in every case; the largest gap is 1.4 of the loop's errors.

## Checked another way

`lab verify` passes. The fair coin and the p = 0.8 coin are checks against published results
and a theorem. Not checked: I have not read the 1993 paper myself; its range comes from the
literature search's report.
