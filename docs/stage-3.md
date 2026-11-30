# Stage 3: the shape

Written 2026-11-30. Studies: `studies/shape` and its amendment `studies/shape-turned`.
Status: **registered. `studies/shape`: 7 held, none failed, 6 not tested.
`studies/shape-turned`: 5 held, 2 failed, 5 not tested.** This is D4 (b).

The open problem is the world's shape: the limit in every direction of travel. A direction
here is the grid's proportion, rows over columns. On a thin strip the limit is 2 for every
kind of number (Martin 2004). This stage measured how three unsolved worlds get from their
limit on the square to that.

## In short

- **The instrument works off the square.** Three solved worlds on oblong grids, down to 1 by
  64, read 2 within one error.
- **The limit moves steadily toward 2 as the grid thins, and never crosses it.** In all three
  worlds and all 28 oblong directions read, the limit is on the side of 2 that the hazard
  rule says. So the rule holds in every direction measured, not only on the square.
- **It gets there slowly.** At 1 by 32 the bell-curve and uniform worlds read 1.881. They are
  0.26 and 0.27 from 2 on the square and still 0.12 from it there.
- **Whether the limits are heading for exactly 2 could be checked in one world of three.**
  For uniform numbers the fit puts the thin-strip level at 2.050 ± 0.024, two errors above 2.
  For the other two it could not place the level at all. The theorem is not contradicted,
  and these grids are not thin enough to confirm it sharply.
- **I got the registered fit wrong.** It ignored that a grid on its side is the same world.
  The run stopped on it, and an amendment was registered while the run was still going. That
  account is below.

Seen after the verdicts, so not registered: the bell-curve and uniform worlds, which differ by
0.015 on the square, read the same within their errors from 1 by 16 on.

## What was run

Thirty-three worlds on fresh streams 10,355 to 10,387, each asked for its limit through the
loop and read with the power fixed. The "side" of an oblong grid is the side of the square of
the same area, so every world cost what a square one does. The thirteen predictions were
committed and pushed before the run (commit 0ff0e32).

The loop read every world except two proportions of the bell-curve world (1/4 and 1/32,
"fragile"), which by the rule are left out.

| Rows over columns | Bell curve | Uniform | Gamma, shape 0.354 |
| --- | --- | --- | --- |
| 1 (square) | 1.7404 ± 0.0011 | 1.7254 ± 0.0009 | 2.0834 ± 0.0021 |
| 1/1.41 | 1.7438 ± 0.0010 | 1.7293 ± 0.0009 | 2.0846 ± 0.0021 |
| 1/2 | 1.7508 ± 0.0010 | 1.7368 ± 0.0009 | 2.0798 ± 0.0021 |
| 1/2.83 | 1.7608 ± 0.0012 | 1.7503 ± 0.0011 | 2.0805 ± 0.0021 |
| 1/4 | not read (1.7763 ± 0.0012) | 1.7664 ± 0.0012 | 2.0734 ± 0.0022 |
| 1/5.66 | 1.7921 ± 0.0013 | 1.7873 ± 0.0013 | 2.0729 ± 0.0023 |
| 1/8 | 1.8111 ± 0.0015 | 1.8070 ± 0.0013 | 2.0654 ± 0.0023 |
| 1/11.3 | 1.8299 ± 0.0016 | 1.8270 ± 0.0016 | 2.0645 ± 0.0025 |
| 1/16 | 1.8490 ± 0.0018 | 1.8488 ± 0.0017 | 2.0605 ± 0.0026 |
| 1/22.6 | 1.8675 ± 0.0020 | 1.8662 ± 0.0020 | 2.0529 ± 0.0028 |
| 1/32 | not read (1.8814 ± 0.0021) | 1.8813 ± 0.0022 | 2.0473 ± 0.0029 |
| thin strip | 2 (proved) | 2 (proved) | 2 (proved) |

Solved worlds on oblong grids: exponential at 1/16, 2.0024 ± 0.0024; geometric (q = 0.5) at
1/4, 2.0014 ± 0.0019, and at 1/64, 1.9985 ± 0.0032.

**Cost.** 86 minutes at half of one core, in two parts. No money.

## The predictions of `studies/shape`

| | Prediction | Measured | |
| --- | --- | --- | --- |
| S1 | no solved oblong world is more than 3 errors from 2 | worst 1.0 | held |
| W1 | bell curve: no direction above 2 by two errors | 0 of 9 | held |
| W2 | uniform: no direction above 2 by two errors | 0 of 11 | held |
| W3 | gamma: no direction below 2 by two errors | 0 of 11 | held |
| M1 | bell curve: the limits fall steadily from strip to square | rank correlation -1.00 | held |
| M2 | uniform: the same | -1.00 | held |
| M3 | gamma: the limits rise steadily from strip to square | +0.98 | held |
| E1 to E3 | the level the limits head for on a strip is within 3 errors of 2 | the fit could not be made | not tested |
| L1 to L3 | the same, by the loop's own fit | the loop found no such law | not tested |

## What went wrong with the fit, and the amendment

`studies/shape` registered a fit of each world's limits as a level approached as a power of
the proportion. That form is wrong. A grid turned on its side is the same world, so the
limit at proportion p equals the limit at 1/p; against the logarithm of the proportion the
curve is symmetric about the square and flat there, and no power of the proportion is flat
there. On limits of that kind the fit runs away (a power of zero and a level in the hundreds
with an error in the tens of thousands), so a claim that "the level is within three errors of
2" would hold whatever the truth was.

I saw this while the run was going, from the first five bell-curve limits. Three things
followed, in this order.

1. An amendment, `studies/shape-turned`, was written, registered and pushed (commit d51b624)
   when 10 of the 33 worlds had finished. It measures nothing. It fits the same limits
   against u = 2 × √p / (1 + p), which is the same for a grid and the grid on its side, is 1
   for a square and falls to 0 for a strip. What I had seen by then is in its registration:
   the loop's limits for five proportions of the bell-curve world, and nothing of the other
   two worlds on oblong grids.
2. The run then stopped: the registered fit failed to converge for the bell-curve world. I
   changed `studies/shape/study.py` so that a fit that cannot be made gives no number
   (commit 4d4843d), and resumed the run. That is the only change made to a registered study
   in this project. It alters no claim and no bound; it turns six claims that could not have
   failed into six that were not tested.
3. The protocol's route for a fault in the method is an amendment and a repeat on fresh data.
   I took the amendment without the repeat: the fault was in the fit and not in the grids,
   and the amendment was registered before most of the limits existed. For the bell-curve
   world it was not blind, and its write-up below says so.

## The predictions of `studies/shape-turned`

The fit is limit = c + a × u^b. Its level c is what the world reads on a thin strip.

| | Prediction | Bell curve | Uniform | Gamma, shape 0.354 |
| --- | --- | --- | --- | --- |
| P | the fit places the level to 0.05 or better | ± 0.117: **failed** | ± 0.024: held | ± 0.81: **failed** |
| A | that level is within 3 errors of 2 | not tested | 2.050, 2.0 errors: held | not tested |
| F | the form fits (chi-square at most 2.5 per degree of freedom) | 0.20: held | 0.55: held | 0.66: held |
| L | the same level, by the loop's own fit | not tested | not tested | not tested |

The loop, asked the same tables, named no law in any of the three ("inconclusive").

So the form fits everywhere, and fits too easily: with proportions only down to 1/32 it can
trade its level against its power, and places the level in one world of three. My bound for P
was set from made-up limits and was too hopeful for a world with two proportions unread and
for one that leaves 2 by only 0.08.

## Read after the verdicts, so not registered

- **The bell-curve and uniform worlds meet.** They differ by 0.0150 on the square, 0.0105 at
  1/2.83, 0.0041 at 1/8, and by 0.0002, 0.0013 and 0.0001 at 1/16, 1/22.6 and 1/32, which is
  nothing within their errors. (The bell curve's number at 1/32 is one the loop did not
  read; the other two stand without it.) Martin's theorem says every kind reads 2 on the strip; this
  says two kinds with the same skewness become the same well before that. Whether the
  skewed gamma world joins them cannot be seen: it is on the other side of 2.
- **How the limit leaves 2.** Holding the level at 2, as the theorem has it, the same fit
  gives a power of u of 0.706 ± 0.009 for the bell curve, 0.774 ± 0.008 for uniform numbers
  and 0.49 ± 0.03 for the gamma world. Near the strip that would mean leaving 2 as the
  proportion to the power 0.35, 0.39 and 0.24. I do not read these as the true powers at the
  strip. They are fitted over the whole range from the square, and the bell-curve and
  uniform worlds get different powers although they agree at the thin end; so the number
  reflects the curve near the square as much as the approach to the strip. With the level
  held at 2 the form also fits the bell-curve world only fairly (a chi-square of 2.1 per
  degree of freedom).
- The literature search passed on a rough hint that for a fair coin the limit leaves 2 as
  the square root of the proportion. Nothing here bears on coins.

## What it does and does not show

**It shows** the shape of three unsolved worlds between the square and 1 by 32, to about
0.002; that the hazard rule's side of 2 holds along the whole of it; and that the instrument
can be trusted on oblong grids.

**It does not show** the power with which the limit leaves 2 at the strip, nor a sharp check
of the theorem. Both need grids thinner than 1 by 32. The twin reads 2 honestly at 1 by 64
with an error of 0.003, so thinner is possible; how thin it would have to be is not known.

## Checked another way

`lab verify` passes on every ledger; 99 of this stage's records were made again and all came
out identical. The solved oblong worlds are a check against a theorem. Not checked: nobody
else has reviewed the amendment or the decision to make it without fresh data.
