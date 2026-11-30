# Stage 5, continued: a form for what the geometric world's best path collects

Written 2026-11-30. Study: `studies/geometric-form`. Status: **registered, 13 of 14
predictions held; the form itself held at three values of q of four.** This is D7 (a).

Martin, Sly and Zhang proved what the exponential world's best path collects: its numbers
have the kind's own density times 1/4 + x/2 + x²/8. They ask what the geometric world's best
path collects, and note that its best paths tie. This stage looked for a form.

## In short

- **A form with nothing fitted, close but not exact.** The leftmost best path of the
  geometric world of parameter q holds the number j with chance

      P(j) × (a + b j + (j ln q)² / 8),     P(j) = (1 − q) q^j,

  where a and b are fixed by two known facts: the chances add up to 1, and the path's
  average is q/(1 − q) + √q/(1 − q) (the world reads 2). The j² term is the exponential
  theorem's x²/8 with x = j ln(1/q).
- **Registered at four fresh values of q, it fitted three.** At q = 0.3, 0.58 and 0.72 its
  chi-square per class was 0.65, 0.75 and 1.61 against a bound of 2. At q = 0.42 it was
  2.28: **failed**.
- **After the verdict the misses have a pattern.** At 8 of the 9 values of q measured, look and
  run together, there are more zeros on the path than the form says, and fewer ones, by
  0.2% to 2%. So the form is a close approximation, good to about 1% in each class, and not
  the exact answer as it stands.
- **It beats the obvious rival.** Rounding the exponential theorem down to whole numbers (a
  geometric number is an exponential one rounded down) misses badly where the two differ:
  chi-square per class 24.9 at q = 0.3 and 4.1 at q = 0.42 (the registered control, held),
  and 98 at q = 0.2 in the look. It cannot be exact either: its average is not the path's.
- **One part looks exact so far.** The j² coefficient, (ln q)²/8, held for the share on
  some best path at all four fresh values of q (within 0.3 to 2.3 errors) and at the five
  of the look. Across all nine, the leftmost path's fitted coefficient agrees too, except at
  q = 0.2 (1.09 ± 0.03 times it).

## What was measured

At each q, square geometric grids of side 100 to 3,200 (4,000 to 60 of them). On the middle
half of the anti-diagonals: per diagonal, how many cells of each number lie on the leftmost
best path, and how many on some best path (`gridpaths.ties`, the two exact forms averaged as
in stage 5). Each class carried to an endless grid as before, and divided by the kind's own
chance P(j).

## The look (not registered)

At q = 0.2, 0.35, 0.5, 0.65 and 0.8, both ratios were quadratics in j: a cubic term was zero
within its error everywhere. Their j² coefficients were the same as each other, and equal to
(ln q)²/8. That left the form above, with nothing to fit:

| q | The form: chi-square per class | Rounded theorem | Classes |
| --- | --- | --- | --- |
| 0.2 | 3.78 | 97.97 | 6 |
| 0.35 | 0.84 | 11.08 | 9 |
| 0.5 | 1.28 | 2.20 | 13 |
| 0.65 | 0.98 | 0.83 | 19 |
| 0.8 | 0.90 | 0.91 | 35 |

## The registered run

Fresh q = 0.3, 0.42, 0.58 and 0.72, streams 10,439 to 10,442; fourteen predictions committed
and pushed first (commit e9be318). Cost: 11 minutes at half of one core.

| q | F: the form (bound 2) | N: rounded theorem (control, must be 3 or more) | U: some best path's j² coefficient vs (ln q)²/8 | I: the path's average |
| --- | --- | --- | --- | --- |
| 0.3 | 0.65, held | 24.88, held | 0.3 errors, held | 0.3 errors, held |
| 0.42 | **2.28, failed** | 4.11, held | 1.1, held | 1.2, held |
| 0.58 | 0.75, held | (1.36, not claimed) | 0.3, held | 0.4, held |
| 0.72 | 1.61, held | (1.47, not claimed) | 2.3, held | 1.1, held |

I had named q = 0.3 as the claim most likely to fail, since it lay between where the form
held and where it failed in the look. It held, and q = 0.42 failed instead.

## Read after the verdict, so not registered

How far each class's share is from the form, in its own errors, for j = 0, 1, 2, ...:

| q | j = 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.2 (look) | +2.5 | −3.1 | +0.4 | +2.3 | +0.3 | +1.0 |
| 0.3 | +0.9 | −1.0 | +0.5 | −0.3 | +0.5 | +0.6 |
| 0.35 (look) | +0.8 | +0.3 | −1.5 | +0.1 | +1.5 | −0.5 |
| 0.42 | +2.3 | −1.6 | −0.4 | −0.2 | −1.4 | +3.0 |
| 0.5 (look) | +0.8 | −1.4 | +0.6 | +1.8 | −1.6 | −1.8 |
| 0.58 | −0.2 | −0.9 | +0.7 | −0.3 | +1.2 | −0.8 |
| 0.65 (look) | +2.0 | −0.9 | −1.0 | +1.2 | −1.5 | −0.2 |
| 0.72 | +3.1 | −0.6 | +0.3 | −1.6 | −2.2 | +1.2 |
| 0.8 (look) | +0.6 | −1.2 | −0.6 | +1.2 | −0.3 | −0.3 |

The zeros come out above the form at 8 of 9 values of q and the ones below it at 8 of 9.
With no pattern, either alone would happen about 1 time in 50 (the two go together: the
form's total and average are fixed, so too much at 0 must be paid for nearby). So something small is missing from the
form at the bottom of the scale. A guess, not tested: the leftmost path is one particular
choice among tied best paths, and the choice may matter most for the zeros, which tie most.
Some best path, the set that does not depend on a choice, may be the object with the clean
form; its j² coefficient is the same, and nothing yet fixes its other two.

## What it does and does not show

**It shows** that what the geometric world's leftmost best path collects is, to about 1% in
every class from q = 0.3 to 0.8, the kind's own chances times a quadratic whose leading term
is the exponential theorem's, rounded to the lattice. Its other two terms are fixed by facts
already known. And it shows that the theorem simply rounded down is not the answer.

**It does not show** an exact form: one of four registered fits failed, and the misses lean
one way. It gives no form for some best path beyond its j² coefficient, and none below
q = 0.3. Nothing in it is proved.

## Checked another way

`lab verify` passes. The path averages are checked against the known limit at every q. The
form's two terms are worked out from the constraints in closed form and the form is checked
to add up to 1. Not checked: nobody else has looked at the form, and it was chosen after the
look's coefficients were seen (the registration says so).
