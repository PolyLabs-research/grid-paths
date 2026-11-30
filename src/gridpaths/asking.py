"""Putting a world's questions to the loop: the instrument that studies/instrument checked.

Two steps.

1. **One world's limit** (`world_limit`). A question to the loop: how does the reading of a
   grid depend on its side? The limit is the constant c of the law that levels off as a power
   of the side (y = c + a*x**b), and it is *read* only where the loop's verdict is "found"
   and the law found is that one. Anything else leaves the world without a limit.
2. **A law across worlds** (`family_law`). The limits read in a family of worlds become a
   table, one row per world with the limit's error, and the loop is asked how the limit
   depends on the family's knob. The loop holds out the largest quarter of the knob's values
   and every fourth of the rest.

The question files are generated here, written once, and checked against what would be
written whenever a question is carried on, so a question cannot change under its own ledger.
The design is the one stage 0 fixed and tested; change it only with a new check.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
from pathlib import Path

from research_loop import cli
from research_loop.ledger import Ledger

# The nine laws research-loop's own check on real tables used: "the laws of Kepler's library
# a known answer could be". The same nine were on offer in stage 0.
LAWS = (
    "constant",
    "logarithmic",
    "linear",
    "power",
    "exponential",
    "exponential_area",
    "relaxation",
    "logistic",
    "shifted_power",
)
LEVELS_OFF_AS_A_POWER = "shifted_power"

# Stage 0's design for one world: 100 grids at each side; eight sides for the fit and a pool of
# four larger ones for the loop to hold out from.
FIT_AT = (100, 150, 200, 300, 400, 600, 800, 1200)
HELDOUT_POOL = (1600, 2400, 3200, 4800)
REPEATS = 100

FAMILY_NEEDS = 6  # rows the loop's rule for a table needs: four to fit, two held out

SIZE_QUESTION = """# Written by gridpaths.asking.
id = "{id}"
x = "{x}"
y = "reading"
fit_at = {fit_at}
heldout_pool = {heldout_pool}
repeats = {repeats}
laws = {laws}

[experiment]
kind = "function"
function = "{id}.py:run"
"""

EXPERIMENT = '''"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading({name}, side, side, stream={stream}, seed=seed{settings})
'''

# A grid that is not square: `side` is the side of the square of the same area, and the grid
# has rows = side * sqrt(proportion) and columns = side / sqrt(proportion), to the nearest whole
# number, so that rows over columns is the proportion.
EXPERIMENT_OBLONG = '''"""Written by gridpaths.asking: the reading of one grid, {proportion:g} times as tall as wide."""

from gridpaths import reading

ROOT = {root!r}  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading({name}, rows, cols, stream={stream}, seed=seed{settings})
'''  # noqa: E501

FAMILY_QUESTION = """# Written by gridpaths.asking.
id = "{id}"
x = "{x}"
y = "limit of the reading"
laws = {laws}

[experiment]
kind = "table"
table = "{id}.csv"
x_column = "x"
y_column = "limit"
y_err_column = "error"
"""


def _write_once(path: Path, text: str) -> None:
    if path.exists():
        if path.read_text() != text:
            raise RuntimeError(f"{path} exists and differs from what would be written")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def ask(questions: Path, lab: Path, qid: str) -> dict:
    """Put questions/<qid>.toml to the loop, which carries on if it was interrupted and does
    nothing if it has answered. Returns the loop's own summary."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        status = cli.main(["ask", str(questions / f"{qid}.toml"), "--lab", str(lab)])
    if status != 0:
        raise RuntimeError(f"lab ask {qid} ended with status {status}")
    return json.loads(out.getvalue())


def last_fits(lab: Path, qid: str) -> dict:
    """Every law's fit to all the settings measured, from the question's last round that fitted
    anything (a question can end with a closing entry that carries no fits)."""
    ledger = Ledger(lab / "ledger.jsonl")
    question = [q for q in ledger.questions() if q["body"].get("id") == qid][-1]
    fits = {}
    for entry in ledger.of("verdict"):
        if entry["body"].get("question") == question["hash"]:
            fits = entry["body"].get("all_data_fits") or fits
    return fits


def world_limit(
    questions: Path,
    lab: Path,
    qid: str,
    name: str,
    stream: int,
    design: dict | None = None,
    proportion: float = 1.0,
    **settings,
) -> dict:
    """Ask one world's size question and return its answer: the verdict, the law, the constants
    of the power-approach law fitted to every size measured, and `read`, whether the limit may
    be taken from them. `design` (fit_at, heldout_pool, repeats) is stage 0's unless given;
    only stage 0's has been checked. `proportion` is rows over columns: 1 for a square grid;
    for any other, the question's "side" is the side of the square of the same area."""
    if not 0 < proportion <= 1:
        raise ValueError("proportion is rows over columns, above 0 and at most 1")
    design = {"fit_at": FIT_AT, "heldout_pool": HELDOUT_POOL, "repeats": REPEATS, **(design or {})}
    text = "".join(f", {k}={v!r}" for k, v in sorted(settings.items()))
    if proportion == 1.0:
        experiment = EXPERIMENT.format(name=json.dumps(name), stream=stream, settings=text)
        x = "side of the grid"
    else:
        experiment = EXPERIMENT_OBLONG.format(
            name=json.dumps(name),
            stream=stream,
            settings=text,
            proportion=proportion,
            root=math.sqrt(proportion),
        )
        x = "side of the square of the same area"
    _write_once(questions / f"{qid}.py", experiment)
    _write_once(
        questions / f"{qid}.toml",
        SIZE_QUESTION.format(
            id=qid,
            x=x,
            fit_at=json.dumps(list(design["fit_at"])),
            heldout_pool=json.dumps(list(design["heldout_pool"])),
            repeats=design["repeats"],
            laws=json.dumps(list(LAWS)),
        ),
    )
    summary = ask(questions, lab, qid)
    out = {
        "id": qid,
        "world": name,
        **settings,
        "proportion": proportion,
        "stream": stream,
        "verdict": summary["verdict"],
        "law": summary.get("law"),
        "rounds": summary.get("rounds"),
        "runs": summary.get("runs"),
    }
    fit = last_fits(lab, qid).get(LEVELS_OFF_AS_A_POWER)
    if fit and fit.get("success"):
        out["limit"] = fit["params"]["c"]
        out["limit_error"] = fit["stderr"]["c"]
        out["power"] = fit["params"]["b"]
        out["power_error"] = fit["stderr"]["b"]
    out["read"] = (
        out["verdict"] == "found" and out["law"] == LEVELS_OFF_AS_A_POWER and "limit" in out
    )
    return out


def family_law(questions: Path, lab: Path, qid: str, x: str, worlds: list[dict], knob: str) -> dict:
    """Ask how the limit depends on the knob across the worlds whose limit was read. Returns
    the verdict, the law, and every law's constants fitted to all the rows."""
    rows = sorted(
        (float(w[knob]), float(w["limit"]), float(w["limit_error"])) for w in worlds if w["read"]
    )  # plain floats: a numpy number would be written into the table as "np.float64(...)"
    if len(rows) < FAMILY_NEEDS:
        return {"id": qid, "verdict": "not asked", "law": None, "rows": len(rows)}
    table = "x,limit,error\n" + "".join(f"{k!r},{c!r},{e!r}\n" for k, c, e in rows)
    _write_once(questions / f"{qid}.csv", table)
    _write_once(
        questions / f"{qid}.toml",
        FAMILY_QUESTION.format(id=qid, x=x, laws=json.dumps(list(LAWS))),
    )
    summary = ask(questions, lab, qid)
    fits = {
        law: {"constants": fit["params"], "errors": fit["stderr"]}
        for law, fit in last_fits(lab, qid).items()
        if fit.get("success")
    }
    return {
        "id": qid,
        "verdict": summary["verdict"],
        "law": summary.get("law"),
        "note": summary.get("note"),
        "rows": len(rows),
        "fits": fits,
    }
