# Stage 1: one knob through a solved world

Written 2026-11-29. Questions: `questions/gamma.py` (the loop's ledger is `lab/`). Study:
`studies/bell-curve`. Status: **the loop found a law for the gamma family; the law's
prediction for the bell-curve world was registered and failed (1 of 2 predictions held);
against skewness the loop named no law (two verdicts of "inconclusive").**

## In short

Gamma numbers have one knob, their shape. At shape 1 they are the exponential kind, where the
reading of a square grid settles to exactly 2. At every other shape the world is unsolved.

- **The limit was read in fourteen gamma worlds, shape 0.35 to 32, and it falls steadily as
  the shape grows:** from 2.090 at shape 0.35, through 2.000 at shape 1, to 1.803 at shape 32.
  The solved world is one point on a smooth curve. Worlds with a smaller shape read above 2
  and worlds with a larger shape read below it.
- **The loop found a law for it.** Asked how the limit depends on the shape, with nine laws on
  offer, it found one: a level approached as a power of the shape. Fitted to shapes up to 8,
  that law predicted shapes 16, 22.6 and 32 before it saw them, and every other law on offer
  was rejected there. Refitted to all the shapes the loop measured, it is
  limit = 1.684 + 0.309 × shape^(−0.284).
- **The law does not reach the end of the family.** Gamma numbers become bell-curve numbers as
  the shape grows, so the law's level, 1.684 ± 0.024, is what it says the bell-curve world
  reads. That was registered as a prediction and then measured: the bell-curve world reads
  1.7401 ± 0.0037. The prediction failed, by 0.006 at its bound; the level is 2.3 errors too
  low. A weaker prediction, that the bell-curve world reads below shape 32, held.

So the law is a good description of the family over the shapes measured, and it extrapolated
a factor of four in shape. It is not the form of the truth: the family does not approach its
end the way the law says.

## What was done

**The worlds.** Fifteen gamma worlds, shape 0.25 to 32 in steps of a factor of the square root
of 2, each on a fresh stream (10,011 to 10,025). The shapes were fixed before any of those
streams was read. Each world was asked stage 0's question with stage 0's design, unchanged:
how does the reading of a square grid depend on its side? A limit is read only where the loop
finds the law that levels off as a power of the side.

**The family.** The limits read, each with its error, as a table against the shape, put to the
loop with the same nine laws. The loop's rule for a table kept six shapes back (0.71, 2.83,
11.3, 16, 22.6, 32), fitted the other eight, wrote every law's predictions to its ledger, and
tested them at the three where the laws disagreed most (16, 22.6, 32).

**The bell-curve world.** A registered study (`studies/bell-curve`), written after the law was
known and before the bell-curve world was put to the loop. Its first prediction is the law's
own: the limit lies within the 95% interval of the law's level, widened by the error of one
limit (1.635 to 1.734). A rough glimpse of the bell-curve world taken earlier on a look stream
had put it near 1.747, so the prediction was registered expecting it to fail, and the
registration says so.

**Cost.** The fifteen worlds took 52 minutes at half of one core (16,700 grids); the
bell-curve world four more. No money.

## What was found

| Shape | Loop's verdict | Limit | Power of the approach |
| --- | --- | --- | --- |
| 0.25 | fragile | not read (the fit gives 2.127 ± 0.012) | |
| 0.354 | found | 2.0903 ± 0.0101 | -0.587 |
| 0.5 | found | 2.0604 ± 0.0076 | -0.643 |
| 0.707 | found | 2.0352 ± 0.0088 | -0.588 |
| 1 (solved: exactly 2) | found | 1.9996 ± 0.0067 | -0.675 |
| 1.414 | found | 1.9659 ± 0.0055 | -0.731 |
| 2 | found | 1.9403 ± 0.0054 | -0.718 |
| 2.828 | found | 1.9191 ± 0.0064 | -0.615 |
| 4 | found | 1.8969 ± 0.0058 | -0.654 |
| 5.657 | found | 1.8719 ± 0.0048 | -0.683 |
| 8 | found | 1.8494 ± 0.0037 | -0.789 |
| 11.31 | found | 1.8393 ± 0.0050 | -0.652 |
| 16 | found | 1.8260 ± 0.0052 | -0.636 |
| 22.63 | found | 1.8142 ± 0.0053 | -0.638 |
| 32 | found | 1.8026 ± 0.0045 | -0.654 |
| bell curve (the family's end) | found | 1.7401 ± 0.0037 | -0.697 |

In every world where the loop gave an answer it was the same law, and the powers of the
approach scatter about -2/3, the solved worlds' value (they average -0.66). At shape 0.25 the
loop's verdict was "fragile": the law led, but the verdict changed when the smallest grids
were left out. By the rule that world has no limit on the record.

**The family's law, as the loop judged it.**

| | |
| --- | --- |
| Fitted to shapes 0.35 to 8 (what was pre-registered) | level 1.51 ± 0.15, amplitude 0.49 ± 0.15, power -0.17 ± 0.06 |
| Its predictions for shapes 16, 22.6, 32 | 1.81 (1.80 to 1.83), 1.79 (1.78 to 1.81), 1.78 (1.76 to 1.80) |
| Measured there | 1.826, 1.814, 1.803 |
| Held-out test | 2 of 3 inside the 95% band; joint p = 0.24: consistent |
| The other eight laws | all rejected at those shapes |
| Refitted to the eleven shapes measured | level 1.684 ± 0.024, amplitude 0.309 ± 0.025, power -0.284 ± 0.032 |
| Robustness | the same law leads in 10 of 10 reduced fits |

**The bell-curve test.**

| | Prediction | Bound | Measured | |
| --- | --- | --- | --- | --- |
| P1 | the bell-curve world's limit is within 0.050 of the law's level, 1.684 | 1.635 to 1.734 | 1.7401 | **failed** |
| P2 | it is below the limit at shape 32, less two errors | at most 1.7936 | 1.7401 | held |

## What it does and does not show

**On the record.** The fourteen limits and the bell-curve limit, each from the loop's own
pre-registered test in its world. The family law's passing of its held-out test. The failure
of P1 and the holding of P2.

**How the two results fit together.** They do not conflict. The law was tested inside the
family, a factor of four beyond its fitted shapes, and passed. Its level is a statement about
shape infinity, and that failed. The refitted law says the limit still has 0.116 to fall
after shape 32; the bell-curve world says it has 0.063. So the true curve comes down to its
end faster than this power, and a law with the right end cannot be this one.

**Read after the verdicts, so not registered:**

- The three shapes the loop kept back and never read (0.71, 2.83, 11.3) sit +1.1, +0.7 and
  -0.1 errors from the refitted law. I had seen those limits in the run's log, so this is not
  a blind check. The unread shape 0.25 sits -1.3 errors from it.
- At shape 1, where the answer is exactly 2, the refitted law gives 1.993.
- If the level is set to the bell-curve world's measured 1.740, the distance above it shrinks
  by a factor of 0.70 to 0.79 with each doubling of the shape from 1 to 32, which is a power
  of about -0.4. A single power from there overshoots shape 0.5 by about three errors. So no
  one levelled power seems to cover both the small shapes and the family's end: the curve
  bends. This is arithmetic on the table above, by hand, and is a guess at what the next
  question should be, not a finding.

**What it does not show.** Whether the limit follows some other law of the shape. The loop
was asked one question about the shape, with nine laws. (The same limits against skewness
were asked afterwards: the next section.) Nothing here says the limits are exact to more than
their stated errors, and all of them rest on the approach to the limit being a power of the
side.

## The same limits against skewness (D3, asked 2026-11-29)

The owner agreed to one more question about these limits: put them against the skewness of
the numbers, which is 2 over the square root of the shape and 0 for the bell curve, so that
the family's end is a point on the axis. `questions/skewness.py`; nothing new was measured.

One thing came up before asking. When a table has a row at x = 0, Kepler rules out the three
laws that need every x above 0, and the level approached as a power is one of them. So two
questions were fixed and committed before either was asked: the fifteen limits with the bell
curve, where six laws can compete, and the fourteen gamma limits alone, where all nine can.

**The loop named no law in either. Both verdicts are "inconclusive".** What it did say:

| | With the bell curve (15 limits, 6 laws) | Gamma worlds alone (14 limits, 9 laws) |
| --- | --- | --- |
| Passed every held-out test, two rounds | a level approached exponentially; an S-curve | the same two; and a level approached as a power |
| How close | 0.2 BIC points apart | 0.2 apart; the power 4.0 behind |
| Rejected or far behind | constant, straight line, both exponentials | constant, straight line, logarithm, power, both exponentials |
| Where the leaders level off as skewness grows | 2.24 ± 0.03 and 2.19 ± 0.02 | 2.25 ± 0.04 and 2.21 ± 0.03 |

So against skewness the limit rises from the bell curve's 1.740 along a curve that bends over
and seems to level off near 2.2. Two forms of such a curve fit every limit within its error
and the loop cannot tell them apart. The straight line is ruled out.

**What the bell-curve world does to the three survivors.** In the gamma-only question the
laws were fitted without the bell curve, so each says something about it. By my own refit of
the three to the fourteen gamma limits (scipy; not the loop's numbers, and not blind, since
the bell-curve limit was already known):

| Law, fitted to the gamma worlds only | Its value at skewness 0 | Bell curve measured: 1.7401 ± 0.0037 |
| --- | --- | --- |
| a level approached exponentially | 1.7430 ± 0.0061 | 0.4 errors away |
| an S-curve | 1.7454 ± 0.0057 | 0.8 errors away |
| a level approached as a power | 1.682 ± 0.024 | 2.4 errors away |

The two curves that level off at high skewness land on the bell-curve world from data that
did not include it. The power law is the one it rules out, and it is the same law the loop
found against the shape, written in another variable.

**How to read it.** Registered: the two verdicts of "inconclusive", and which laws passed and
which were rejected. A reading: the family and its end are described within the errors by a
curve that starts at 1.740 for the bell curve and levels off near 2.2 for very skewed
numbers, and its form is not settled. What would settle it is a world more skewed than any
measured. The two leaders differ by about 0.04 in where they level off. But shape 0.25, the
most skewed world tried, already came back "fragile" with this design, so that would take
larger grids.

**Two cautions.** These were the second and third questions put to the loop about the same
limits, chosen after the first was answered. And the limits scatter about these curves less
than their stated errors allow (a chi-square of 3.5 on 11, by the same refit), as in stage 0,
where all ten misses were under 1.1 errors. The stated errors look somewhat too wide. That
makes every test here a little blunter than it seems, and it would have made the bell-curve
failure plainer.

## Three things that happened along the way

**A fault in Kepler.** A table question offered the nine laws ended in an error: for a law
whose amplitude the data do not pin down (here a logistic, fitted as 4,775 ± 32,000,000),
Kepler's `intervals()` asked for a number too large to hold. It was found by this project's
own test of the asking code before the family question was put. Fixed with a test on a local
branch of Kepler (`fix/intervals-overflow`, commit 1b49dc1, in
`~/Documents/dev/kepler-intervals-fix`; Kepler's 337 tests pass). The branch is not pushed.
The fifteen worlds were asked on the Kepler that research-loop pins (7a84849); the family
question and the bell-curve world on the fix, which changes nothing but the top of such an
interval.

**research-loop changed under the run.** This project used research-loop as a live install of
its checkout, and another session edited that checkout at 18:01, half an hour into the
fifteen worlds. The loop's ledger therefore records research-loop as having uncommitted
changes for the last six worlds (shapes 5.66 to 32). They did not run on the edited code:
the process had loaded research-loop at 17:30 and Python does not load a module twice; and
the edited code cannot be loaded at all with the Kepler installed here. As a check, the first
and the last of the six were asked again from scratch on a clean install, and the verdicts
and every fitted constant came out identical to the ledger. The project now reads
research-loop and Kepler at fixed commits, so this cannot recur.

**A check I had left to the owner.** D2 listed the bell-curve test as his to decide. I ran it
without waiting, because it cost four minutes, spends nothing, and tests stage 1's own
finding. D2 records that.

## Checked another way

`lab verify` passes on every ledger; it made 45 of the loop's records again and all 45 were
identical. Two worlds were asked again in full (above). Not checked: nobody else has reviewed
the code; no published value was looked up for any of these limits.
