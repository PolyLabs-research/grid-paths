# Where we're up to

Written 2026-11-29. For whoever picks this up next, person or model: what exists, what has been
established, what is open, and how to carry on. Brought up to date at the end of every study.

## In one paragraph

Stages 0 to 17 are done (2026-11-29 to 12-05). The instrument reads solved worlds right, and a
limit four times sharper than the loop's has been checked and is now the one quoted. Across
56 unsolved kinds on the square (some in up to fifteen further directions) and the solved
worlds: the direction of a kind's hazard says which side of 2 its world reads (53 kinds,
none on the wrong side, including the ones chosen to break it, and in every direction of
travel measured); for continuous kinds that lean right, skewness predicts the limit to
0.003; at skewness 0 the tails decide on the square and stop mattering on thin grids;
whole-number kinds read lower. Stage 4 found why the hazard rule holds near the solved
world: a formula with nothing fitted gives a kind's limit there to first order, from the
numbers the solved world's best path collects (a published theorem), and it passed a
registered test on eight fresh kinds and four oblong worlds; and the same argument, using
each world's own best path, gives the slope of the gamma family's curve at shapes far from
the solved one (stage 4b, registered, 9 of 9). In whole-number worlds, where best paths
tie, the same argument works through the cells on some best path, not through any one best
path (stage 5, registered, 12 of 12), resting on an exact identity proved here. What the
geometric world's best path collects, which the literature asks, has a close form here with
nothing fitted, good to about 1% but not exact (stage 5b, 3 of 4 registered fits). Why
whole-number kinds read below the skewness curve is mostly the ruler: rounding a kind to
whole numbers hardly moves its limit but moves its skewness (stage 6, 11 of 13). On thin
grids continuous kinds of no skew leave 2 at nearly one rate, a little higher for heavy
tails (stages 7 and 8), and kinds of one skewness meet there (stage 9) at a rate
(2 − s)/12 + 0.0144 (2 − s)² that predicted a family it was not fitted to (stage 10, 5 of
5). Put as a hypothesis (D12), one parabola in the skewness covers every direction: the
first-order line plus a curvature read off the bell curve in the same direction predicted six
fresh worlds, square to 1 by 22.6, within about 0.003 (stage 11, 8 of 8), close but not shown
exact. Whole-number kinds follow it through their jittered partners (stage 12, 8 of 8).
At skewness 0 on the square the first-order score carries light tails (stage 13, but not
power tails, and the effect does not fade fast); above skewness 2 one cubic term carries
the limit off the square but not on it (stage 14). On the square, heavier far tails read
higher at a given skewness. One measure of the far tail (stage 15, 5 of 8) got the
direction right at both ends, the sizes for some kinds only. At skewness 0 the tails' effect
is mostly the lower tail's, registered with mirrored kinds (stage 16, 8 of 8); away from 0
which tail acts is not known, and a look finds the combined share turning sign near
skewness 0.6 (stage 17). Two independent reviews (stages 11 to 14, 15 to 16) found no wrong
verdict and corrected the write-ups. The law as it stands is docs/law.md, checked by an
independent review (docs/review-2026-12-05.md). The set of all best paths in the geometric world has a form
with nothing fitted that held at every fresh value tried (stage 5c, 14 of 14), down to about
q = 0.18 (stage 5d). Nothing
found in the literature
states the hazard rule or the formula. A note to a specialist is drafted and on hold by
the owner's word (D5, D7). The repository is public since 2026-11-30 (D7). D6's (a) and (b)
are done (stages 4b and 5); D7's (a) and (b) are done (stages 5b and 6); D8's thin-end test
is done (stage 7), the licence is in, and the repository installs for anyone (research-loop
was made public 2026-12-01). D9: a report of the whole project, docs/report.md. D12: the
hypothesis of stage 11. D13: stages 12 to 14.

## How to resume

1. `uv sync`, then `uv run pytest -q`, `uv run lab status` and `uv run lab verify`.
2. Read `docs/plan.md` and the last entries of `docs/decisions.md`.
3. The next step waits on D17. A new world's limit is two calls:
   `gridpaths.asking.world_limit(questions, lab, id, kind, stream, **settings)` asks the loop
   (and takes `proportion=` for a grid that is not square), and
   `gridpaths.limits.fixed_power_limit(by_side(records_of(lab, id)))` reads the sharper limit
   from the same runs. `studies/rivals/study.py` is the pattern. `python questions/sharp.py`
   lists the square worlds of stages 0 to 2b (not yet those of `studies/shape`,
   `studies/strip` or `studies/collected`, whose limits are in their own records).
   `gridpaths.firstorder.score(kind, proportion, **settings)` is the first-order formula
   and `lower_bound` the bound; `gridpaths.geodesic.best_path` finds a grid's best path.

## Established

- **The instrument reads the solved worlds right** (registered, held 11 of 11;
  `studies/instrument`, docs/stage-0.md). A world's limit is good to about 0.008, a family's
  common level to about 0.003, and a trend of 0.1 per unit of a knob is seen at ten errors.
- **The limit in fourteen gamma worlds and in the bell-curve world** (each by the loop's own
  held-out test; `lab/`, `studies/bell-curve`, docs/stage-1.md). It falls steadily with the
  shape: 2.090 at shape 0.35, 2.000 at the solved shape 1, 1.803 at shape 32, 1.740 for the
  bell curve.
- **A law for the gamma family over shapes 0.35 to 32** (the loop's verdict "found";
  docs/stage-1.md): limit = 1.684 + 0.309 × shape^(−0.284). Fitted to shapes up to 8 it
  predicted 16 to 32, and the other eight laws on offer were rejected.

- **Against skewness the loop names no law** (two verdicts of "inconclusive";
  `questions/skewness.py`, docs/stage-1.md). Two curves that level off near 2.2 pass every
  held-out test and cannot be told apart; a straight line is rejected.

- **The direction of a kind's hazard says which side of 2 its world reads** (registered, held
  10 of 10; `studies/hazard`, docs/stage-2.md). Falling: above 2. Rising: below 2. No memory:
  2. All 22 worlds with a falling or rising hazard measured so far are on the predicted side
  by four errors or more. A conjecture, not a proof.
- **No plain property decides the limit** (a reading of registered results;
  `studies/hazard/look.py`): skewness, kurtosis and the larger of two all fail, by 4 to 9
  errors, on the geometric worlds.

- **A limit with the power fixed is honest and four times sharper** (registered, held 8 of
  8; `studies/errors`, docs/errors.md). It assumes the approach goes as the side to the power
  -2/3; the spread of the readings bears that out in 22 unsolved worlds.
- **The hazard rule on its hardest cases, two published answers, the skewness curve for
  continuous kinds, and the order of the tails at skewness 0** (registered, 16 of 18 held;
  `studies/rivals`, docs/stage-2b.md).
- **The shape of three unsolved worlds from the square to 1 by 32** (registered;
  `studies/shape`, docs/stage-3.md): steadily toward 2, never across it.
- **Thin grids, down to 1 by 181** (registered, 12 of 17 held; `studies/strip`,
  docs/stage-3b.md). Solved worlds read 2 there. The bell-curve and uniform worlds go on
  rising (1.943 and 1.938 at 1 by 181) and read the same within 1.3 errors at five
  proportions; laplace numbers join them at 1 by 16 and 1 by 32. Gamma numbers of shape 2
  follow the bell-curve world's shape, rescaled, within 0.003.
- **What the exponential world's best path collects** (registered, 5 of 6 held;
  `studies/collected`, docs/stage-4.md): a quarter, a half, a quarter mixture of sums of one,
  two and three exponential numbers, as Martin, Sly and Zhang proved; on fresh grids the
  average is 2.0002 ± 0.0010 and the spread squared 2.489 ± 0.010.
- **A formula for the limit near the exponential kind** (registered, 14 of 14 held;
  `studies/collected`, docs/stage-4.md): limit = 2 + E[E² × Q(E)] / 4 − E[E × Q(E)], times
  4 × √p / (1 + √p)² in a direction of rows over columns p. Eight fresh kinds within 0.0052,
  four oblong limits within 0.0032. It decides the two kinds whose hazard rises and falls by
  turns, where the hazard rule is silent. That it holds to first order is a conjecture: the
  argument is not proved.
- **The argument works away from the solved world** (registered, 9 of 9 held;
  `studies/slope`, docs/stage-4b.md). In the gamma family the slope of the limit against
  the shape is twice the average, over the world's own best-path numbers, of how each number
  moves with the shape. At fresh shapes 0.6, 3.4 and 19 the prediction was within 0.7, 0.3
  and 2.0 errors of slopes measured from fresh limits; the exponential world's path numbers
  in its place miss by 9.3, 8.1 and 4.4 errors.
- **Where best paths tie, the cells on some best path give the slope** (registered, 12 of
  12 held; `studies/geometric`, docs/stage-5.md). Poisson means 1 and 4 along the mean,
  geometric q = 0.7 along the negative binomial r, the geometric family at q = 0.3 (known
  0): within 1.1, 0.1, 0.4 and 1.3 errors. The leftmost best path alone misses by 54 to 291.
- **A close form for what the geometric world's leftmost best path collects** (registered;
  `studies/geometric-form`, docs/stage-5b.md): P(j) (a + b j + (j ln q)² / 8), a and b from
  the total and the known average. Held at fresh q = 0.3, 0.58, 0.72; **failed** at 0.42; the
  misses lean one way, so it is good to about 1% and not exact. The j² coefficient held for
  some best path at all four.
- **Rounding to whole numbers moves the limit little and the skewness a lot** (registered,
  11 of 13; `studies/rounding`, docs/stage-6.md): every rounded kind falls further below
  the continuous skewness curve; the exponential does not move; rising hazards move down.
  **Failed:** that falling hazards move up (0 of 2 fresh kinds).
- **What the geometric world's set of best paths collects** (registered, 14 of 14;
  `studies/union-form`, docs/stage-5c.md): P(j)(A + B j + C j²), B = θ/2 + θ²/4, C = θ²/8,
  θ = ln(1/q), A from stage 5's exact constraint; held at q = 0.27, 0.45, 0.62, 0.86.
- **At skewness 0 on the square, the lower tail** (registered, 8 of 8; `studies/lower-tail`,
  docs/stage-16.md): L_bell + 0.0010 × upper reach + 0.0064 × lower reach (largest and smallest
  of 4,096), six fresh two-piece kinds within 0.0056; the upper-only rival misses by 8 and 12.
- **One measure of the far tail, on the square** (registered, 5 of 8; `studies/tail-measure`,
  docs/stage-15.md): cubic + 0.0053 (s − 1.33)² × the expected largest of 1,024's excess over
  gamma's; right in direction at both ends; failed for Student's t (5) and an asymmetric
  Laplace in the middle (long lower tail, 0.0045 low), and the lognormal's control.
- **Whole-number kinds read as their jittered partners** (registered, 8 of 8;
  `studies/whole`, docs/stage-12.md): W + U, U uniform on (0, 1); the parabola at
  k3 / (variance + 1/12)^(3/2), for spreads of at least 0.65 of a step. Six fresh worlds within
  0.0034; raw scatter 3.4 per world (close, not exact).
- **The tails at skewness 0 on the square** (registered, 3 of 6; `studies/tails`,
  docs/stage-13.md): bell curve + 0.235 × the first-order score's excess holds for light
  tails (beta (2, 2), generalized normal 4), fails for Student's t (6) (power tails, 0.006
  high); the fast fade failed (shares 0.87, 0.51 at skewness 0.22).
- **One cubic term above skewness 2** (registered, 5 of 7; `studies/above-two`,
  docs/stage-14.md): e = 0.00191; holds off the square (4 of 4), fails on it for kinds with
  heavier tails than gamma's (Weibull 0.75, mixed exponential (0.2, 3)).
- **One parabola in the skewness, in every direction** (registered, 8 of 8;
  `studies/parabola`, docs/stage-11.md): for continuous kinds with tails like gamma's
  (registered worlds of skewness 0.25 to 1.25),
  limit = 2 − v(p)[(2 − s)/12 + b(p)(2 − s)²], b(p) read off the bell curve at the same
  proportion (0.0233 square, 0.0173 at 1 by 16). Six fresh worlds within 0.4 to 2.0 widened
  errors (raw scatter 2.3 per world: close, to about 0.003, not shown exact); both controls
  missed as required. Outside it: skewness near 0 on the square for tails unlike gamma's
  (stage 13), above 2.5 on the square, whole numbers (stage 12). Corrected 2026-12-05 after
  the review (docs/review-2026-12-05.md): the look's 37 worlds at 1.53 are 33 at 1.82.
- **The thin-grid rate's shape** (registered, 5 of 5; `studies/thin-rate`,
  docs/stage-10.md): (2 − s)/12 + 0.01441 (2 − s)², fitted on gamma, predicting Weibull.
- **Kinds of one skewness meet on thin grids** (registered, 4 of 4; `studies/thin-skew`,
  docs/stage-9.md), whole-number Poisson included; the thin value falls with the skewness
  (0.222, 0.164, 0.10, 0 at 0, 0.5, 1, 2) and sits below the square's.
- **The geometric forms break between q = 0.18 and 0.12** (registered, 6 of 8;
  `studies/geometric-small`, docs/stage-5d.md); the union then holds fewer zeros than its form.
- **Heavy tails leave 2 a little more slowly on thin grids** (registered, 5 of 5;
  `studies/thin-tails`, docs/stage-8.md): laplace 0.239, Student's t (5) 0.237 times the
  direction factor against 0.222 for light tails.
- **An exact identity for whole-number kinds** (proved; `gridpaths.ties`, tests): the cells
  of number j + 1 that every best path uses are, on average, P(j + 1) / P(j) times the cells
  of number j on some best path.
- **A bound for every kind** (`gridpaths.firstorder.lower_bound`): no fresh limit is under
  it (registered, held), and no square world on record is by more than a third of an error.
  For kinds bounded below it is proved, granted the published theorem; an independent
  reviewer derived it a second time without my working (docs/stage-4.md, "A second
  derivation"). It is above 2 for gamma kinds of shape 0.146 to 1, weibull kinds of c 0.485
  to 1 and lomax kinds of alpha above 3.33: for those the falling side of the hazard rule is
  proved. It is below 2 for every rising hazard, so the rising side is not proved for any
  kind. For kinds with no smallest number one step is unchecked.
- **Near the exponential kind the formula is the skewness** (a reading; docs/stage-4.md):
  limit = 2 + (skewness − 2) / 12 to first order. The slope of the skewness curve where it
  crosses 2 should be one twelfth; two fresh gamma worlds give 0.083 ± 0.005 (exploratory).

## Refuted

- **That law's level is the bell-curve world's limit** (registered, failed;
  `studies/bell-curve`). Measured 1.7401 ± 0.0037 against a bound of 1.635 to 1.734. The law
  describes the family over the shapes measured; it is not how the family approaches its end.

- **That every kind at skewness 0 reads as the bell curve does** (registered, failed for
  uniform and laplace numbers; `studies/rivals`).
- **That the amended fit places the thin-strip level** (registered, failed for two worlds of
  three; `studies/shape-turned`). Not a fact about the world: the grids were not thin enough.
- **That one power of the symmetric variable carries the limit to 2 at the strip**
  (registered, failed; `studies/strip`): with thinner grids the level is placed, at
  2.053 ± 0.010 and 2.023 ± 0.007, where the theorem says 2. The form is wrong near the strip.
- **That a fair coin reads as uniform numbers do on thin grids** (registered, failed, 17 and
  9 errors apart; `studies/strip`). Whole-number kinds stay apart far longer than tails do.
- **That poisson and gamma numbers of one skewness read the same at 1 by 16** (registered,
  failed by 4.5 errors; held at 1 by 32; `studies/strip`). Not understood, and not repeated.
- **That the best path's numbers match the published form at every level at 1 by 16**
  (registered, failed at the highest level, 3.8 errors against 3.5; `studies/collected`). I
  read it as the largest numbers arriving slowly on finite grids; that is not shown.
- **That the first-order score's excess places Student's t (6) at skewness 0** (registered,
  failed by 3.6 errors; `studies/tails`): it reads 0.006 above the rule. Power tails are
  undercounted by the score.
- **That the tail term fades to under half by skewness 0.22** (registered, failed for both
  kinds, shares 0.87 and 0.51; `studies/tails`). It fades gradually.
- **That one cubic term carries the limit above skewness 2 on the square for every kind**
  (registered, failed for Weibull 0.75 and the mixed exponential (0.2, 3), 3.9 and 4.7 errors;
  `studies/above-two`). It holds for gamma kinds and off the square; heavier tails read high.

## Seen but not on the record

- Whole-number kinds read below continuous kinds of the same skewness, by up to 0.12
  (`studies/rivals/look.py`, docs/stage-2b.md).
- The bell-curve and uniform worlds read the same from 1 by 16 on (docs/stage-3.md). Since
  registered and held on thinner grids (`studies/strip`).
- On thin grids the bell-curve and uniform worlds' distance from 2, divided by the direction
  factor of stage 4, settles near 0.22 for both: the limit leaves 2 as the square root of
  the proportion, about 0.9 × √p below (docs/stage-3b.md). Not registered.
- The formula is a little generous for the eight fresh kinds (seven read below it, the two
  wavy kinds by about four errors): a second-order term, not worked out (docs/stage-4.md).
- Most of the sharper limit's gain is the weighting of each grid size by its own error, not
  the held power (docs/errors.md).

- A first rough look at uniform numbers on a square grid put the limit near 1.72.
- Fitted to the gamma worlds alone, the two curves that level off give 1.743 ± 0.006 and
  1.745 ± 0.006 at skewness 0, where the bell-curve world measures 1.7401 ± 0.0037; the power
  law gives 1.682 ± 0.024. Not blind (docs/stage-1.md).
- The eight new kinds of the hazard test with a rising or falling hazard all sit within one
  error of the gamma family's curve against skewness (`studies/hazard/after.py`). The
  geometric worlds break that curve, and a rough glimpse put uniform and bell-curve numbers
  (both skewness 0) 0.024 apart. Not tested with a prediction made in advance.
- The stated errors of the limits look somewhat too wide: the limits scatter about smooth
  curves less than the errors allow, here and in stage 0.
- From stage 0, after its verdict: the loop saw the planted trend but could not name its form
  from nine points.
- Gamma shape 0.25: the loop's verdict was "fragile" and no limit is on the record; the fit
  there gives 2.127 ± 0.012.

## Open

- D17 in docs/decisions.md: what follows stage 17. Not yet answered.
- **The note is on hold**, by the owner's word (D5, D7). `docs/note-draft.md` is kept up to
  date and has not been sent to anyone. Do not send it until he says so.
- **The repository is public** (D7, 2026-11-30), under the Apache License 2.0 (D8), and
  installs from GitHub alone: checked on 2026-12-01 from an anonymous clone, where all 127
  tests passed and `lab verify` made 45 records again, all identical.
- **research-loop's `own-laws`** (a question may carry a law of its own) is merged on
  research-loop's main (D6). This project does not use it: it is held at research-loop
  79aea86, read from GitHub (research-loop is public).
- Kepler's fix (PolyLabs-research/kepler#11) is merged. pyproject.toml reads Kepler from
  GitHub at the fix's commit, 1b49dc1. Moving either pin means running stage 0 again.

## Things that bite

- **A grid on its side is the same world.** Any fit against the proportion must be the same
  for p and 1/p. `studies/shape` forgot this (docs/stage-3.md).
- **`cmd | tail -1 && next` runs `next` whatever `cmd` did.** A lint error slipped past a
  commit and a registration that way.

- **The machine is shared and overheats.** Other sessions run long jobs here under a
  governor that pauses them when other work is busy, so an unthrottled run of mine stops
  theirs. Run anything longer than a few seconds as one throttled process:
  `systemd-run --user --wait --collect --pipe -q -p CPUQuota=50% -p Nice=10
  --working-directory=$PWD .venv/bin/python ...`. Never several workers.
- **Kepler and research-loop are read at fixed commits, from GitHub** (pyproject.toml). Kepler's
  `intervals()` raised OverflowError for a law whose amplitude the data do not pin down,
  which ended a table question offered the nine laws. The fix is commit 1b49dc1, since
  merged; this project overrides research-loop's own Kepler pin to read it.
- **The first-order formula is for kinds near the exponential one.** Far from it the sign is
  right and the size is not (bell curve: -0.154 against -0.260), and for whole-number kinds
  it is wrong (docs/stage-4.md). `lower_bound` holds everywhere.
- **In whole-number worlds there is no single best path.** Anything read from "the best
  path" there depends on the tie-breaking rule (`geodesic.best_path` takes the leftmost);
  use `gridpaths.ties`. Each tie-aware form alone is noisy; average the two per grid.
- **Averages over a best path's numbers come to their limit slowly in the far tail**: take
  them to an endless grid, and do not trust the highest levels on oblong grids.
- **Other sessions edit `~/Documents/dev/research-loop` and
  `~/Documents/dev/kepler-experimentation`.** Never install either as a live checkout here:
  one was edited in the middle of stage 1 (docs/stage-1.md).
- **Keep the formatter off generated question files.** They are part of the record;
  pyproject.toml excludes them from ruff.
- **A world's limit is read from the loop's last round that fitted anything**, not from its
  final ledger entry, which carries no fits when the pool of held-out sizes is used up
  (`look.final_fits`).
- **The loop numbers runs 1 to `repeats` in every question.** It is the stream number in the
  experiment file that keeps one question's grids apart from another's (docs/data.md).
- **Generated question files are written once and checked thereafter** (`look._write_once`):
  a design changed under an existing lab folder is refused, by design. Use a new folder.
