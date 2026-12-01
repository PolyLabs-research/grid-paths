# Stage 5, continued: what the set of all best paths collects in the geometric world

Written 2026-12-01. Study: `studies/union-form`. Status: **registered, 14 of 14 predictions
held.** This is D9's second item.

In a whole-number world best paths tie, and stage 5 found that the slope of the limit comes
from the cells on *some* best path (the union of all of them), not from any one best path.
Stage 5b found a close form for what the geometric world's *leftmost* best path collects, and
for the union only its j² coefficient. This stage looked for the union's whole form.

## In short

- **A form with nothing fitted, and it held at every fresh value of q.** Writing θ = ln(1/q)
  and P(j) = (1 − q) q^j, the cells of number j on some best path, per diagonal, are

      P(j) × (A + B j + C j²),    B = θ/2 + θ²/4,   C = θ²/8,

  where B and C are the j and j² terms of the exponential theorem's ratio 1/4 + x/2 + x²/8
  read at the top of each class, x = θ (j + 1), and A is fixed by stage 5's exact
  constraint: the sum over j of (j + 1) times these cells is (1 + √q)² / (2 √q (1 − q)).
- **Registered at four values of q never measured** (0.27, 0.45, 0.62, 0.86) it fitted every
  class: chi-square per class 1.72, 1.70, 0.53 and 1.07 against a bound of 2.
- **It gives the union's size in closed form**, A + B q/(1 − q) + C q(1 + q)/(1 − q)²
  cells per diagonal: 1.6249, 1.3451, 1.1947 and 1.0580 at the four values, against
  1.6197, 1.3426, 1.1955 and 1.0581 measured (1.9, 1.6, 0.9 and 0.1 errors).
- **The constraint is what makes it work.** The theorem at the class top with its own
  constant fails where the two differ (chi-square per class 31.6 at q = 0.27 and 9.7 at
  0.45: the registered control, held).
- **It does better than the leftmost path's form.** That one failed at q = 0.42 and leaned
  one way; this one fitted there in the look and at 0.45 here. Both fail at q = 0.2, where
  80% of cells are 0.

## Where the form came from (not registered)

From stage 5b's tallies of the union at nine values of q (`studies/union-form/look.py`). The
ratio of the union's share to the kind's own chance was a quadratic in j with j² coefficient
θ²/8 (stage 5b). Its j coefficient, by eye, matched the theorem's at the class top,
θ/2 + θ²/4, at every q. The theorem's own constant did not fit below q = 0.65; the constant the
exact constraint gives did, at eight of the nine values (chi-square per class 0.64 to 1.63)
and not at 0.2 (3.72). Those nine values were all seen before this registration, which says
so.

## Read after the verdict, so not registered

- At the bottom of each class the theorem's ratio is read at x = θ j; at the top, at
  x = θ (j + 1). Stage 5's exact identity says that the cells every best path uses, at
  number j, are P(j)/P(j − 1) times the union's at j − 1. So if the union's share follows the
  theorem read at the class top, the cells every best path uses follow it read at the class
  bottom, with the same constant correction. The leftmost path lies between the two.
- The form's B and C are a guess that fits; nothing here says why the class top. It is a
  conjecture about an open question, with registered support at four fresh values and nine
  seen ones, and the same failure at q = 0.2 as the leftmost path's form.

## What it does and does not show

**It shows** a closed form, with nothing fitted, for what the set of all best paths in the
geometric world collects, number by number, for q from 0.27 to 0.86; and through it the
number of cells per diagonal on some best path, which stage 5 showed sets the slope of the
limit for nearby whole-number kinds.

**It does not show** why the form holds, or that it is exact (every class fitted within its
errors, which are about 0.2% to 2%), and it fails at q = 0.2. Nothing in it is proved.

## Checked another way

`lab verify` passes. The leftmost path's average is checked against the known limit at each
q (within 0.4 to 2.7 errors). The measurement is studies/geometric-form's, unchanged.
