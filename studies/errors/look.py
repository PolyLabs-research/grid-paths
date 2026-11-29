"""
A first look: are the errors of a world's limit honest, and can they be narrowed? Exploratory.

    python studies/errors/look.py stated     # the loop's stated errors, on the twin
    python studies/errors/look.py fixed      # a limit with the power of the approach fixed

**What is asked.** D4 (d). On real grids the limits have scattered less than their stated
errors allow. Two questions follow. Are the loop's stated errors too wide? And is there an
honest way to a sharper limit?

**What is read.**

*stated.* The exponential world's question was put to its exact twin 100 times when stage 0
was sized (`python studies/instrument/look.py twin 100 base`, look streams 1001 to 1100).
The truth there is exactly 2, so the spread of the limits read can be set against the errors
the loop stated for them.

*fixed.* The loop fits a level approached as a power of the side and leaves the power free.
In every world measured so far that power has come out near -2/3, the value proved for the
solved worlds and expected, though not proved, for the rest. If the power is taken as known,
the limit is the intercept of a straight line in side**(-2/3), and a straight line has an
exact error. This tries that on 300 fresh draws of the twin (look streams 4001 to 4300; each
100 draws at each of stage 0's twelve sides), three ways: the straight line alone; the same
with the smallest sides left out; and with one more term, in 1/side, which is the next term
the solved world is known to have. Then on the records of the twelve worlds without memory
already measured, where the answer is 2.

**What it showed** (2026-11-29). Full account in docs/errors.md.

- *The loop's stated errors are about a fifth too wide, not a half.* Over the 95 limits read
  on the twin, the limits spread by 0.0053 where the stated errors average 0.0066; 78% are
  within one stated error of 2 (68% if honest) and 96% within two. A limit and its stated
  error move together (correlation 0.95), which is why the misses lean low.
- *Fixing the power gives a limit about four times sharper, and honest, provided the term in
  1/side is kept.* The straight line alone is biased low by about one of its own errors
  (mean miss -0.93). With the 1/side term: mean 1.9999, spread 0.0016, stated error 0.0017,
  72% within one error and 96% within two. On the records of the twelve worlds without memory:
  mean 2.0001, spread 0.0015, all within two errors of 2.
- *The fit cannot tell whether the power is right.* Made-up runs approaching 2 with a power
  of -0.55 fit the form with no complaint and give a limit two errors low (-0.60: one error;
  -0.50: three). So the sharper limit is as good as the assumption that the power is -2/3.
- *The assumption can be checked another way.* The spread of the readings shrinks with the
  side at the same power. On the twin that power reads -0.661 ± 0.017 per draw, and in the
  twelve worlds without memory -0.643 to -0.695.

What is worth putting on the record: the sharper limit on fresh draws of the twin and on fresh
solved grids, and the power of the spread in the twenty-two unsolved worlds, whose spreads
nothing has yet looked at. What would count against it: a bias on the twin, a solved grid
world more than three errors from 2, or unsolved worlds whose spread shrinks at another power.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from gridpaths.limits import POWER, by_side, fixed_power_limit, spread_power
from gridpaths.twin import twin_reading

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SIDES = (100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800)


WAYS = {
    "straight line, every side": {"least": 0, "next_term": False},
    "straight line, sides from 400": {"least": 400, "next_term": False},
    "straight line, sides from 800": {"least": 800, "next_term": False},
    "with a term in 1/side, every side": {"least": 0, "next_term": True},
}


def summary(limits, errors, truth: float = 2.0) -> str:
    limits, errors = np.array(limits), np.array(errors)
    z = (limits - truth) / errors
    return (
        f"mean {limits.mean():.4f}  spread {limits.std(ddof=1):.4f}  stated error "
        f"{errors.mean():.4f}  misses: mean {z.mean():+.2f} rms {np.sqrt(np.mean(z**2)):.2f}  "
        f"within 1: {np.mean(abs(z) < 1):.2f}  within 2: {np.mean(abs(z) < 2):.2f}"
    )


def look_stated() -> None:
    from research_loop.ledger import Ledger

    lab = ROOT / "studies/instrument/scratch/twin-base"
    if not (lab / "ledger.jsonl").is_file():
        raise SystemExit("first: python studies/instrument/look.py twin 100 base")
    ledger = Ledger(lab / "ledger.jsonl")
    ids = {q["hash"]: q["body"]["id"] for q in ledger.questions()}
    fits, final = {}, {}
    for entry in ledger.of("verdict"):
        body = entry["body"]
        qid = ids[body["question"]]
        fits[qid] = body.get("all_data_fits") or fits.get(qid)
        if body.get("final"):
            final[qid] = (body.get("verdict"), body.get("law"))
    read = [
        (f["shifted_power"]["params"]["c"], f["shifted_power"]["stderr"]["c"])
        for qid, f in fits.items()
        if f and final.get(qid) == ("found", "shifted_power")
    ]
    print(f"{len(read)} limits read of {len(fits)} askings of the twin; the truth is 2")
    print("the loop, power left free:", summary(*zip(*read, strict=True)))
    limits, errors = (np.array(v) for v in zip(*read, strict=True))
    together = np.corrcoef(limits, errors)[0, 1]
    print(f"limit and its stated error move together: correlation {together:.2f}")


def twin_sides(stream: int, runs: int = 100) -> dict:
    return by_side(
        {"x": side, "y": twin_reading(side, side, stream, seed)}
        for side in SIDES
        for seed in range(1, runs + 1)
    )


def look_fixed(replicates: int = 300) -> None:
    out: dict[str, list] = {way: [] for way in WAYS}
    powers = []
    for r in range(replicates):
        sides = twin_sides(4001 + r)
        powers.append(spread_power(sides))
        for way, options in WAYS.items():
            out[way].append(fixed_power_limit(sides, **options))
    print(f"the twin, {replicates} draws of 100 runs at each of {len(SIDES)} sides; the truth is 2")
    for way, fits in out.items():
        chi2 = np.mean([f["chi2"] / f["dof"] for f in fits])
        print(
            f"  {way:36s} {summary([f['limit'] for f in fits], [f['error'] for f in fits])}"
            f"  chi2/dof {chi2:.2f}"
        )
    slopes = np.array([p[0] for p in powers])
    print(
        f"  power of the spread: mean {slopes.mean():.4f}, spread across draws "
        f"{slopes.std(ddof=1):.4f}, stated error {np.mean([p[1] for p in powers]):.4f}"
        f"  (-2/3 = {POWER:.4f})"
    )
    print()
    print("the worlds without memory already measured (records on disk; the truth is 2)")
    worlds = [
        (f"stage 0 {p.stem.rsplit('-', 1)[0]}", p)
        for p in sorted((ROOT / "studies/instrument/lab/records").glob("*.jsonl"))
        if not p.stem.startswith("geometric-family")
    ]
    worlds.append(("gamma, shape 1", next((ROOT / "lab/records").glob("gamma-04-*.jsonl"))))
    worlds.append(
        ("negative binomial, r = 1", next((ROOT / "studies/hazard/lab/records").glob("l1-*.jsonl")))
    )
    table: dict[str, list] = {way: [] for way in WAYS}
    for name, path in worlds:
        sides = by_side(json.loads(line) for line in path.read_text().splitlines())
        row = []
        for way, options in WAYS.items():
            fit = fixed_power_limit(sides, **options)
            table[way].append(fit)
            row.append(f"{fit['limit']:.4f} ± {fit['error']:.4f}")
        power, power_error = spread_power(sides)
        print(
            f"  {name:28s} " + "   ".join(row) + f"   spread power {power:.3f} ± {power_error:.3f}"
        )
    for way, fits in table.items():
        print(f"  {way:36s} {summary([f['limit'] for f in fits], [f['error'] for f in fits])}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "stated"
    look_stated() if what == "stated" else look_fixed()
