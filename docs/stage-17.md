# Stage 17: the tails' effect across skewness, on the square

Written 2026-12-05. Study: `studies/lower-sweep` (a look on look streams 8015 to 8029;
nothing registered). This is D16 (b), followed by D16 (d), a second independent review of
stages 15 and 16 (docs/review-2026-12-05-b.md).

## In short

- **The question.** At skewness 0 on the square a longer lower tail reads higher (stage 16,
  registered). A look at skewness 1.3 suggested the opposite. Where does it turn?
- **The design.** The same three lower halves (uniform, half-normal, exponential) under one
  exponential upper half, at skewness 0.3, 0.6, 1.0, 2.0 and 2.5. That is fifteen two-piece
  kinds, with skewness 0 and 1.3 from stage 16.
- **What it showed.** The share per unit of lower reach (the smallest of 4,096 numbers against
  the gamma kind's of the same skewness) falls steadily and changes sign near skewness 0.6:

  | skewness | 0 | 0.3 | 0.6 | 1.0 | 1.3 | 2.0 | 2.5 |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | share | +0.0066 | +0.0037 | +0.0002 | −0.0027 | −0.0036 | −0.0020 | −0.0034 |
  | ± | 0.0006 | 0.0005 | 0.0005 | 0.0005 | 0.0006 | 0.0008 | 0.0027 |

- **At skewness 2.** Two kinds with long lower tails read 0.0014 and 0.0036 below 2, where the
  exponential kind of the same skewness reads exactly 2. The one with a short lower tail
  reads 2.0001.
- **What it cannot say.** Within each skewness the three kinds' upper reach, after levelling,
  grows with their lower one. "The lower tail" here means the two together, with the upper
  part removed at its share at skewness 0, an assumption. Telling the tails apart away from 0
  needs kinds whose upper half also varies.

## The look

Each kind's b solves its skewness to 1e-6. Each world was measured with 100 grids at each side
from 100 to 4,800 and read with the power fixed. Against stage 14's cubic, with the upper
reach's part (0.0010 per unit) removed:

| Skewness | Lower half | Found − cubic | Upper reach | Lower reach |
| --- | --- | --- | --- | --- |
| 0.3 | uniform | −0.0047 | +1.00 | −1.24 |
| 0.3 | half-normal | +0.0033 | +1.45 | +0.64 |
| 0.3 | exponential | +0.0103 | +1.90 | +2.40 |
| 0.6 | uniform | −0.0041 | +0.91 | −0.81 |
| 0.6 | half-normal | −0.0021 | +1.25 | +0.92 |
| 0.6 | exponential | +0.0016 | +1.60 | +2.56 |
| 1.0 | uniform | −0.0012 | +0.71 | −0.35 |
| 1.0 | half-normal | −0.0051 | +0.93 | +1.15 |
| 1.0 | exponential | −0.0049 | +1.18 | +2.62 |
| 2.0 | uniform | +0.0001 | +0.02 | +0.06 |
| 2.0 | half-normal | −0.0014 | +0.07 | +0.87 |
| 2.0 | exponential | −0.0036 | +0.14 | +1.76 |
| 2.5 | uniform | −0.0035 | −0.32 | −0.05 |
| 2.5 | half-normal | −0.0018 | −0.31 | +0.25 |
| 2.5 | exponential | −0.0025 | −0.30 | +0.62 |

Each is good to about ±0.0015.
- At 0, 0.3, 1.3 and 2.0 the three kinds at each skewness lie on a line through the gamma
  kind (chi-square at most 4.4 over 2).
- At 0.6 they do not (18.4). They still rise with the lower reach (−0.0041, −0.0021,
  +0.0016), but along a line that passes about 0.003 below the cubic at zero reach, not
  through the gamma kind.
- At 1.0 (8.4) the half-normal and exponential lower halves read alike.
- At 2.5 the reaches hardly differ, so the share there is barely measured.

## What it does and does not show

**It shows**, as a look, that the effect of lengthening the lower half of these kinds turns
from raising the limit at skewness 0 to lowering it from about 1 on. It changes sign near 0.6,
smoothly. It also shows a kind of skewness 2 reading below 2 by up to 0.004 when its lower
tail is long.

**It does not show** that this is the lower tail acting alone. The upper reach moves with it
here, and its part was removed at a share measured only at skewness 0. It is not registered,
and the 0.6 and 1.0 sets do not fit a line through the gamma kind. The middle of stage 15,
where 13 kinds on record read on the cubic whatever their tails, had small lower-tail
differences. That fits a share near 0 around 0.6 to 1, but this look does not test it. It
proves nothing.

## A design that would tell the tails apart

At skewness up to about 1.2, a second family with a different upper half (half-normal, which
reaches skewness up to 1.64 in this kind, or the generalized normal half, to 1.20) under the
same three lower halves would give six kinds at each skewness. Their upper and lower reaches
would no longer move together, so a two-term fit at each skewness separates the tails. At 0.3,
0.6 and 1.0 that is nine more worlds, about 45 minutes as a look.

## Checked another way

Not reviewed independently; it is a look. Every figure here is printed by
`studies/lower-sweep/look.py read` from its committed measurements (`measured.json`) and stage
16's. The kinds' skewness was solved to 1e-6 and their reaches use the same code as stage 16's
registered rule.
