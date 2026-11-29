# Stage 2: what decides a world's limit?

Written 2026-11-29. Study: `studies/hazard` (look, registered test, and a note made after the
verdict). Status: **registered, held (10 of 10 predictions).**

## In short

The question was whether one property of a kind of number decides its world's limit, as one
statistic nearly does in the sister problem.

- **No plain property does.** Read from results already on the record: the nine geometric
  worlds differ from one another in skewness, in kurtosis and in the average of the larger of
  two numbers, and all read 2. Gamma worlds with the same value of each property read up to
  0.09 higher, which is 4 to 9 errors. So none of the three can be what decides the limit.
- **What the worlds reading 2 share is having no memory.** Exponential and geometric numbers
  are the kinds for which a number that has already reached some size is no more and no less
  likely to stop there than a fresh one. For other kinds that chance either rises with size
  (a thinner upper tail) or falls (a fatter one). This is the kind's hazard.
- **The direction of the hazard says which side of 2 a world reads, and that was registered
  and held.** Nine kinds that nothing here had simulated, from five families, three of them
  whole-number kinds. The four with a falling hazard read 2.059 to 2.079, each 5 to 9 errors
  above 2. The four with a rising hazard read 1.771 to 1.922, each 13 to 47 errors below 2.
  The control, a kind without memory, read 2.0021 ± 0.0073.

Taking this project as a whole, every one of its 22 worlds with a falling or rising hazard is
on the predicted side of 2 by four errors or more, and all 12 of its worlds without memory
are within 1.1 errors of 2.

It is a rule about which side of 2, found in one family and then tested on others. It is not
a proof, and it says nothing about how far from 2.

## The look: no plain property decides the limit

`studies/hazard/look.py` measures nothing. It sets each geometric world of stage 0 beside the
gamma family of stage 1 at the same value of a property, taking the gamma family's limit
there by a straight line between the two gamma worlds either side.

| Property | Geometric world | Its value there | That world reads | The gamma family reads there | Apart | From exactly 2 |
| --- | --- | --- | --- | --- | --- | --- |
| skewness | q = 0.2 | 2.68 | 2.0086 | 2.0523 | 4.1 errors | 8.9 errors |
| kurtosis | q = 0.1 | 14.1 | 1.9922 | 2.0730 | 8.6 errors | 11.9 errors |
| larger of two | q = 0.3 | 0.421 | 2.0019 | 2.0870 | 7.4 errors | 9.7 errors |

The rows shown are the widest gap for each property; the script prints them all. Both sides of
each comparison are registered results (stage 0's and stage 1's limits). The comparison itself
was not registered, and at 4 to 12 errors it does not need to be.

The same argument rules out any property that takes different values across the geometric
worlds and a value in that range somewhere in the gamma family away from shape 1.

## The registered test

**The claim.** A kind with a falling hazard reads above 2; a kind with a rising hazard reads
below 2; a kind without memory reads 2. Before the test, the only worlds with a rising or falling hazard were
thirteen gamma worlds and the bell curve, which is the gamma family's end; and within that
family "falling hazard" and "shape below 1" are the same statement. (The study's own text
says "fifteen of sixteen"; that count was loose, and this is the right one.)

**What was run.** Nine kinds, none of which had been put on a grid, each on a fresh stream
(10,027 to 10,035), each asked for its limit by the instrument stage 0 checked, unchanged.
The ten predictions were committed and pushed before the run (commit fc74ce1). The loop read
the limit in all nine.

| | Kind | Hazard | Limit | Errors from 2 | Prediction | |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | weibull, c = 0.8 | falling | 2.0721 ± 0.0113 | +6.4 | at least +2 | held |
| F2 | two exponentials mixed (averages 1 and 4) | falling | 2.0608 ± 0.0091 | +6.7 | at least +2 | held |
| F3 | lomax, alpha = 8 (a power-law tail) | falling | 2.0785 ± 0.0089 | +8.9 | at least +2 | held |
| F4 | negative binomial, r = 0.5 (whole numbers) | falling | 2.0587 ± 0.0115 | +5.1 | at least +2 | held |
| R1 | weibull, c = 1.5 | rising | 1.9054 ± 0.0056 | -16.9 | at most -2 | held |
| R2 | weibull, c = 3 | rising | 1.7711 ± 0.0049 | -47.0 | at most -2 | held |
| R3 | negative binomial, r = 3 (whole numbers) | rising | 1.9218 ± 0.0058 | -13.5 | at most -2 | held |
| R4 | poisson, average 2 (whole numbers) | rising | 1.8451 ± 0.0042 | -37.1 | at most -2 | held |
| L1 | negative binomial, r = 1 (a geometric kind): the control | level | 2.0021 ± 0.0073 | +0.3 | within 3 | held |
| W | no falling or rising kind on the wrong side of 2 by two errors | | 0 of 8 | | 0 | held |

**Cost.** 35 minutes at half of one core. No money.

## What it does and does not show

**It shows** that the pattern seen in the gamma family holds in four other families, on both
sides of two of them (weibull and negative binomial each have a member without memory, and
were taken on either side of it), for whole-number kinds as well as continuous ones.

**It does not show**

- *that it is true.* Twenty-two worlds agreeing is a conjecture. I know of no proof and have
  not looked hard for one: two web searches on 2026-11-29 found no statement of it, which is
  weak evidence that it is new and no evidence that it is right.
- *anything about kinds whose hazard neither only rises nor only falls* (lognormal numbers,
  for one). None was tested.
- *how far from 2.* The direction of the hazard is two-valued and the limits are not.

## After the verdict: skewness comes close, for all but the kinds without memory

Not registered. Thought of after the run, and read from numbers already seen
(`studies/hazard/after.py`).

The look showed skewness cannot decide the limit. But set the nine new worlds beside the gamma
family's curve against skewness, and the eight with a rising or falling hazard all sit on it:

| | Kind | Skewness | Limit | Gamma family at that skewness | Apart |
| --- | --- | --- | --- | --- | --- |
| F1 | weibull, c = 0.8 | 2.82 | 2.0721 | 2.0596 | +0.9 errors |
| F2 | two exponentials mixed | 2.80 | 2.0608 | 2.0589 | +0.2 |
| F3 | lomax, alpha = 8 | 3.12 | 2.0785 | 2.0766 | +0.2 |
| F4 | negative binomial, r = 0.5 | 3.00 | 2.0587 | 2.0700 | -0.9 |
| R1 | weibull, c = 1.5 | 1.07 | 1.9054 | 1.9053 | 0.0 |
| R2 | weibull, c = 3 | 0.17 | 1.7711 | 1.7698 | +0.2 |
| R3 | negative binomial, r = 3 | 1.22 | 1.9218 | 1.9225 | -0.1 |
| R4 | poisson, average 2 | 0.71 | 1.8451 | 1.8494 | -0.8 |
| L1 | negative binomial, r = 1 (control) | 2.28 | 2.0021 | 2.0261 | -2.4 |

Eight for eight within one error, from a curve made of gamma worlds alone, for kinds that are
not gamma kinds. Only the control, a kind without memory, is off it.

Two things already known stand against reading this as a rule, and they are why it is not
one. The geometric worlds break it by up to nine errors (above). And an early rough glimpse
put uniform numbers at 1.723 and bell-curve numbers at 1.747 by the same rough method, though
both have skewness 0, which suggests that the weight of the tails matters as well. So the
honest reading is: skewness is a close guide for the kinds measured here, it is certainly not
the whole story, and nothing about it has been tested with a prediction made in advance.

There is also a coincidence to be wary of. The gamma curve reads 2 at skewness 2, because the
exponential kind has skewness exactly 2. For the continuous kinds here a falling hazard goes
with skewness above 2 and a rising one with skewness below 2, so the hazard rule and "which
side of skewness 2" make the same predictions for them. They part company only for
whole-number kinds whose hazard rises while their skewness is above 2 (a poisson kind with a
small average, for one). No such kind has been measured.

## What would test it

1. *Rising hazard, skewness above 2.* Poisson numbers with a small average, negative binomial
   numbers with r a little above 1 and small q, a coin that rarely comes up. The hazard rule
   says below 2; the skewness curve says above. One of them is wrong there.
2. *Same skewness, different tails.* Uniform numbers, and symmetric kinds with heavier tails
   than the bell curve, all at skewness 0. The curve says they all read 1.740.
3. *Kinds placed on the curve in advance.* The curve's value at a new kind's skewness, written
   down before the kind is measured.

These are D4 in [decisions.md](decisions.md).

## Checked another way

`lab verify` passes on every ledger; 27 of this study's records and 45 of the project's were
made again and all came out identical. Each exact property (skewness, kurtosis, larger of two)
and each hazard direction is checked against large samples of its kind
(`tests/test_properties.py`). The control is a geometric kind drawn by different code from
stage 0's geometric worlds, and read 2. Not checked: no one else has reviewed the code or the
claim, and the literature search was two queries.
