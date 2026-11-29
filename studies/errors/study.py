"""
A registered test: is the limit with the power fixed honest, and is the power what it assumes?

    python studies/errors/study.py register     then commit and push
    python studies/errors/study.py run
    lab verify studies/errors

**Why.** D4 (d). The look in this folder found a way to read a world's limit about four times
more sharply than the loop does: take the power with which the reading approaches its limit
as known (-2/3), and the limit is one constant of a straight-line fit
(`gridpaths.limits.fixed_power_limit`). On the look's draws it was honest. But its fit cannot
tell whether the power is right, so it is only as good as that assumption. This puts both
halves on the record before the sharper limit is used for anything.

**What is run.**

- T, the twin: 300 fresh draws of the exponential world's twin (streams 10,036 to 10,335),
  each 100 runs at each of twelve sides from 100 to 4,800. The truth is exactly 2.
- G, grids: four solved worlds on real grids that nothing has run (exponential; geometric with
  q = 0.25, 0.55 and 0.85; streams 10,336 to 10,339), the same twelve sides and 100 grids at
  each. The truth is exactly 2.
- S, the spread: in the 22 unsolved worlds already measured (13 gamma worlds, the bell curve,
  and the eight of the hazard test), the power with which the spread of the readings shrinks
  as the side grows, from the runs on disk. Their mean readings have been studied; their
  spreads have not been looked at by anything.

**Predictions** (`predictions`).

- T: the limits average within 0.0004 of 2; their misses, in their own stated errors, have a
  root mean square of at most 1.15; at least 92% are within two errors; and they spread by
  at most 0.0020.
- G: no world is more than 3 errors from 2, and the four average within 0.0027 of 2.
- S: the spread's power averages within 0.012 of the twin's value over the 22 worlds, and no
  world's is more than 3.5 errors from it.

S is the one that matters most and the one most able to fail: it is the only check of the
assumption in worlds nobody has solved, and it is about numbers the look never saw.

A claim holds if its number is inside its bound and fails if it is not.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling

from gridpaths import reading
from gridpaths.limits import by_side, fixed_power_limit, records_of, spread_power

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
look = sibling(__file__, "look")  # the sides, and the twin's draws

TWIN_DRAWS, TWIN_FIRST = 300, 10_036  # data/ledger.jsonl: streams 10,036 to 10,335
GRIDS = [  # id, kind, settings; streams 10,336 to 10,339 in this order
    ("exponential", "exponential", {}),
    ("geometric-25", "geometric", {"q": 0.25}),
    ("geometric-55", "geometric", {"q": 0.55}),
    ("geometric-85", "geometric", {"q": 0.85}),
]
GRID_FIRST = 10_336
RUNS = 100

# the bounds, each with the rule it was set by
# The look's 300 draws averaged 1.9999, and an average of 300 is good to 0.0001. 0.0004 is a
# quarter of one limit's error: a bias that size would be hidden in any single limit.
T_MEAN_WITHIN = 0.0004
# Honest errors give a root mean square miss of 1; the look gave 0.95, and 300 draws fix it to
# about 0.04. 1.15 is the look's value plus five of those.
T_RMS = 1.15
# Honest errors put 95.4% within two; the look gave 96%; 300 draws fix a share that size to
# about 0.012. 0.92 is three of those under.
T_WITHIN_2 = 0.92
# The look's limits spread by 0.0016. The claim of sharpness is that they spread by under a
# third of the loop's 0.0066.
T_SPREAD = 0.0020
# With honest errors one world in 370 is three errors out.
G_WORST = 3.0
# One limit is good to about 0.0018, so an average of four to 0.0009; 0.0027 is three of those.
G_MEAN_WITHIN = 0.0027
# On the look's draws of the twin the spread's power read -0.661 (not quite -2/3 at these
# sides), each draw good to 0.017. An average over 22 worlds is good to 0.0036; 0.012 is a
# little over three of those. A power of -0.60 would miss it by seventeen.
S_TWIN, S_MEAN_WITHIN, S_WORST = -0.661, 0.012, 3.5
S_ENOUGH = 20


def question() -> dict:
    return {
        "id": "errors",
        "title": "Is the limit with the power fixed honest, and is the power what it assumes?",
        "why": (
            "Fixing the power of the approach at -2/3 gives a limit about four times sharper "
            "than the loop's, but its fit cannot tell whether the power is right."
        ),
        "seen_before_registration": (
            "Look streams 4001 to 4300 of the twin: the limit with the power fixed and a term "
            "in 1/side averaged 1.9999, spread 0.0016, stated error 0.0017, 96% within two "
            "errors; the spread's power read -0.661 on average, 0.018 from draw to draw. The "
            "records of the twelve worlds without memory already measured: limits averaging "
            "2.0001, all within two errors of 2; spread powers -0.643 to -0.695. The mean "
            "readings of the 22 unsolved worlds, through the loop's own fits. Not seen: any "
            "of streams 10,036 to 10,339; and the spread of the readings in any unsolved "
            "world, which no script has computed."
        ),
    }


def predictions() -> list[dict]:
    spread = {"measure": "s_worlds", "at_least": S_ENOUGH}
    return [
        claim("T1", f"the twin's limits average within {T_MEAN_WITHIN} of 2", measure="t_mean",
              at_least=2 - T_MEAN_WITHIN, at_most=2 + T_MEAN_WITHIN,
              drawn_from="the look: 1.9999 over 300 draws; see T_MEAN_WITHIN"),
        claim("T2", f"their misses have a root mean square of at most {T_RMS}", measure="t_rms",
              at_most=T_RMS, drawn_from="the look: 0.95; see T_RMS"),
        claim("T3", f"at least {T_WITHIN_2:.0%} are within two of their errors of 2",
              measure="t_within_2", at_least=T_WITHIN_2,
              drawn_from="the look: 96%; see T_WITHIN_2"),
        claim("T4", f"they spread by at most {T_SPREAD}", measure="t_spread", at_most=T_SPREAD,
              drawn_from="the look: 0.0016, against the loop's 0.0053; see T_SPREAD"),
        claim("G1", f"no solved grid world is more than {G_WORST:g} errors from 2",
              measure="g_worst", at_most=G_WORST,
              drawn_from="the twelve worlds without memory of the look were all within 2"),
        claim("G2", f"the four solved grid worlds average within {G_MEAN_WITHIN} of 2",
              measure="g_mean", at_least=2 - G_MEAN_WITHIN, at_most=2 + G_MEAN_WITHIN,
              drawn_from="the look's twelve averaged 2.0001; see G_MEAN_WITHIN"),
        claim("S1", "over the unsolved worlds the power of the spread averages within "
              f"{S_MEAN_WITHIN} of the twin's {S_TWIN}", measure="s_mean",
              at_least=S_TWIN - S_MEAN_WITHIN, at_most=S_TWIN + S_MEAN_WITHIN,
              drawn_from="the twin and the twelve worlds without memory; see S_MEAN_WITHIN",
              needs=spread),
        claim("S2", f"no unsolved world's is more than {S_WORST} of its errors from it",
              measure="s_worst", at_most=S_WORST,
              drawn_from="with honest errors the worst of 22 is past 3.5 one time in 100",
              needs=spread),
    ]  # fmt: skip


def unsolved_worlds() -> list[tuple[str, Path, str]]:
    """(name, lab folder, question id) for the 22 unsolved worlds whose limit the loop read."""
    out = []
    gamma = json.loads((ROOT / "lab/gamma.json").read_text())["worlds"]
    for w in gamma:
        if w["read"] and w["shape"] != 1.0:
            out.append((f"gamma, shape {w['shape']:.3g}", ROOT / "lab", w["id"]))
    out.append(("bell curve", ROOT / "studies/bell-curve/lab", "bell-curve"))
    hazard = json.loads((ROOT / "studies/hazard/records.jsonl").read_text().splitlines()[-1])
    for w in hazard["detail"]:
        if w["read"] and w["wid"] != "L1":
            out.append((f"{w['world']} {w['settings']}", ROOT / "studies/hazard/lab", w["id"]))
    return out


def grid_runs(wid: str, name: str, stream: int, settings: dict) -> list[dict]:
    """The world's runs, made if they are not already on disk (a resumed run repeats none)."""
    path = HERE / "runs" / f"{wid}.jsonl"
    path.parent.mkdir(exist_ok=True)
    done = [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
    have = {(r["x"], r["seed"]) for r in done}
    with path.open("a") as out:
        for side in look.SIDES:
            for seed in range(1, RUNS + 1):
                if (side, seed) in have:
                    continue
                record = {"x": side, "seed": seed,
                          "y": reading(name, side, side, stream, seed, **settings)}  # fmt: skip
                out.write(json.dumps(record) + "\n")
                out.flush()
                done.append(record)
    return done


def execute(path: Path, workers: int) -> None:
    twin = [fixed_power_limit(look.twin_sides(TWIN_FIRST + r)) for r in range(TWIN_DRAWS)]
    limits = np.array([f["limit"] for f in twin])
    miss = (limits - 2.0) / np.array([f["error"] for f in twin])
    grids = []
    for i, (wid, name, settings) in enumerate(GRIDS):
        fit = fixed_power_limit(by_side(grid_runs(wid, name, GRID_FIRST + i, settings)))
        grids.append({"id": wid, "world": name, "settings": settings, **fit})
    g_miss = [(g["limit"] - 2.0) / g["error"] for g in grids]
    spreads = []
    for name, lab, qid in unsolved_worlds():
        power, error = spread_power(by_side(records_of(lab, qid)))
        spreads.append({"world": name, "power": power, "error": error})
    s_miss = [(s["power"] - S_TWIN) / s["error"] for s in spreads]
    record = {
        "t_mean": float(limits.mean()),
        "t_rms": float(np.sqrt(np.mean(miss**2))),
        "t_within_2": float(np.mean(np.abs(miss) < 2)),
        "t_spread": float(limits.std(ddof=1)),
        "t_mean_error": float(np.mean([f["error"] for f in twin])),
        "g_worst": float(np.max(np.abs(g_miss))),
        "g_mean": float(np.mean([g["limit"] for g in grids])),
        "s_worlds": len(spreads),
        "s_mean": float(np.mean([s["power"] for s in spreads])),
        "s_worst": float(np.max(np.abs(s_miss))),
        "detail": {"grids": grids, "spreads": spreads},
    }
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
