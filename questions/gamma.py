"""
Stage 1: one knob through a solved world.

    python questions/gamma.py worlds     # the fifteen worlds' limits
    python questions/gamma.py            # those (read back if already asked), then the family

Gamma numbers of shape 1 are the exponential kind, where the reading of a square grid settles
to exactly 2. Every other shape is an unsolved world. This asks the loop for the limit in
fifteen gamma worlds, shape 0.25 to 32 in steps of a factor of the square root of 2, and then
how the limit depends on the shape.

Nothing here is tuned. The design of a world's question and the nine laws on offer are stage
0's (src/gridpaths/asking.py), each world has a fresh stream of its own (10,011 to 10,025,
`lab seeds claim`), and every prediction is the loop's own, written to lab/ledger.jsonl before
the grids that test it are run. The shapes were fixed before any of these streams was read; a
rough glimpse of the family on look stream 5 had been seen (docs/STATUS.md).

It carries on from the loop's ledger if it is interrupted. When it has finished, commit lab/
and questions/.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from gridpaths import asking

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "lab"
FIRST_STREAM = 10_011  # data/ledger.jsonl: fifteen streams claimed for this
SHAPES = [0.25 * 2 ** (i / 2) for i in range(15)]  # 0.25, 0.354, 0.5, ..., 1, ..., 32


def worlds() -> list[dict]:
    """Ask every gamma world for its limit (or read back the answers already in the ledger)."""
    out = []
    for i, shape in enumerate(SHAPES):
        world = asking.world_limit(
            HERE, LAB, f"gamma-{i:02d}", "gamma", FIRST_STREAM + i, shape=shape
        )
        out.append(world)
        limit = (
            f"{world['limit']:.4f} ± {world['limit_error']:.4f}  power {world['power']:.3f}"
            if "limit" in world
            else "-"
        )
        read = "read" if world["read"] else "not read"
        print(
            f"shape {shape:7.3f}  {world['verdict']:12s} {str(world['law']):14s} {limit}  ({read})",
            flush=True,
        )
    return out


def family(answers: list[dict]) -> dict:
    """Ask how the limit depends on the shape, across the worlds whose limit was read."""
    out = asking.family_law(
        HERE, LAB, "gamma-family", "shape of the gamma numbers", answers, "shape"
    )
    print(json.dumps({k: v for k, v in out.items() if k != "fits"}, indent=1), flush=True)
    for law, fit in (out.get("fits") or {}).items():
        print(f"  {law:18s} {fit['constants']}", flush=True)
    return out


def main(argv: list[str]) -> None:
    """`worlds` asks only the fifteen worlds; with no argument the family is asked as well."""
    answers = worlds()
    if argv[:1] == ["worlds"]:
        return
    result = family(answers)
    (LAB / "gamma.json").write_text(json.dumps({"worlds": answers, "family": result}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
