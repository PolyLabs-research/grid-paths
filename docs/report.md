# What decides the limit of a best-path world? A report on the grid-paths project

Written 2026-12-01, at the end of stage 7. This is one account of the whole project for a
reader who was not there. The stage write-ups in `docs/` hold the detail, and every number
here is in one of them, in a ledger or in a record. Where a statement is a registered result,
an exploratory reading, a proof or a guess, it says so.

## Summary

A grid is filled with independent random numbers, all of one kind, and a path crosses it from
corner to corner stepping right or up. Its best total grows in proportion to the grid's side.
After the numbers are levelled to average 0 and spread 1, the constant of proportion on a
square grid is the world's *limit* (in the field's words: the time constant of directed
last-passage percolation, standardised). It is known exactly for two kinds of number,
exponential and geometric, where it is 2, and for no other.

Over three days this project measured the limit in more than 130 worlds by simulation,
read with an instrument checked on the solved worlds, and tested its readings with 172
predictions written down before the data that tested them; 145 held, 16 failed and 11 could
not be tested. What it found:

1. **A rule for which side of 2 a world reads.** A kind of number whose hazard falls reads
   above 2, one whose hazard rises reads below 2, and a memoryless kind reads 2. Held in 42
   kinds from 16 families and in every direction of travel measured, including the cases
   chosen to break it. Not found in the literature. Its falling side is proved for large
   families of kinds, given a published theorem.
2. **A formula for the limit near the solved world, with nothing fitted,** from what the
   exponential world's best path collects (a 2021 theorem). Near that world it is
   2 + (skewness − 2)/12. Eight fresh kinds landed within 0.006 of it (the largest miss
   0.0052).
3. **The same argument away from the solved world**, through each world's own best path, and
   **in whole-number worlds**, through the set of all best paths, resting on an exact
   identity proved here.
4. **Why whole-number kinds seem to read low**: rounding a kind to whole numbers hardly
   moves its limit but does move its skewness, so measured against skewness it lands low.
5. **The shape**: off the square the limit moves steadily toward 2 as the grid thins, and
   continuous kinds of no skew approach 2 at nearly one rate, about 0.22 times a factor that
   goes as the square root of the grid's proportion.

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
  on fresh solved worlds before being used (stage `errors`), and the spread of the readings
  confirms the assumed power in every unsolved world measured (−0.666 on average).

**The protocol.** Each test is a registered study (`studies/NAME`): a first look on look
streams claims nothing and suggests predictions; the predictions, each a number and a bound
set by a stated rule, go into a ledger that is committed and pushed before the run; the run
uses fresh random streams, claimed in `data/ledger.jsonl`; and each prediction is judged
held, failed or not tested by the rule fixed beforehand. Nothing in a registered study is
changed after registration, with one exception that is recorded (stage 3). A miss by a hair
is a failure. `lab verify` checks the chain of hashes, the order of entries, and remakes
records where it can.

**Money and machines.** None and one: every run went on one shared desktop machine, as one
process at half of one core. Registered runs took 4 to 86 minutes each. The repository
installs from GitHub on any machine with `uv`, and an anonymous clean install reproduces 45
records exactly.

## 3. Results

### 3.1 The instrument (stage 0 and `errors`)

In all ten solved worlds (exponential, and geometric at nine values of q) the loop read the
limit, named the right law every time, and gave 2 within 1.1 of its own errors. Across the
geometric family it found "constant", 2.0016 ± 0.0026, and a trend of 0.1 per unit of q
planted in that table was seen and measured as 0.105 ± 0.010. **Registered, 11 of 11
held.** The loop's stated errors turned out about a fifth too wide; the sharper limit was
honest on the twin and on fresh solved worlds. **Registered, 8 of 8 held.** All limits after
this are quoted with the power fixed.

Off the square, solved worlds read 2 within one error at every proportion tried, down to 1
by 128 and 1 by 181 (stages 3, 3b, 7).

### 3.2 One family through the solved world (stage 1)

Gamma numbers of shape 1 are exponential. In fourteen gamma worlds from shape 0.35 to 32 the
limit falls steadily as the shape grows: 2.083 at 0.35, 2.003 at 1, 1.801 at 32. The solved
world is one point on a smooth curve. The loop found a law for the family,
1.684 + 0.309 × shape^(−0.284), which predicted the largest shapes from the smaller ones.
Its level was registered as a prediction of the bell-curve world (the family's end) and
**failed**: the bell-curve world reads 1.740, above the law's 1.684 ± 0.024.

### 3.3 Which side of 2: the hazard rule (stages 2 and 2b)

The worlds that read exactly 2 share one thing: no memory. The *hazard* of a kind is the
chance that a number stops at a given size, given that it got that far; it is constant for
exponential and geometric numbers, falls for kinds with a fat upper tail and rises for kinds
with a thin one.

**The rule: a falling hazard reads above 2, a rising one below, a level one 2.** Registered on
nine kinds nothing had simulated, from five families: falling 2.059 to 2.079, rising 1.771 to
1.922, the memoryless control 2.0021 (as the loop read them). **10 of 10 held.** It was then put where it could break:
sparse whole-number kinds, whose skewness is above 2 like the falling-hazard kinds' but whose
hazard rises. All four read below 2 (1.934 to 1.979). Two published values came out right on
the way: a fair coin reads 1.6394 ± 0.0009 (published 1.60 to 1.70) and a coin with p = 0.8
reads 1.0000 (known to be 1).

Over the project the rule has held in 42 kinds from 16 families, on the square and in every
direction measured, with no world on the wrong side. It says nothing about how far from 2.

### 3.4 How far from 2: skewness and tails (stage 2b)

For continuous kinds that lean right, skewness nearly decides the limit: four kinds placed in
advance on the gamma family's curve against skewness landed within 0.003 of it (**registered,
held**). At skewness 0 it does not: five kinds read in the order of their tails, uniform
1.7254, triangular 1.7359, bell curve 1.7404, logistic 1.7494, Laplace 1.7561 (**registered:
that they read as the bell curve does failed for two of the four kinds tested**). Whole-number kinds read below the curve, the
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
4.4 errors. **Registered, 9 of 9 held.** What the best path collects changes from world to
world: it leans on the largest numbers less as the shape grows.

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
The exponential theorem simply rounded down does not fit. The j² coefficient of the share on
*some* best path was (ln q)²/8 at all four fresh values.

### 3.8 Whole-number kinds against the skewness curve (stage 6)

Rounding a continuous kind X down to whole numbers, W = floor(X / s), and measuring both on
the same grids:

- **The limit hardly moves**: for kinds without bounds by at most 0.04 at scales up to 1.5
  times the spread (**registered, 4 of 4 held**; uniform numbers, bounded, moved 0.059 in the
  look), and not at all for exponential numbers, whose roundings are geometric (**registered,
  held**).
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
(**held**) and 0.258 at 1 by 128 (**failed**, 4.2 errors); pooled, 0.2297 ± 0.0024 (held,
2.7 errors). So on thin grids the limit leaves 2 nearly as the square root of the
proportion, at nearly one rate for continuous kinds of no skew, with the heaviest-tailed
kind lagging at the thinnest grid. A single-power form in a symmetric variable, fitted all
the way from the square, puts the strip level above 2 and is wrong (**registered, failed**).

## 4. What failed, and what was learned from it

| Failed | Stage | What it taught |
| --- | --- | --- |
| The gamma family's law reaches the bell curve | 1 | A law that fits a family need not be its form at the end |
| Every kind of no skew reads as the bell curve does | 2b | Tails matter beyond skewness |
| A thin-strip fit that ignored the grid's symmetry | 3 | My design mistake: a grid on its side is the same world. Amended openly mid-run; the one change ever made to a registered study, a guard against a crash, is recorded |
| The amended fit places the strip level (2 of 3 worlds) | 3 | The grids were not thin enough |
| A fair coin meets uniform numbers on thin grids; a single-power form to the strip; poisson and gamma agree at 1 by 16 | 3b | Lattices stay apart longer; the last of these did not repeat in stage 7 (held at 1.2 errors) |
| The best path's far tail at 1 by 16 | 4 | Large numbers arrive slowly on finite grids (a reading, not shown) |
| The geometric path's form at q = 0.42 | 5b | The form is close, not exact |
| Rounding raises falling-hazard kinds | 6 | Only the rising side moves measurably |
| One thin-grid constant at 1 by 128 | 7 | Heavy tails may slow the approach, or the fit strains there |

Two of my own expectations were wrong and are recorded as such: that the loop's errors were
half again too wide (they were a fifth), and an early guess at the best path's mixture on
oblong grids (the published one is right).

## 5. What is new, what is known, what is proved

**Known before this project**, and reproduced here as checks: the solved limits; the thin
strip; the fair coin's range; the exponential world's best-path numbers (found here from the
grids before the literature search reported the theorem); the first-order argument for the
sister problem.

**Not found in the literature** by two searches (an agent's; the two key statements were
then fetched and checked, the proofs not read): the hazard rule in any form; the first-order
formula for this model and its skewness form; the direction factor; the bound and its
consequence for the falling side; the identity between some and every best path; the
tie-aware slope; the geometric world's near-form; a sweep of limits across kinds.

**Proved here or from published theorems**: the bound for kinds bounded below (given Martin,
Sly and Zhang's convergence, which is stated for bounded functions and extends to these by
approximation from below); the identity (elementary, one paragraph). **Conjectured, with
registered support**: the hazard rule, the first-order formula, the tie-aware slope, the
geometric near-form, the thin-grid rate.

## 6. Limitations

- **Simulation and extrapolation.** Every limit is extrapolated from grids of side at most
  4,800 with an assumed power. It is checked on solved worlds and against the spread of the
  readings, but a change in the approach beyond the sides used would not be seen. At the
  thinnest proportions the smallest grids are a few rows tall.
- **Precision.** Limits are good to about 0.001 to 0.003. Differences smaller than that are
  invisible, and several claims sit within one or two errors of their bounds.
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
- What exactly does the geometric world's best path collect, and what does the set of all
  best paths collect?
- Do heavy tails slow the approach to 2 on thin grids?
- What is the natural continuous partner of a whole-number kind such as the Poisson, so that
  its limit can be predicted and not only placed?

## 8. Reproducing it

```
git clone https://github.com/PolyLabs-research/grid-paths
cd grid-paths
uv sync
uv run pytest -q           # 127 tests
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
| **All** | | | **172** | **145** | **16** | **11** | |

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
- **Registered**: predicted, with a pass mark, before the data that tests it existed.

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
- Martin, J. B., Sly, A., Zhang, L. (2021). Convergence of the environment seen from
  geodesics in exponential last-passage percolation. J. Eur. Math. Soc. arXiv:2106.05242.
- Rost, H. (1981). Non-equilibrium behaviour of a many particle process: density profile and
  local equilibria. Z. Wahrsch. Verw. Gebiete.
