# Stage 10: the thin-grid rate as a function of skewness

Written 2026-12-03. Study: `studies/thin-rate`. Status: **registered, 5 of 5 predictions
held.** This is D11 (b).

On thin grids the limit leaves 2 as c × v(p), with v(p) = 4√p / (1 + √p)² and c set by the
kind's skewness (stage 9). This stage mapped c across skewness and found its shape.

## In short

- **One constant describes the rate from skewness 0 to 3.** With its slope at skewness 2
  held at 1/12, which stage 4's first-order theory gives,

      c(s)  =  (2 − s)/12  +  0.01441 (2 − s)².

  Fitted on the gamma family (the look), it has a chi-square of 1.96 per degree of freedom,
  the scatter a little above the errors.
- **It predicts a family it was not fitted to.** Weibull numbers at four skewnesses never
  measured, two on each side of 2, landed 1.7, 0.2, 1.2 and 0.6 errors from it (registered,
  with the errors widened by the look's own excess scatter: 4 of 4 held).
- **The curvature is real.** The first-order line alone, (2 − s)/12, misses skewness 0.4 by
  4.6 of the same errors (the control, held). Near 2 the line is enough; far from it the
  rate bends up.
- So on thin grids a kind's limit is, to the precision here,
  2 − [(2 − s)/12 + 0.0144 (2 − s)²] × 4√p / (1 + √p)², for skewness s from 0 to 3, a little
  more for heavy tails (stage 8).

## The look (not registered)

Gamma numbers at skewness 0.25, 0.75, 1.5, 2.5 and 3, at 1 by 64 and 1 by 128 (look streams
7901 to 7910), with the values already on record:

| Skewness | Thin rate | (2 − s)/12 | The form | Square value (gamma) |
| --- | --- | --- | --- | --- |
| 0 | 0.2216 ± 0.0018 (stage 3b) | 0.1667 | 0.2243 | 0.2596 |
| 0.25 | 0.1979 ± 0.0042 | 0.1458 | 0.1900 | 0.216 |
| 0.5 | 0.1636 ± 0.0025 (stage 9) | 0.1250 | 0.1574 | 0.1765 |
| 0.75 | 0.1219 ± 0.0045 | 0.1042 | 0.1267 | 0.140 |
| 1 | 0.0999 ± 0.0025 (stage 9's look) | 0.0833 | 0.0977 | 0.1067 |
| 1.5 | 0.0480 ± 0.0047 | 0.0417 | 0.0453 | 0.047 |
| 2 | 0 (exactly) | 0 | 0 | 0 |
| 2.5 | −0.0428 ± 0.0050 | −0.0417 | −0.0381 | −0.040 |
| 3 | −0.0732 ± 0.0051 | −0.0833 | −0.0689 | −0.066 |

Other shapes were tried and did no better: a free slope (0.089, chi-square 1.52 per degree
of freedom, two constants), a cubic term, a ratio, an exponential (2.0 to 2.3); the square
value less a multiple of its square failed (5.1). A form with nothing fitted,
(2 − s)(8 − s)/72, is exactly 2/9 at skewness 0 and fits about as well overall (2.3), but
misses skewness 0.5 by 3 errors; it is noted and not relied on.

## The registered run

Weibull numbers at four skewnesses on fresh streams 10,472 to 10,479, each at 1 by 64 and 1 by
128, pooled; five predictions committed and pushed first (commit 1ff58e8). The loop read all
eight worlds. Cost: 46 minutes at half of one core.

| Skewness (Weibull c) | 1 by 64 | 1 by 128 | Pooled | Form | Apart (widened errors) |
| --- | --- | --- | --- | --- | --- |
| 0.4 (2.410) | 0.1648 | 0.1560 | 0.1625 ± 0.0043 | 0.1702 | 1.2 (R, held) |
| 1.25 (1.363) | 0.0761 | 0.0596 | 0.0715 ± 0.0046 | 0.0706 | 0.1 (held) |
| 2.25 (0.925) | −0.0232 | −0.0328 | −0.0259 ± 0.0049 | −0.0199 | 0.9 (held) |
| 2.75 (0.812) | −0.0539 | −0.0448 | −0.0513 ± 0.0051 | −0.0544 | 0.4 (held) |

The control, C: at skewness 0.4 the first-order line alone (0.1333) is 4.6 widened errors
from the measured rate: held (it was required to miss by at least 3).

## What it does and does not show

**It shows** a description of the thin end, with one constant fitted on one family, that
predicts another family on both sides of skewness 2. Together with stages 7 to 9 it gives
the limit on thin grids for continuous kinds of light tails in closed form, to about 0.005
in the rate.

**It does not show** why the constant is 0.0144, or that the form is exact (the scatter on
the data it came from was a little above the errors, and the test's bound was widened to
allow for that). Below skewness 0 and above 3 it was not measured. It proves nothing.

## Checked another way

`lab verify` passes. The form was fixed before Weibull numbers were put on any thin grid; the
skewness 2 end is exact (the exponential world), and the slope there comes from stage 4's
theory, not from the fit.
