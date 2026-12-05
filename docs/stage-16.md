# Stage 16: which tail, and where the sign turns

Written 2026-12-05. Studies: `studies/tail-split` and `studies/tail-turn` (looks, on look
streams 8001 to 8014) and `studies/lower-tail` (registered, **8 of 8 predictions held**).
This is D15: "b + c".

## In short

- **At skewness 0 on the square it is the lower tail.** A kind and its mirror image share
  spread, skewness and kurtosis and swap their tails. In three mirrored pairs (the look), the
  limit followed the lower tail, not the upper. Over the fifteen worlds of skewness 0 on the
  square on record, the best description is

      limit  =  L_bell + 0.0010 × (upper reach) + 0.0064 × (lower reach),

  the reaches being how much further the largest of 4,096 levelled numbers goes above, and
  the smallest goes below, than the bell curve's. A longer lower tail reads higher, about six
  times as much as a longer upper one.
- **Registered on six fresh kinds, it held 8 of 8.** These were six two-piece kinds of skewness
  0 built from two half-kinds the look had not used: a power tail and a light one. All six
  landed within 0.0055 of the rule. The rival "only the upper tail matters" missed the
  decisive pair by 12 and 8 errors (the controls, held). It is close, not exact: on raw
  errors the six give a chi-square of 4.0 per world. The two kinds with a power-tailed piece
  both read about 0.005 below the rule.
- **At skewness 1.3 the lower tail works the other way** (look, not registered). Three kinds
  with the same exponential upper half read lower the longer their lower tail: −0.0022,
  −0.0028 and −0.0087 against the cubic. Why the sign differs between skewness 0 and 1.3 is
  not known.
- **Where the sign turns between the square and thin grids** (look, not registered). For
  heavy-tailed kinds of no skew it turns near 1 by 8 for Laplace, and between 1 by 16 and 1
  by 64 for Student's t (5). Light tails do not turn: the uniform's effect fades to about 0
  by 1 by 16 and stays there.
- **A plain reading of the first point.** The numbers are levelled to spread 1. Rare low
  numbers, which a best path can step round, use up spread that the rest would otherwise
  have, so the rest sits higher. That is a reading, not tested.

## (b) The look: mirrored pairs (`studies/tail-split/look.py`)

The two-piece kind (`gridpaths.kinds`): a fair coin chooses an upper half-kind of scale 1 or a
lower one of scale b, mirrored below 0. With b set for skewness 0, a kind and its mirror (the
halves swapped, scale 1/b) differ only in which tail is where. The symmetric kinds on record
cannot tell the two tails apart, since for them both reach equally far. Calibrated on them,
"all from the upper tail" and "all from the lower tail" predict opposite results for each
pair. Measured with 100 grids at each side, on the square:

| Pair (above / below) | Found − bell | Upper only | Lower only | Mirror: found − bell | Upper only | Lower only |
| --- | --- | --- | --- | --- | --- | --- |
| exponential / uniform | −0.0112 | +0.0068 | −0.0143 | +0.0025 | −0.0143 | +0.0068 |
| exponential / half-normal | +0.0026 | +0.0120 | +0.0029 | +0.0135 | +0.0029 | +0.0120 |
| half-normal / uniform | −0.0124 | −0.0032 | −0.0152 | −0.0059 | −0.0152 | −0.0032 |

Every pair goes the lower tail's way:
- "only the upper tail" leaves a chi-square of 446 over the six;
- "only the lower tail" leaves 21.6;
- fitted freely, 0.0019 × upper + 0.0092 × lower leaves 6.1.

Over all fifteen worlds of skewness 0 on the square (nine symmetric, six two-piece), the
reach of 4,096 numbers fits best: 0.0010 × upper + 0.0064 × lower, chi-square 25.4 over 13.
The worst is triangular at +3.2. Reaches of 256, 1,024 and 16,384 give 87.2, 36.7 and 47.0.

At skewness 1.3 the look measured three two-piece kinds with an exponential upper half and a
uniform, half-normal or exponential lower half. Against the cubic of stage 14 they read
−0.0022, −0.0028 and −0.0087, with lower reaches −0.10, +0.95 and +1.90 beyond the gamma
kind's. That is the opposite sign to skewness 0, and the same as the asymmetric Laplace in
stage 15.

## The registered run (`studies/lower-tail`)

Six two-piece kinds of skewness 0 on the square, fresh streams 10,510 to 10,515, 200 grids at
each side. The eight predictions were committed and pushed first (commit 53b6750). The loop
read all six worlds. The run took 75 minutes at half of one core. The test's error combines
the limit's, the bell curve's and the two constants' (their covariance), widened by
√(25.4/13). Half-kind "t" is the size of a Student's t (5) number and "g" the size of a
generalized normal number of shape 4.

| World (above / below) | Reach above | Reach below | Found | Rule | Raw errors | Test's errors | Upper only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| t / uniform | +2.11 | −1.72 | 1.7264 | 1.7315 | −2.9 | 2.1 (held) | 1.7558 |
| uniform / t | −1.72 | +2.11 | 1.7466 | 1.7521 | −3.2 | 2.3 (held) | 1.7277 |
| g / exponential | −0.68 | +1.26 | 1.7477 | 1.7477 | 0.0 | 0.0 (held) | 1.7353 |
| exponential / g | +1.26 | −0.68 | 1.7342 | 1.7373 | −2.2 | 1.5 (held) | 1.7496 |
| half-normal / t | +0.32 | +2.90 | 1.7610 | 1.7593 | +1.1 | 0.8 (held) | 1.7427 |
| g / uniform | −1.09 | −1.85 | 1.7276 | 1.7273 | +0.2 | 0.1 (held) | 1.7323 |

The controls U, which had to miss: the upper-tail-only rival is 11.9 of the test's errors from
t / uniform and 7.7 from uniform / t. Both held.

The claims I named most likely to fail were the power-tailed ones. They held, but the two
kinds of the first pair, the one with a power tail above and the one with it below, both read
about 0.005 below the rule. On raw errors the six give a chi-square of 24.2 over 6 (4.0 per
world). A spread that wide comes up about 1 time in 2,000 if the rule and the errors were
exact. So the rule is close (to about 0.005), not exact, and the miss sits on the power tail.

## (c) The look: where the sign turns (`studies/tail-turn/look.py`)

Laplace numbers at 1 by 2, 1 by 4 and 1 by 8, and Student's t (5) at 1 by 4 and 1 by 16, 100
grids at each side, set beside the bell curve at the same proportion. Divided by the direction
factor, with the record's values in the other directions:

| Kind | square | 1/2 | 1/4 | 1/8 | 1/16 | 1/64 |
| --- | --- | --- | --- | --- | --- | --- |
| Laplace | +0.016 | +0.016 | +0.009 | +0.001 | −0.002 | −0.014 |
| Student's t (5) | +0.029 | | +0.020 | | +0.003 | −0.021 |
| uniform | −0.015 | −0.014 | −0.011 | −0.005 | 0.000 | −0.002 |

The errors are about ±0.002 near the square, ±0.004 at 1 by 16 and ±0.007 at 1 by 64.
- Laplace's sign turns near 1 by 8. Student's t's turns between 1 by 16 and 1 by 64, from a
  square value twice as large.
- The uniform's does not turn; it fades to about 0 by 1 by 16.

A reading, not tested: the square's tail effect fades with the direction in much the same way
for every kind, to about three quarters by 1 by 4, a third by 1 by 8 and nothing by 1 by 16.
Beyond about 1 by 16, heavy tails carry a second effect of the other sign (stage 8).

*A caveat found here.* The bell curve's limits at 1 by 4 and 1 by 32 (stage 3) were not read
by the loop's own held-out test, though their limits with the power fixed lie smoothly between
their neighbours. Stages 11 and 14 used them without saying so: stage 14's Lomax world at 1 by
4 was predicted from the bell curve at 1 by 4. This is added to docs/review-2026-12-05.md.

## What it does and does not show

**It shows** that at skewness 0 on the square the tails' effect sits mostly in the lower tail.
That was registered on six fresh kinds from two new half-kinds, with the rival that puts it
in the upper tail failing by 8 and 12 errors. Together with stage 13's symmetric kinds, the
symmetric kinds' effect is now split into its two halves. A longer lower tail reads higher.

**It does not show** why, or what happens away from skewness 0. At 1.3 the lower tail's
effect has the other sign (one look, three worlds). Nor does it give the turn between the
square and thin grids as a law; that is a look. The rule's misses sit on the power tail. It
proves nothing.

## Checked another way

`lab verify studies/lower-tail` passes, with the two usual warnings. The two new half-kinds
were checked against large samples before the run: their moments, and the largest of 16
(tests/test_properties.py). Each kind and its mirror were checked to share spread and kurtosis
exactly. Every figure here comes from a committed script reading the whole record or a run's
own record: `studies/tail-split/look.py`, `studies/tail-turn/look.py` (their measurements in
`measured.json`) and `studies/lower-tail/after.py`.
