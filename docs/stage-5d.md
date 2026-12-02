# Stage 5, continued: the geometric forms at the coarse end, and why the class top

Written 2026-12-02. Study: `studies/geometric-small`. Status: **registered, 6 of 8 predictions held.** These
are two of D10's open edges: what happens below q = 0.27, where both geometric forms failed,
and why the union form reads the exponential theorem at the top of each class.

## In short

- **The geometric forms hold down to about q = 0.18 and break below.** At q = 0.12 the union
  form misses (chi-square per class 5.46, registered as a predicted failure: held); at
  q = 0.18 it still fits (1.63: the predicted failure **did not happen**). In the look it
  missed from q = 0.2 down (2.7 to 8.9). The breakdown sets in between q = 0.18 and 0.12,
  where 82% to 88% of the cells are 0.
- **Where they miss, they miss one way.** The union holds fewer zeros than its form says:
  2.1 and 3.4 errors at q = 0.18 and 0.12 (registered, held), 2.5 to 5.2 in the look; its
  size per diagonal is below the form's at all six values below 0.27. The leftmost path holds
  more zeros than its form: 4.6 errors at q = 0.12 (held), but only 0.6 at q = 0.18
  (**failed**).
- **Not the measurement.** The largest grids on their own miss the forms by the same 1% to 4%
  as the values carried to an endless grid.
- **Why the class top, as a reading:** see below. The union form's constant correction is
  θ²/48 to leading order, and the cells every best path uses follow the theorem read at the
  bottom of each class.

## Why the class top: a reading, not a proof

The union form (stage 5c) says that the cells of number j on some best path, per diagonal,
are P(j) (R(θ(j + 1)) − δ), with R(x) = 1/4 + x/2 + x²/8 the exponential theorem's ratio,
θ = ln(1/q), and δ a constant fixed by stage 5's exact constraint. Worked out in closed form
(not registered; algebra):

    δ(θ) = θ²/48 − θ⁴/1152 + …,

and the union's size per diagonal is

    1 + 3θ/8 + θ²/16 + θ³/96 + …   cells.

Three things follow, by algebra from the form and the exact identity of stage 5:

- **The unavoidable cells follow the theorem at the bottom of each class.** By the identity,
  the cells of number j that every best path uses are P(j)/P(j − 1) times the union's cells
  of number j − 1; so they are P(j) (R(θ j) − δ).
- **So the union and the unavoidable cells bracket the theorem**, read at the two ends of
  each class, less the same small constant.
- **For fine classes, ties add about 3θ/8 cells per diagonal**: the union is one cell per
  diagonal (the single best path of the exponential world) plus that.

A picture that fits this, offered as a reading and not checked: a geometric number is an
exponential one rounded down, so a cell of number j stands for any exponential value in its
class. A cell can lie on *some* best path of the rounded world when a best path of the
exponential world would take it with its value at the top of its class, and on *every* best
path when one would take it even at the bottom. Reading the theorem at the two ends counts
exactly those, if each cell is taken alone; δ, second order in the class width (θ²/48 is the
theorem's curvature, 1/4, times the variance of a number spread evenly over a class, θ²/12),
would be the cost of all the cells being rounded at once. Nothing here proves it.

## The look (not registered)

At q = 0.1, 0.15, 0.2 and 0.25 (look streams 7801 to 7804), measured as in stage 5b:

| q | Union form, chi-square per class | Leftmost form | Union's zeros vs form | Leftmost's zeros vs form |
| --- | --- | --- | --- | --- |
| 0.25 | 2.74 | 2.03 | −2.5 errors | +2.2 errors |
| 0.2 | 4.54 | 2.48 | −4.2 | +1.9 |
| 0.15 | 8.87 | 6.52 | −5.2 | +3.4 |
| 0.1 | 8.62 | 10.45 | −2.8 | +3.9 |

## The registered run

q = 0.12 and 0.18 on fresh streams 10,470 and 10,471; eight predictions committed and pushed
first (commit 202e44b). Cost: 5 minutes at half of one core.

| Claim | q = 0.12 | q = 0.18 |
| --- | --- | --- |
| F: the union form fails (chi-square per class above 2) | 5.46: held | 1.63: **failed** |
| Z: the union's zeros below its form by two errors or more | 3.4: held | 2.1: held |
| L: the leftmost path's zeros above its form by two errors or more | 4.6: held | 0.6: **failed** |
| I: the leftmost path's average is what it must be | 1.6 errors: held | 0.9: held |

The union's size per diagonal: 2.1875 ± 0.0074 at q = 0.12 against the form's 2.2003, and
1.8850 ± 0.0053 at 0.18 against 1.8895: below both times.

## What it does and does not show

**It shows** where the geometric forms stop working (between q = 0.18 and 0.12) and which way
they go wrong there: the union of best paths takes fewer zeros than the form says. It gives,
by algebra, the form's constant correction in closed form (θ²/48 to leading order), the
union's size, and the unavoidable cells' form.

**It does not show** what replaces the forms at the coarse end, or why the class top; the
picture offered for that is a reading. The look's failure at q = 0.2 was not confirmed at
0.18, so the edge is fuzzier than the look made it seem.

## Checked another way

`lab verify` passes. The closed forms for δ and the union's size were worked out with a
computer algebra system from the form and the constraint, and agree with the form's values
at every q used.
