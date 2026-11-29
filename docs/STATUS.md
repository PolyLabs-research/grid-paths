# Where we're up to

Written 2026-11-29. For whoever picks this up next, person or model: what exists, what has been
established, what is open, and how to carry on. Brought up to date at the end of every study.

## In one paragraph

The project was set up on 2026-11-29. The simulator is built and tested, with an exact second
implementation of the exponential world. Stage 0 of the plan, the check of the instrument on
the solved worlds, has had its look and is written as a registered study
(`studies/instrument`); its run is the next step. Nothing is established yet.

## How to resume

1. `uv sync`, then `uv run pytest -q`, `uv run lab status` and `uv run lab verify`.
2. Read `docs/plan.md` and the last entries of `docs/decisions.md`.
3. The next step is: `python studies/instrument/study.py run` if its ledger holds only the
   registration, or `resume` if a run was started and did not finish. Then the write-up.

## Established

Nothing yet.

## Refuted

Nothing yet.

## Seen but not on the record

- A first rough look at uniform numbers on a square grid put the reading's limit near 1.73
  (two grid sizes, 20 grids each, the power of the approach assumed to be -2/3). The solved
  worlds read 2.
- The instrument's look (`studies/instrument/look.py`, "What it showed").

## Open

- Stages 2 and 3 of the plan are my proposal and have not been put to the owner (D1).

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
