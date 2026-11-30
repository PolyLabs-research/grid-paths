"""
A registered amendment to studies/shape: the same limits, fitted in a form that respects the
grid's symmetry.

    python studies/shape-turned/study.py register     then commit and push
    python studies/shape-turned/study.py run          after studies/shape has finished
    lab verify studies/shape-turned

**Why.** studies/shape registered, for each of three unsolved worlds, a fit of the limit
against the grid's proportion whose level is the limit on a thin strip, and claimed that
level is within three errors of 2 (Martin's theorem). The form was wrong, and wrong in a way
that makes the claim unable to fail (look.py): a grid on its side is the same world, so the
curve is flat at the square, and a power of the proportion is not. That was my mistake in
the design, seen while the run was going. Its claims E1 to E3 and L1 to L3 stand on the
record as registered and say nothing either way.

This is the amendment. It measures nothing: it reads the limits studies/shape's run records.
The protocol's route for a diagnosed fault in the method is an amendment and a repeat on
fresh data. I have taken the amendment without the repeat, because the fault is in the fit
and not in the grids, and because this was registered before most of those limits existed.
What that leaves open is said in `seen_before_registration`.

**What is read.** For each world, its limits at the eleven proportions (the ten of
studies/shape and the square), each read with the power fixed, against
u = 2 * sqrt(p) / (1 + p), which is the same for a grid and the grid on its side. The fit is
limit = c + a * u**b, weighted by the limits' errors. The same table is put to the loop.

**Predictions** (`predictions`), for each of the three worlds.

- P: the fit places the level: its error is at most 0.05. (The bell-curve and uniform
  worlds leave 2 by about 0.26 on the square, so 0.05 still says where the curve is heading.
  For the gamma world, which leaves 2 by only 0.08, it says much less.)
- A: the level is within three of its errors of 2. Martin's theorem. Not tested unless P holds.
- F: the form fits: its chi-square is at most 2.5 per degree of freedom.
- L: where the loop finds a level approached as a power of u, that level is within three of
  its errors of 2.

The power b is measured and not predicted. Near the strip the limit leaves 2 as the
proportion to the power b/2; nothing in the literature says what that should be. It is
reported two ways: from the fit above, and from the same fit with the level held at 2, which
is what the theorem says it is and gives the power much more sharply.

F is the claim most able to fail: one power of one symmetric variable is the simplest form
that could be right, and there is no reason it must be.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from research_loop.study import sibling
from scipy.optimize import curve_fit

from gridpaths import asking

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LAB = HERE / "lab"
look = sibling(__file__, "look")  # u, and the form
FIRST = ROOT / "studies/shape/records.jsonl"  # written when studies/shape's run ends

FAMILIES = {"n": "bell-curve numbers", "u": "uniform numbers", "f": "gamma numbers, shape 0.354"}
NUMBER = {"n": "1", "u": "2", "f": "3"}

# the bounds, each with the rule it was set by
# look.py: on made-up limits of this kind the level's error is 0.009 to 0.036, depending on
# the power. 0.05 is a fifth of the bell-curve and uniform worlds' departure from 2 on the
# square: a level known no better than that would not say where the curve is heading.
PLACED = 0.05
MISS = 3.0  # with honest errors a level is three errors out 1 time in 370
FITS = 2.5  # with eight degrees of freedom a true form exceeds this about 1 time in 100
ENOUGH = 8  # of a world's eleven limits


def question() -> dict:
    return {
        "id": "shape-turned",
        "title": "The same limits, fitted in a form that is the same for a grid on its side",
        "why": (
            "studies/shape's fit ignored that a grid on its side is the same world, which "
            "left its claims about the thin strip unable to fail."
        ),
        "seen_before_registration": (
            "This was registered while studies/shape's run was going. At that time 10 of its "
            "33 worlds had finished and I had looked at nine of them: the loop's own limits "
            "(not the sharper ones) "
            "for the three solved oblong worlds and for five proportions of the bell-curve "
            "world: 1.745, 1.750, 1.756, 1.796 and 1.816 at 1/1.41, 1/2, 1/2.83, 1/5.66 and "
            "1/8, with 1/4 unread. From those five, by hand, the bell-curve world's "
            "departure from 2 looked like a power of u of roughly 0.7; so for that world F "
            "is not blind. I had seen nothing of the uniform or gamma worlds on oblong "
            "grids, which had not been run. The made-up limits of look.py."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for letter, text in FAMILIES.items():
        n = NUMBER[letter]
        enough = {"measure": f"{letter}_read", "at_least": ENOUGH}
        out.append(
            claim(
                f"P{n}",
                f"{text}: the fit places the thin-strip level to {PLACED} or better",
                measure=f"{letter}_level_error",
                at_most=PLACED,
                drawn_from="look.py: on made-up symmetric limits this form places the level "
                "to 0.009 to 0.036, depending on the power; see PLACED",
                needs=enough,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"A{n}",
                f"{text}: that level is within {MISS:g} of its errors of 2",
                measure=f"{letter}_level_miss",
                at_most=MISS,
                drawn_from="Martin's theorem: every kind reads 2 on a thin strip",
                needs={"measure": f"{letter}_placed", "at_least": 1},
            )  # fmt: skip
        )
        out.append(
            claim(
                f"F{n}",
                f"{text}: a level approached as a power of u fits, with a "
                f"chi-square of at most {FITS} per degree of freedom",
                measure=f"{letter}_chi2_per_dof",
                at_most=FITS,
                drawn_from="the simplest form with the symmetry; see FITS. For the "
                "bell-curve world five rough limits had been seen",
                needs=enough,
            )  # fmt: skip
        )
        out.append(
            claim(
                f"L{n}",
                f"{text}: where the loop finds a level approached as a power of u, "
                f"that level is within {MISS:g} of its errors of 2",
                measure=f"{letter}_loop_level_miss",
                at_most=MISS,
                drawn_from="Martin's theorem, by the loop's own fit",
                needs={"measure": f"{letter}_loop_found", "at_least": 1},
            )  # fmt: skip
        )
    return out


def numbers(letter: str, rows: list[dict], table: dict) -> dict:
    out: dict = {f"{letter}_read": len(rows)}
    if len(rows) < ENOUGH:
        return out
    u = look.turned([r["proportion"] for r in rows])
    y = np.array([r["limit"] for r in rows])
    e = np.array([r["error"] for r in rows])
    start = (2.0, float(y[np.argmax(u)] - 2.0), 1.0)
    constants, covariance = curve_fit(
        look.level_power, u, y, p0=start, sigma=e, absolute_sigma=True, maxfev=20000
    )
    errors = np.sqrt(np.diag(covariance))
    chi2 = float(np.sum(((look.level_power(u, *constants) - y) / e) ** 2))
    out.update(
        {
            f"{letter}_level": float(constants[0]),
            f"{letter}_level_error": float(errors[0]),
            f"{letter}_placed": int(errors[0] <= PLACED),
            f"{letter}_level_miss": float(abs(constants[0] - 2.0) / errors[0]),
            f"{letter}_amplitude": float(constants[1]),
            f"{letter}_power": float(constants[2]),
            f"{letter}_power_error": float(errors[2]),
            f"{letter}_chi2": chi2,
            f"{letter}_dof": len(rows) - 3,
            f"{letter}_chi2_per_dof": chi2 / (len(rows) - 3),
        }
    )
    # the same form with the level held at 2, as the theorem has it: the power, more sharply

    def from_two(x, a, b):
        return look.level_power(x, 2.0, a, b)

    held, held_cov = curve_fit(
        from_two, u, y, p0=start[1:], sigma=e, absolute_sigma=True, maxfev=20000
    )
    out.update(
        {
            f"{letter}_held_amplitude": float(held[0]),
            f"{letter}_held_power": float(held[1]),
            f"{letter}_held_power_error": float(np.sqrt(held_cov[1, 1])),
            f"{letter}_held_chi2_per_dof": float(
                np.sum(((from_two(u, *held) - y) / e) ** 2) / (len(rows) - 2)
            ),
        }
    )
    found = table.get("verdict") == "found" and table.get("law") == "shifted_power"
    out[f"{letter}_loop_found"] = int(found)
    out[f"{letter}_loop_verdict"] = f"{table.get('verdict')}: {table.get('law')}"
    fit = (table.get("fits") or {}).get("shifted_power")
    if found and fit:
        out[f"{letter}_loop_level"] = fit["constants"]["c"]
        out[f"{letter}_loop_level_miss"] = abs(fit["constants"]["c"] - 2.0) / fit["errors"]["c"]
        out[f"{letter}_loop_power"] = fit["constants"]["b"]
    return out


def execute(path: Path, workers: int) -> None:
    if not FIRST.exists():
        raise SystemExit("studies/shape has not finished: its records are not there yet")
    first = json.loads(FIRST.read_text().splitlines()[-1])
    record: dict = {"detail": {}}
    for letter in FAMILIES:
        rows = [r for r in first["detail"][letter]["rows"] if r["read"]]
        table = asking.family_law(
            LAB / "questions", LAB, f"{letter}-turned", "u, the same for a grid on its side",
            [{"x": float(look.turned(r["proportion"])), "limit": r["limit"],
              "limit_error": r["error"], "read": True} for r in rows], "x",
        )  # fmt: skip
        record.update(numbers(letter, rows, table))
        record["detail"][letter] = {"rows": rows, "table": table}
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
