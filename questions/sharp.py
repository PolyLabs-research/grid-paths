"""
Every world measured so far, read again with the power fixed.

    python questions/sharp.py

Exploratory. Nothing new is measured: each world's runs are on disk from the question the loop
was asked about it, and this reads a second limit from the same runs with
`gridpaths.limits.fixed_power_limit`, the limit that studies/errors checked. The loop's own
limit stands beside it. The worlds were all chosen, and their mean readings studied, before
this way of reading them existed, so nothing here is a prediction.

Writes lab/sharp.json: one entry per world, with the kind, its settings, its exact skewness
and kurtosis, the direction of its hazard, both limits, and whether the loop read a limit.
"""

from __future__ import annotations

import json
from pathlib import Path

from gridpaths.limits import by_side, fixed_power_limit, records_of, spread_power
from gridpaths.properties import hazard, kurtosis, skewness

ROOT = Path(__file__).resolve().parents[1]


def _world(source: str, lab: str, kind: str, settings: dict, w: dict, limit: str) -> dict:
    return {
        "from": source,
        "lab": lab,
        "id": w["id"],
        "kind": kind,
        "settings": settings,
        "read": w["read"],
        # studies that keep both limits name the loop's "loop_limit" and "loop_error"
        "loop_limit": w.get("loop_limit", w.get(limit)),
        "loop_error": w.get("loop_error", w.get(f"{limit}_error")),
    }


def worlds() -> list[dict]:
    """Every world the loop has been asked about: where its runs are, what kind it is, and
    what the loop made of it."""
    out = []
    stage0 = json.loads((ROOT / "studies/instrument/records.jsonl").read_text().splitlines()[-1])
    for w in stage0["detail"]["worlds"]:
        settings = {"q": w["q"]} if "q" in w else {}
        out.append(_world("stage 0", "studies/instrument/lab", w["world"], settings, w, "c"))
    for w in json.loads((ROOT / "lab/gamma.json").read_text())["worlds"]:
        out.append(_world("stage 1", "lab", "gamma", {"shape": w["shape"]}, w, "limit"))
    for study in ("bell-curve", "hazard", "rivals"):
        path = ROOT / "studies" / study / "records.jsonl"
        if not path.exists():
            continue
        detail = json.loads(path.read_text().splitlines()[-1])["detail"]
        for w in detail if isinstance(detail, list) else [detail]:
            settings = w.get("settings") or {}
            out.append(_world(study, f"studies/{study}/lab", w["world"], settings, w, "limit"))
    return out


def sharp(world: dict) -> dict:
    sides = by_side(records_of(ROOT / world["lab"], world["id"]))
    fit = fixed_power_limit(sides)
    power, power_error = spread_power(sides)
    kind, settings = world["kind"], world["settings"]
    return {
        **world,
        "limit": fit["limit"],
        "error": fit["error"],
        "chi2": fit["chi2"],
        "dof": fit["dof"],
        "spread_power": power,
        "spread_power_error": power_error,
        "skewness": skewness(kind, **settings),
        "kurtosis": kurtosis(kind, **settings),
        "hazard": hazard(kind, **settings),
    }


def main() -> None:
    table = [sharp(w) for w in worlds()]
    print(
        "from        kind               settings                 hazard   skew   kurt   "
        "loop's limit        power fixed         chi2/dof"
    )
    for w in table:
        loop = f"{w['loop_limit']:.4f} ± {w['loop_error']:.4f}" if w["loop_limit"] else "-"
        loop += "" if w["read"] else " (not read)"
        settings = ", ".join(f"{k}={v:g}" for k, v in w["settings"].items())
        print(
            f"{w['from']:11s} {w['kind']:18s} {settings:24s} {w['hazard']:8s} "
            f"{w['skewness']:5.2f} {w['kurtosis']:6.2f}   {loop:19s} "
            f"{w['limit']:.4f} ± {w['error']:.4f}   {w['chi2'] / w['dof']:.2f}"
        )
    (ROOT / "lab/sharp.json").write_text(json.dumps(table, indent=1))


if __name__ == "__main__":
    main()
