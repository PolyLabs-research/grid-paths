# The limits' errors, and a sharper way to read a limit

Written 2026-11-30. Study: `studies/errors`. Status: **registered, held (8 of 8 predictions).**
This is D4 (d).

## In short

- **The loop's stated errors are about a fifth too wide, not a half.** On the solved world's
  exact twin, 95 limits read by the loop spread by 0.0053 where their stated errors average
  0.0066. I had guessed "about half again too wide" from three small sets of grid results;
  that was an overestimate.
- **There is a limit about four times sharper, and it is honest.** The loop leaves the power
  of the approach free. Taking it as known (-2/3) makes the limit one constant of a
  straight-line fit. On 300 fresh draws of the twin it averaged 2.0001 with an error of
  0.0017 that matched its real spread, and on four fresh solved grid worlds it read 2 within
  two errors each.
- **It rests on one assumption, which its own fit cannot check, and which was checked another
  way.** A world approaching its limit with a different power would fit just as well and give
  a wrong limit. But where the shortfall of the reading shrinks as the side to the power
  -2/3, so does the spread of the readings from grid to grid. In the 22 unsolved worlds
  measured so far that spread shrinks with a power of -0.666 on average, and no world is more
  than 1.4 errors from the solved world's value.

From here on a world's limit is quoted with the power fixed, and the loop's limit beside it.
The loop still decides whether a world's limit may be read at all.

## What the loop's errors look like

From the 100 askings of the twin made when stage 0 was sized (look streams). The truth is 2.

| | |
| --- | --- |
| Limits read | 95 of 100 |
| Their average | 1.9992 |
| Their spread | 0.0053 |
| The loop's stated error, on average | 0.0066 |
| Within one stated error of 2 | 78% (68% if the errors were exact) |
| Within two | 96% (95%) |

A limit and its stated error move together (correlation 0.95): a fit that comes out low also
comes out sure of itself. That is why the misses lean low and are not symmetric.

## The limit with the power fixed

The mean reading at side N is fitted as

    limit + a * N^(-2/3) + d / N

with each side's mean weighted by its own standard error (`gridpaths.limits`). The term in
1/N is needed: without it the limit is biased low by about one of its own errors.

**The registered run.** The predictions were committed and pushed before the run (commit
447a957).

| | Prediction | Bound | Measured | |
| --- | --- | --- | --- | --- |
| T1 | on 300 fresh draws of the twin, the limits average within 0.0004 of 2 | 1.9996 to 2.0004 | 2.0001 | held |
| T2 | their misses have a root mean square of at most 1.15 | at most 1.15 | 1.03 | held |
| T3 | at least 92% are within two of their errors | at least 0.92 | 0.933 | held |
| T4 | they spread by at most 0.0020 | at most 0.0020 | 0.0017 | held |
| G1 | no fresh solved grid world is more than 3 errors from 2 | at most 3 | 1.89 | held |
| G2 | the four average within 0.0027 of 2 | 1.9973 to 2.0027 | 1.9993 | held |
| S1 | over the 22 unsolved worlds the spread's power averages within 0.012 of the twin's -0.661 | -0.673 to -0.649 | -0.666 | held |
| S2 | no unsolved world's is more than 3.5 errors from it | at most 3.5 | 1.43 | held |

The four fresh solved grid worlds read 1.9969 ± 0.0016, 1.9968 ± 0.0019, 2.0030 ± 0.0017
and 2.0005 ± 0.0017.

**Cost.** 14 minutes at half of one core. No money.

## What it rests on

The fit cannot tell whether the power is right. Worked out on made-up runs with the solved
world's errors: if a world approached its limit with a power of -0.60, this limit would come
out low by 0.0019, about one of its errors; with -0.55, by 0.0036; with -0.50, by 0.0057.
In none of those cases does the fit's own measure of misfit rise at all.

So the check has to come from elsewhere, and S is that check. The spread of the readings and
the shortfall of their mean are the same fluctuation seen two ways, and should shrink with
the same power. In every one of the 22 unsolved worlds the spread's power is within 1.4 of
its errors of the solved world's, and the average is -0.666 ± 0.004. A power of -0.60 would
have missed by seventeen errors.

That is strong evidence that the power is the same in these worlds as in the solved ones. It
is evidence about the spread, carried over to the mean by an argument, and not a measurement
of the mean's own power, which the loop's free fit gives only to about ±0.06 per world.

## Read after the verdict, so not registered

- Three of the four fresh solved grid worlds are between 1.7 and 1.9 errors from 2, which is
  more than one would expect of four. The twelve solved worlds read the same way in the look
  were calmer than expected (none past 1.7). All sixteen together have a root mean square
  miss of 1.08, which is what honest errors give. I read the four as chance, and note it.
- Read this way, every world measured so far is in `lab/sharp.json` (`questions/sharp.py`).
  Those limits were all first seen through the loop, so nothing in that table is a
  prediction.

## What changes

- **A world's limit** is now the limit with the power fixed, with its own error (about
  0.0011 to 0.0022). The loop's limit and stated error are kept beside it.
- **Whether a limit may be read** is still the loop's verdict: found, and the law that
  levels off as a power of the side. That rule is unchanged from the plan.
- **The loop's stated errors** are left as they are. They are a little wide, which is the
  safe side, and correcting them would mean changing code that stage 0 checked.
- **What the loop cannot do.** It cannot fit a law with one constant held at a known value,
  which is all the sharper limit is. That is worth adding to research-loop; here it is done
  outside the loop, in a registered study.

## Checked another way

The limit with the power fixed is twenty lines of straight-line fitting, tested on made-up
runs whose limit is known, including the case where it must go wrong
(`tests/test_limits.py`). `lab verify` passes. Not checked: nobody else has reviewed it.

## Added 2026-11-30: where the sharpness comes from

Not registered; found while building a feature for research-loop.

The limit with the power fixed does two things the loop's limit does not: it holds the power
at -2/3, and it weights each side's mean by that side's own error. The readings scatter
thirteen times more at side 100 than at side 4,800 while their mean moves by a tenth, and
the loop's fit, which takes one scatter for every side on the scale it fits on, does not
give the large sides the weight they have earned.

Taken apart on the twelve solved worlds on record (the truth is 2):

| How the limit is read | Its error | Limits average | Misses, root mean square |
| --- | --- | --- | --- |
| the loop: power free, one scatter for every side | about 0.007 | 2.002 | 0.6 |
| power free, each side weighted by its own error | 0.0029 | 2.0008 | 0.88 |
| power held at -2/3, with the 1/side term, weighted the same way | 0.0018 | 2.0001 | 0.85 |

So more than half of the gain is the weighting, which assumes nothing about the power. A
limit read that way is good to about 0.003, and every result in stage 2 and after that was
quoted with the power held would stand at that precision too: the differences they rest on
are 0.004 at the least and mostly ten times that.

The middle row leans a little high (2.0008, with fitted powers averaging -0.644 where the
truth is -2/3): leaving out the 1/side term does that. It is inside its errors.
