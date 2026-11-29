"""
A first look: the instrument on the solved worlds. Exploratory: it claims nothing.

    python studies/instrument/look.py twin [REPLICATES]   # sizing, on the exact twin
    python studies/instrument/look.py tiny                # the whole pipeline once, small

**What is asked.** Stage 0 of docs/plan.md. Before the loop is trusted in a world whose shape
nobody knows, it is put to the two worlds whose shape is known (exponential and geometric
numbers), where the reading of a square grid settles to exactly 2. The instrument has two
steps, and both are checked:

1. *One world's limit.* A question to the loop: how does the reading depend on the side of
   the grid? The loop is offered nine laws. The right one levels off at a limit c as a power
   of the side (`shifted_power`, y = c + a*x**b), and c is the number the later stages want.
   The limit is read only where the loop's verdict is "found" and the law is that one.
2. *A law across worlds.* The limits of a family of worlds become a table (one row per world,
   with the limit's error), and the loop is asked how the limit depends on the family's knob.
   For geometric numbers of every q the limit is 2, so the right answer is "constant".

**What is read.** `numbers` below: how many worlds got the right law, a wrong one or no
answer; how far each limit is from 2, in its own stated errors and outright; and what the
loop says of the family.

**How it is sized.** The exponential world has an exact twin that needs no grid
(src/gridpaths/twin.py), so the same question can be put to it many times for almost nothing.
`twin` does that, on look streams, to see how often the design gets an answer and how good
the limit and its error are. `tiny` runs the whole pipeline on real grids, small, to see that
the code holds together. Neither reads a stream the registered run will use.

**What it showed** (2026-11-29). All of it exploratory, on look streams.

- *One asking of the exponential world on real grids* (stream 11, the design below): found,
  the right law, limit 2.010 ± 0.008, power -0.57 ± 0.05. About 45 seconds of one core.
- *The same question put to the twin 100 times* (streams 1001 to 1100): the right law 95
  times, a wrong law never, no answer 5 times. The 95 limits averaged 1.9992, with stated
  errors averaging 0.0066. Four of the 95 were more than two of their own errors from 2
  (about what honest errors give); the worst was 2.76 errors and 0.019 outright. The misses
  lean low and are not symmetric: a limit that comes out low comes with a small stated error
  (the average miss was -0.24 errors). The fitted powers averaged -0.673, against -2/3.
- *Two geometric worlds on real grids at the full design* (q = 0.1 and q = 0.9, the ends of
  the family; streams 3010 and 3090): both found, the right law, limits 2.009 ± 0.010 and
  1.998 ± 0.007, powers -0.59 and -0.65.
- *The whole pipeline on tiny grids* (sides 10 to 220): no world got an answer, as expected
  of grids that small, and the family step found "constant" from the rough limits. It showed
  that the code holds together and nothing more.

What is worth putting on the record: the whole instrument, on fresh streams, in all ten solved
worlds, with the family step and a planted trend as its control. That is study.py. What would
count against it: a wrong law named anywhere, limits whose stated errors do not cover 2, or a
family step that sees a trend where there is none or misses the one planted.

One thing the look did not settle: the twin is the exponential world only. Whether the eight
geometric worlds between the two looked at behave as well is what the registered run tests.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
import sys
from pathlib import Path

from research_loop import cli
from research_loop.ledger import Ledger

HERE = Path(__file__).resolve().parent

# The laws on offer: the nine that research-loop's own check on real tables used
# (research-loop/scripts/realdata.py), "the laws of Kepler's library a known answer could be".
# Chosen by that rule, before anything was run here.
LAWS = [
    "constant",
    "logarithmic",
    "linear",
    "power",
    "exponential",
    "exponential_area",
    "relaxation",
    "logistic",
    "shifted_power",
]
RIGHT = "shifted_power"

# The design of one world's question. `design()` returns it; the look tries others.
FIT_AT = [100, 150, 200, 300, 400, 600, 800, 1200]
HELDOUT_POOL = [1600, 2400, 3200, 4800]
REPEATS = 100

GEOMETRIC_Q = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
# The loop's rule for a table holds out the largest quarter of the knob's values and every
# fourth of the rest, and fits at least four: that takes six rows.
FAMILY_NEEDS = 6

SIZE_QUESTION = """# Written by studies/instrument/look.py.
id = "{id}"
x = "side of the grid"
y = "reading"
fit_at = {fit_at}
heldout_pool = {heldout_pool}
repeats = {repeats}
laws = {laws}

[experiment]
kind = "function"
function = "{id}.py:run"
"""

GRID_EXPERIMENT = '''"""Written by studies/instrument/look.py: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading({name!r}, side, side, stream={stream}, seed=seed{settings})
'''

TWIN_EXPERIMENT = '''"""Written by studies/instrument/look.py: one draw from the exponential world's twin."""

from gridpaths.twin import twin_reading


def run(side, seed):
    return twin_reading(side, side, stream={stream}, seed=seed)
'''  # noqa: E501

FAMILY_QUESTION = """# Written by studies/instrument/look.py.
id = "{id}"
x = "{x}"
y = "limit of the reading"

[experiment]
kind = "table"
table = "{id}.csv"
x_column = "x"
y_column = "limit"
y_err_column = "error"
"""


def design(fit_at=None, heldout_pool=None, repeats=None) -> dict:
    return {
        "fit_at": list(fit_at or FIT_AT),
        "heldout_pool": list(heldout_pool or HELDOUT_POOL),
        "repeats": int(repeats or REPEATS),
    }


def _write_once(path: Path, text: str) -> None:
    """Write a generated file, or check that the one already there is the same: a question
    that is carried on must be the question that was started."""
    if path.exists():
        if path.read_text() != text:
            raise RuntimeError(f"{path} exists and differs from what would be written")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def ask(lab: Path, qid: str) -> dict:
    """Put questions/<qid>.toml to the loop (it carries on if it was interrupted) and return
    the loop's own summary."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        status = cli.main(["ask", str(lab / "questions" / f"{qid}.toml"), "--lab", str(lab)])
    if status != 0:
        raise RuntimeError(f"lab ask {qid} ended with status {status}")
    return json.loads(out.getvalue())


def final_fits(lab: Path, qid: str) -> dict:
    """Every law's fit to all the settings measured, from the question's last round that fitted
    anything (a question can end with a closing entry that carries no fits, when its pool of
    held-out settings is used up)."""
    ledger = Ledger(lab / "ledger.jsonl")
    question = [q for q in ledger.questions() if q["body"].get("id") == qid][-1]
    fits = {}
    for entry in ledger.of("verdict"):
        if entry["body"].get("question") == question["hash"]:
            fits = entry["body"].get("all_data_fits") or fits
    return fits


def size_question(lab: Path, qid: str, experiment: str, spec: dict) -> dict:
    """One world's question, asked: the verdict, and the limit where it may be read."""
    questions = lab / "questions"
    _write_once(questions / f"{qid}.py", experiment)
    _write_once(
        questions / f"{qid}.toml",
        SIZE_QUESTION.format(
            id=qid,
            fit_at=json.dumps(spec["fit_at"]),
            heldout_pool=json.dumps(spec["heldout_pool"]),
            repeats=spec["repeats"],
            laws=json.dumps(LAWS),
        ),
    )
    summary = ask(lab, qid)
    out = {
        "id": qid,
        "verdict": summary["verdict"],
        "law": summary.get("law"),
        "rounds": summary.get("rounds"),
        "runs": summary.get("runs"),
    }
    fit = final_fits(lab, qid).get(RIGHT)
    if fit and fit.get("success"):
        for name in ("c", "a", "b"):
            out[name] = fit["params"][name]
            out[f"{name}_error"] = fit["stderr"][name]
    out["read"] = out["verdict"] == "found" and out["law"] == RIGHT and "c" in out
    return out


def grid_world(lab: Path, qid: str, name: str, stream: int, spec: dict, **settings) -> dict:
    text = "".join(f", {k}={v!r}" for k, v in sorted(settings.items()))
    experiment = GRID_EXPERIMENT.format(name=name, stream=stream, settings=text)
    return {"world": name, **settings, **size_question(lab, qid, experiment, spec)}


def twin_world(lab: Path, qid: str, stream: int, spec: dict) -> dict:
    experiment = TWIN_EXPERIMENT.format(stream=stream)
    return {"world": "exponential (twin)", **size_question(lab, qid, experiment, spec)}


def family_question(lab: Path, qid: str, x: str, rows: list[tuple[float, float, float]]) -> dict:
    """The limits of a family of worlds as a table, and the loop asked how they depend on the
    family's knob. `rows`: (knob, limit, its error). The loop holds out the largest quarter of
    the knob's values and every fourth of the rest (its rule for tables)."""
    if len(rows) < FAMILY_NEEDS:
        return {"id": qid, "verdict": "not asked", "law": None, "rows": len(rows)}
    questions = lab / "questions"
    table = "x,limit,error\n" + "".join(f"{k!r},{c!r},{e!r}\n" for k, c, e in sorted(rows))
    _write_once(questions / f"{qid}.csv", table)
    _write_once(questions / f"{qid}.toml", FAMILY_QUESTION.format(id=qid, x=x))
    summary = ask(lab, qid)
    out = {"id": qid, "verdict": summary["verdict"], "law": summary.get("law"), "rows": len(rows)}
    fits = final_fits(lab, qid)
    fit = fits.get("constant")
    if fit and fit.get("success"):
        out["constant"] = fit["params"]["a"]
        out["constant_error"] = fit["stderr"]["a"]
    line = fits.get("linear")  # y = a*x + b
    if line and line.get("success"):
        out["slope"] = line["params"]["a"]
        out["slope_error"] = line["stderr"]["a"]
    return out


# The control for the second step: a trend put into the family's table by hand, which the loop
# must not call constant. 0.1 per unit of the knob is 0.08 over the family's range, under a
# third of the gap the first rough look saw between the uniform world and the solved ones
# (0.27), so a method that misses this would miss what the later stages look for.
PLANTED_SLOPE = 0.1


def plant(rows: list[tuple[float, float, float]]) -> list[tuple[float, float, float]]:
    return [(k, c + PLANTED_SLOPE * k, e) for k, c, e in rows]


TRUE_LIMIT = 2.0


def numbers(worlds: list[dict], family: dict | None = None, planted: dict | None = None) -> dict:
    """The measures, from the worlds' answers (and the family's, when there is one). The
    registered study calls this same function, so the look and the test measure the same
    thing. A miss is how far a limit is from 2 in units of its own stated error."""
    read = [w for w in worlds if w["read"]]
    misses = [(w["c"] - TRUE_LIMIT) / w["c_error"] for w in read]
    out = {
        "worlds": len(worlds),
        "right": len(read),
        "wrong": sum(w["verdict"] == "found" and w["law"] != RIGHT for w in worlds),
        "no_answer": sum(w["verdict"] != "found" for w in worlds),
        "worst_miss": max((abs(m) for m in misses), default=None),
        "mean_miss": sum(misses) / len(misses) if misses else None,
        "misses_over_2": sum(abs(m) > 2 for m in misses),
        "worst_off": max((abs(w["c"] - TRUE_LIMIT) for w in read), default=None),
        "mean_limit": sum(w["c"] for w in read) / len(read) if read else None,
        "mean_error": sum(w["c_error"] for w in read) / len(read) if read else None,
        "mean_exponent": sum(w["b"] for w in read) / len(read) if read else None,
    }
    if family is not None:
        found = family["verdict"] == "found"
        out["family_rows"] = family["rows"]
        out["family_constant_found"] = int(found and family["law"] == "constant")
        out["family_wrong"] = int(found and family["law"] != "constant")
        if "constant" in family:
            out["family_constant"] = family["constant"]
            out["family_miss"] = abs(family["constant"] - TRUE_LIMIT) / family["constant_error"]
    if planted is not None:
        found = planted["verdict"] == "found"
        out["planted_rows"] = planted["rows"]
        out["planted_constant_found"] = int(found and planted["law"] == "constant")
        out["planted_law"] = planted["law"] if found else planted["verdict"]
        out["planted_slope"] = planted.get("slope")
    return out


def family_rows(worlds: list[dict], knob: str) -> list[tuple[float, float, float]]:
    return [(w[knob], w["c"], w["c_error"]) for w in worlds if w["read"] and knob in w]


def look_twin(replicates: int, spec: dict, tag: str) -> dict:
    """The exponential world's question, put to its twin `replicates` times on look streams."""
    lab = HERE / "scratch" / f"twin-{tag}"
    worlds = [twin_world(lab, f"twin-{r:03d}", 1000 + r, spec) for r in range(1, replicates + 1)]
    for w in worlds:
        limit = f"{w['c']:.4f} ± {w['c_error']:.4f}  b {w['b']:.3f}" if "c" in w else "-"
        print(f"  {w['id']}  {w['verdict']:12s} {str(w['law']):14s} {limit}", flush=True)
    return numbers(worlds)


def look_tiny() -> dict:
    """The whole pipeline once on real grids, with a design far too small to mean anything:
    it shows that the code holds together, and nothing else."""
    lab = HERE / "scratch" / "tiny"
    spec = design([10, 14, 20, 28, 40, 56, 80], [110, 160, 220], 40)
    worlds = [grid_world(lab, "exponential", "exponential", 2000, spec)]
    for i, q in enumerate(GEOMETRIC_Q):
        qid = f"geometric-{round(100 * q):02d}"
        worlds.append(grid_world(lab, qid, "geometric", 2001 + i, spec, q=q))
    for w in worlds:
        print(" ", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in w.items()})
    # every geometric world's fitted limit goes in, read or not: this only exercises the code
    rows = [(w["q"], w["c"], w["c_error"]) for w in worlds if "q" in w and "c" in w]
    family = family_question(lab, "geometric-family", "q", rows)
    planted = family_question(lab, "geometric-family-planted", "q", plant(rows))
    print(" ", family)
    print(" ", planted)
    return numbers(worlds, family, planted)


def look_grids(qs: list[float]) -> dict:
    """Real grids at the full design, on look streams: geometric worlds of the given q."""
    lab = HERE / "scratch" / "grids"
    worlds = []
    for q in qs:
        qid = f"geometric-{round(100 * q):02d}"
        worlds.append(grid_world(lab, qid, "geometric", 3000 + round(100 * q), design(), q=q))
        w = worlds[-1]
        limit = f"{w['c']:.4f} ± {w['c_error']:.4f}  b {w['b']:.3f}" if "c" in w else "-"
        print(f"  {w['id']}  {w['verdict']:12s} {str(w['law']):14s} {limit}", flush=True)
    return numbers(worlds)


def main(argv: list[str]) -> None:
    what = argv[0] if argv else "twin"
    if what == "tiny":
        result = look_tiny()
    elif what == "grids":
        result = look_grids([float(a) for a in argv[1:]])
    elif what == "twin":
        replicates = int(argv[1]) if len(argv) > 1 else 20
        tag = argv[2] if len(argv) > 2 else "base"
        spec = design(*(json.loads(a) for a in argv[3:6]))
        print(f"design {tag}: {spec}")
        result = look_twin(replicates, spec, tag)
    else:
        raise SystemExit(f"unknown look {what!r}: twin, grids or tiny")
    print(
        json.dumps(
            {
                k: (v if not isinstance(v, float) or math.isfinite(v) else None)
                for k, v in result.items()
            },
            indent=1,
        )
    )


if __name__ == "__main__":
    main(sys.argv[1:])
