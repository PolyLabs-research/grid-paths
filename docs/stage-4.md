# Stage 4: what the best path collects, and the limit it implies

Written 2026-11-30. Study: `studies/collected`. Code: `gridpaths.geodesic`,
`gridpaths.firstorder`. Status: **registered, 21 of 22 predictions held.** This is D5 (2).

The question was what, beside skewness, decides a world's limit. The answer found is not a
second statistic. Near the solved world there is a formula, with nothing fitted in it.

## In short

- **An exact starting point.** Change every number in a grid a little, and the best total
  changes, to first order, by the sum of the changes along the best path. So a kind's limit
  near the exponential world is fixed by which numbers that world's best path collects.
- **What it collects is known.** A quarter single exponential numbers, a half sums of two, a
  quarter sums of three. That is a theorem of Martin, Sly and Zhang (2021). This project
  found the same form from its own grids before learning of it, and the registered run
  confirms it on fresh grids up to side 4,000.
- **Together they give a kind's limit to first order.** Write a kind's numbers as Q(E), with
  E an exponential number, levelled to average 0 and spread 1. Then

      limit  =  2 + E[E² × Q(E)] / 4 − E[E × Q(E)]     (to first order),

  which is 2 plus half the average of Q's second derivative over sums of three exponential
  numbers. Eight kinds near the exponential one, none of them measured before, read within
  0.0052 of it (the registered bound was 0.006). Their departures from 2 are 0.013 to 0.035.
  (Corrected 2026-12-01: this line first said "within 0.005".)
- **The hazard rule follows from it, near the solved world, and it says more than the rule.**
  Q curves upward for a falling hazard and downward for a rising one, so the formula's sign
  is the rule's. Two kinds were made with a hazard that rises and falls by turns, where the
  rule says nothing. The formula put one below 2 and one above, and they read 1.965 and
  2.026.
- **It gives the direction too.** In another direction a kind's departure from 2 is its
  departure on the square times 4 × √p / (1 + √p)², for rows over columns p. Four oblong
  limits read within 0.0032 of that (corrected 2026-12-01 from "within 0.003").
- **And a bound that holds for every kind**, near or far: a world's limit is at least twice
  the average of its levelled Q over the numbers on the exponential world's best path. No
  limit measured in this project is below it. For the seven continuous kinds with a falling
  hazard measured in stages 1 and 2, the bound is itself above 2 (2.026 to 2.051): for them
  "reads above 2" is proved, granted the published theorem. The same goes for every gamma
  kind of shape 0.146 to 1, every weibull kind of c 0.485 to 1 and every lomax kind of alpha
  above 3.33. The bound proves nothing on the rising side.
- **Near the solved world the formula is the skewness**: limit = 2 + (skewness − 2) / 12, to
  first order. That is the reason behind stage 2b's skewness curve near 2, and it gives the
  curve's slope there, one twelfth. Two fresh gamma worlds give 0.083 ± 0.005. (Found by an
  independent reviewer after the verdict; see "A second derivation" below.)

What here is new and what is not is set out at the end.

## The argument

A grid's best total is the largest of the totals of all its paths. Change the numbers a
little. The path that was best is still as good as any, to first order, so the best total
changes by the change along that one path. Divide by the grid's side and let the grid grow:
the change in the limit is the number of cells per unit side (2 on a square grid) times the
average change over the cells of the best path.

To apply it, every kind has to be written as a change to the exponential kind. Any kind's
numbers can be made from exponential numbers: Q(E) is the number that a fraction exp(−E) of
the kind exceeds, so E is the number's cumulative hazard. The exponential kind is Q(E) = E.
The best path of the exponential world collects numbers E with some distribution; average
Q(E) over that distribution, double it, and that is the new world's best total per unit
side, to first order. Levelling Q (subtracting its average, dividing by its spread) takes
away what the same path would have gained anyway, and leaves

    limit − 2  =  2 × ( average of levelled Q over the best path's numbers
                        − average of levelled Q over size-biased numbers ),

a size-biased exponential number being one drawn with chance in proportion to its size.

With the best path's numbers a quarter, a half and a quarter mixture of sums of one, two and
three exponential numbers, the bracket is half the second difference of the averages over
sums of one, two and three, which is the formula above. It is a formula in the kind alone:
no grid is needed to work it out (`gridpaths.firstorder.score`).

The sign. The best path's numbers have a larger average excess over every level than
size-biased numbers do, by level² × exp(−level) / 8. Averages of any upward-curving function
are therefore larger over the best path's numbers, and of any downward-curving function
smaller. A falling hazard is an upward-curving Q.

The bound. A world's best total is at least its total along any path, so at least along the
path that is best for the exponential numbers its grid was made from. That is the same
average, with no "first order" in it.

## What was run

- **A. The best path's numbers.** Exponential grids on fresh stream 10,410: squares of side
  250 to 4,000, and grids of rows over columns 1/4 and 1/16. The best path was found in each
  and the numbers on its middle half kept; each average was taken to an endless grid.
- **B. Eight kinds near the exponential kind**, on fresh streams, 200 grids at each side, each
  asked through the loop and read with the power fixed: gamma, weibull, the exponential kind
  with its small numbers pushed up or down ("eased"), and with a ripple ("wavy").
- **C. Two of those kinds on oblong grids**, at 1/4 and 1/16.

The 22 predictions were committed and pushed before the run (commit 4b67a7d). The loop read
all twelve worlds. Cost: 60 minutes at half of one core.

## What was found

**A. What the best path collects** (exponential world, square grids, 1,240 best paths).

| | Published form | Measured |
| --- | --- | --- |
| Average | 2 | 2.0002 ± 0.0010 |
| Spread squared | 5/2 | 2.489 ± 0.010 |
| Average excess over each of eleven levels | exp(−c) × (2 + c + c²/8) | all within 2.3 errors |
| The same, less a size-biased number's | c² × exp(−c) / 8, above 0 | above 0 by 20 errors or more at every level from 0.5 to 6 |

On the oblong grids the excesses match the published form for those directions within 1.2
errors at every level at 1/4, and within 1.5 at ten of eleven levels at 1/16. At the
eleventh, the highest (8), the measured excess is 0.00203 ± 0.00014 where the form gives
0.00256: 3.8 errors, against a bound of 3.5. **That claim failed.** The square leans the same
way at its highest levels (1.5, 2.2 and 1.2 errors low at levels 5, 6 and 8). I read it as
the largest numbers being slow to appear on paths of finite grids, slower than the straight
line used to take averages to an endless grid allows for. I have not shown that.

**B and C. The limits.**

| | Kind | Hazard | Formula says | Measured | Apart |
| --- | --- | --- | --- | --- | --- |
| B1 | gamma, shape 0.85 | falling | 2.0141 | 2.0132 ± 0.0012 | -0.0008 |
| B2 | gamma, shape 1.2 | rising | 1.9855 | 1.9847 ± 0.0011 | -0.0008 |
| B3 | weibull, c = 0.9 | falling | 2.0277 | 2.0260 ± 0.0013 | -0.0017 |
| B4 | weibull, c = 1.12 | rising | 1.9733 | 1.9709 ± 0.0011 | -0.0024 |
| B5 | eased, bend 0.4 | falling | 2.0277 | 2.0269 ± 0.0013 | -0.0009 |
| B6 | eased, bend -0.4 | rising | 1.9773 | 1.9780 ± 0.0011 | +0.0007 |
| B7 | wavy, wave 0.25 | rises and falls | 1.9689 | 1.9648 ± 0.0012 | -0.0041 |
| B8 | wavy, wave -0.25 | rises and falls | 2.0311 | 2.0259 ± 0.0012 | -0.0052 |
| C1 | weibull, c = 0.9, at 1/4 | falling | 2.0246 | 2.0214 ± 0.0014 | -0.0032 |
| C2 | the same, at 1/16 | falling | 2.0177 | 2.0182 ± 0.0018 | +0.0004 |
| C3 | eased, bend -0.4, at 1/4 | rising | 1.9798 | 1.9804 ± 0.0012 | +0.0006 |
| C4 | the same, at 1/16 | rising | 1.9855 | 1.9861 ± 0.0016 | +0.0006 |

All twelve are inside the registered 0.006. The two wavy kinds read 30 errors below 2 and
21 errors above it. No limit is under the bound. No kind with a rising or falling hazard is
on the wrong side of 2.

## Read after the verdict, so not registered

- The formula is a little generous here. Seven of the eight square limits are below it, and
  the two wavy kinds by 3.5 and 4.2 errors. Those two have the largest scores. This is what
  a second-order term would look like. It does not always have that sign: of the kinds on
  record from earlier stages, lomax numbers (alpha 8) read 2.077 ± 0.002 where the formula
  gives 2.071.
- Scored from the fresh best paths themselves, with no form assumed for them, the eight
  kinds get the same scores as from the published form, within 0.0005.
- Far from the exponential kind the formula has the right sign and too small a size: the
  bell curve scores -0.154 and reads -0.260. For coarse whole-number kinds it fails, as it
  must: a staircase is never close to a straight line. Geometric kinds read exactly 2 and
  score up to +0.16; sparse coins score above 0 and read below (`studies/collected/look.py`).
- The direction factor is where stage 3's "how does the limit leave 2" seems to be answered:
  see [stage-3b.md](stage-3b.md), the last section.

## A second derivation, and what it added

Made after the verdict and after the rest of this page was drafted, so nothing in this
section is registered.

The argument matters more than any one number here, so it was checked another way: a second
agent was given the published theorem's statement and the question "what follows for other
kinds of number", and none of my working. Its report, with what I then checked myself:

- **The same bound and the same formula.** It derived both, and its numbers for seven kinds
  agree with `gridpaths.firstorder` to four decimals (the bound for gamma numbers of shape
  0.5 is 2.0439 by both, for uniform numbers 1.5155 by both, and so on).
- **The bound is proved for kinds that are bounded below**, granted the published theorem.
  A bound from below needs Q only approximated from below by bounded continuous functions,
  and the theorem as stated covers those. That includes whole-number kinds, for which the
  bound is slack. For kinds with no smallest number (bell curve, laplace, logistic, gumbel)
  one more step is needed, about how small the smallest numbers on the best path can be. The
  reviewer gave an argument for it. Nobody has checked that argument.
- **What the bound can and cannot prove.** It is never above √17 / 2 = 2.0616, and it is
  below 2 for every kind with a rising hazard. So it can prove "above 2" for a hazard that
  falls gently, and can never prove "below 2". It is above 2 for gamma numbers of shape
  0.146 to 1, weibull numbers of c 0.485 to 1, and lomax numbers of alpha above 3.33
  (found with `lower_bound`, which agrees with the reviewer's values). For those kinds the
  falling side of the hazard rule is proved, granted the theorem. The rising side is not
  proved for any kind.
- **Near the solved world, the formula is the skewness.** For a small change to the
  exponential kind's density, the formula's score is exactly (skewness − 2) / 12 to first
  order (the reviewer's result; I have worked the algebra through and it holds). So

      limit  =  2 + (skewness − 2) / 12     (to first order, near the exponential kind).

  This is the reason behind stage 2b's finding that skewness predicts the limit of
  continuous kinds, at least near 2, and it gives the slope of that curve where it crosses
  2: one twelfth, 0.0833. The two fresh gamma worlds of this study, either side of the
  crossing, give 0.0832 ± 0.0049. It does not explain why kinds far from the exponential
  kind stay on one curve, and it is no help with whole-number kinds, where the formula fails.

The two forms of the formula differ only at second order, and the registered test cannot
tell them apart:

| Kind | Skewness | 2 + (skewness − 2) / 12 | The registered formula | Measured |
| --- | --- | --- | --- | --- |
| gamma, shape 0.85 | 2.169 | 2.0141 | 2.0141 | 2.0132 ± 0.0012 |
| gamma, shape 1.2 | 1.826 | 1.9855 | 1.9855 | 1.9847 ± 0.0011 |
| weibull, c = 0.9 | 2.345 | 2.0287 | 2.0277 | 2.0260 ± 0.0013 |
| weibull, c = 1.12 | 1.688 | 1.9740 | 1.9733 | 1.9709 ± 0.0011 |
| eased, bend 0.4 | 2.336 | 2.0280 | 2.0277 | 2.0269 ± 0.0013 |
| eased, bend -0.4 | 1.731 | 1.9776 | 1.9773 | 1.9780 ± 0.0011 |
| wavy, wave 0.25 | 1.631 | 1.9693 | 1.9689 | 1.9648 ± 0.0012 |
| wavy, wave -0.25 | 2.372 | 2.0310 | 2.0311 | 2.0259 ± 0.0012 |

Far from the exponential kind they part, and neither is right: for the bell curve the
skewness form gives 1.833 and the registered formula 1.846, where the world reads 1.740.

The reviewer also noted a bound from above for kinds with a rising hazard, from the solved
world's limit alone. It is too weak to give the rule: for gamma numbers of shape 2 it says
at most 2.129, where the world reads 1.944.

## What is new here and what is not

From two searches of the literature by an agent ([literature.md](literature.md)). The two
statements leaned on here were then fetched from the papers and checked word for word; the
proofs have not been read.

- **Not new: what the best path collects.** Martin, Sly and Zhang (arXiv:2106.05242) proved
  the mixture, for every direction. This project's measurement of it is a check of the
  simulator against a theorem, and a good one: the form was found here from the grids first.
- **Not new: the first-order argument.** Bates (2024) proved it for the sister problem,
  where the path seeks the smallest total, and remarked that it could be carried over.
- **As far as the searches found, new:** putting the two together at the exponential kind;
  the formula; that its sign is the hazard rule's; the direction factor; and the bound.
  Nothing found states a derivative or an expansion of this model's limit at the exponential
  kind, or the hazard rule in any form.
- **Proved, granted the published theorem: the bound, for kinds bounded below.** For kinds
  with no smallest number it rests on one further step that nobody has checked.
- **Not proved: the formula.** It needs the limit to have a derivative at the exponential
  kind, which in turn needs every nearly-best path, and not only the best one, to collect
  the same numbers. Before levelling, a world's limit is the largest of many totals that
  are each a straight-line function of Q, so along any line of kinds it curves upward, and a
  function that does has a derivative at all but countably many points. That is as far as
  Bates's result goes for the sister problem: it cannot say that a chosen kind is not one of
  the exceptions. The registered test is evidence that the exponential kind is not.

## Checked another way

`lab verify` passes on every ledger. The best-path code is tested against every path listed
out on small grids. The formula's closed form is tested against its definition, and gives
the same scores as the fresh best paths do with no form assumed. Part A is a check against a
published theorem, whose statement was fetched and checked. The bound and the formula were
derived a second time by a reviewer who had the theorem and not my working, with the same
numbers. Not checked: no specialist has seen any of it; the two papers' proofs have not been
read; the reviewer's step for kinds with no smallest number has not been checked by anyone.
