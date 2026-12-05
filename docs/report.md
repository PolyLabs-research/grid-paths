# What decides the limit of a best-path world? A report on the grid-paths project

Written 2026-12-01, at the end of stage 7, and brought up to date after each stage since
(last on 2026-12-05, after stage 17 and two independent reviews, of stages 11 to 14 and 15 to
16, whose corrections are listed in docs/review-2026-12-05.md and docs/review-2026-12-05-b.md).
This is one account of the whole project for a
reader who was not there. The stage write-ups in `docs/` hold the detail, and every number
here is in one of them, in a ledger or in a record. Where a statement is a registered result,
an exploratory reading, a proof or a guess, it says so.

## Summary

A grid is filled with independent random numbers, all of one kind, and a path crosses it from
corner to corner stepping right or up. Its best total grows in proportion to the grid's side.
After the numbers are levelled to average 0 and spread 1, the constant of proportion on a
square grid is the world's *limit* (in the field's words: the time constant of directed
last-passage percolation, standardised). It is known exactly for two kinds of number,
exponential and geometric, where it is 2, and for coins so weighted toward 1 that a best path
can avoid every 0; for every other kind it is unknown.

Over six days this project measured the limit in more than 130 worlds by simulation,
read with an instrument checked on the solved worlds, and tested its readings with 253
predictions written down before the data that tested them (one amendment of 12, below, was
registered part way through its run); 216 held, 26 failed and 11 could not be tested. What
it found:

1. **A rule for which side of 2 a world reads.** A kind of number whose hazard falls reads
   above 2, one whose hazard rises reads below 2, and a memoryless kind reads 2. Held in 53
   kinds from 16 families and in every direction of travel measured, including the cases
   chosen to break it. Not found in the literature. Its falling side is proved, given a
   published theorem, for gamma kinds of shape 0.15 to 1, Weibull kinds of 0.49 to 1 and
   Lomax kinds above 3.3.
2. **A formula for the limit near the solved world, with nothing fitted,** from what the
   exponential world's best path collects (a 2021 theorem). Eight fresh kinds landed within
   0.006 of it (the largest miss 0.0052). Near that world it reduces, to first order, to
   2 + (skewness − 2)/12 (found after the test, by an independent reviewer).
3. **The same argument away from the solved world**, through each world's own best path, and
   **in whole-number worlds**, through the set of all best paths, resting on an exact
   identity proved here. What the geometric world's set of best paths collects has a form
   with nothing fitted that fitted at every fresh value tried from q = 0.18 up, and breaks
   by q = 0.12, where zeros dominate.
4. **Why whole-number kinds seem to read low**: rounding a kind to whole numbers hardly
   moves its limit but does move its skewness, so measured against skewness it lands low.
5. **The shape**: off the square the limit moves steadily toward 2 as the grid thins, and
   kinds of one skewness approach 2 at one rate, a factor that goes as the square root of
   the grid's proportion times a rate set by the skewness s: (2 − s)/12 + 0.0144 (2 − s)²,
   from s = 0 (about 0.22; 0.24 for heavy tails) through 0 at s = 2 to negative beyond.
   Fitted on one family, it predicted another.
6. **One hypothesis for every direction.** For continuous kinds whose tails are like the
   gamma family's,
   limit = 2 − v(p)[(2 − s)/12 + b(p)(2 − s)²]. Here v(p) is the direction factor and b(p)
   a curvature read off the bell curve in the same direction. Nothing is fitted to the kind.
   It predicted six fresh worlds of skewness 0.25 to 1.25, from the square to 1 by 22.6,
   within 0.004. It is close (to about 0.003) and not shown exact. Above skewness 2.5 it runs
   low on the square, and near skewness 0 kinds with tails unlike gamma's sit off it (item 8).
7. **Whole-number kinds through their jittered partners.** A whole-number kind plus an
   independent uniform number rounds back down to itself; the formula at that partner's
   skewness predicted six fresh whole-number worlds within 0.0034.
8. **The edges.** Above skewness 2 one cubic term carries the limit off the square. On the
   square the tails still matter. At skewness 0 the first-order formula measures this for
   the light tails tested, not for power tails. Five of the thirteen predictions made about
   these edges failed: three in stage 13 and two in stage 14. Read after the verdicts
   (exploratory), the failures share one pattern on the square: at a given skewness, heavier
   far tails read higher. One measure of the upper far tail, registered in stage 15, got the
   direction right at both ends of the skewness range and the sizes for some kinds, not
   others (5 of 8). With kinds built as mirror images of each other, stage 16 found that at
   skewness 0 the effect sits mostly in the lower tail (8 of 8): a longer lower tail reads
   higher. A look (stage 17) finds the effect turning sign near skewness 0.6; away from 0 the
   tails on the square remain open.

None of the formulas is proved; each rests on a step that is named below. No specialist has
reviewed the work.

## 1. The problem

**The world.** A grid of R rows and C columns holds independent random numbers of one kind. A
path starts at one corner and ends at the opposite one, each step going right or up, and
collects the numbers of the cells it visits; every such path visits R + C − 1 cells. The
best total over all paths, G(R, C), is the quantity of interest.

**The reading and the limit.** Shifting or scaling every number shifts or scales every path's
total alike, so only the shape of the kind of number matters. The numbers are levelled to
average 0 and spread 1, and a grid's *reading* is its levelled best total divided by
√(R × C). As the grid grows with its proportion p = R / C fixed, the reading settles to a
*limit*. On a square grid this project calls it the kind's limit.

**What was known.**

- For exponential numbers the limit is 2 in every direction (Rost 1981), and the best total's
  fluctuations follow the Tracy–Widom law (Johansson 2000). The same holds for geometric
  numbers. These are the two solved kinds.
- For any kind with enough moments the limit tends to 2 as the grid thins to a strip
  (Martin 2004).
- Comparisons in convex order give inequalities (Greenberg, Schlunk and Whitt 1993; Martin
  2004), and simulations put a fair coin's limit between 1.60 and 1.70 (Greenberg, Schlunk
  and Whitt 1993). Glynn and Whitt (1991) conjectured that the limit depends on more than
  the first two moments.
- A coin heavily weighted toward 1 (p = 0.8, say) has a limit known exactly, 1 in these
  units: above a critical p a best path can avoid every 0, the "flat edge" (Rassoul-Agha
  2018).
- For any other kind, the limit is unknown. A search of the literature found no sweep of
  the limit across kinds of number for this model.
- Martin, Sly and Zhang (2021) proved what the exponential world's best path collects: its
  numbers have density (1/4 + x/2 + x²/8) e^(−x), in the diagonal direction, with a formula
  for every direction. They pose the same question for geometric numbers. Bates (2024)
  proved, for the sister problem of first-passage percolation, that a change to the kind of
  number changes the limit by the change averaged along the best path, where the derivative
  exists.

**The aim.** A law for how a kind's limit depends on its properties. Anything found by
simulation is a conjecture.

## 2. How the work was done

**The simulator.** `gridpaths.world` computes a grid's best total row by row. It is checked
against every path listed out on small grids, and against an exact second implementation of
the exponential world (`gridpaths.twin`), which draws the best total as the largest
eigenvalue of a Laguerre random matrix without any grid. Twenty kinds of number are
available, among them gamma, Weibull, Lomax, lognormal, Laplace, logistic, coins, Poisson and
negative binomial (`gridpaths.kinds`).

**Reading a limit.** A world's limit is read from the mean reading at twelve grid sides from
100 to 4,800, 100 or 200 grids at each. Two readings are kept:

- the research loop's (`lab ask`): it fits nine candidate laws of the side, chooses held-out
  sides, writes every law's predictions to a ledger before measuring them, and judges. A
  limit is read only where the loop finds the law that levels off as a power of the side;
  otherwise the world has no limit on the record;
- a sharper one (`gridpaths.limits.fixed_power_limit`): a weighted straight-line fit of the
  mean reading on side^(−2/3) and 1/side, the power being that of the solved worlds. Its
  error is about 0.002 against the loop's 0.007. It was checked on 300 draws of the twin and
  on fresh solved worlds before being used (stage `errors`). The power it assumes is checked
  another way, by how fast the readings' spread shrinks: in the 22 unsolved worlds of that
  check, −0.666 on average against the solved world's −0.661. Of the 38 square worlds now on
  record that are not memoryless, three sit off it: the p = 0.8 coin (−1.03, a flat-edge
  world, outside this behaviour), and beta (5, 2) and uniform numbers (−0.71, about three
  errors off).

**The protocol.** Each test is a registered study (`studies/NAME`): a first look on look
streams claims nothing and suggests predictions; the predictions, each a number and a bound
set by a stated rule, go into a ledger that is committed and pushed before the run; the run
uses fresh random streams, claimed in `data/ledger.jsonl`; and each prediction is judged
held, failed or not tested by the rule fixed beforehand. Nothing in a registered study is
changed after registration, with one exception that is recorded (stage 3), and one
amendment (`shape-turned`) was registered after 10 of its 33 worlds had run, which its
registration says. A miss by a hair is a failure. `lab verify` checks the chain of hashes, the order of entries, and remakes
records where it can.

**Money and machines.** None and one: every run went on one shared desktop machine, as one
process at half of one core. Registered runs took 4 to 86 minutes each. The repository
installs from GitHub alone: an anonymous clone in a fresh home installed with `uv`, passed
its tests, and made 45 records again exactly.

## 3. Results

### 3.1 The instrument (stage 0 and `errors`)

In all ten solved worlds (exponential, and geometric at nine values of q) the loop read the
limit, named the right law every time, and gave 2 within 1.1 of its own errors. Across the
geometric family it found "constant", 2.0016 ± 0.0026, and a trend of 0.1 per unit of q
planted in that table was seen and measured as 0.105 ± 0.010. **Registered, 11 of 11
held.** The loop's stated errors turned out about a fifth too wide; the sharper limit was
honest on the twin and on fresh solved worlds. **Registered, 8 of 8 held.** All limits after
this are quoted with the power fixed.

Off the square, solved worlds read 2 within 1.5 errors at every proportion tried, down to 1
by 128 and 1 by 181 (stages 3, 3b, 7).

### 3.2 One family through the solved world (stage 1)

Gamma numbers of shape 1 are exponential. In fourteen gamma worlds from shape 0.35 to 32 the
limit falls steadily as the shape grows: 2.083 at 0.35, 2.003 at 1, 1.801 at 32. The solved
world is one point on a smooth curve. The loop found a law for the family, a level
approached as a power of the shape: fitted to shapes up to 8, it predicted shapes 16 to 32
(two of three inside its band, jointly consistent, p = 0.24), and every other law on offer
was rejected there; refitted to all the shapes, 1.684 + 0.309 × shape^(−0.284). Its level
was registered as a prediction of the bell-curve world (the family's end) and
**failed**: the bell-curve world reads 1.740, above the law's 1.684 ± 0.024.

### 3.3 Which side of 2: the hazard rule (stages 2 and 2b)

The worlds that read exactly 2 share one thing: no memory. The *hazard* of a kind is the
chance that a number stops at a given size, given that it got that far; it is constant for
exponential and geometric numbers, falls for kinds with a fat upper tail and rises for kinds
with a thin one.

**The rule: a falling hazard reads above 2, a rising one below, a level one 2.** Registered on
nine kinds nothing had simulated, from five families: falling 2.048 to 2.077, rising 1.770 to
1.920, the memoryless control 1.998 (with the power fixed; the loop's own readings, which the
claims were judged on, were 2.059 to 2.079, 1.771 to 1.922 and 2.0021). **10 of 10 held.** It was then put where it could break:
sparse whole-number kinds, whose skewness is above 2 like the falling-hazard kinds' but whose
hazard rises. All four read below 2 (1.934 to 1.979). Two published values came out right on
the way: a fair coin reads 1.6394 ± 0.0009 (published 1.60 to 1.70) and a coin with p = 0.8
reads 1.0000 (known to be 1).

Over the project the rule has held in 53 kinds from 16 families (42 by stage 4, and since
then nine gamma worlds and two Poisson worlds), on the square and in every direction
measured, with no world on the wrong side. It says nothing about how far from 2.

### 3.4 How far from 2: skewness and tails (stage 2b)

For continuous kinds that lean right, skewness nearly decides the limit: four kinds placed in
advance on the gamma family's curve against skewness landed within 0.003 of it (**registered,
held**). At skewness 0 it does not: five kinds read in the order of their tails, uniform
1.7254, triangular 1.7359, bell curve 1.7404, logistic 1.7494, Laplace 1.7561 (**registered:
the order of the tails held, and Laplace above uniform by more than 0.02 held; that they
read as the bell curve does failed for two of the four kinds tested**). Whole-number kinds read below the curve, the
sparse ones by up to 0.12 (exploratory; section 3.8).

### 3.5 Why, near the solved world: a first-order formula (stage 4)

**The argument.** Change every number a little. The best path stays the best to first order,
so the best total changes by the change along it, and the limit by twice the average change
over the best path's numbers. Write any kind's numbers as Q(E), with E an exponential number
(E is the number's cumulative hazard), and level Q. Near the exponential kind, then, a kind's
limit depends only on which numbers the exponential world's best path collects, and that is
the 2021 theorem. Putting the two together:

    limit  =  2 + E[E² X] / 4 − E[E X]  =  2 + ½ E[X''(G)],   G ~ Gamma(3),

to first order, where X = Q levelled. Nothing in it is fitted, and no grid is needed to work
it out (`gridpaths.firstorder.score`). Three consequences:

- **The hazard rule, near 2.** A falling hazard is an upward-curving Q, so the formula is
  above 2 exactly when the rule says.
- **Skewness, near 2.** For a small change to the exponential kind the formula is
  2 + (skewness − 2)/12. This gives the slope of the skewness curve where it crosses 2: one
  twelfth. Two fresh gamma worlds either side of it give 0.083 ± 0.005 (exploratory).
- **Every direction.** On a grid of proportion p a kind's distance from 2 is its distance on
  the square times v(p) = 4√p / (1 + √p)².

**The test** (**registered, 21 of 22 held**). Eight kinds near the exponential one, never
simulated, among them two whose hazard rises and falls by turns, where the hazard rule says
nothing: all within the registered 0.006 of the formula (the largest miss 0.0052; their
distances from 2 are 0.013 to 0.035), the two rippled kinds placed correctly on either side
of 2 (30 errors below and 21 above). Four oblong worlds within 0.006 of the formula times
v(p) (the largest miss 0.0032). The best path's numbers in the
exponential world matched the theorem on fresh grids up to side 4,000 (average 2.0002 ±
0.0010); the one failure was the highest of eleven levels at 1 by 16, 3.8 errors off against
a bound of 3.5.

**A bound for every kind.** A world's best total is at least its total along the exponential
world's best path, coupled through E. So every kind's limit is at least 2 E_ν[X], with ν the
theorem's law. No limit on record lies under it by more than a third of an error. For kinds
bounded below this is proved,
given the theorem. The bound is above 2 for gamma kinds of shape 0.146 to 1, Weibull kinds of
0.485 to 1 and Lomax kinds above 3.33, so for them "reads above 2" is proved; the bound can
never prove "below 2". The argument and the bound were derived a second time by an
independent reviewer given only the theorem, with the same numbers.

**Not proved:** that the limit has a derivative at the exponential kind, which needs every
nearly-best path to collect the same numbers as the best one.

### 3.6 Away from the solved world (stage 4b)

Along the gamma family the same argument, with each world's own best path in place of the
exponential world's, predicts the slope of the limit against the shape:

    slope per unit of log shape  =  2k × average over the world's best path of dX_k(E)/dk.

The path's numbers are measured on grids; nothing is fitted and no limit goes in. At three
fresh shapes the predicted slopes were −0.0801, −0.0677 and −0.0359; the slopes measured
from fresh limits either side were −0.0827, −0.0686 and −0.0408 (0.7, 0.3 and 2.0 errors).
The same prediction made with the exponential world's path numbers missed by 9.3, 8.1 and
4.4 errors. **Registered, 9 of 9 held.** Read after the verdict: what the best path collects
changes from world to world, leaning on the largest numbers less as the shape grows.

### 3.7 Whole-number worlds: ties (stages 5 and 5b)

**One best path is not enough.** In a whole-number world many paths tie for the best total.
Raise a few numbers by one, and the best total gains one for each raised cell that lies on
*some* best path. Lower a few, and it loses one only for each that *every* best path uses.
One chosen best path sees neither: the leftmost one gave rates wrong by an order of
magnitude.

**An exact identity** (proved; `gridpaths.ties`). Raise by one a cell of number j that lies on
some best path: the best total rises by one, and every best path of the new grid passes
through it. Lowering it again undoes this. So, on average and at any size, for any
whole-number kind,

    (cells of number j + 1 on every best path)  =  P(j + 1) / P(j)  ×  (cells of number j on
                                                                       some best path).

The tests check it exactly over every 2-by-3 grid of three values. It makes the two one-sided
rates equal, so the argument gives one slope. For Poisson numbers moved along their mean the
slope is set by a single count: the cells per diagonal that lie on some best path (about
1.43 at mean 1, 1.30 at 2, 1.23 at 4).

**The test** (**registered, 12 of 12 held**). Poisson numbers of mean 1 and 4 along the mean:
predicted −0.0428 and −0.0080, measured on grids shared between neighbouring kinds −0.0503
and −0.0085 (1.1 and 0.1 errors). Geometric numbers of q = 0.7 moved toward the negative
binomial kinds: −0.0790 against −0.0810 (0.4). The geometric family itself at q = 0.3,
whose slope is exactly 0: −0.029 ± 0.022 (1.3; a loose check). The leftmost best path missed
by 54 to 291 errors.

**What the geometric world's best path collects** (stage 5b). The share of each number j on
the leftmost best path is close to

    P(j) × (a + b j + (j ln q)² / 8),     P(j) = (1 − q) q^j,

with a and b fixed by the total, 1, and the path's known average, q/(1 − q) + √q/(1 − q).
Nothing is fitted; the j² term is the theorem's x²/8 at x = j ln(1/q). **Registered: it
fitted at q = 0.3, 0.58 and 0.72 and failed at 0.42** (chi-square per class 2.28 against a
bound of 2). After the verdict the misses lean one way, with more zeros and fewer ones than
the form says at 8 of 9 values of q, by 0.2% to 2%. It is good to about 1% and not exact.
The exponential theorem simply rounded down fails where the two differ (q = 0.42 and below;
the registered control held at 0.3 and 0.42) and fits as well as the form from q = 0.58 up.
The j² coefficient of the share on *some* best path was within three errors of (ln q)²/8 at
all four fresh values (0.3, 1.1, 0.3 and 2.3 errors).

**What the set of all best paths collects** (stage 5c). Here there is a form that held at
every fresh value tried. The cells of number j on some best path, per diagonal, are

    P(j) × (A + B j + C j²),    B = θ/2 + θ²/4,   C = θ²/8,   θ = ln(1/q),

with B and C the j and j² terms of the exponential theorem's ratio 1/4 + x/2 + x²/8 read at
the top of each class, x = θ(j + 1), and A fixed by stage 5's exact constraint. Nothing is
fitted. **Registered, 14 of 14 held**: at q = 0.27, 0.45, 0.62 and 0.86 it fitted every class
(chi-square per class 1.72, 1.70, 0.53, 1.07), and the union's size per diagonal, which it
gives in closed form, was within 0.1 to 1.9 errors; the theorem with its own constant failed
where the two differ (the control). Its constant correction is θ²/48 to leading order, and
by the exact identity the cells every best path uses follow the theorem at the bottom of each
class (algebra, stage 5d).

**The coarse end** (stage 5d). Both forms break below about q = 0.18: at q = 0.12 the union
form misses (chi-square per class 5.46; **registered as a predicted failure, held**), at 0.18
it still fits (**the predicted failure did not happen**). Where they miss, the union holds
fewer zeros than its form (held at both) and the leftmost path more (held at 0.12, failed at
0.18).

### 3.8 Whole-number kinds against the skewness curve (stage 6)

Rounding a continuous kind X down to whole numbers, W = floor(X / s), and measuring both on
the same grids:

- **The limit hardly moves**: for the four fresh kinds by at most 0.04 at scales up to 1.5
  times the spread (**registered, 4 of 4 held**; in the look, uniform numbers, bounded on both
  sides, moved 0.059), and not at all for exponential numbers, whose roundings are geometric
  (**registered, held**).
- **The skewness does move**, in ways that depend on the kind: the exponential's rises from 2
  to 2.59 at 1.5 spreads, the bell curve's stays 0.
- **So every rounded kind lands below the skewness curve**, further than the kind itself
  stood, by about 0.012 to 0.027 at one spread, growing about as the square of the scale
  (**registered, 4 of 4 fresh kinds, by 6.9 to 9.1 errors**).
- **What the limit does move goes down for rising hazards** (**registered, 2 of 2 held**);
  **that it goes up for falling hazards failed** (0 of 2).

So "whole-number kinds read below continuous kinds of the same skewness" is, for rounded
kinds, mostly about the ruler: skewness is not the right measure to compare a lattice with a
continuum.

### 3.9 The shape: other directions and thin grids (stages 3, 3b and 7)

In the bell-curve, uniform and gamma (shape 0.354) worlds the limit moves steadily toward 2
as the grid thins and never crosses it: the hazard rule holds in every direction measured
(**registered, held**). Down to 1 by 181 the bell-curve and uniform worlds keep rising (1.943
and 1.938) and read the same as each other within 1.3 errors; Laplace numbers join them by
1 by 16; a fair coin does not (**registered, held and failed respectively**).

**How the limit leaves 2.** Divided by the direction factor v(p), the bell-curve and uniform
worlds' distance from 2 settles on one constant on thin grids, 0.2216 ± 0.0018
(exploratory, stage 3b). Registered on three fresh kinds of no skew (stage 7): logistic and
triangular numbers gave 0.221 to 0.230 at 1 by 64 and 1 by 128, Laplace 0.229 at 1 by 64
(**held**) and 0.258 at 1 by 128 (**failed**, 4.2 errors), so the three did not read the same
at 1 by 128 (**failed**, 3.1 errors); pooled, 0.2297 ± 0.0024 (held, 2.7 errors).

**Heavy tails** (stage 8). Laplace's failure at 1 by 128 was neither the fit straining (it
does not move when the smallest grids are dropped) nor a lag growing as the grid thins, and
on fresh grids the same world gave 0.235. What is left is a small real excess for heavy
tails: on fresh grids laplace's values pool to 0.239 ± 0.005 and Student's t (5) to
0.237 ± 0.005, 3.5 and 3.0 errors above 0.2216, and 2.7 combined errors above the bell curve
on the same grids, which sits on 0.2216 (**registered, 5 of 5 held**). So on thin grids the
limit leaves 2 nearly as the square root of the proportion, at about 0.222 times the
direction factor for light tails and about 0.238 for heavy ones.

**Skewed kinds** (stage 9). Kinds of one skewness meet on thin grids too. At skewness 1
(look) gamma, Weibull and lognormal numbers read 0.084 to 0.114; at skewness 0.5, on fresh
grids, the same three read 0.166, 0.166, 0.168 at 1 by 64 and agree within 1.5 errors at 1 by
128, and Poisson numbers of that skewness join them (**registered, 4 of 4 held**). The thin
value sits below the square's (0.164 against 0.1765 at skewness 0.5, 4.6 errors), by less as
the skewness rises toward 2, where it does not move at all. A straight-line guess,
(2 − skewness)/9, which fits skewness 0, 0.5 and 2, fails at 1 and 3.36.

**The rate's shape** (stage 10). Mapped along the gamma family from skewness 0.25 to 3 and
held to the first-order slope 1/12 at skewness 2, one constant describes it:
c(s) = (2 − s)/12 + 0.01441 (2 − s)². Fixed, it predicted Weibull numbers at skewness 0.4,
1.25, 2.25 and 2.75 within 1.7 raw errors each, and the line alone missed at 0.4 (**registered,
5 of 5 held**). A single-power form in a symmetric variable, fitted all
the way from the square, puts the strip level above 2 and is wrong (**registered, failed**).

### 3.10 One hypothesis for every direction (stage 11)

Asked to propose a hypothesis rather than explain the forms that fit (D12), I put forward
this: for a continuous kind of skewness s between 0 and 2, in any direction p,

    limit  =  2 − v(p) [ (2 − s)/12  +  b(p) (2 − s)² ].

The straight term is stage 4's first-order theory, exact at s = 2. The curvature b(p) depends
on the direction alone and is read off the bell curve's limit at the same proportion. It is
0.0233 on the square, 0.0173 at 1 by 16, and about 1/72 on thin grids. There the formula
becomes (2 − s)(8 − s)/72, which is stage 10's form. On the record before the run it
placed 33 in-scope worlds at a chi-square of 1.82 per world, with nothing fitted to them
(exploratory). Its largest miss was gamma of shape 13.4 at +4.0 errors. *Corrected
2026-12-05:* the look had reported 37 worlds within 2.6 errors at 1.53 per world, from code
never committed and apparently missing the six square gamma worlds of stage 4b. Registered on six
worlds never measured, it held 8 of 8. Each world landed within 0.004 of the formula:

- lognormal and a bounded beta on the square;
- Weibull at 1 by 8;
- lognormal at 1 by 5.66;
- gamma at 1 by 16;
- half-normal at 1 by 22.6.

On the widened errors registered for the test, that is 0.4 to 2.0 errors. The first-order
line alone missed by 14.8 errors, and the square's curvature at 1 by 16 missed by 4.5, so
the curvature does depend on the direction (**registered, held**). On raw errors the six
give a chi-square of 2.3 per world, so the formula is close, to about 0.003, and not shown
exact. After the verdict (**exploratory**), 22 of the 25 continuous worlds on record above
skewness 2 sit above the formula. Above 2.5 all 16 do, by up to 0.014 on the square and less
on thin grids, while between 2 and 2.4 they straddle it. So the stated scope is a real edge.
*Corrected 2026-12-05:* this first said "every" world above 2. Stage 13 later showed the
scope is also narrower near skewness 0, for kinds whose tails are unlike gamma's.

### 3.11 Whole-number kinds through their jittered partners (stage 12)

Every whole-number kind W is the rounding down of W + U, U uniform on (0, 1) and independent
of W. Stage 6 found rounding hardly moves the limit, so W should read as W + U. Its skewness is
k3 / (variance + 1/12)^(3/2), since U adds 1/12 to the variance and nothing to the third
cumulant. On the record (exploratory), the partner placed the twelve whole-number worlds of
spread 0.78 or more within 2.5 errors, and stage 6's rounded Weibull worlds within 1.5. It
failed for coarser kinds (spread 0.56 or less): the right-skewed ones read above it and the
coins far below. Registered for spreads of
at least 0.65 (a scope set after looking), it held 8 of 8. Six fresh Poisson and negative
binomial worlds, from the square to 1 by 16, landed within 0.0034 of their partners. Their own
skewness missed Poisson 0.7 and 0.5 by 0.021 and 0.028 (the controls, **held**). On raw errors
the six scatter 3.4 per world, so it is close, not exact. This is the account of stage 2b's
"whole-number kinds read low": their own skewness is the wrong ruler.

### 3.12 The tails at skewness 0, and above skewness 2 (stages 13 and 14)

**At skewness 0 on the square** the four kinds on record sat off the bell curve by 0.235 ±
0.015 times their first-order score's excess over the bell curve's (exploratory; kurtosis in
its place failed). Registered on fresh kinds, the rule placed beta (2, 2) on it to four
decimals and the generalized normal of shape 4 within 0.0008 (**held**). Student's t (6),
whose tails thin as a power, read 0.0062 above it (**failed**, 3.6 errors). I had also proposed
that the term fades fast as the skewness grows. That **failed**: at skewness 0.22 the
asymmetric Laplace kept 0.87 of the term and beta (1, 1.3) 0.51, against a bound of 0.5. Read
after the verdict, the term fades gradually, being near 0 by skewness 1.

**Above skewness 2** one cubic term was added, keeping the curve through the bell curve at
s = 0. That gives limit = 2 − v(p)[(2 − s)/12 + b(p)(2 − s)² + e(2 − s)³] with
b(p) = ((2 − L_bell(p))/v(p) − 1/6 − 8e)/4, so its net shift from the parabola is
v(p)·e·s(2 − s)². With e = 0.00191 fitted once on 64 worlds, it took the record's
chi-square from 383 to 84 (exploratory). *Corrected 2026-12-05:* this first gave the term
as "e (2 − s)³ times the direction factor", leaving out the change to b(p). Registered on six fresh worlds, it held for all four off the square (1 by 2 to
1 by 16) and failed for both on the square. There Weibull 0.75 read 0.0073 above it and the
mixed exponential (0.2, 3) 0.0107 above (**failed**, 3.9 and 4.7 errors). The parabola misses the
latter by far more (the control, **held**).

Read after the verdicts, the failures on the square share one thing. At a given skewness,
kinds whose far tail is heavier than the gamma kind's read higher, at skewness 0 and above 2
alike. The first-order score measures that at skewness 0 for light tails and goes the wrong way
above 2. On thin grids heavy tails go the other way (stage 8).

### 3.13 One measure of the far tail (stage 15)

On the record (exploratory), no measure of the tails fitted the 29 non-gamma square worlds
with one constant. The middle (skewness 0.3 to 2.4) read on the cubic whatever its tails, while
the ends moved. With the term made to vanish at one middle skewness, the expected largest of
1,024 levelled numbers fitted best:

    cubic + 0.0053 (s − 1.33)² × (its excess over the gamma kind's).

That gave a chi-square of 47.5 against 837, chosen after looking among about forty variants.
Registered on six fresh square worlds it held 5 of 8:
- it placed the generalized normal of shape 8 and Weibull 0.7 within 1 raw error;
- it placed beta (1, 2) and the lognormal 0.75 within its bound;
- Student's t (5) read 0.0082 above it (**failed**);
- the asymmetric Laplace at skewness 1.28 read 0.0045 below the cubic, where the form says
  the tails do not matter (**failed**);
- the lognormal's control, that the cubic alone misses it, **failed** (1.6 errors): it kept
  a third of the term.

On raw errors the six scatter at 11.2 per world. After the verdict (exploratory): the measure
undercounts power tails and overcounts lognormal ones. The asymmetric Laplace, the first
middle kind on record with a long lower tail, suggests the lower tail pulls the limit down.

### 3.14 Which tail, and where the sign turns (stage 16)

The kinds on record cannot say which tail moves the limit. For a symmetric kind both tails
reach equally far. A two-piece kind can: a fair coin picks an upper half-kind or a lower one,
and at skewness 0 a kind and its mirror image (halves swapped) share spread, skewness and
kurtosis. In
three mirrored pairs at skewness 0 on the square (exploratory), the limit followed the lower
tail. "Only the upper tail" left a chi-square of 446 over the six, "only the lower" 21.6. Over
all fifteen worlds of skewness 0 on the square the best description was

    L_bell + 0.0010 × (upper reach) + 0.0064 × (lower reach),

with reaches of the largest and smallest of 4,096 numbers against the bell curve's. Registered
on six fresh two-piece kinds built from a power-tailed and a light half-kind, it held 8 of 8.
All six landed within 0.0056, and the upper-tail-only rival missed the mirrored pair by 12 and
8 errors (the controls, **held**). The raw scatter was 4.0 per world. The largest misses, about
0.005, were the mirrored pair with a power tail. The two shares are 0.0010 ± 0.0003 and
0.0064 ± 0.0003.

A longer lower tail reads higher: with the spread held at 1, rare low numbers a best path can
step round take up spread the rest would otherwise have (a reading). At skewness 1.3, three
kinds with one upper half read lower the longer their lower tail (exploratory). But their
upper reach grows with the lower one, so that look cannot say which tail it is.

Between the square and thin grids (exploratory), heavy tails' effect is positive to 1 by 4 and
negative by 1 by 64, consistent with 0 in between. The uniform, the only light-tailed kind
measured in between, fades to nothing by 1 by 16 without turning.

### 3.15 The tails' effect across skewness (stage 17)

A look with fifteen more two-piece kinds put the same three lower halves under one exponential
upper half, at skewness 0.3, 0.6, 1.0, 2.0 and 2.5. The share per unit of lower reach, with the
upper part removed at its skewness-0 share, falls steadily: +0.0066 at 0, +0.0037 at 0.3, about
0 at 0.6, and about −0.003 from 1.0 to 2.5. At skewness 2, kinds with long lower tails read up
to 0.004 below 2. Within each skewness the upper reach moves with the lower, so the two tails
are not told apart away from 0 (**exploratory**).

## 4. What failed, and what was learned from it

The twenty-six registered failures, by study:

| Study | Failed | What it taught |
| --- | --- | --- |
| `bell-curve` (1) | The gamma family's law reaches the bell curve | A law that fits a family need not be its form at the end |
| `rivals` (2) | Uniform and Laplace numbers read as the bell curve does | Tails matter beyond skewness |
| `shape-turned` (2) | The amended fit places the strip level, for the bell-curve and gamma worlds | The grids were not thin enough |
| `strip` (5) | A fair coin meets uniform numbers at 1 by 16 and 1 by 32; a single-power form reaches 2 at the strip, in two worlds; poisson and gamma agree at 1 by 16 | Lattices stay apart longer; the form is wrong near the strip; the last did not repeat in stage 7 (held at 1.2 errors) |
| `collected` (1) | The best path's far tail at 1 by 16 matches the theorem | Large numbers arrive slowly on finite grids (a reading, not shown) |
| `geometric-form` (1) | The form fits at q = 0.42 | The form is close, not exact |
| `rounding` (2) | Rounding raises two falling-hazard kinds | Only the rising side moves measurably |
| `thin` (2) | Laplace at 1 by 128 shares the constant; the three kinds read the same there | A small real excess for heavy tails, plus chance (stage 8) |
| `geometric-small` (2) | At q = 0.18 the union form fails, and the leftmost path's zeros lean above its form | The forms hold lower than the look suggested; the breakdown is between 0.18 and 0.12 |
| `tails` (3) | Student's t (6) on the tail rule; the tail term fades to under half by skewness 0.22, for two kinds | The first-order score undercounts power tails; the term fades gradually, and the look's fast fade came from kinds with small excesses |
| `above-two` (2) | The cubic on the square for Weibull 0.75 and the mixed exponential (0.2, 3) | On the square heavier far tails read higher, above skewness 2 too; skewness alone does not settle it there |
| `tail-measure` (3) | The far-tail measure for Student's t (5) and the asymmetric Laplace 0.7; the lognormal's control | One upper-tail measure does not carry power and lognormal tails together; a long lower tail may matter in the middle |

Not a failure in the count, but my mistake: `studies/shape` registered a fit of the thin-strip
level that ignored that a grid on its side is the same world. Its six claims about the level
could not fail, and were recorded as not tested; the amendment above was registered while
the run was going, and the one change ever made to a registered study (a guard against a
crash) is recorded with it.

Some of my own expectations were wrong, and the record says so where each was made: that the
loop's errors were half again too wide (a fifth); a first guess at the best path's mixture
on oblong grids (the published one is right); running a test I had listed as the owner's to
decide (D2); that the second property would be another statistic rather than an argument
(D5); that (b) of D6 would need a form for the geometric world before anything else (it
needed the ties); the hope that the geometric form would be exact (D7); which stage 5b
claim was most likely to fail; and, in stage 13, my reading that the tail term fades fast
(the look had nothing between skewness 0 and 0.17, and I read too much into kinds whose term
was small).

## 5. What is new, what is known, what is proved

**Known before this project.** Reproduced here as checks: the solved limits, on the square
and off it; the fair coin's range and the p = 0.8 coin's exact limit; the exponential world's
best-path numbers (found here from the grids before the literature search reported the
theorem). Consistent with, but not sharply confirmed here: that every kind reads 2 on a thin
strip (the grids were not thin enough to place the level to better than a few hundredths).
Carried over from the sister problem, not reproduced: the first-order argument.

**Not found in the literature.** Two searches were made (an agent's; the two key statements
were then fetched and checked, the proofs not read). The first looked for the hazard rule and
for sweeps of the limit across kinds, and found neither. The second looked for the
first-order formula for this model, the direction factor and the bound, and found none of
them, while finding the theorem and the sister problem's argument they rest on. The later
results (the skewness form, the identity between some and every best path, the tie-aware
slope, the geometric forms, the rounding and thin-grid results) came after both searches and
have not been searched for; Martin, Sly and Zhang pose the geometric question as open.

**Proved here or from published theorems**: the bound for kinds bounded below (given Martin,
Sly and Zhang's convergence, which is stated for bounded functions and extends to these by
approximation from below), and so the falling side of the hazard rule for the families
named; the identity (elementary, one paragraph). **Conjectured, with registered support**:
the hazard rule in general, the first-order formula, the tie-aware slope, the geometric
near-forms (the leftmost path's close, the union's held at every fresh value), the thin-grid
rate and its small dependence on the tails, stage 11's parabola for every direction, the
jittered partner for whole-number kinds, the tail rule at skewness 0 for light tails, the
cubic above skewness 2 off the square, and the lower-tail rule at skewness 0 on the square.

## 6. Limitations

- **Simulation and extrapolation.** Every limit is extrapolated from grids of side at most
  4,800 with an assumed power. It is checked on solved worlds and against the spread of the
  readings, but a change in the approach beyond the sides used would not be seen. At the
  thinnest proportions the smallest grids are a few rows tall.
- **Precision.** Limits are good to about 0.001 to 0.003. Differences smaller than that are
  invisible, and several claims sit within one or two errors of their bounds.
- **Counts that move.** "53 kinds" counts kinds with a rising or falling hazard measured on
  the square to date; the families are those of docs/STATUS.md.
- **Unproved steps.** The formula needs the limit to have a derivative at the exponential
  kind; the tie-aware slope needs rare raised cells to act independently; the bound needs an
  extra step for kinds unbounded below.
- **Choices made after looking.** Each registration says what it had seen. The near-form for
  the geometric path, for instance, was chosen after its coefficients were seen.
- **One reviewer.** An independent agent derived the stage 4 argument a second time. No
  specialist has looked at any of it.

## 7. Open questions

- Is the hazard rule true for every kind? A proof of its rising side would need a different
  argument from the bound's.
- Why does the first-order formula stay good far from the exponential kind for continuous
  right-leaning kinds, and what is its second-order term? The eight fresh kinds lean slightly
  below it.
- Why does what the geometric world's set of best paths collects follow the exponential
  theorem read at the top of each class (stage 5c; a reading in stage 5d), and what replaces
  it below q = 0.18?
- Why does the curvature of stage 11's parabola depend on the direction as the bell curve's
  limit does?
- What sets how much the tails move the limit on the square at a given skewness? The first-order
  score, the kurtosis and the expected largest of n each fail somewhere (stages 13 to 15);
  At skewness 0 it is mostly the lower tail (stage 16); why does a longer lower tail read
  lower by skewness 1.3? Does the turn between the square and thin grids have a form?
- Why is the thin-grid rate's curvature 0.0144 (stage 10), and why does it depend a little
  on the tails?
- What is the natural continuous partner of a whole-number kind such as the Poisson, so that
  its limit can be predicted and not only placed?

## 8. Reproducing it

```
git clone https://github.com/PolyLabs-research/grid-paths
cd grid-paths
uv sync
uv run pytest -q           # 141 tests
uv run lab verify          # every ledger, with records made again
```

Each study runs with `python studies/NAME/study.py run`; its streams are in
`data/ledger.jsonl`, so a run made again gives the same numbers. Run anything long as a
single process.

## Appendix A: the registered studies

| Study | Stage | Question | Predictions | Held | Failed | Not tested | Registered |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `instrument` | 0 | Does the instrument read the solved worlds right? | 11 | 11 | 0 | 0 | 88b4922 |
| `bell-curve` | 1 | Is the gamma law's level the bell curve's limit? | 2 | 1 | 1 | 0 | 29346e6 |
| `hazard` | 2 | Does the hazard decide the side of 2? | 10 | 10 | 0 | 0 | fc74ce1 |
| `errors` | — | Are the errors honest; is the sharper limit? | 8 | 8 | 0 | 0 | 447a957 |
| `rivals` | 2b | The hazard rule's hardest cases; skewness; tails | 18 | 16 | 2 | 0 | 9595f00 |
| `shape` | 3 | The shape of three worlds to 1 by 32 | 13 | 7 | 0 | 6 | 0ff0e32 |
| `shape-turned` | 3 | The same in a symmetric form (amendment) | 12 | 5 | 2 | 5 | d51b624 |
| `strip` | 3b | Thinner grids; do kinds meet? | 17 | 12 | 5 | 0 | 7d29ffc |
| `collected` | 4 | The best path's numbers; the first-order formula | 22 | 21 | 1 | 0 | 4b67a7d |
| `slope` | 4b | The argument away from the solved world | 9 | 9 | 0 | 0 | 977e748 |
| `geometric` | 5 | Whole-number worlds: the tie-aware slope | 12 | 12 | 0 | 0 | a51734b |
| `geometric-form` | 5b | A form for the geometric world's best path | 14 | 13 | 1 | 0 | e9be318 |
| `rounding` | 6 | What rounding to whole numbers does | 13 | 11 | 2 | 0 | 56de59c |
| `thin` | 7 | One thin-grid rate for kinds of no skew? | 11 | 9 | 2 | 0 | b2d5e9b |
| `union-form` | 5c | A form for the geometric world's set of best paths | 14 | 14 | 0 | 0 | 0d7bb96 |
| `thin-tails` | 8 | Do heavy tails leave 2 more slowly on thin grids? | 5 | 5 | 0 | 0 | b151236 |
| `thin-skew` | 9 | Do kinds of one skewness meet on thin grids? | 4 | 4 | 0 | 0 | c060529 |
| `geometric-small` | 5d | Which way the geometric forms miss below q = 0.27 | 8 | 6 | 2 | 0 | 202e44b |
| `thin-rate` | 10 | The thin-grid rate as a function of skewness | 5 | 5 | 0 | 0 | 1ff58e8 |
| `parabola` | 11 | A hypothesis: one parabola in the skewness, in every direction | 8 | 8 | 0 | 0 | a11dfbe |
| `whole` | 12 | Whole-number kinds read as their jittered partners | 8 | 8 | 0 | 0 | eb22702 |
| `tails` | 13 | The tails at skewness 0 on the square, and their fade | 6 | 3 | 3 | 0 | 7afb3df |
| `above-two` | 14 | One cubic term above skewness 2 | 7 | 5 | 2 | 0 | 7afb3df |
| `tail-measure` | 15 | One measure of the far tail for the square | 8 | 5 | 3 | 0 | cf39015 |
| `lower-tail` | 16 | At skewness 0 on the square, the lower tail | 8 | 8 | 0 | 0 | 53b6750 |
| **All** | | | **253** | **216** | **26** | **11** | |

Besides these, the research loop's own questions (`lab/`): the fifteen gamma worlds and the
family's law (stage 1), and two questions against skewness (inconclusive).

## Appendix B: words used

- **Levelled**: shifted to average 0 and scaled to spread 1.
- **Reading, limit**: the levelled best total over √(area); its value as the grid grows.
- **Hazard**: the chance a number stops at a size given that it got there; *cumulative
  hazard* E: the number a fraction exp(−E) of the kind exceeds is at E.
- **Skewness**: how far a kind leans to one side (0 for symmetric kinds, 2 for exponential).
- **Direction factor** v(p) = 4√p / (1 + √p)², for a grid of rows over columns p.
- **Some / every best path**: the cells that lie on at least one best path / on all of them.
- **Registered**: predicted, with a pass mark, before the data that tests it existed (one
  amendment, `shape-turned`, was registered when 10 of its 33 worlds had run, and says so).

## References

- Bates, E. (2024). Empirical measures, geodesic lengths, and a variational formula in
  first-passage percolation. Mem. Amer. Math. Soc. arXiv:2006.12580.
- Georgiou, N., Rassoul-Agha, F., Seppäläinen, T. (2017). Geodesics and the competition
  interface for the corner growth model. arXiv:1510.00859.
- Glynn, P. W., Whitt, W. (1991). Departures from many queues in series. Ann. Appl. Probab.
- Greenberg, A. G., Schlunk, O., Whitt, W. (1993). Using distributed-event parallel
  simulation to study departures from many queues in series. Probab. Eng. Inform. Sci.
- Johansson, K. (2000). Shape fluctuations and random matrices. Comm. Math. Phys.
- Martin, J. B. (2004). Limiting shape for directed percolation models. Ann. Probab.
  arXiv:math/0301055.
- Martin, J. B., Sly, A., Zhang, L. (preprint 2021; J. Eur. Math. Soc. 2025). Convergence of
  the environment seen from geodesics in exponential last-passage percolation.
  arXiv:2106.05242.
- Rassoul-Agha, F. (2018). arXiv:1804.05715 (the flat edge, for the p = 0.8 coin).
- Rost, H. (1981). Non-equilibrium behaviour of a many particle process: density profile and
  local equilibria. Z. Wahrsch. Verw. Gebiete.
