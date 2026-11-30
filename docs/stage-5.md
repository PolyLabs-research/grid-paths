# Stage 5: whole-number worlds, where best paths tie

Written 2026-11-30. Study: `studies/geometric`. Code: `gridpaths.ties`. Status: **registered, 12 of
12 predictions held.** This is D6 (b).

Stage 4's formula fails for whole-number kinds, and stage 2b found that they read below
continuous kinds of the same skewness. Their solved world is the geometric one. This stage
asked whether the first-order argument, which stages 4 and 4b found to work for continuous
kinds, works for them too.

## In short

- **One best path does not give the slope in a whole-number world.** Its best paths tie,
  and the leftmost best path's one-sided rates are wrong by an order of magnitude: in the
  registered run they missed the measured slopes by 54 to 291 errors. This is why stage 4's
  formula, which follows one path, cannot be carried over as it stands.
- **The cells on some best path do give it.** Raising a few numbers by one gains one for
  each raised cell that lies on some best path. Lowering them costs one for each that every
  best path uses. An exact identity, proved here, makes those two rates equal, so the
  argument gives one slope with no corner. In four fresh conditions it held: Poisson
  numbers of mean 1 and 4 moved along the mean (predicted −0.0428 and −0.0080, measured
  −0.0503 and −0.0085), geometric numbers of q = 0.7 moved toward the negative binomial
  kinds (−0.0790 against −0.0810), and the geometric family itself at q = 0.3, whose slope
  is exactly 0 (−0.029 ± 0.022). That is within 1.1, 0.1, 0.4 and 1.3 errors.
- **The identity**: on average, the cells of number j + 1 that every best path uses are
  P(j + 1) / P(j) times the cells of number j that lie on some best path. It holds at every
  size for any whole-number kind. It is checked exactly in the tests, over every 2-by-3 grid
  of 0, 1 and 2.
- **For Poisson numbers the slope is one count.** Moving the mean makes every number step up
  with the same chance, so the slope of the best total is set by how many cells per diagonal
  lie on some best path: about 1.43 at mean 1, 1.30 at mean 2 and 1.23 at mean 4.

So the first-order argument now covers both kinds of world this project has measured: in
continuous worlds through the world's own best path (stages 4 and 4b), and in whole-number
worlds through the set of all its best paths.

## Why one best path is not enough

In a world of whole numbers many paths share the best total. Raise a few numbers by one: the
best total gains one for each raised cell that lies on some best path, because among all the
tied best paths there is one through it. Lower a few numbers by one: the best total loses one
only for a cell that every best path uses, because otherwise a tied path avoids it. One best
path, picked by a rule such as "leftmost", sees neither: it gains only the raised cells it
happens to pass and loses every lowered cell it passes.

So the first-order argument splits in two. Move a whole-number kind a little along a family,
keeping each cell's uniform number, so that the chance F(j) of a number j or less falls by
c_j per unit of the family's knob. Then the best total per diagonal moves at

    going up:    sum over j of (cells of number j on some best path) * c_j / P(j)
    going down:  sum over j of (cells of number j + 1 on every best path) * c_j / P(j + 1)

(per diagonal; the first counts cells at the top of each class, which step up, the second
cells at the bottom of the next, which step down).

## An exact identity, and no corner

Raise a cell of number j that lies on some best path by one. The best total rises by one,
and every best path of the new grid passes through that cell. Lower it again and it lies on
some best path. So the grids that have such a cell of number j, and the grids that have an
unavoidable cell of number j + 1 in the same place, match one to one, and their chances
differ by P(j + 1) / P(j). On average, at any size, for any whole-number kind:

    cells of number j + 1 on every best path  =  P(j + 1) / P(j)  ×  cells of number j on
                                                                   some best path.

The tests check it exactly, cell by cell, over every 2-by-3 grid of 0, 1 and 2 under two
sets of chances. It means the two rates above are equal: the argument gives one slope, the
same from both sides, in every direction.

For Poisson numbers the rate is especially plain. Moving the mean shifts each class boundary
by that class's own chance, so every cell steps up with the same small chance, and the rate
is just the number of cells per diagonal that lie on some best path.

## The look

On look streams (`studies/geometric/look.py`; not registered). In the geometric world of
q = 0.5, best paths tie in the same way at every size from 100 to 3,200: about 1.29 cells
per diagonal lie on some best path, and on 77% of diagonals all best paths pass one cell.
The world reads 1.9978 ± 0.0019 (it is 2).

| | Leftmost path, up / down | Some best path | Every best path | Both averaged | Measured |
| --- | --- | --- | --- | --- | --- |
| geometric q = 0.5, along the family | −2.003 / +1.993 | +0.03 ± 0.13 | −0.08 ± 0.14 | −0.021 ± 0.013 | 0 (known) |
| geometric q = 0.5, along r | −0.529 / +0.383 | −0.066 ± 0.027 | −0.086 ± 0.028 | −0.076 ± 0.002 | −0.068 to −0.077 |
| Poisson mean 2, along the mean | −0.462 / +0.461 | −0.039 ± 0.027 | −0.008 ± 0.027 | −0.021 ± 0.003 | −0.023 to −0.027 |

Each form alone is noisy, because a cluster of tied cells adds to one count and takes from
the other. Since the identity gives the two forms one expectation, the registered prediction
averages them grid by grid, which is ten times steadier.

One thing in the look was set aside. The tallies suggested that the slope is simply the
average of the leftmost path's two one-sided rates. That is exactly right along the
geometric family (it follows from the family's known limit), and gave −0.073 along r. But
for Poisson numbers it gives −0.0003 where the slope is −0.025, and on small grids the
class-by-class relation behind it is off by 3% to 19%.

What the geometric world's best paths collect, per diagonal, at q = 0.5 (all sizes pooled,
which biases the averages about 1% low):

| Number | The kind | Leftmost path | Some best path | Every best path |
| --- | --- | --- | --- | --- |
| 0 | 0.5000 | 0.2076 | 0.3242 | 0.1210 |
| 1 | 0.2500 | 0.2214 | 0.2939 | 0.1631 |
| 2 | 0.1250 | 0.1840 | 0.2274 | 0.1478 |
| 3 | 0.0625 | 0.1362 | 0.1614 | 0.1146 |
| 4 | 0.0312 | 0.0937 | 0.1079 | 0.0812 |
| 5 | 0.0156 | 0.0612 | 0.0689 | 0.0542 |

Martin, Sly and Zhang ask what the geometric world's best path collects. This is a
measurement of it, for three ways of reading "the best path", and not a form.

## The registered run

Four conditions on fresh streams 10,435 to 10,438, each on grids of side 100 to 3,200
(4,000 to 60 of them), each grid's uniform numbers making the base world and the worlds a
step either side. The twelve predictions were committed and pushed before the run (commit
a51734b). Cost: 23 minutes at half of one core.

| Condition | Tie-aware slope | Measured | Apart | Leftmost path, up / down | Its miss |
| --- | --- | --- | --- | --- | --- |
| Poisson mean 1, along the mean (step 0.2) | −0.0428 ± 0.0047 | −0.0503 ± 0.0031 | 1.1 errors (S, held) | −0.939 / +0.941 | 174 errors (N, held) |
| Poisson mean 4, along the mean (step 0.8) | −0.0080 ± 0.0013 | −0.0085 ± 0.0004 | 0.1 (held) | −0.227 / +0.228 | 54 (held) |
| geometric q = 0.7, along r (step 0.2) | −0.0790 ± 0.0018 | −0.0810 ± 0.0014 | 0.4 (held) | −0.349 / +0.189 | 59 (held) |
| geometric q = 0.3, along the family | −0.029 ± 0.022 | 0, known | 1.3 (held) | −3.34 / +3.32 | 291 (held) |

"Apart" counts both errors and an allowance of 0.004 for the bend over the step (`BEND`).
Without the allowance the three measured comparisons are 1.3, 0.4 and 0.9 errors apart.

The checks (I, all held): twice the leftmost path's average levelled number against the
world's limit, 1.8791 against 1.8771 (Poisson mean 1), 1.8204 against 1.8192 (mean 4),
1.9994 against 2.0000 (q = 0.7); the q = 0.3 world reads 2.0010 ± 0.0018 (it is 2).

## Read after the verdict, so not registered

- The known-answer test is the weakest. At q = 0.3 the prediction is good only to 0.022, and
  its values by grid size drift from +0.44 at side 100 to −0.03 at 3,200 before being
  carried to an endless grid. It held, but it is a loose check, not a sharp one.
- Ties grow as numbers get coarser. Cells per diagonal on some best path: 1.51 for the
  geometric world of q = 0.3 (70% zeros), 1.43 for Poisson mean 1, 1.30 for mean 2, 1.23 for
  mean 4, 1.12 for geometric q = 0.7. Cells all best paths share, per diagonal: 0.65, 0.69,
  0.77 (at q = 0.5), 0.81, 0.89.
- Both the prediction and the measured slope move with the grid's size, and the prediction
  more (for q = 0.7, from 0.00 at side 100 to −0.071 at 3,200, carried to −0.079; measured
  from −0.048 to −0.077, carried to −0.081). Taking them to an endless grid is what brings
  them together.

## What it does and does not show

**It shows** that in whole-number worlds the slope of the limit along a family follows from
the set of all best paths, through a rate the identity makes one-sided-free. One best path
does not give it. This held in four fresh conditions, three of them unsolved worlds.

**It does not show** why whole-number kinds read below continuous kinds of the same
skewness. That would need a family running from one to the other, and none was tried. It
gives no form for what the geometric world's best paths collect. It proves nothing beyond
the identity: the step from "one raised cell gains one" to "a few raised cells gain one
each" assumes they are far enough apart not to interfere, which is true for a small enough
move but is not proved here. Nor is it proved that the limit has a derivative at all.

## Checked another way

`lab verify` passes. The cells on some and on every best path are checked against every path
listed out on 300 small grids; the identity exactly, over every 2-by-3 grid of three values
under two sets of chances; the q = 0.3 world against its known limit; each world's limit
against twice its leftmost path's average. Not checked: nobody else has reviewed the
argument or the identity's proof.
