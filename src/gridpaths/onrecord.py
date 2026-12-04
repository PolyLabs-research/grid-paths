"""Every limit on the record, in one list.

Looks need the worlds already measured, and those are spread over the studies' records. This
gathers them: each world's kind, settings, proportion, its limit read with the power fixed
(`limits.fixed_power_limit`) and that limit's error, whether the loop read a limit at all,
and where the number came from. Nothing is measured; it only reads files.

Sources, in this order (a world met twice keeps its first entry, so no world counts twice):

- lab/sharp.json: the square worlds of stages 0 to 2b (questions/sharp.py);
- studies/shape: the bell-curve, uniform and gamma (shape 2^-1.5) worlds in eleven directions;
- the studies whose records list worlds with their limits: collected, slope, strip, thin,
  thin-tails, thin-skew, thin-rate, parabola.

Stage 6's rounded worlds are not here: that study kept each rounded world's change in limit,
not the limit itself. Nor are the studies from stage 12 on (whole, tails, above-two): the
looks that used this list read the record as it stood before them, and adding those studies
would change what the looks print.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from gridpaths.properties import hazard, kurtosis, skewness

ROOT = Path(__file__).resolve().parents[2]
STUDIES = ("collected", "slope", "strip", "thin", "thin-tails", "thin-skew", "thin-rate",
           "parabola")  # fmt: skip
SHAPE_FAMILIES = {"n": ("normal", {}), "u": ("uniform", {}),
                  "f": ("gamma", {"shape": 2.0**-1.5})}  # fmt: skip


def _last(path: Path) -> dict:
    return json.loads(path.read_text().splitlines()[-1])


def _key(kind: str, settings: dict, proportion: float) -> tuple:
    return kind, tuple(sorted((k, round(v, 6)) for k, v in settings.items())), round(proportion, 6)


def worlds() -> list[dict]:
    """Every world on the record: kind, settings, proportion, limit, error, read, source,
    skewness, kurtosis, hazard."""
    out: list[dict] = []
    seen: set[tuple] = set()

    def add(kind, settings, proportion, limit, error, read, source):
        key = _key(kind, settings, proportion)
        if key in seen or limit is None or error is None:
            return
        seen.add(key)
        out.append({"kind": kind, "settings": settings, "proportion": proportion,
                    "limit": limit, "error": error, "read": bool(read), "source": source,
                    "skewness": skewness(kind, **settings),
                    "kurtosis": kurtosis(kind, **settings),
                    "hazard": hazard(kind, **settings)})  # fmt: skip

    for w in json.loads((ROOT / "lab/sharp.json").read_text()):
        add(w["kind"], w["settings"], 1.0, w["limit"], w["error"], w["read"], "sharp")
    shape = _last(ROOT / "studies/shape/records.jsonl")
    for family, (kind, settings) in SHAPE_FAMILIES.items():
        for r in shape["detail"][family]["rows"]:
            add(kind, settings, r["proportion"], r["limit"], r["error"], r["read"], "shape")
    for study in STUDIES:
        for r in _last(ROOT / f"studies/{study}/records.jsonl")["detail"]:
            if not isinstance(r, dict) or "limit" not in r:
                continue
            kind = r.get("world", "gamma")
            settings = r.get("settings", {"shape": r["shape"]} if "shape" in r else {})
            add(kind, settings, r.get("proportion", 1.0), r["limit"], r.get("error"),
                r.get("read", True), study)  # fmt: skip
    return out


def in_scope(w: dict, low: float = 0.0, high: float = 2.0, continuous: bool = True) -> bool:
    """Read, of skewness in [low, high], and (by default) not a whole-number kind."""
    whole = w["kind"] in {"geometric", "bernoulli", "negative_binomial", "poisson"}
    return w["read"] and low <= w["skewness"] <= high and not (continuous and whole)


def z(found: float, error: float, predicted: float, predicted_error: float = 0.0) -> float:
    return (found - predicted) / math.hypot(error, predicted_error)
