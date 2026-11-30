# Stage 6: rounding a kind down to whole numbers

Written 2026-11-30. Study: `studies/rounding`. Status: **registered, 11 of 13 predictions
held.** This is D7 (b).

Stage 2b found that whole-number kinds read below continuous kinds of the same skewness, and
said nothing about why. This stage made whole-number kinds from continuous ones, by rounding
down, and watched what rounding does.

## In short

- **Rounding hardly moves the limit.** A continuous kind X rounded down on a scale s,
  W = floor(X / s), reads within 0.04 of X itself at scales up to 1.5 times its spread
  (registered, 4 of 4 fresh kinds). Exponential numbers do not move at all, since their
  roundings are geometric and read exactly 2 (the control, held).
- **But it moves the skewness, so rounded kinds fall below the skewness curve.** Against
  the continuous curve (stage 1's gamma worlds and the bell curve), every rounded kind sits
  further below than the kind it came from, by about 0.012 to 0.027 at one spread, growing
  about as the square of the scale (registered at 6.9 to 9.1 errors for four fresh kinds; the
  look's five kinds the same). The reasons differ: the exponential's limit does not move and
  its skewness rises; the bell curve's skewness does not move and its limit falls.
- **So "whole-number kinds read low" is mostly about the ruler.** Skewness is the wrong yard
  stick for a lattice: rounding inflates it, or leaves it while the limit dips, and either
  way the kind lands below the continuous curve. Measured against the kind it was rounded
  from, a rounded kind barely moves.
- **What little the limit does move has the hazard's direction only on the rising side.**
  At half a spread, kinds with a rising hazard moved down (fresh: Weibull 1.5 by 7.0 errors,
  logistic by 5.3; the look's three likewise). The two fresh kinds with a falling hazard
  did not move up: Weibull 0.8 by +1.3 errors and Lomax 12 by −0.9. **Both claims failed.**
  The look's one falling kind (gamma 0.5) had moved up by 4 errors; a gentler falling hazard
  seems to give no measurable change.

## What was measured

For each kind X: square grids of side 100 to 1,600 (2,000 to 125 of them), each grid's
numbers of X and the same numbers rounded down at several scales, so that the change in the
reading is measured grid by grid. Each change carried to an endless grid. The rounded kind's
exact chances, average, spread, skewness and hazard come from X's distribution.

## The look (not registered)

Five kinds rounded at 0.1 to 1.5 spreads (stream 7501). Changes in the limit:

| Kind (hazard) | 0.5 spread | 1 spread | 1.5 spreads | Skewness, 1.5 spreads |
| --- | --- | --- | --- | --- |
| exponential (level) | +0.0006 | +0.0018 | −0.0004 | 2.00 → 2.59 |
| uniform (rising) | −0.0022 | +0.0238 | +0.0587 | 0 → 0.47 |
| bell curve (rising) | −0.0044 | −0.0167 | −0.0308 | 0 → 0 |
| gamma 2 (rising) | −0.0070 | −0.0222 | −0.0141 | 1.41 → 1.55 |
| gamma 0.5 (falling) | +0.0038 | +0.0001 | −0.0016 | 2.83 → 3.81 |

Errors 0.0008 to 0.0024. Below the continuous curve, beyond where each kind itself stood:
−0.005, −0.004, −0.004, −0.004, −0.007 at half a spread; −0.019, −0.012, −0.017, −0.018,
−0.027 at one; −0.043, −0.020, −0.031, −0.028, −0.046 at 1.5. For the exponential the
amount is s²/48: near 2 the curve rises as (skewness − 2)/12, and rounding raises the
exponential's skewness to 2 cosh(s/2).

## The registered run

Four kinds the look did not use, and the exponential as the control, on stream 10,443;
thirteen predictions committed and pushed first (commit 56de59c). Cost: 6 minutes at half of
one core.

| Kind (hazard) | Change at 0.5 / 1 / 1.5 spreads | H: the hazard's direction at 0.5 | M: at most 0.04 at 1.5 | G: below the curve at 1, beyond the kind |
| --- | --- | --- | --- | --- |
| Weibull 1.5 (rising) | −0.0055 / −0.0147 / −0.0138 | 7.0 errors down, held | 0.014, held | 6.9 errors, held |
| logistic (rising) | −0.0047 / −0.0196 / −0.0393 | 5.3 errors down, held | 0.039, held | 7.8 errors, held |
| Weibull 0.8 (falling) | +0.0012 / −0.0012 / −0.0031 | +1.3 errors, **failed** | 0.003, held | 9.1 errors, held |
| Lomax 12 (falling) | −0.0008 / −0.0016 / −0.0018 | −0.9 errors, **failed** | 0.002, held | 7.4 errors, held |
| exponential (control) | +0.0001 / +0.0019 / +0.0015 | C: within 1.1 errors of 0 at every scale, held | | |

## Read after the verdict, so not registered

- The logistic's change at 1.5 spreads, 0.039, was a hair under its bound of 0.04. Kinds
  with two unbounded tails (bell curve, logistic) moved the most of those without bounds.
- On the falling side the changes are all small: gamma 0.5 +0.0038, Weibull 0.8 +0.0012,
  Lomax 12 −0.0008 at half a spread. The three falling hazards differ in how steeply they
  fall near 0 (gamma 0.5 and Weibull 0.8 have a density that is infinite at 0, Lomax a
  finite one), which may be what matters; this was not looked at.
- Every whole-number kind on record sits below the continuous curve too: the geometric
  worlds by 0.003 to 0.088 (more as q falls and the lattice coarsens), coins and sparse
  kinds by up to 0.12.

## What it does and does not show

**It shows** that rounding a continuous kind to whole numbers moves its limit by little and
can move its skewness a lot, and that rounded kinds therefore land below the continuous
skewness curve, in every case tried. That accounts for stage 2b's observation as far as
rounded kinds go. It shows that rounding lowers kinds with a rising hazard.

**It does not show** that rounding raises kinds with a falling hazard: two of two fresh ones
did not move. It does not say what natural continuous kind a whole-number kind such as the
Poisson "comes from", so for kinds not made by rounding it gives a direction, not a number.
It proves nothing.

## Checked another way

`lab verify` passes. The control is a check against a theorem (geometric worlds read 2).
Each rounded kind's chances are computed in closed form from its parent, with the upper
tail from the survival function; its hazard direction and skewness are checked to be what
they should be for the exponential (level, 2 cosh(s/2)). Not checked: nobody else has looked.
