# What shape does a best-path world have?

A small simulated world with an open problem in it, studied with the research loop (`lab`).

**The world.** A grid whose cells each hold a random number. A path crosses it from one corner
to the opposite one, stepping only right or up, and collects the numbers it visits. The
quantity is the best total any path can collect. How that grows with the grid, in each
direction of travel, is the world's shape.

**The open problem.** The shape is known exactly for two kinds of random number (exponential
and geometric) and for no other. Put in this project's terms: level the numbers to average 0
and spread 1, and divide the best total by the square root of the grid's area. Call that the
grid's reading. In the two solved worlds the reading settles to exactly 2 as the grid grows,
in every direction. For any other kind of number it is known to settle to 2 only for a grid
that is a thin strip. What it settles to for a square grid, with uniform numbers or coin
flips or anything else, nobody knows.

**The aim.** A law: how the reading's limit depends on a property of the numbers in the grid.
A law found here would be a conjecture, not a proof.

Started 2026-11-29. The work follows a fixed loop (`CLAUDE.md`): a first look that claims
nothing, predictions written to a ledger before the data that tests them is read, one run,
and a verdict by a rule fixed beforehand. `lab verify` checks the order.

**Picking this up?** [docs/STATUS.md](docs/STATUS.md) says where things stand.

## Findings so far

| Finding | Status | Write-up | Study |
| --- | --- | --- | --- |
| The instrument reads the solved worlds right: the limit 2 in ten worlds of ten, each within 1.1 of its own errors; "constant" (2.0016 ± 0.0026) across the geometric family; a planted trend not missed | **registered, held** (11 of 11) | [docs/stage-0.md](docs/stage-0.md) | `studies/instrument` |
| In fourteen gamma worlds (shape 0.35 to 32) the limit falls steadily as the shape grows, from 2.090 through 2.000 at the solved shape 1 to 1.803; the bell-curve world reads 1.7401 ± 0.0037 | **registered, held** (each limit by the loop's own held-out test in its world) | [docs/stage-1.md](docs/stage-1.md) | `questions/gamma.py`, `lab/` |
| Across the gamma family the loop found a law, limit = 1.684 + 0.309 × shape^(−0.284): fitted to shapes up to 8 it predicted shapes 16 to 32, and every other law on offer was rejected | **registered, held** (the loop's held-out test, p = 0.24) | [docs/stage-1.md](docs/stage-1.md) | `questions/gamma.py`, `lab/` |
| That law's level is the bell-curve world's limit | **registered, failed** (1.7401 against 1.635 to 1.734; the level is 2.3 errors too low). A weaker claim, that the fall continues past shape 32, held | [docs/stage-1.md](docs/stage-1.md) | `studies/bell-curve` |
| Against the skewness of the numbers, the gamma limits and the bell curve lie on a curve that bends over and levels off near 2.2; a straight line is ruled out | **registered: inconclusive** (two forms of the curve pass every held-out test and cannot be told apart). That the curves fitted to the gamma worlds alone land on the bell curve is **a reading**, not blind | [docs/stage-1.md](docs/stage-1.md) | `questions/skewness.py`, `lab/` |
| No plain property of the numbers decides the limit: geometric worlds differ in skewness, kurtosis and the larger of two and all read 2, where gamma worlds with the same values read 4 to 9 errors higher | **a reading** of registered results (stages 0 and 1) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard/look.py` |
| The direction of a kind's hazard says which side of 2 its world reads: falling, above; rising, below; no memory, exactly 2. Nine kinds never simulated before, from five families | **registered, held** (10 of 10) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard` |
| The eight new kinds with a rising or falling hazard all sit within one error of the gamma family's curve against skewness | **exploratory** (seen after the verdict; the geometric worlds break it) | [docs/stage-2.md](docs/stage-2.md) | `studies/hazard/after.py` |

Status is one of: **registered, held** (n of m predictions) · **registered, failed** ·
**exploratory** (a look: nothing registered) · **a reading** (reasoning beyond what was run).

## Where things are

- `src/gridpaths/`: the world (`world.py`), the kinds of number (`kinds.py`), and an exact
  second implementation of the exponential world that needs no grid (`twin.py`)
- `tests/`: the world against the plain rule, against every path listed out, against its twin
  and against what is known of the solved kinds
- `docs/plan.md`: the plan and its stages
- `docs/decisions.md`: the decisions log (D1, D2, ...)
- `docs/next-projects.md`: other open worlds, logged as projects that could follow this one
- `docs/data.md`: how runs are generated and told apart
- `data/ledger.jsonl`: the random streams claimed by runs on the record
- `studies/`: one folder per registered study, each with its look, its study and its ledger
- `questions/`, `lab/`: questions put straight to the discovery loop, and its ledger

## Setting up

```
uv sync
uv run pytest -q
uv run lab status
uv run lab verify
```

This machine is shared and overheats under load: run anything longer than a few seconds as
one throttled process (docs/STATUS.md, "Things that bite").
