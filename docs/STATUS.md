# Where we're up to

Written 2026-11-29. For whoever picks this up next, person or model: what exists, what has been
established, what is open, and how to carry on. Brought up to date at the end of every study.

## In one paragraph

The project was set up on 2026-11-29 and three pieces of work were done that day. Stage 0: the
instrument reads the ten solved worlds right (11 of 11 registered predictions held). Stage 1:
in fourteen gamma worlds the limit falls steadily as the shape grows, and the loop found a law
for the family that passed its own held-out test. The bell-curve test: that law's level is
not the bell-curve world's limit (registered, failed). What comes next is the owner's choice
(D3 in docs/decisions.md).

## How to resume

1. `uv sync`, then `uv run pytest -q`, `uv run lab status` and `uv run lab verify`.
2. Read `docs/plan.md` and the last entries of `docs/decisions.md`.
3. The next step waits on D3. If he chooses the skewness question: a table question from
   `lab/gamma.json` and `studies/bell-curve/records.jsonl`, through `gridpaths.asking`.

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

## Refuted

- **That law's level is the bell-curve world's limit** (registered, failed;
  `studies/bell-curve`). Measured 1.7401 ± 0.0037 against a bound of 1.635 to 1.734. The law
  describes the family over the shapes measured; it is not how the family approaches its end.

## Seen but not on the record

- A first rough look at uniform numbers on a square grid put the limit near 1.72.
- With the level set to the bell-curve world's 1.740, the distance above it shrinks as about
  the shape to the power -0.4 from shape 1 to 32, and that power overshoots shape 0.5 by
  about three errors: the curve seems to bend (docs/stage-1.md).
- From stage 0, after its verdict: the loop saw the planted trend but could not name its form
  from nine points.
- Gamma shape 0.25: the loop's verdict was "fragile" and no limit is on the record; the fit
  there gives 2.127 ± 0.012.

## Open

- D3: the next question in this world; whether to push the Kepler fix; whether this
  repository gets a remote. Not yet answered.
- D2 (a), the order of stages 2 and 3, is folded into D3.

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
