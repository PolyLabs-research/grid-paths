# The law as it stands

Written 2026-12-05, after stage 14, for D14 (d). This is one statement of what the project
now says a world's limit is, with the kind of support each part has, its scope and its known
misses. Every number here is in a stage write-up, a ledger or a record. Nothing in it is
proved, except where it says so.

*Corrected 2026-12-05, after an independent review (docs/review-2026-12-05.md):*
- the parabola's tested range and its scope near skewness 0;
- how scatter is stated;
- the reference the tail term is measured against for skewed kinds;
- where 1/72 comes from;
- how coarse whole-number kinds miss.

## The words

- A *kind* is the distribution the grid's numbers are drawn from. Its numbers are *levelled*
  (average 0, spread 1) before anything is measured.
- The *limit* is the levelled best total over the square root of the grid's area, on an
  endless grid. It is 2 for exponential and geometric numbers in every direction.
- *p* is the grid's proportion, rows over columns, at most 1. The square is p = 1.
- *v(p) = 4√p / (1 + √p)²* is the direction factor: 1 on the square, going to 0 as √p on
  thin grids.
- *s* is the skewness of the kind: the average cube of its levelled numbers.
- *L_bell(p)* is the bell curve's limit at proportion p, measured (table below).

## The statement

**1. Which side of 2** (stages 2 and 2b; registered, held in 53 kinds from 16 families, in
every direction measured). A kind whose hazard rises reads below 2, one whose hazard falls
reads above 2, and a memoryless kind reads 2. The falling side is proved for gamma kinds of
shape 0.146 to 1, Weibull kinds of c 0.485 to 1 and Lomax kinds of alpha above 3.33, granted a
published theorem (stage 4).

**2. How far from 2, for a continuous kind** (stages 4, 11 and 14):

    limit  =  2 − v(p) [ (2 − s)/12  +  b(p)(2 − s)²  +  e (2 − s)³ ].

- The first term is the first-order theory near the exponential kind. It is exact at s = 2
  (stage 4, registered, 14 of 14 for the formula it comes from).
- b(p) is fixed so that the curve passes through the bell curve at s = 0:
  b(p) = ((2 − L_bell(p)) / v(p) − 1/6 − 8e) / 4.
- With e = 0 this is **stage 11's parabola**. It was stated for skewness 0 to 2 and registered
  on six fresh worlds of skewness 0.25 to 1.25, from the square to 1 by 22.6. All six
  landed within 0.004 (8 of 8 held). It is close, not exact: a raw chi-square of 2.3 per
  world, a scatter about 1.5 times the errors. It holds for kinds whose tails are like the
  gamma family's. Near skewness 0 on the square, kinds with other tails sit off it (point 4).
- e = 0.00191 ± 0.00011 is **stage 14's cubic term**, fitted once on 64 worlds on record. It
  was registered above skewness 2: four of four held off the square, from 1 by 2 to 1 by 16,
  and both worlds on the square failed (point 4). Below 2 it is a fit only, never registered,
  though it fits the record better than the parabola there (chi-square 49.6 against 74.0 over
  39 worlds).

**3. Whole-number kinds** (stage 12; registered, 8 of 8). Use point 2 with the skewness of the
jittered partner W + U (U uniform on (0, 1), independent of W):

    s_j  =  k3 / (variance + 1/12)^(3/2),

with k3 the kind's third cumulant. This holds for kinds whose spread is at least 0.65 of a
step, an edge set after looking. Six fresh worlds landed within 0.0034, where the kind's own
skewness misses by up to 0.028. The raw chi-square was 3.4 per world, a scatter about 1.85
times the errors. The registered test
used e = 0. Read afterwards, the six sit slightly nearer the cubic: a chi-square of 16.3
against 20.6 over six (exploratory).

**4. The tails, on the square** (stages 2b and 13 to 16). Point 2 knows a kind only by its
skewness. On the square that is not enough. *Rewritten 2026-12-05 after a second independent
review (docs/review-2026-12-05-b.md).* The earlier bullets had piled up and contradicted each
other; this is one account.

- **At s = 0** (stage 16; registered, 8 of 8):

      limit = L_bell + 0.0010 × (upper reach) + 0.0064 × (lower reach),

  - The reaches are how much further the largest and smallest of 4,096 levelled numbers go
    than the bell curve's.
  - The tails' effect is mostly the lower tail's: a longer lower tail reads higher. The two
    shares are 0.0010 ± 0.0003 and 0.0064 ± 0.0003.
  - Six fresh two-piece kinds came within 0.0056 of it. The rival "only the upper tail" missed
    by 8 and 12 errors.
  - It is close, not exact (raw chi-square 4.0 per world), and its misses are not tied to one
    kind of tail.
  - It replaces stage 13's rule, bell curve plus 0.235 × the first-order score's excess. That
    held for two light-tailed kinds and failed for Student's t (6).
- **Just above 0, near skewness 0.1 to 0.3**, the effect is still there and fades as the
  skewness grows. About 0.8 of stage 13's term was seen near 0.1 to 0.2 (exploratory, after
  a registered fast fade **failed**).
- **In the middle, skewness 0.3 to 2.4**, the 13 non-gamma square worlds on record read on point
  2 whatever their tails (chi-square 19 with no term). Two things are known against that:
  - the asymmetric Laplace at 1.28 read 0.0045 low (it failed stage 15's form);
  - three two-piece kinds at 1.3 read lower as their tails lengthen (a look, one of them
    clearly). That look cannot tell the lower tail from the upper.
- **Above 2.5**, kinds whose far tail is heavier than the gamma kind's read above point 2:
  Weibull 0.75 and the mixed exponential (0.2, 3) **failed** stage 14's cubic, by up to 0.011.
  Stage 15's measure, 0.0053 (s − 1.33)² times the excess of the expected largest of 1,024
  numbers, got the direction right at both ends but held only 5 of 8. Its sizes were right
  for Weibull 0.7 and the generalized normal 8, and wrong for Student's t (5) and the
  lognormal 0.75.
- **Across skewness** (stage 17, a look): lengthening the lower half of kinds with one upper
  half raises the limit at s = 0 (+0.0066 per unit of lower reach). The effect falls to
  +0.0037 at 0.3 and about 0 at 0.6, then lowers it from about 1 to 2.5 (about −0.003). At s =
  2 such kinds read up to 0.004 below 2. The upper reach moved with the lower there, so the
  two tails are not separated.
- So at s = 0 the tails' effect is understood as mostly the lower tail's. Elsewhere on the
  square no registered measure captures it.
- **From the square to thin grids** (stage 16, a look): heavy tails' effect is positive to 1 by
  4 and negative by 1 by 64, so it turns somewhere between. The values from 1 by 8 to 1 by 32
  are consistent with 0. The uniform's fades to about 0 by 1 by 16 without turning. It is the
  only light-tailed kind measured in between.

**5. Thin grids** (stages 7 to 10). There stage 10 registered the rate on its own:

    2 − limit  ≈  v(p) [ (2 − s)/12 + 0.0144 (2 − s)² ],

fitted on gamma kinds of skewness 0 to 3 and tested on Weibull kinds at 0.4 to 2.75 (5 of 5
held). Point 2's parabola gives nearly the same. Its curvature on thin grids, from stage 7's
thin rate for kinds of no skew (0.2216), is 0.0137, about 1/72, within one error of 0.0144.
The table below stops at 1 by 32, where it is 0.0164 ± 0.0010. The tails' effect is small on thin grids and goes the other way: heavy tails
read about 7% further from 2 (stage 8, registered, 5 of 5).

## The bell curve's limit, and the curvature in each direction

Measured (studies/bell-curve on the square; studies/shape elsewhere). b is the curvature with
e = 0 (the parabola) and with e = 0.00191 (the cubic). * At 1 by 4 and 1 by 32 the loop's own
held-out test did not pass, so it did not read a limit there. The limit with the power fixed,
used here and by stages 11, 12 and 14, lies smoothly between its neighbours.

| p | v(p) | L_bell(p) | b, parabola | b, cubic |
| --- | --- | --- | --- | --- |
| 1 | 1.0000 | 1.7404 ± 0.0011 | 0.02325 | 0.01943 |
| 1/1.41 | 0.9925 | 1.7438 ± 0.0010 | 0.02288 | 0.01906 |
| 1/2 | 0.9706 | 1.7508 ± 0.0010 | 0.02253 | 0.01871 |
| 1/2.83 | 0.9354 | 1.7608 ± 0.0012 | 0.02227 | 0.01845 |
| 1/4 * | 0.8889 | 1.7763 ± 0.0012 | 0.02125 | 0.01743 |
| 1/5.66 | 0.8335 | 1.7921 ± 0.0013 | 0.02070 | 0.01688 |
| 1/8 | 0.7719 | 1.8111 ± 0.0015 | 0.01953 | 0.01571 |
| 1/11.3 | 0.7066 | 1.8299 ± 0.0016 | 0.01853 | 0.01471 |
| 1/16 | 0.6400 | 1.8490 ± 0.0018 | 0.01733 | 0.01351 |
| 1/22.6 | 0.5741 | 1.8675 ± 0.0020 | 0.01603 | 0.01221 |
| 1/32 * | 0.5106 | 1.8814 ± 0.0021 | 0.01641 | 0.01259 |

## Scope, and where it is known to miss

- **Measured from skewness 0 to 3.6.** Below 0 the only continuous kind on record, beta (5, 2)
  at s = −0.6, reads 0.017 below the parabola carried there. Nothing claims that range.
- **Coarse whole-number kinds**, with a spread under about 0.6 of a step (coins, geometric
  q ≤ 0.2, Poisson 0.15), are not covered. The right-skewed ones read above their partners,
  by 5.6 to 48 errors. The coins read below: the fair coin 0.10 below the bell curve, and
  the p = 0.8 coin (skewed left) is the known flat edge.
- **Tails unlike the gamma family's, on the square** (point 4). At s = 0 the lower-tail rule
  covers them, to about 0.005. Just above 0, and above 2.5, nothing does yet.
- **Precision.** Each part is good to about 0.003 in the limit where it holds. None is shown
  exact: every registered test of a formula here found scatter above the errors.

## What is proved, and what is not

Proved here: the identity between the cells on some and on every best path in whole-number
worlds (stage 5). Proved granted a published theorem: the lower bound, and so the falling side
of point 1 for the families named (stage 4). Everything else is a conjecture with registered
support, or a reading, as marked. No specialist has reviewed any of it.
