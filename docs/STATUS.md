# Where we're up to

Written 2026-11-29. For whoever picks this up next, person or model: what exists, what has been
established, what is open, and how to carry on. Brought up to date at the end of every study.

## In one paragraph

The project was set up on 2026-11-29 and stages 0, 1 and 2 of the plan were done that day.
Stage 0: the instrument reads the ten solved worlds right. Stage 1: across gamma worlds the
limit falls steadily with the shape; the loop found a power law for it whose level was then
refuted at the bell curve, and against skewness it named no law. Stage 2: no plain property of
the numbers decides the limit, and the direction of a kind's hazard says which side of 2 its
world reads (registered, 10 of 10 held on nine kinds never simulated before). The repository
is on GitHub (PolyLabs-research/grid-paths, private). What comes next is the owner's choice
(D4 in docs/decisions.md).

## How to resume

1. `uv sync`, then `uv run pytest -q`, `uv run lab status` and `uv run lab verify`.
2. Read `docs/plan.md` and the last entries of `docs/decisions.md`.
3. The next step waits on D4. A new world's limit is one call:
   `gridpaths.asking.world_limit(questions, lab, id, kind, stream, **settings)`; a registered
   study wraps it as `studies/hazard/study.py` does.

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

## Refuted

- **That law's level is the bell-curve world's limit** (registered, failed;
  `studies/bell-curve`). Measured 1.7401 ± 0.0037 against a bound of 1.635 to 1.734. The law
  describes the family over the shapes measured; it is not how the family approaches its end.

## Seen but not on the record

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

- D4: what follows stage 2. Not yet answered.
- Kepler's fix is open as PolyLabs-research/kepler#11. When it is merged, pin Kepler here to
  the merged commit and drop the local path from pyproject.toml.
- research-loop has no GitHub repository, so this one cannot be installed from GitHub alone.

## Things that bite

- **The machine is shared and overheats.** Other sessions run long jobs here under a
  governor that pauses them when other work is busy, so an unthrottled run of mine stops
  theirs. Run anything longer than a few seconds as one throttled process:
  `systemd-run --user --wait --collect --pipe -q -p CPUQuota=50% -p Nice=10
  --working-directory=$PWD .venv/bin/python ...`. Never several workers.
- **Kepler here is a local fix, and both it and research-loop are read at fixed commits**
  (pyproject.toml). Kepler's `intervals()` raised OverflowError for a law whose amplitude the
  data do not pin down, which ended a table question offered the nine laws. The fix is commit
  1b49dc1 on branch `fix/intervals-overflow` in `~/Documents/dev/kepler-intervals-fix`, not
  pushed. When it is merged and research-loop is pinned to it, drop the override.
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
