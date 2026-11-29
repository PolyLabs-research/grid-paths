# Stage 0: the instrument reads the solved worlds right

Written 2026-11-29. Study: `studies/instrument`. Status: **registered, held (11 of 11
predictions)**.

## In short

Before the loop is used on a world nobody has solved, it was put to the ten worlds in this
project whose answer is known: the reading of a square grid settles to exactly 2 for
exponential numbers and for geometric numbers of every q. Eleven predictions were written to
the ledger and committed before the run (commit 88b4922). All eleven held.

- The loop read the limit in all ten worlds, named the right law every time and a wrong law
  never.
- Every limit was within 1.1 of its own stated errors of 2, and within 0.0092 outright. The
  stated errors ran from 0.006 to 0.009.
- Asked how the limit depends on q across the nine geometric worlds, the loop found
  "constant", 2.0016 ± 0.0026.
- With a trend of 0.1 per unit of q planted in that table by hand, the loop did not call it
  constant, and read the slope as 0.105 ± 0.010.

So a world's limit can be read to about 0.008, a family's common level to about 0.003, and a
trend a third the size of the gap already glimpsed between solved and unsolved worlds does
not go unseen.

## What was done

**The worlds.** Exponential numbers, and geometric numbers with q = 0.1 to 0.9 in steps of
0.1. Each on a random stream of its own that nothing had read (10,001 to 10,010).

**One world's question.** How does the reading of a square grid depend on its side? 100 grids
at each of eight sides from 100 to 1,200 for the fit, and a pool of four larger sides (1,600
to 4,800) from which the loop chose what to hold out. Nine laws were on offer. The loop wrote
every law's predictions for the held-out sides to its ledger before those grids were run. A
world's limit was read only where the loop's verdict was "found" and the law was the one that
levels off as a power of the side, y = c + a*x**b; the limit is its c.

**A law across worlds.** The nine geometric limits, each with its error, as a table against q.
The loop's rule for a table kept four of the nine back (q = 0.3, 0.7, 0.8, 0.9), fitted the
other five, wrote its predictions, and tested them on the three where its laws disagreed
most (q = 0.7, 0.8, 0.9).

**The control.** The same table with 0.1 times q added to every limit.

**How the pass marks were set.** On look streams, before registration: the exponential
world's question was put 100 times to an exact twin of that world that needs no grid
(`src/gridpaths/twin.py`), which showed how often this design gets an answer (95 in 100) and
how good its limits and errors are; and two geometric worlds were run once each on real
grids. Each bound and its rule is in `studies/instrument/study.py`.

**Cost.** 23.5 minutes at half of one core, 11,100 grids.

## What was found

| | Prediction | Bound | Measured | |
| --- | --- | --- | --- | --- |
| A1 | no world is given a wrong law | 0 | 0 | held |
| A2 | the limit is read in at least 7 of the 10 worlds | at least 7 | 10 | held |
| A3 | every limit is within 3.5 of its own errors of 2 | at most 3.5 | 1.09 | held |
| A4 | every limit is within 0.03 of 2 outright | at most 0.03 | 0.0092 | held |
| A5 | the limits average within 0.007 of 2 | 1.993 to 2.007 | 2.0024 | held |
| A6 | the fitted powers average within 0.075 of -2/3 | -0.742 to -0.592 | -0.633 | held |
| B1 | across the geometric family the loop finds "constant" | yes | yes | held |
| B2 | and no other law | none | none | held |
| B3 | the constant is within 0.007 of 2 | 1.993 to 2.007 | 2.0016 | held |
| C1 | with the trend planted, the loop does not find "constant" | not found | not found | held |
| C2 | the planted slope of 0.1 is read within 0.03 | 0.07 to 0.13 | 0.105 | held |

World by world (the miss is the limit's distance from 2 in its own stated errors):

| World | Limit | Miss | Power |
| --- | --- | --- | --- |
| exponential | 2.0008 ± 0.0070 | +0.11 | -0.647 ± 0.060 |
| geometric, q = 0.1 | 1.9922 ± 0.0071 | -1.09 | -0.739 ± 0.060 |
| geometric, q = 0.2 | 2.0086 ± 0.0088 | +0.97 | -0.574 ± 0.056 |
| geometric, q = 0.3 | 2.0019 ± 0.0072 | +0.26 | -0.640 ± 0.056 |
| geometric, q = 0.4 | 2.0032 ± 0.0078 | +0.41 | -0.621 ± 0.061 |
| geometric, q = 0.5 | 2.0092 ± 0.0091 | +1.01 | -0.544 ± 0.061 |
| geometric, q = 0.6 | 1.9971 ± 0.0062 | -0.47 | -0.721 ± 0.060 |
| geometric, q = 0.7 | 2.0061 ± 0.0083 | +0.74 | -0.583 ± 0.059 |
| geometric, q = 0.8 | 2.0001 ± 0.0063 | +0.02 | -0.664 ± 0.058 |
| geometric, q = 0.9 | 2.0049 ± 0.0075 | +0.65 | -0.597 ± 0.056 |

Nine of the ten worlds were answered in one round of held-out grids and one (q = 0.2) needed
a second.

## What it does and does not show

**It shows** that this design, in these worlds, gives limits whose stated errors can be
believed, that the family step neither invents a trend nor misses one of the size planted,
and that the simulator's geometric worlds read 2 as the theorem says they must. The last is a
check of the simulator as much as of the loop.

**Read from the run after the verdict, so not registered:**

- The loop did not call the planted trend constant, but it did not name it either. Its verdict
  on that table was "inconclusive": a straight line led, with an exponential, a power and a
  logarithm too close to rule out. Over nine points and a narrow range of the knob, smooth
  laws look alike. The later stages should expect the same: a trend can be seen long before
  its form can be named, and naming it will take a wider range or smaller errors.
- The limits lean a little high (average miss +0.26 errors, average limit 2.0024) and the
  powers a little shallow (-0.633 against -2/3, about 1.5 errors of that average). Both are
  inside their bounds and neither is evidence of a fault. They go together: a fit with a
  shallower power puts its limit higher.
- On the twin, a limit that came out low came with a small stated error, so the misses were
  not symmetric (`studies/instrument/look.py`). Ten worlds are too few to see that here.

**It does not show** how the instrument behaves in a world where the reading approaches its
limit in some other way than a power of the side near -2/3. No such world has a known answer
to test against. In an unsolved world the loop's own held-out test is the only guard: a rival
form that fits as well leaves the world without a limit.

**Checked another way:** the exponential world has a second implementation (the twin), and
the grid and the twin agree in distribution (tests/test_twin.py). `lab verify` made 30 of the
loop's records again and all 30 came out identical. **Not checked:** the geometric worlds have
no second implementation; nobody else has reviewed the code or the bounds.
