# What shape does a best-path world have?

A small simulated world with an open problem in it, studied with the research loop (`lab`).

**The world.** A grid whose cells each hold a random number. A path crosses it from one corner
to the opposite one, stepping only right or up, and collects the numbers it visits. The
quantity is the best total any path can collect. How that grows with the grid, in each
direction of travel, is the world's shape.

**The open problem.** The shape is known exactly for two kinds of random number (exponential
and geometric) and for no other. Put in this project's terms: level the numbers to average 0
and spread 1, and divide the best total by the square root of the grid's area. Call that the
grid's reading. In the two solved worlds the reading settles to exactly 2 as the grid grows,
in every direction. For any other kind of number it is known to settle to 2 only for a grid
that is a thin strip. What it settles to for a square grid, with uniform numbers or coin
flips or anything else, nobody knows.

**The aim.** A law: how the reading's limit depends on a property of the numbers in the grid.
A law found here would be a conjecture, not a proof.

Started 2026-11-29. The work follows a fixed loop (`CLAUDE.md`): a first look that claims
nothing, predictions written to a ledger before the data that tests them is read, one run,
and a verdict by a rule fixed beforehand. `lab verify` checks the order.

**Picking this up?** [docs/STATUS.md](docs/STATUS.md) says where things stand, and
[docs/law.md](docs/law.md) states the law as it now stands.

## In brief

*Written 2026-12-01 for someone arriving here. Every number below is on the record in this
repository; what kind of claim each one is ("registered", "exploratory", "proved") is said
beside it, and the write-ups in `docs/` give the detail.*

**The world.** Fill a grid with random numbers, all drawn the same way. A path crosses it
from corner to corner, stepping only right or up, and collects the numbers it passes. The
best total grows in proportion to the grid's side; after levelling the numbers (average 0,
spread 1), the constant of proportion on a square grid is the world's *limit*. It is known
exactly for two kinds of number, exponential and geometric, where it is 2. For every other
kind it is an open problem, and has been for decades.

**What was found**, most solid first.

1. **The hazard rule** (registered, held in every test; 53 kinds from 16 families). A kind
   whose hazard falls (the chance of a number ending, given it has got this far, shrinks as
   it grows) reads above 2; one whose hazard rises reads below 2; memoryless kinds read 2.
   It holds in every direction of travel measured. Nothing in the literature states it.
   For gamma kinds of shape 0.15 to 1, Weibull kinds of 0.49 to 1 and Lomax kinds above
   3.3 its falling side is *proved*, given a published theorem (stage 4).
2. **Why, near the solved world: a formula with nothing fitted** (registered, 21 of 22).
   Change every number a little and the best total changes by the change along the best
   path. At the exponential world what that path collects is a theorem (Martin, Sly and
   Zhang, 2021), and together they give any nearby kind's limit to first order; for a small
   change of the exponential kind that is 2 + (skewness − 2)/12. Eight fresh kinds landed
   within 0.006 of the formula (the largest miss 0.0052).
3. **The same argument works far from the solved world** (registered, 9 of 9). Along the
   gamma family the slope of the limit is predicted, again with nothing fitted, from what
   each world's own best path collects.
4. **In whole-number worlds best paths tie, and the argument still works**, through the set
   of all best paths, not any one of them (registered, 12 of 12). It rests on an exact
   identity, proved here, about which cells lie on some best path and which on every one.
5. **What the geometric world's best paths collect**, which the 2021 paper asks. For the
   leftmost best path, a form with nothing fitted, good to about 1% in each class, but **not
   exact** (registered: it fitted at three new values of the world's parameter and failed at
   the fourth). For the set of all best paths, a form with nothing fitted that **held at all
   four fresh values** (registered, 14 of 14; stage 5c). Both break between q = 0.18 and
   0.12, where zeros dominate (stage 5d).
6. **Why whole-number kinds seem to read low**: rounding a kind to whole numbers hardly
   moves its limit but does move its skewness, so against the skewness curve it lands low
   (registered, 11 of 13; the two failures are below).
7. **On thin grids** the limit approaches 2 in every kind measured, as a theorem says it
   must, and continuous kinds of no skew approach it at nearly one rate: their distance from
   2 is about 0.22 times a factor that goes as the square root of the grid's proportion
   (registered, 9 of 11, stage 7), and a little more, about 0.24, for heavy-tailed kinds
   (registered, 5 of 5, stage 8). Kinds of one skewness meet there too, whole-number ones
   included, at a rate that falls with the skewness s as (2 − s)/12 + 0.0144 (2 − s)²
   (registered, stages 9 and 10: fitted on the gamma family, it predicted Weibull numbers).
8. **One hypothesis for every direction** (registered, 8 of 8; stage 11). For a continuous
   kind whose tails are like the gamma family's, on a grid of rows over columns p, the limit is
   2 − v(p)[(2 − s)/12 + b(p)(2 − s)²]. Here v(p) is the direction factor and b(p) a
   curvature read off the bell curve in the same direction. With nothing fitted to them, six
   fresh worlds of skewness 0.25 to 1.25, from the square to 1 by 22.6, landed within 0.004
   of it. Close, not shown exact. Above skewness 2.5 it runs low on the square
   (exploratory), and near skewness 0 kinds with tails unlike gamma's sit off it (stage 13).
9. **Whole-number kinds read as their jittered partners** (registered, 8 of 8; stage 12). Add an
   independent uniform number between 0 and 1 to a whole-number kind and it rounds back down
   to itself. The parabola at that partner's skewness placed six fresh Poisson and negative
   binomial worlds within 0.0034, where the kind's own skewness misses by up to 0.028. This
   is why whole-number kinds seemed to read low: their own skewness is the wrong ruler.
10. **The edges, in part** (registered; stages 13 and 14). At skewness 0 on the square, the
   first-order formula's excess over the bell curve's, times 0.235, placed two fresh
   light-tailed kinds within 0.001, but not Student's t with power tails (failed). The effect does not fade fast
   as the skewness grows (failed). Above skewness 2 one cubic term carries the limit off the
   square (four of four), but not on it, where kinds with heavier tails than gamma's read
   higher (two failures). Read after the verdicts (exploratory): on the square, at a given
   skewness, heavier far tails read higher.
11. **No single measure of the tails, on the square** (registered, 5 of 8; stage 15). The
   expected largest of 1,024 numbers, scaled by (s − 1.33)², got the direction right at both
   ends, and the size right for Weibull 0.7 and the generalized normal 8. It failed for
   Student's t (5), for an asymmetric Laplace in the middle (0.0045 low), and in the
   lognormal's control (the lognormal kept only a third of its term). The tails on the square remain an open
   edge; see docs/law.md.
12. **At skewness 0 it is the lower tail** (registered, 8 of 8; stage 16). At skewness 0 a kind
   and its mirror image share spread, skewness and kurtosis and swap their tails. The limit follows
   the lower one. The rule L_bell + 0.0010 × upper reach + 0.0064 × lower reach placed six
   fresh kinds within 0.0056; "only the upper tail" missed by 8 and 12 errors. A longer lower
   tail reads higher, about six times as much as a longer upper one (the upper share uncertain
   by a third). Away from skewness 0 it is not known which tail acts. A look (stage 17) finds
   the combined share turning sign near skewness 0.6.

**What failed**, among others (each is in its write-up and in the findings table):
a law for the gamma family that was supposed to reach the bell curve (stage 1); "every kind
of no skew reads as the bell curve does" (stage 2b); a single-power form for the thin end
(stage 3b); the closed form at one of four values (stage 5b); "rounding raises kinds with a
falling hazard" (stage 6, 0 of 2); one shared thin-grid constant at 1 by 128 (stage 7);
the tail rule for Student's t and a fast fade of the tail term (stage 13); the cubic on the
square for kinds with heavier tails than gamma's (stage 14); one far-tail measure for Student's
t (5), the asymmetric Laplace and the lognormal's control (stage 15).

**How sure.** A *registered* finding was predicted, with a pass mark, before the data that
tests it existed, and the prediction and the data are in this repository with a chain of
hashes (`lab verify`). Nothing here is a proof unless it says so; the formulas are supported
conjectures, and the arguments behind them have steps that are not proved, each named in
its write-up. No specialist has reviewed any of it yet.

**Where to read.** `docs/STATUS.md` says where things stand; `docs/stage-*.md` are the
write-ups in order; `docs/decisions.md` is every decision and who made it; the table below
lists every finding with its status.

## Findings so far

| Finding | Status | Write-up | Study |
| --- | --- | --- | --- |
| The instrument reads the solved worlds right: the limit 2 in ten worlds of ten, each within 1.1 of its own errors; "constant" (2.0016 ± 0.0026) across the geometric family; a planted trend not missed | **registered, held** (11 of 11) | [docs/stage-0.md](docs/stage-0.md) | `studies/instrument` |
| In fourteen gamma worlds (shape 0.35 to 32) the limit falls steadily as the shape grows, from 2.090 through 2.000 at the solved shape 1 to 1.803; the bell-curve world reads 1.7401 ± 0.0037 | **registered, held** (each limit by the loop's own held-out test in its world) | [docs/stage-1.md](docs/stage-1.md) | `questions/gamma.py`, `lab/` |
| Across the gamma family the loop found a law, limit = 1.684 + 0.309 × shape^(−0.284): fitted to shapes up to 8 it predicted shapes 16 to 32, and every other law on offer was rejected | **registered, held** (the loop's held-out test, p = 0.24) | [docs/stage-1.md](docs/stage-1.md) | `questions/gamma.py`, `lab/` |
| That law's level is the bell-curve world's limit | **registered, failed** (1.7401 against 1.635 to 1.734; the level is 2.3 errors too low). A weaker claim, that the fall continues past shape 32, held | [docs/stage-1.md](docs/stage-1.md) | `studies/bell-curve` |
| Against the skewness of the numbers, the gamma limits and the bell curve lie on a curve that bends over and levels off near 2.2; a straight line is ruled out | **registered: inconclusive** (two forms of the curve pass every held-out test and cannot be told apart). That the curves fitted to the gamma worlds alone land on the bell curve is **a reading**, not blind | [docs/stage-1.md](docs/stage-1.md) | `questions/skewness.py`, `lab/` |
| No plain property of the numbers decides the limit: geometric worlds differ in skewness, kurtosis and the larger of two and all read 2, where gamma worlds with the same values read 4 to 9 errors higher | **a reading** of registered results (stages 0 and 1) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard/look.py` |
| The direction of a kind's hazard says which side of 2 its world reads: falling, above; rising, below; no memory, exactly 2. Nine kinds never simulated before, from five families | **registered, held** (10 of 10) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard` |
| The eight new kinds with a rising or falling hazard all sit within one error of the gamma family's curve against skewness | **exploratory** (seen after the verdict; the geometric worlds break it) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard/after.py` |
| The limits' errors: the loop's are about a fifth too wide; a limit with the power of the approach fixed is four times sharper and honest, and the power it assumes is borne out by the spread of the readings in 22 unsolved worlds | **registered, held** (8 of 8) | [docs/errors.md](docs/errors.md) | `studies/errors` |
| The hazard rule on its hardest cases: four sparse whole-number kinds with a rising hazard and a skewness above 2 all read below 2. Two published answers reproduced (fair coin 1.6394; p = 0.8 coin 1.0000) | **registered, held** | [docs/stage-2b.md](docs/stage-2b.md) | `studies/rivals` |
| For continuous kinds that lean right, skewness predicts the limit: four kinds placed on the gamma family's curve in advance landed within 0.003 | **registered, held** (4 of 4) | [docs/stage-2b.md](docs/stage-2b.md) | `studies/rivals` |
| At skewness 0 the tails decide: five kinds read in the order of their tails, 1.7254 to 1.7561 | **registered, held**; that they all read as the bell curve does, **registered, failed** (2 of 4) | [docs/stage-2b.md](docs/stage-2b.md) | `studies/rivals` |
| Whole-number kinds read below continuous kinds of the same skewness | **exploratory** | [docs/stage-2b.md](docs/stage-2b.md) | `studies/rivals/look.py` |
| The shape: in three unsolved worlds the limit moves steadily toward 2 as the grid thins and never crosses it, down to 1 by 32; solved worlds read 2 on oblong grids | **registered, held** (7 of 7 tested) | [docs/stage-3.md](docs/stage-3.md) | `studies/shape` |
| That the limits head for exactly 2 on a thin strip | **registered, held** for uniform numbers (2.050 ± 0.024); **not tested** for the other two, where the fit could not place the level (**registered, failed**) | [docs/stage-3.md](docs/stage-3.md) | `studies/shape-turned` |
| The bell-curve and uniform worlds read the same from 1 by 16 on | **exploratory** | [docs/stage-3.md](docs/stage-3.md) | `studies/shape` |
| On thin grids, down to 1 by 181: solved worlds read 2; the bell-curve and uniform worlds go on rising toward 2 (1.943 and 1.938 at 1 by 181) and stay within 1.3 errors of each other; laplace numbers read as uniform numbers do at 1 by 16 and 1 by 32; gamma numbers of shape 2 follow the bell curve's shape, rescaled, within 0.003 | **registered, held** (12 of 17 in the study) | [docs/stage-3b.md](docs/stage-3b.md) | `studies/strip` |
| That a fair coin reads as uniform numbers do on thin grids (17 and 9 errors apart); that poisson and gamma numbers of one skewness agree at 1 by 16 (4.5 errors); that one power of the symmetric variable carries the limit to exactly 2 at the strip (the level comes out at 2.053 ± 0.010 and 2.023 ± 0.007) | **registered, failed** (5 of 17) | [docs/stage-3b.md](docs/stage-3b.md) | `studies/strip` |
| On thin grids the bell-curve and uniform worlds leave 2 as the square root of the proportion, about 0.9 × √p below it, the same for both | **exploratory** (read after the verdict, with a factor taken from stage 4) | [docs/stage-3b.md](docs/stage-3b.md) | `studies/strip` |
| What the exponential world's best path collects: a quarter single exponential numbers, a half sums of two, a quarter sums of three (a published theorem; found here from the grids first). On fresh grids to side 4,000: average 2.0002 ± 0.0010, spread squared 2.489 ± 0.010, the form matched at eleven levels on the square and at 1 by 4 | **registered, held** (5 of 6). At 1 by 16 the highest level is 3.8 errors low against a bound of 3.5: **registered, failed** | [docs/stage-4.md](docs/stage-4.md) | `studies/collected` |
| A formula for a kind's limit near the exponential kind, with nothing fitted: limit = 2 + E[E² × Q(E)] / 4 − E[E × Q(E)], Q levelled. Eight kinds never measured before read within 0.0052 of it (their departures from 2 are 0.013 to 0.035), among them two whose hazard rises and falls by turns, where the hazard rule is silent; four oblong limits read within 0.0032 of it times the direction's factor 4 × √p / (1 + √p)² | **registered, held** (14 of 14). That the formula holds to first order is a conjecture; the argument is not proved | [docs/stage-4.md](docs/stage-4.md) | `studies/collected` |
| A bound for every kind: its limit is at least twice the average of its levelled Q over the numbers on the exponential world's best path. No fresh limit is under it, and none of the 50 square worlds on record is by more than a third of an error; for the seven continuous kinds with a falling hazard measured earlier the bound is itself above 2, as it is for all gamma kinds of shape 0.146 to 1, weibull kinds of c 0.485 to 1 and lomax kinds of alpha above 3.33, so for those "reads above 2" is proved, granted the published theorem | **registered, held** (1 of 1) for the fresh limits; the rest **a reading** (the argument was derived a second time by an independent reviewer; no specialist has seen it; for kinds with no smallest number one step is unchecked) | [docs/stage-4.md](docs/stage-4.md) | `studies/collected` |
| Near the exponential kind the formula is the skewness: limit = 2 + (skewness − 2) / 12 to first order. It gives the slope of stage 2b's skewness curve where it crosses 2, one twelfth; two fresh gamma worlds give 0.083 ± 0.005 | **a reading** (algebra, found by the independent reviewer and checked) and **exploratory** (the slope, read after the verdict) | [docs/stage-4.md](docs/stage-4.md) | `studies/collected` |
| Away from the solved world the argument still gives the slope: in the gamma family the slope of the limit against the shape follows from what each world's own best path collects, with nothing fitted. At three shapes never measured (0.6, 3.4, 19) the predicted slopes were within 0.7, 0.3 and 2.0 errors of those measured from fresh limits; made from the exponential world's path numbers instead, they miss by 9.3, 8.1 and 4.4 | **registered, held** (9 of 9) | [docs/stage-4b.md](docs/stage-4b.md) | `studies/slope` |
| What the best path collects changes from world to world: in the gamma family it leans on the largest numbers less as the shape grows (excess over 4 on the exponential scale 0.156 at shape 0.6, 0.147 at 1, 0.113 at 19) | **exploratory** | [docs/stage-4b.md](docs/stage-4b.md) | `studies/slope` |
| In whole-number worlds best paths tie, and one best path does not give the slope of the limit (the leftmost best path misses by 54 to 291 errors); the cells on some best path do. At Poisson means 1 and 4, geometric q = 0.7 along the negative binomial r, and the geometric family at q = 0.3 (slope known to be 0), the tie-aware slope was within 1.1, 0.1, 0.4 and 1.3 errors | **registered, held** (12 of 12) | [docs/stage-5.md](docs/stage-5.md) | `studies/geometric` |
| An exact identity for any whole-number kind: the cells of number j + 1 that every best path uses are, on average, P(j + 1) / P(j) times the cells of number j that lie on some best path; so the tie-aware slope is the same from both sides | **proved** here (one paragraph), and checked exactly over every 2-by-3 grid of three values | [docs/stage-5.md](docs/stage-5.md) | `gridpaths.ties`, `tests/test_ties.py` |
| What the geometric world's leftmost best path collects: the kind's chance of each number j times a + b j + (j ln q)² / 8, with a and b fixed by known facts (nothing fitted). It fitted at fresh q = 0.3, 0.58, 0.72 and failed at 0.42 (chi-square per class 2.28 against 2); the exponential theorem rounded down fails where they differ | **registered: held at 3 of 4, failed at 1** (13 of 14 predictions held in the study) | [docs/stage-5b.md](docs/stage-5b.md) | `studies/geometric-form` |
| The form's misses lean one way (more zeros than it says, fewer ones, at 8 of 9 values of q, by 0.2% to 2%): close to 1%, not exact | **exploratory** | [docs/stage-5b.md](docs/stage-5b.md) | `studies/geometric-form` |
| Rounding a continuous kind down to whole numbers moves its limit by little (at most 0.04 at 1.5 spreads; exponential numbers not at all) while moving its skewness, so every rounded kind falls further below the continuous skewness curve (6.9 to 9.1 errors at one spread, four fresh kinds): why whole-number kinds read "low" is mostly the ruler | **registered, held** (control, 4 of 4 small changes, 4 of 4 below the curve) | [docs/stage-6.md](docs/stage-6.md) | `studies/rounding` |
| Rounding lowers kinds with a rising hazard (two fresh, by 7.0 and 5.3 errors); that it raises kinds with a falling hazard | **registered: rising held (2 of 2); falling failed (0 of 2)** | [docs/stage-6.md](docs/stage-6.md) | `studies/rounding` |
| On thin grids continuous kinds of no skew leave 2 by about one constant times the direction factor (0.2216 from stage 3b; fresh logistic, triangular and laplace within 1.5 errors at 1 by 64, logistic and triangular at 1 by 128, pooled 0.2297 ± 0.0024) | **registered, held** (7 of 8 such claims); laplace at 1 by 128, and the three reading the same there, **registered, failed** | [docs/stage-7.md](docs/stage-7.md) | `studies/thin` |
| Stage 3b's failed claim M5 (poisson and gamma of one skewness apart at 1 by 16) does not repeat: 1.2 errors apart on fresh grids | **registered, held** (the protocol's repeat) | [docs/stage-7.md](docs/stage-7.md) | `studies/thin` |
| What the geometric world's set of all best paths collects: P(j)(A + B j + C j²), B and C the exponential theorem's at the top of each class, A fixed by an exact constraint, nothing fitted. Fitted every class at fresh q = 0.27, 0.45, 0.62, 0.86, and gave the union's size per diagonal within 0.1 to 1.9 errors | **registered, held** (14 of 14) | [docs/stage-5c.md](docs/stage-5c.md) | `studies/union-form` |
| On thin grids heavy-tailed kinds leave 2 a little more slowly: laplace 0.239 and Student's t (5) 0.237 times the direction factor, against 0.222 for light tails; no lag growing with thinness; stage 7's laplace failure was this excess plus chance | **registered, held** (5 of 5) | [docs/stage-8.md](docs/stage-8.md) | `studies/thin-tails` |
| On thin grids kinds of one skewness meet: gamma, Weibull and lognormal at skewness 0.5 (0.166, 0.166, 0.168 at 1 by 64), with Poisson of that skewness joining them; the thin value sits below the square's (0.164 against 0.1765) | **registered, held** (4 of 4) | [docs/stage-9.md](docs/stage-9.md) | `studies/thin-skew` |
| The geometric forms break between q = 0.18 and 0.12: at 0.12 the union form fails and the union holds fewer zeros than it says (held); that it fails at 0.18, and the leftmost path's lean there | **registered: 6 of 8 held, 2 failed** | [docs/stage-5d.md](docs/stage-5d.md) | `studies/geometric-small` |
| The thin-grid rate as a function of skewness s: (2 − s)/12 + 0.01441 (2 − s)², one constant fitted on the gamma family with the first-order slope held; it predicted Weibull numbers at skewness 0.4, 1.25, 2.25 and 2.75 (1.7, 0.2, 1.2, 0.6 raw errors), where the first-order line alone misses | **registered, held** (5 of 5) | [docs/stage-10.md](docs/stage-10.md) | `studies/thin-rate` |
| One parabola in the skewness for every direction: for continuous kinds whose tails are like gamma's (tested at skewness 0.25 to 1.25), limit = 2 − v(p)[(2 − s)/12 + b(p)(2 − s)²], b(p) read off the bell curve at the same proportion, nothing fitted to the kind. Six fresh worlds (lognormal and bounded beta on the square, Weibull 1 by 8, lognormal 1 by 5.66, gamma 1 by 16, half-normal 1 by 22.6) within 0.4 to 2.0 widened errors; the line alone and the square's curvature at 1 by 16 miss | **registered, held** (8 of 8); raw scatter 2.3 per world, so close (about 0.003), not shown exact | [docs/stage-11.md](docs/stage-11.md) | `studies/parabola` |
| Above skewness 2.5 the parabola runs low: all 16 continuous worlds on record there sit above it, by 1.6 to 6.5 errors (up to 0.014), less on thin grids; between 2 and 2.4 they straddle it (22 of 25 above 2 sit above). Corrected 2026-12-05: first stated as "every world above 2" | **exploratory** (read after the verdict) | [docs/stage-11.md](docs/stage-11.md) | `studies/parabola/after.py` |
| Whole-number kinds of spread at least 0.65 read as their jittered partners W + U: the parabola at k3 / (variance + 1/12)^(3/2), nothing fitted. Six fresh Poisson and negative binomial worlds, square to 1 by 16, within 0.0034 (0.3 to 2.6 widened errors); the kind's own skewness misses Poisson 0.7 and 0.5 by 17 and 21 errors | **registered, held** (8 of 8); raw scatter 3.4 per world, so close, not exact | [docs/stage-12.md](docs/stage-12.md) | `studies/whole` |
| At skewness 0 on the square, limit = bell curve + 0.235 × (first-order score − the bell curve's): beta (2, 2) on it to 0.0000, generalized normal 4 within 0.0008 | **registered, held** (2 of the 3 kinds, and the control) | [docs/stage-13.md](docs/stage-13.md) | `studies/tails` |
| The same rule for Student's t (6), whose tails thin as a power (0.0062 above it); that the term fades to under half by skewness 0.22 (shares 0.87 and 0.51) | **registered, failed** (3 of 6 failed) | [docs/stage-13.md](docs/stage-13.md) | `studies/tails` |
| The tail term fades gradually with skewness: about 0.8 of it near 0.1 to 0.2, 0.5 at 0.3, near 0 by 1 | **exploratory** (after the verdict) | [docs/stage-13.md](docs/stage-13.md) | `studies/tails/after.py` |
| One cubic term above skewness 2: e(2 − s)³ added inside the bracket with b(p) lowered by 2e, keeping the bell curve at s = 0 (a net shift of v(p)·e·s(2 − s)²), e = 0.00191 fitted once on 64 worlds: off the square, lognormal (1 by 2), Lomax (1 by 4), gamma (1 by 8), eased exponential (1 by 16) within 0.0021 | **registered, held** (4 of 4 off the square, with the control) | [docs/stage-14.md](docs/stage-14.md) | `studies/above-two` |
| The same cubic on the square for Weibull 0.75 (0.0073 above it) and the mixed exponential (0.2, 3) (0.0107 above) | **registered, failed** (2 of 2 on the square) | [docs/stage-14.md](docs/stage-14.md) | `studies/above-two` |
| On the square, at a given skewness, kinds with heavier far tails than gamma's read higher, at skewness 0 and above 2 alike; neither the first-order score nor the kurtosis measures it | **exploratory** (after the verdicts) | [docs/stage-14.md](docs/stage-14.md) | `studies/above-two/after.py` |
| On the square, limit = cubic + 0.0053 (s − 1.33)² × the excess of the expected largest of 1,024 levelled numbers over the gamma kind's: generalized normal 8, Weibull 0.7, beta (1, 2) and lognormal 0.75 within the bound; the cubic alone misses Student's t (5) | **registered, held** (5 of 8) | [docs/stage-15.md](docs/stage-15.md) | `studies/tail-measure` |
| The same for Student's t (5) (0.0082 above it) and the asymmetric Laplace at skewness 1.28 (0.0045 below); that the cubic alone misses the lognormal (only 1.6 errors) | **registered, failed** (3 of 8) | [docs/stage-15.md](docs/stage-15.md) | `studies/tail-measure` |
| A long lower tail may pull the limit down in the middle (the asymmetric Laplace, one world) | **exploratory** (after the verdict) | [docs/stage-15.md](docs/stage-15.md) | `studies/tail-measure/after.py` |
| At skewness 0 on the square, limit = L_bell + 0.0010 × upper reach + 0.0064 × lower reach (largest and smallest of 4,096 levelled numbers against the bell curve's): six fresh two-piece kinds, from a power-tailed and a light half-kind, within 0.0056; the upper-tail-only rival misses the mirrored pair by 12 and 8 errors | **registered, held** (8 of 8); raw scatter 4.0 per world, the largest misses (about 0.005) the mirrored pair with a power tail | [docs/stage-16.md](docs/stage-16.md) | `studies/lower-tail` |
| Mirrored pairs at skewness 0 follow the lower tail (upper only: chi-square 446 over 6; lower only: 21.6); at skewness 1.3 three kinds read lower as their tails lengthen, a design that cannot tell which tail | **exploratory** (look) | [docs/stage-16.md](docs/stage-16.md) | `studies/tail-split/look.py` |
| Heavy tails' effect on the square turns sign towards thin grids, somewhere between 1 by 4 (positive) and 1 by 64 (negative) for Laplace and Student's t (5); the uniform fades by 1 by 16 without turning | **exploratory** (look) | [docs/stage-16.md](docs/stage-16.md) | `studies/tail-turn/look.py` |
| The share of the lower reach (with the upper moving alongside) falls with skewness on the square: +0.0066 at 0, +0.0037 at 0.3, about 0 at 0.6, about −0.003 from 1 to 2.5; at skewness 2 kinds with long lower tails read up to 0.004 below 2 | **exploratory** (a look; the two tails not separated) | [docs/stage-17.md](docs/stage-17.md) | `studies/lower-sweep/look.py` |
| Most of the sharper limit's gain is in weighting each grid size by its own error (0.007 to 0.0029), not in holding the power (to 0.0018) | **exploratory** (twelve solved worlds on record) | [docs/errors.md](docs/errors.md) | |
| Nothing in the literature states, proves or refutes the hazard rule; no sweep across kinds has been published for this world | **a reading** (a search by an agent; papers not read by me) | [docs/literature.md](docs/literature.md) | |
| The best path's numbers are a 2021 theorem (Martin, Sly and Zhang); the first-order argument is proved for the sister problem (Bates); nothing found states the formula, the direction factor or the bound for this world | **a reading** (a second search by an agent; the two statements then fetched and checked, the proofs not read) | [docs/literature.md](docs/literature.md) | |

Status is one of: **registered, held** (n of m predictions) · **registered, failed** ·
**exploratory** (a look: nothing registered) · **a reading** (reasoning beyond what was run).

## Where things are

- `src/gridpaths/`: the world (`world.py`), the kinds of number (`kinds.py`), and an exact
  second implementation of the exponential world that needs no grid (`twin.py`); `asking.py` puts a world's question to the loop, `limits.py` reads a limit with the power fixed, `properties.py` has each kind's exact skewness, kurtosis and hazard, `geodesic.py` finds a grid's best path and the numbers on it, `ties.py` the cells on some and on every best path in a whole-number world, and `firstorder.py` has the first-order formula, the direction factor and the bound
- `tests/`: the world against the plain rule, against every path listed out, against its twin
  and against what is known of the solved kinds
- `docs/plan.md`: the plan and its stages
- `docs/decisions.md`: the decisions log (D1, D2, ...)
- `docs/stage-0.md` to `docs/stage-17.md`, `docs/errors.md`, `docs/literature.md`: the write-ups
- `docs/report.md`: the whole project in one account
- `docs/law.md`: the law as it stands; `docs/review-2026-12-05.md` and `docs/review-2026-12-05-b.md`: independent reviews of stages 11 to 14 and 15 to 16, and what they corrected
- `docs/note-draft.md`: a note to a specialist, kept up to date and not sent (on hold, D5)
- `docs/next-projects.md`: other open worlds, logged as projects that could follow this one
- `docs/data.md`: how runs are generated and told apart
- `data/ledger.jsonl`: the random streams claimed by runs on the record
- `studies/`: one folder per registered study, each with its look, its study and its ledger
- `questions/`, `lab/`: questions put straight to the discovery loop, and its ledger

## Setting up

Everything it needs is public, so it installs anywhere with `uv` and Python 3.12 or later:

```
git clone https://github.com/PolyLabs-research/grid-paths
cd grid-paths
uv sync
uv run pytest -q
uv run lab status
uv run lab verify
```

This machine is shared and overheats under load: run anything longer than a few seconds as
one throttled process (docs/STATUS.md, "Things that bite").

## Licence

Apache License 2.0 ([LICENSE](LICENSE)), as for the owner's other public repositories.
