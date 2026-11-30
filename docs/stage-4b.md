# Stage 4, continued: the argument away from the solved world

Written 2026-11-30. Study: `studies/slope`. Status: **registered, 9 of 9 predictions held.**
This is D6 (a).

Stage 4's formula rests on one argument: change every number in a grid a little, and the
best total changes, to first order, by the change along the best path. At the exponential
world that argument passed a registered test. But there what the best path collects is a
theorem, so the test could not say whether the argument works anywhere else. If it does
not, stage 4 is a fact about one point. This stage asked it away from that point.

## In short

- **The argument works away from the solved world.** In the gamma family, the slope of the
  limit against the shape follows from what each world's own best path collects, with
  nothing fitted and no limit put in. At three shapes nothing had measured (0.6, 3.4 and
  19), the predicted slopes were −0.0801, −0.0677 and −0.0359. The slopes measured from
  fresh limits either side were −0.0827, −0.0686 and −0.0408. That is within 0.7, 0.3 and
  2.0 errors, against a registered bound of 3.
- **It has to be the world's own best path.** The same prediction made with the exponential
  world's best-path numbers (what stage 4's formula uses) gives −0.0528, −0.0901 and
  −0.0514, and misses by 9.3, 8.1 and 4.4 errors. Made with size-biased numbers it is
  further off still at the small shapes (+0.051 at shape 0.6).
- **What the best path collects changes from world to world.** The path leans on a kind's
  largest numbers less as the shape grows: on the exponential scale, its average excess over
  4 is 0.156 at shape 0.6, 0.147 at shape 1 (the theorem's value), 0.127 at 3.4 and 0.113
  at 19.
- **A check of the measurement held too.** Twice the average levelled number on a world's
  best path is that world's limit. The fresh paths gave it within 0.5, 1.2 and 1.6 errors of
  the fresh limits.

So the first-order argument is not a fact about one solvable point. Along the gamma family
it explains the whole curve that stage 1 measured, one slope at a time. What it needs is a
measurement of the world's own best path, which a grid gives and no theorem does.

## The prediction

Stage 1 measured the gamma family's limit at fifteen shapes. The curve falls from 2.08 at
shape 0.35 through 2 at shape 1 to 1.80 at shape 32. The argument predicts how steeply it
falls at any shape, from a different measurement altogether.

Write a gamma number of shape k as Q_k(E), where E is its cumulative hazard (a fraction
exp(−E) of the kind exceeds Q_k(E)), and level it: X_k(E) = (Q_k(E) − k) / √k. Move the shape
a little and keep every cell's E. Each number moves by the change in X_k(E), and by the
argument the limit moves by twice the average of that change over the numbers on the
world's best path. Per unit of the logarithm of the shape:

    slope(k)  =  2k × average over the best path's numbers of  dX_k(E)/dk.

The derivative is worked out exactly from the kind; the average is taken over the numbers on
the middle half of the best paths of square grids of side 250 to 4,000, and carried to an
endless grid as stage 4 did. At shape 1, where the path's numbers are known, the formula must
give −1/12 (stage 4), and it gives −0.083333.

## The look

On look streams, at shapes stage 1 had measured on both sides (not registered):

| Shape | Predicted from the world's own best path | Stage 1: smooth curve | Stage 1: the two neighbours | Control: the exponential world's path numbers |
| --- | --- | --- | --- | --- |
| 1 | −0.0832 ± 0.0014 | −0.0840 ± 0.0010 | −0.0881 ± 0.0036 | −0.0833 |
| 0.5 | −0.0781 ± 0.0017 | −0.0775 ± 0.0028 | −0.0738 ± 0.0041 | −0.0369 |
| 2 | −0.0771 ± 0.0009 | −0.0784 ± 0.0011 | −0.0762 ± 0.0031 | −0.0955 |
| 8 | −0.0510 ± 0.0005 | −0.0505 ± 0.0010 | −0.0524 ± 0.0026 | −0.0713 |

The identity was within 1.4 errors at three shapes and 2.3 errors low at shape 0.5, which
is why the registered run took its paths up to side 4,000.

## The registered run

Three fresh shapes, with fresh paths (streams 10,423 to 10,425) and nine fresh worlds at each
shape and a factor √2 either side (streams 10,426 to 10,434, 200 grids at each side). The
nine predictions were committed and pushed before any of it existed (commit 977e748). The
loop read all nine limits. Cost: 68 minutes at half of one core.

| Shape | Predicted | Measured | Apart | Control | Control apart |
| --- | --- | --- | --- | --- | --- |
| 0.6 | −0.0801 ± 0.0013 | −0.0827 ± 0.0027 | 0.7 errors (S1, held) | −0.0528 | 9.3 errors (N1, held) |
| 3.4 | −0.0677 ± 0.0006 | −0.0686 ± 0.0020 | 0.3 errors (S2, held) | −0.0901 | 8.1 errors (N2, held) |
| 19 | −0.0359 ± 0.0002 | −0.0408 ± 0.0017 | 2.0 errors (S3, held) | −0.0514 | 4.4 errors (N3, held) |

"Apart" counts the predicted and measured slopes' errors together with an allowance of
0.0017 for the bend of the curve over a factor of 2 (set before the run from stage 1's
curve; see `BEND`). The control's distance counts the measured slope's error and the
allowance.

The nine limits: 2.0710, 2.0422, 2.0136 (shapes 0.42, 0.6, 0.85); 1.9297, 1.9069, 1.8822
(2.40, 3.4, 4.81); 1.8337, 1.8181, 1.8054 (13.4, 19, 26.9); each ± 0.0008 to 0.0014.

The identity: twice the average levelled number on the path, 2.0409, 1.9046 and 1.8207,
against the limits 2.0422, 1.9069 and 1.8181 (I1 to I3, held at 0.5, 1.2 and 1.6 errors).

## Read after the verdict, so not registered

- The worst of the three is shape 19, two errors off, with the measured slope steeper than
  predicted. Of its two fresh neighbours, the one at 26.9 lies on stage 1's curve and the
  one at 13.4 is 0.0024 above it, about two of its errors. A difference that size is what
  chance gives one time in twenty or so, and nothing here says more than that.
- What the best path collects, on the exponential scale (fresh paths, endless grid):

  | Shape | Average E | Excess over 1 | over 2 | over 4 | over 6 |
  | --- | --- | --- | --- | --- | --- |
  | 0.6 | 1.9965 | 1.1593 | 0.6251 | 0.1559 | 0.0336 |
  | 1 (the theorem) | 2 | 1.1496 | 0.6090 | 0.1465 | 0.0310 |
  | 3.4 | 1.9896 | 1.1192 | 0.5714 | 0.1270 | 0.0250 |
  | 19 | 1.9724 | 1.0889 | 0.5376 | 0.1126 | 0.0214 |

  Errors are 0.0004 to 0.0015. The path's numbers move steadily away from the theorem's as
  the shape moves from 1, in opposite directions on the two sides. What form they take
  outside the exponential world is not known and was not looked for.
- Size-biased numbers give +0.0508, −0.0470 and −0.0350 at the three shapes. At shape 19 that
  is closer to the measured slope than the prediction is; this is why the registration used
  the exponential world's path numbers as the control and not these.

## What it does and does not show

**It shows** that, in the gamma family, the slope of the limit is what the first-order
argument says it is, computed from the world's own best path, at six shapes besides the
solved one (three in the look, three registered), and that a wrong path measure gives
a wrong slope. So stage 4's argument is a way of reading the whole family, not only its
neighbourhood of 2.

**It does not show** that the argument holds for every kind, or along other families; nor
does it give the path's numbers in closed form anywhere but at the exponential world, so the
slope cannot be predicted without simulating the world's paths. It does not prove anything:
the argument's derivative is assumed to exist at each shape (the same assumption stage 4
made at shape 1), and these tests are evidence that it does.

## Checked another way

`lab verify` passes. The derivative of the kind was checked at two step sizes (they agree to
four decimals) and at shape 1 against the exact −1/12. The identity is an independent check
of the path measurement at each fresh shape. Not checked: nobody else has reviewed this
stage, and the path measurement uses the same code as stage 4's (`gridpaths.geodesic`),
which is tested against every path listed out on small grids.
