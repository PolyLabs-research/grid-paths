# The plan: What shape does a best-path world have?

**Status:** agreed in outline by the owner on 2026-11-29 ("Love, your suggestion, go with it
... Commence the build as suggested"). What he agreed was three steps in a chat message; this
is the fuller plan built from them. Where it goes beyond what he saw, D1 in
[decisions.md](decisions.md) says so.

## The question

The owner's direction, in his words: "I want to use my research loop project with data from a
simulated world, but I want the world we simulate to be one small enough for us to tackle with
our resources but also, currently open as a problem."

The world chosen is a grid of random numbers crossed by a path that may only step right or up.
The path collects the numbers it crosses, and the quantity is the best total any path can
collect. How that total grows with the grid, in each direction of travel, is the world's
shape. The shape is known exactly for two kinds of random number and for no other. The plan is
to check the loop on the two solved worlds, then turn one knob that carries a solved world
into unsolved ones and ask the loop how the shape changes.

The answer sought is a law: how one number that describes the shape depends on one property
of the numbers in the grid. The likely outcome is a law that holds to within measurement over
some family of worlds, which would be a conjecture and not a proof. It is also quite possible
that no law in the loop's library fits, and the plan counts that as a result.

## What we have

- **The simulator** (`src/gridpaths`). All data is generated; there is no source to take in
  and nothing to seal. Looks use random streams 1 to 10,000, and every run that goes on the
  record claims fresh ones with `lab seeds claim` ([data.md](data.md)).
- **A second implementation of one solved world.** For exponential numbers the best total has
  exactly the distribution of the largest eigenvalue of a random matrix, which can be drawn
  without any grid (`src/gridpaths/twin.py`). The grid and the twin agree (tests).
- **The loop** (`lab ask`): it fits laws of one variable from a fixed library, chooses
  held-out settings, records every law's predictions, measures and judges.
- **What was known before the work began.** The solved shapes (Rost 1981; Johansson 2000).
  That every kind with a finite spread behaves like the solved ones along the edges of the
  world (Martin 2004). That the general case is open and that experts do not expect a neat
  exact formula for it. Two web searches on 2026-11-29 found no study that sweeps the shape
  across kinds of number for this world; that is weak evidence that none exists.

## The problem, stated once

**The reading.** Every right-and-up path across a grid visits the same number of cells. So
shifting or scaling the numbers shifts or scales every path's total alike, and only the shape
of a kind of number matters. The numbers are therefore levelled first (average 0, spread 1),
and the reading of a grid is its best total divided by the square root of its area. As the
grid grows with its proportions fixed, the reading settles to a limit.

- In the two solved worlds the limit is exactly 2, in every direction.
- In every world with a finite spread the limit is 2 for a grid that is a thin strip.
- What the limit is for a square grid, or any proportion that is not a thin strip, in any
  other world, is the open problem. A first rough look gave about 1.73 for uniform numbers
  on a square grid (exploratory, two grid sizes, 20 grids each).

**What is measured, against what.** The limit of the reading, for a kind of number and a
direction, against 2.

**The floor.** A grid is finite and the reading approaches its limit slowly: in the solved
worlds the shortfall shrinks as the side to the power -2/3. So every limit is an
extrapolation over grid sizes, made by asking the loop how the reading depends on the side.
Sizing on the exact twin (studies/instrument/look.py) puts the error of one world's limit at
about 0.007 for 100 grids at each of twelve sizes up to 4,800, which is about 45 seconds of
one core. Differences between worlds smaller than that are invisible at that design.

**What a null result looks like.** Across a family of worlds, no law in the library passes
its held-out test, or several do and cannot be told apart. Or every world reads 2, which
would be a surprise.

## Rules of the work

The loop's rules (CLAUDE.md) hold. In addition:

- A world's limit is read only where the loop's verdict on its size question is "found" and
  the law found is the one that levels off as a power of the side. A world where the loop
  says anything else has no limit on the record.
- The baseline is 2, the solved worlds' reading.
- The control is a solved world: any method used on an open world is first shown to give 2
  where 2 is the answer.
- Designs (grid sizes, runs, laws on offer) are chosen on look streams or on the twin, never
  on the streams of a run that is on the record.

## Stages

Each ends with the owner's go or stop.

| stage | question | what decides it |
| --- | --- | --- |
| 0 | Does the instrument read the solved worlds right: the limit 2 in each, and "constant" across the geometric family? | pass marks registered before the run (studies/instrument) |
| 1 | One knob through a solved world. Gamma numbers of shape 1 are the exponential kind; other shapes are unsolved. How does the square grid's limit depend on the shape? | a look, then the loop's own pre-registered predictions |
| 2 | Across kinds. Is there one property of a kind of number that decides its limit, as the expected smallest of four draws nearly does in the sister problem? | a look to choose the property, then a registered test on kinds the look never saw |
| 3 | The shape proper. In one open world, how does the limit depend on the grid's proportions, from the thin strip (2, proved) to the square? | the loop's pre-registered predictions |

Stage 0 was agreed as step 1 of the three and is done ([stage-0.md](stage-0.md)). Stage 1 was
agreed as step 2 and is done ([stage-1.md](stage-1.md)). Stage 2 was agreed in D3 and is done
([stage-2.md](stage-2.md)): its answer to the question as put here is no, and what it found
instead is the hazard rule. Stage 3 and three further pieces of work were agreed in D4 and are
done ([stage-2b.md](stage-2b.md), [stage-3.md](stage-3.md), [errors.md](errors.md),
[literature.md](literature.md)). One rule above has changed: a world's limit is still read
only where the loop finds its law, but the number quoted is now the limit with the power
fixed. D5 agreed three more pieces, all done on 2026-11-30: thinner grids
([stage-3b.md](stage-3b.md)); the second property, which turned out to be a first-order
formula and is written up as stage 4 ([stage-4.md](stage-4.md)); and a way to offer the loop
a law of one's own (a branch of research-loop, not merged). What follows is D6.

| stage | question | what decided it |
| --- | --- | --- |
| 3b | On grids thinner than 1 by 32: how does the limit leave 2, and do kinds of one skewness meet? | a registered study (`studies/strip`), 12 of 17 held |
| 4 | What, beside skewness, decides a kind's limit? | a look that found an argument, then a registered test of the formula it gives (`studies/collected`), 21 of 22 held |
| 4b | Does that argument work away from the solved world? (D6 (a)) | a registered test along the gamma family (`studies/slope`), 9 of 9 held |
| 5 | And in whole-number worlds, where best paths tie? (D6 (b)) | a look that found the tie-aware form and an exact identity, then a registered test (`studies/geometric`), 12 of 12 held |
| 5b | What does the geometric world's best path collect? (D7 (a)) | a look that found a form, then a registered test at fresh q (`studies/geometric-form`), 13 of 14 held; the form failed at one q of four |
| 6 | Why do whole-number kinds read below the skewness curve? (D7 (b)) | a look at rounded kinds, then a registered test on fresh kinds (`studies/rounding`), 11 of 13 held |
| 7 | How does the limit leave 2 on thin grids? (D6 (c), D8) | a registered test of stage 3b's constant on fresh kinds, and M5 repeated (`studies/thin`), 9 of 11 held |
| 5c | What does the geometric world's set of best paths collect? (D9) | a look over stage 5b's tallies, then a registered test at fresh q (`studies/union-form`), 14 of 14 held |
| 8 | Do heavy tails slow the approach to 2 on thin grids? (D9) | a look, then a registered test on fresh grids (`studies/thin-tails`), 5 of 5 held |
| 9 | Do kinds of one skewness meet on thin grids? (D10) | a look at skewness 1, then a registered test at 0.5 (`studies/thin-skew`), 4 of 4 held |
| 5d | Below q = 0.27, and why the class top (D10) | a look, a registered test of the miss's direction (`studies/geometric-small`), 6 of 8 held; the class top as a reading |
| 10 | The thin-grid rate as a function of skewness (D11) | a map along the gamma family, then a registered prediction for Weibull (`studies/thin-rate`), 5 of 5 held |
| 11 | A hypothesis: one parabola in the skewness, in every direction (D12) | a look over the in-scope worlds on record (33, not the 37 first reported; see the review of 2026-12-05), then six fresh worlds predicted (`studies/parabola`), 8 of 8 held |
| 12 | Whole-number kinds through their jittered partners (D13 (d)) | a look over the record, then six fresh whole-number worlds (`studies/whole`), 8 of 8 held |
| 13 | The tails at skewness 0 on the square (D13 (b)) | a look, then six fresh square worlds (`studies/tails`), 3 of 6 held |
| 14 | One cubic term above skewness 2 (D13 (c)) | a fit on the record, then six fresh worlds (`studies/above-two`), 5 of 7 held |
| 15 | One measure of the far tail for the square (D14 (b)) | a look over 29 square worlds, then six fresh ones (`studies/tail-measure`), 5 of 8 held |
| 16 | Which tail, and where the sign turns (D15) | looks with mirrored two-piece kinds and heavy tails across directions (`studies/tail-split`, `studies/tail-turn`), then six fresh kinds (`studies/lower-tail`), 8 of 8 held |
| 17 | The tails' effect across skewness (D16 (b)) | a look, fifteen two-piece kinds at skewness 0.3 to 2.5 (`studies/lower-sweep`); a second independent review (D16 (d)) |

Stages 2 and 3 were my proposal when this plan was written and were agreed in D3 and D4. The owner's third
step, the two-strings world, is logged as a separate project at his request
([next-projects.md](next-projects.md)).

## What it costs

- **This machine.** It is shared with other sessions' jobs and overheats under load, so
  runs here are kept to one throttled process. Stage 0 is about 8 minutes of one core.
  Stage 1 is about the same for ten shapes at the same design.
- **Money.** None so far. A stage that needs more precision than this machine can give in an
  hour or so would go to a rented machine, and each such launch needs the owner's yes first.
- **Sealed data.** None: all data is generated.

## What this plan does not cover

- Proof. A law found here is a conjecture.
- Laws of two variables, or laws outside the loop's library. The loop does not propose new
  forms.
- The size of the fluctuations in open worlds, beyond what the size questions show in
  passing (the power with which the reading approaches its limit).
- The other worlds in [next-projects.md](next-projects.md).

## Risks

- **No neat law exists.** Experts expect none in general. The plan asks for laws within
  measurement over a family, and reports "none fits" as plainly as a law.
- **The extrapolation rests on a form.** Reading a limit assumes the reading approaches it as
  a power of the side. That is proved in the solved worlds and believed, not proved, in the
  others. The loop tests it world by world (a rival form that fits as well blocks the
  reading), but a limit read from sizes up to a few thousand can still be off if the approach
  changes character beyond them.
- **The twin is only the exponential world.** The check's design was sized on it. The
  geometric worlds are assumed to behave alike; the registered run is what tests that.
- **Someone has done it.** The literature search was two queries. A published value for a
  kind studied here would be a welcome check and would be reported.
- **One variable at a time.** A real dependence on two properties of a kind at once would
  show up here as scatter that no law of one variable removes.

## Decisions for the owner

See [decisions.md](decisions.md).
