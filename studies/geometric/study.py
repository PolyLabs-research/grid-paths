"""
A registered test: in worlds of whole numbers, where best paths tie, do the cells on some best
path give the slope of the limit?

    python studies/geometric/study.py register     then commit and push
    python studies/geometric/study.py run
    lab verify studies/geometric

**Why.** D6 (b). Stage 4's argument (change the numbers a little and the best total changes
by the change along the best path) fails as it stands for whole-number kinds, because their
best paths tie: the look found that one best path gives one-sided rates of about -0.5 and
+0.4 where the slope is about -0.03 to -0.07. Taking ties into account: a number that steps
up raises the best total by one if, and only if, it lies on some best path, and one that
steps down lowers it by one if, and only if, every best path uses it. An exact identity
(`gridpaths.ties`, proved there and checked over every small grid in the tests) makes the
two rates one, so the argument gives a single slope with no corner. The look found it right
where the answer is known (the geometric family, slope 0) and near the measured slopes where
it is not (negative binomial kinds through the geometric world; Poisson numbers of mean 2),
and too noisy to say more until the two forms were averaged.

**What is run.** Four conditions, each on fresh grids of side 100 to 3,200 (4,000 to 60 of
them), streams 10,435 to 10,438. Each grid's uniform numbers make the base world and, for the
measured slope, the world moved a step either way, so that their difference is measured on
the same grids.

- `p1`: Poisson numbers of mean 1, moved along the mean by 0.2 either side.
- `p4`: Poisson numbers of mean 4, moved along the mean by 0.8 either side.
- `g7`: geometric numbers of q = 0.7, moved along the negative binomial kinds (r = 1 is the
  geometric kind) by 0.2 either side.
- `g3`: geometric numbers of q = 0.3, moved along the geometric family itself, where every
  world reads 2 and the slope is exactly 0. Nothing is measured there: the answer is known.

**What is read**, each per grid and carried to an endless grid as the look did:

- the prediction: the tie-aware slope (`ties.rate`, the average of the "some" and "every"
  forms, put into `ties.slope` with the grid's own reading as the limit);
- the leftmost best path's two one-sided slopes, the control;
- the measured slope: the difference of the readings a step either side, over two steps;
- the check: twice the leftmost path's levelled average number against the limit.

**Predictions** (`predictions`).

- S: the prediction is within three errors of the measured slope (of 0 for `g3`). The errors
  of both, and an allowance for the bend over the step (`BEND`), counted together.
- N, the control, which must NOT hold: each of the leftmost path's two one-sided slopes is at
  least three errors from the measured slope (from 0 for `g3`).
- I: twice the leftmost path's average levelled number is within three errors of the limit
  (for `g3`, the limit is within three errors of 2).

S is the test. With the two forms averaged the look gave the prediction to about 0.003
(Poisson, negative binomial) and 0.013 (along the geometric family, whose weights grow with
the number). The claim most likely to fail is S_g3: at q = 0.5 the same prediction was 1.7
errors from its known answer, and drifted with the grid's size more than the others did.

**What the registration had seen** is in the question's `seen_before_registration`.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from research_loop import Study, append_records, claim, judge, main
from scipy import stats

from gridpaths import ties
from gridpaths.geodesic import best_totals
from gridpaths.limits import fixed_power_limit
from gridpaths.world import generator

HERE = Path(__file__).resolve().parent

STREAM = 10_435  # data/ledger.jsonl: four streams, 10,435 to 10,438
SIDES = {100: 4000, 200: 2000, 400: 1000, 800: 500, 1600: 250, 3200: 60}  # side: grids
TOP = 64  # numbers tallied one by one; far past any that matters here
MISS = 3.0  # with honest errors, three errors out 1 time in 370
# The measured slope is a difference over two steps, not the slope at the middle. The look's
# central differences at three step sizes spread by 0.003 (Poisson, mean 2: steps of 5%, 10%
# and 20% of the mean) and 0.005 (negative binomial: 0.05, 0.1, 0.2), each within its noise.
# The allowance is 0.004, added to the errors in quadrature.
BEND = 0.004


# ----------------------------------------------------------------------------- the conditions


def poisson(mean: float) -> dict:
    kind = stats.poisson(mean)
    top = int(mean + 20.0 * math.sqrt(mean) + 30.0)

    def table(m: float) -> np.ndarray:
        return stats.poisson(m).cdf(np.arange(top))

    chance = kind.pmf(np.arange(TOP))
    return {
        "table": table,
        "at": mean,
        "chance": chance,
        "crossing": chance.copy(),  # dF(j)/d mean = -P(j): every number steps up alike
        "mean": lambda m: m,
        "spread": lambda m: math.sqrt(m),
        "d_mean": 1.0,
        "d_spread": 1.0 / (2.0 * math.sqrt(mean)),
    }


def negative_binomial(q: float) -> dict:
    """Moved along r, at r = 1 (the geometric kind of this q)."""
    j = np.arange(TOP)
    h = 1e-6

    def table(r: float) -> np.ndarray:
        top = int(math.log(1e-17) / math.log(q)) + 60  # far past any number drawn
        return stats.nbinom(r, 1.0 - q).cdf(np.arange(top))

    crossing = -(stats.nbinom(1 + h, 1 - q).cdf(j) - stats.nbinom(1 - h, 1 - q).cdf(j)) / (2 * h)
    spread = math.sqrt(q) / (1.0 - q)
    return {
        "table": table,
        "at": 1.0,
        "chance": stats.nbinom(1, 1 - q).pmf(j),
        "crossing": crossing,
        "mean": lambda r: r * q / (1.0 - q),
        "spread": lambda r: math.sqrt(r * q) / (1.0 - q),
        "d_mean": q / (1.0 - q),
        "d_spread": spread / 2.0,
    }


def geometric_family(q: float) -> dict:
    """Moved along q itself; every world of the family reads 2."""
    j = np.arange(TOP)
    return {
        "table": lambda p: 1.0 - p ** (np.arange(int(math.log(1e-17) / math.log(q)) + 40) + 1),
        "at": q,
        "chance": (1.0 - q) * q**j,
        "crossing": (j + 1) * q**j,  # F(j) = 1 - q**(j + 1)
        "mean": lambda p: p / (1.0 - p),
        "spread": lambda p: math.sqrt(p) / (1.0 - p),
        "d_mean": 1.0 / (1.0 - q) ** 2,
        "d_spread": (1.0 + q) / (2.0 * math.sqrt(q) * (1.0 - q) ** 2),
    }


CONDITIONS = [  # id, what, the family, the step either side (None: nothing measured)
    ("p1", "Poisson numbers of mean 1, along the mean", lambda: poisson(1.0), 0.2),
    ("p4", "Poisson numbers of mean 4, along the mean", lambda: poisson(4.0), 0.8),
    ("g7", "geometric numbers of q = 0.7, along the negative binomial r",
     lambda: negative_binomial(0.7), 0.2),
    ("g3", "geometric numbers of q = 0.3, along the geometric family (slope 0)",
     lambda: geometric_family(0.3), None),
]  # fmt: skip


# ----------------------------------------------------------------------------- one grid


def levelled(grid: np.ndarray, mean: float, spread: float) -> float:
    rows, cols = grid.shape
    best = best_totals(grid)[-1, -1]
    return (best - (rows + cols - 1) * mean) / (spread * math.sqrt(rows * cols))


def one_grid(u: np.ndarray, family: dict, step: float | None) -> dict:
    at = family["at"]
    mean, spread = family["mean"](at), family["spread"](at)
    grid = ties.numbers(u, family["table"](at))
    reading = levelled(grid, mean, spread)
    t = ties.tallies(grid, middle=0.5, top=TOP)
    c, p = family["crossing"], family["chance"]
    d_mean, d_spread = family["d_mean"], family["d_spread"]

    def slope_of(per_diagonal: float) -> float:
        return ties.slope(per_diagonal, reading, d_mean, d_spread, spread)

    up, down = ties.path_rates(t["left"], c, p)
    out = {
        "reading": reading,
        "predicted": slope_of(ties.rate(t["some"], t["every"], c, p)),
        "left_up": slope_of(up),
        "left_down": slope_of(down),
        "twice_path": 2.0 * (float(np.sum(np.arange(TOP) * t["left"])) - mean) / spread,
        "some_per_diagonal": float(t["some"].sum()),
        "every_per_diagonal": float(t["every"].sum()),
    }
    if step is not None:
        moved = {}
        for sign in (1.0, -1.0):
            k = at + sign * step
            g = ties.numbers(u, family["table"](k))
            moved[sign] = levelled(g, family["mean"](k), family["spread"](k))
        out["measured"] = (moved[1.0] - moved[-1.0]) / (2.0 * step)
    return out


def condition_numbers(cid: str, family: dict, step: float | None, stream: int) -> dict:
    per_side: dict = {}
    for side, grids in SIDES.items():
        rows = [
            one_grid(generator(stream, seed, side, side).random((side, side)), family, step)
            for seed in range(1, grids + 1)
        ]
        for key in rows[0]:
            v = np.array([r[key] for r in rows])
            per_side.setdefault(key, {})[side] = (
                float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v))), len(v)
            )  # fmt: skip
    out: dict = {}
    for key, sides in per_side.items():
        fit = fixed_power_limit(sides)
        out[f"{key}_{cid}"] = fit["limit"]
        out[f"{key}_error_{cid}"] = fit["error"]
        out[f"{key}_by_side_{cid}"] = {str(s): v[0] for s, v in sides.items()}
    return out


def judged(cid: str, n: dict) -> dict:
    """The measures the claims read, for one condition."""
    pred, perr = n[f"predicted_{cid}"], n[f"predicted_error_{cid}"]
    if f"measured_{cid}" in n:
        truth, terr = n[f"measured_{cid}"], math.hypot(n[f"measured_error_{cid}"], BEND)
    else:
        truth, terr = 0.0, 0.0  # known exactly
    out = {f"slope_miss_{cid}": abs(pred - truth) / math.hypot(perr, terr)}
    out[f"control_miss_{cid}"] = min(
        abs(n[f"left_{side}_{cid}"] - truth) / math.hypot(n[f"left_{side}_error_{cid}"], terr)
        for side in ("up", "down")
    )
    lim, lerr = n[f"reading_{cid}"], n[f"reading_error_{cid}"]
    if f"measured_{cid}" in n:
        twice, terr2 = n[f"twice_path_{cid}"], n[f"twice_path_error_{cid}"]
        out[f"identity_miss_{cid}"] = abs(twice - lim) / math.hypot(terr2, lerr)
    else:
        out[f"identity_miss_{cid}"] = abs(lim - 2.0) / lerr
    return out


# ----------------------------------------------------------------------------- the study


def question() -> dict:
    return {
        "id": "geometric",
        "title": "Where best paths tie, do the cells on some best path give the slope?",
        "why": (
            "One best path does not give the slope of the limit in a whole-number world. "
            "The cells on some best path (equivalently, by an exact identity, those on every "
            "best path) should, and the look found them right where the answer is known and "
            "near the measured slopes where it is not."
        ),
        "seen_before_registration": (
            "The look (studies/geometric/look.py; stream 7301, geometric q = 0.5; stream 7311, "
            "Poisson mean 2; grids of side 100 to 3,200): at q = 0.5 the world reads 1.9978 ± "
            "0.0019; along the geometric family the some-form slope +0.03 ± 0.13 and the "
            "every-form -0.08 ± 0.14 (true 0), the leftmost path -2.003 and +1.993; along the "
            "negative binomial r the some-form -0.066 ± 0.027, the every-form -0.086 ± 0.028, "
            "measured about -0.07 (central differences -0.077, -0.068, -0.073 at steps 0.05, "
            "0.1, 0.2), the leftmost path -0.529 and +0.383. Poisson mean 2: limit 1.8474 ± "
            "0.0015, some-form -0.039 ± 0.027, every-form -0.008 ± 0.027, measured -0.0266, "
            "-0.0249, -0.0234 (steps 0.1, 0.2, 0.4), leftmost path -0.462 and +0.461, and the "
            "average of the leftmost path's two rates -0.0003 (wrong, so set aside). The "
            "averaged form (the two forms averaged grid by grid), from the same streams: "
            "-0.021 ± 0.013 along the geometric family at q = 0.5 (true 0; its values by "
            "grid size drift from -0.21 to -0.03), -0.076 ± 0.002 along the negative "
            "binomial r, -0.021 ± 0.003 for Poisson mean 2. The exact identity, proved "
            "and tested. Not seen: Poisson numbers of mean 1 or 4, geometric numbers of "
            "q = 0.7 or 0.3 on any grid; streams 10,435 to "
            "10,438."
        ),
    }


def predictions() -> list[dict]:
    out = []
    for cid, what, _, step in CONDITIONS:
        known = step is None
        out.append(
            claim(
                f"S_{cid}",
                f"{what}: the tie-aware slope is within {MISS:g} errors of "
                + ("0, the known slope" if known else "the slope measured on shared grids"),
                measure=f"slope_miss_{cid}",
                at_most=MISS,
                drawn_from="the tie-aware argument and the exact identity (gridpaths.ties); "
                "the look: within about one error at q = 0.5 and Poisson mean 2",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"N_{cid}",
                f"control, which must not hold: {what}: each of the leftmost best path's two "
                f"one-sided slopes is at least {MISS:g} errors from "
                + ("0" if known else "the measured slope"),
                measure=f"control_miss_{cid}",
                at_least=MISS,
                drawn_from="the look: the leftmost path's rates were 0.4 to 2 from the slope",
            )  # fmt: skip
        )
        out.append(
            claim(
                f"I_{cid}",
                f"{what}: "
                + (
                    "the limit is within 3 errors of 2"
                    if known
                    else "twice the leftmost "
                    "path's average levelled number is within 3 errors of the limit"
                ),
                measure=f"identity_miss_{cid}",
                at_most=MISS,
                drawn_from="a theorem (Johansson) / an identity; the look: the path average within "
                "0.6 errors of what it must be at q = 0.5 and 0.5 errors at Poisson mean 2",
            )  # fmt: skip
        )
    return out


def execute(path: Path, workers: int) -> None:
    record: dict = {}
    for n, (cid, _, make, step) in enumerate(CONDITIONS):
        record.update(condition_numbers(cid, make(), step, STREAM + n))
        record.update(judged(cid, record))
    append_records(path, [record])


def decide(rows: list[dict], registered: list[dict]) -> dict:
    return judge(registered, rows[-1])


STUDY = Study(HERE, question, predictions, execute, decide)

if __name__ == "__main__":
    main(STUDY)
