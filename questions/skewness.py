"""
Stage 1, continued (D3): the same limits against the skewness of the numbers.

    python questions/skewness.py

The loop's law for the gamma family, in terms of the shape, failed at the family's end: the
bell-curve world lies at shape infinity, beyond any table. The skewness of gamma numbers is 2
over the square root of their shape, and it is 0 for bell-curve numbers, so against skewness
the family's end is a point on the axis.

Two questions, fixed before either was asked, and asked in this order.

1. `skewness-with-bell`: the fourteen gamma limits and the bell-curve limit, fifteen rows from
   skewness 0 to 3.36. This is the question the owner agreed to. One thing was learned after
   he agreed, from a table of made-up numbers: when a table has a row at x = 0, Kepler rules
   out the three laws that need every x above 0 (logarithm, power, and a level approached as
   a power). So here only six of the nine laws can compete.
2. `skewness-gamma`: the fourteen gamma limits alone, where all nine laws can compete. If the
   law found has a value at skewness 0, that value is compared with the bell-curve world's
   limit. That comparison is not blind: the bell-curve limit (1.7401 ± 0.0037) was already
   known when this was written.

Nothing new is measured: both are tables of limits already on the record (lab/gamma.json and
studies/bell-curve/records.jsonl). With the shape question that makes three questions put to
the loop about the same limits, the second and third chosen after the first was answered.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from gridpaths import asking

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LAB = ROOT / "lab"


def rows() -> tuple[list[dict], dict]:
    """The gamma worlds whose limit was read, each with its skewness, and the bell-curve world."""
    gamma = [
        {**w, "skewness": 2.0 / math.sqrt(w["shape"])}
        for w in json.loads((LAB / "gamma.json").read_text())["worlds"]
        if w["read"]
    ]
    record = json.loads((ROOT / "studies/bell-curve/records.jsonl").read_text().splitlines()[-1])
    bell = {**record["detail"], "skewness": 0.0}
    return gamma, bell


def show(answer: dict) -> None:
    print(json.dumps({k: v for k, v in answer.items() if k != "fits"}, indent=1), flush=True)
    for law, fit in (answer.get("fits") or {}).items():
        constants = {k: round(v, 5) for k, v in fit["constants"].items()}
        print(f"  {law:18s} {constants}", flush=True)


def main() -> None:
    gamma, bell = rows()
    x = "skewness of the numbers"
    with_bell = asking.family_law(HERE, LAB, "skewness-with-bell", x, [*gamma, bell], "skewness")
    show(with_bell)
    alone = asking.family_law(HERE, LAB, "skewness-gamma", x, gamma, "skewness")
    show(alone)
    (LAB / "skewness.json").write_text(
        json.dumps({"with_bell": with_bell, "gamma_alone": alone, "bell": bell}, indent=1)
    )


if __name__ == "__main__":
    main()
