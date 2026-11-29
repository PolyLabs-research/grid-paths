# Where we're up to

Written 2026-11-29. For whoever picks this up next, person or model: what exists, what has been
established, what is open, and how to carry on. Brought up to date at the end of every study.

## In one paragraph

The project was set up on 2026-11-29. The simulator is built and tested, with an exact second
implementation of the exponential world. Stage 0 of the plan, the check of the instrument on
the solved worlds, is done: all eleven registered predictions held (docs/stage-0.md). Stage 1,
the gamma family, is the step in hand (D2 in docs/decisions.md).

## How to resume

1. `uv sync`, then `uv run pytest -q`, `uv run lab status` and `uv run lab verify`.
2. Read `docs/plan.md` and the last entries of `docs/decisions.md`.
3. The next step is stage 1: `python questions/gamma.py` (it carries on from the loop's
   ledger if it was interrupted), then commit `lab/` and write it up.

## Established

- **The instrument reads the solved worlds right** (registered, held 11 of 11;
  `studies/instrument`, docs/stage-0.md). A world's limit is good to about 0.008, a family's
  common level to about 0.003, and a trend of 0.1 per unit of a knob is seen at ten errors.

## Refuted

Nothing yet.

## Seen but not on the record

- A first rough look at uniform numbers on a square grid put the reading's limit near 1.73
  (two grid sizes, 20 grids each, the power of the approach assumed to be -2/3). The solved
  worlds read 2.
- The instrument's look (`studies/instrument/look.py`, "What it showed").
- A rough glimpse of the gamma family (two grid sizes, 40 grids each, look stream 5, the power
  assumed to be -2/3): the limit falls steadily as the shape grows, about 2.11 at shape 0.25,
  2.00 at shape 1, 1.94 at 2, 1.90 at 4, 1.87 at 8, 1.83 at 16, 1.81 at 32; bell-curve numbers
  about 1.75 and uniform about 1.72.
- From stage 0, after its verdict: the loop saw the planted trend but could not name its form
  from nine points (straight line, exponential, power and logarithm too close to call).

## Open

- D2: whether stages 2 and 3 are what the owner wants next, and whether to add the
  bell-curve prediction to stage 1. Not yet answered.

## Things that bite

- **The machine is shared and overheats.** Other sessions run long jobs here under a
  governor that pauses them when other work is busy, so an unthrottled run of mine stops
  theirs. Run anything longer than a few seconds as one throttled process:
  `systemd-run --user --wait --collect --pipe -q -p CPUQuota=50% -p Nice=10
  --working-directory=$PWD .venv/bin/python ...`. Never several workers.
- **A world's limit is read from the loop's last round that fitted anything**, not from its
  final ledger entry, which carries no fits when the pool of held-out sizes is used up
  (`look.final_fits`).
- **The loop numbers runs 1 to `repeats` in every question.** It is the stream number in the
  experiment file that keeps one question's grids apart from another's (docs/data.md).
- **Generated question files are written once and checked thereafter** (`look._write_once`):
  a design changed under an existing lab folder is refused, by design. Use a new folder.
