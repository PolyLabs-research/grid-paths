"""The asking code holds together: a world's question and a family's table go through the loop
and come back in the form the stages use. The design here is far too small to mean anything."""

from __future__ import annotations

import numpy as np
import pytest

from gridpaths import asking

TINY = {"fit_at": [8, 10, 12, 16, 20, 24], "heldout_pool": [32, 40], "repeats": 6}


def test_a_world_is_asked_once_and_carried_on(tmp_path):
    questions, lab = tmp_path / "questions", tmp_path / "lab"
    first = asking.world_limit(questions, lab, "w", "geometric", 7, TINY, q=0.5)
    assert first["world"] == "geometric" and first["q"] == 0.5 and first["stream"] == 7
    assert first["verdict"] in {"found", "fragile", "inconclusive", "none fits"}
    assert first["read"] == (first["verdict"] == "found" and first["law"] == "shifted_power")
    assert "geometric" in (questions / "w.py").read_text()
    assert "q=0.5" in (questions / "w.py").read_text()
    # asked again, the loop has already answered: the same answer, no new runs
    again = asking.world_limit(questions, lab, "w", "geometric", 7, TINY, q=0.5)
    assert again == first
    # the same id with another world is refused: a question cannot change under its ledger
    with pytest.raises(RuntimeError):
        asking.world_limit(questions, lab, "w", "geometric", 7, TINY, q=0.6)


def test_a_family_is_asked_from_the_limits_that_were_read(tmp_path):
    questions, lab = tmp_path / "questions", tmp_path / "lab"
    worlds = [  # numpy numbers, as a calculation would hand them over
        {
            "knob": np.float64(k),
            "limit": np.float64(2.0 + 0.001 * (-1) ** k),
            "limit_error": np.float64(0.01),
            "read": True,
        }
        for k in range(1, 10)
    ]
    worlds.append({"knob": 10.0, "limit": 9.0, "limit_error": 0.01, "read": False})
    family = asking.family_law(questions, lab, "family", "the knob", worlds, "knob")
    assert family["rows"] == 9  # the world whose limit was not read is left out
    assert family["verdict"] == "found" and family["law"] == "constant"
    assert family["fits"]["constant"]["constants"]["a"] == pytest.approx(2.0, abs=0.01)
    table = (questions / "family.csv").read_text().splitlines()
    assert table[0] == "x,limit,error" and len(table) == 10


def test_too_few_limits_and_no_family_question(tmp_path):
    worlds = [{"knob": 1.0, "limit": 2.0, "limit_error": 0.01, "read": True}] * 3
    family = asking.family_law(tmp_path / "q", tmp_path / "lab", "family", "knob", worlds, "knob")
    assert family == {"id": "family", "verdict": "not asked", "law": None, "rows": 3}
    assert not (tmp_path / "q").exists()


def test_a_grid_that_is_not_square(tmp_path):
    questions, lab = tmp_path / "questions", tmp_path / "lab"
    answer = asking.world_limit(
        questions, lab, "w", "exponential", 9, {**TINY, "repeats": 4}, proportion=0.25
    )
    assert answer["proportion"] == 0.25
    text = (questions / "w.py").read_text()
    assert "ROOT = 0.5" in text and "0.25 times as tall as wide" in text
    assert "side of the square of the same area" in (questions / "w.toml").read_text()
    # the grids really are that shape: side 16 at a quarter is 8 rows by 32 columns
    from gridpaths import reading
    from gridpaths.limits import records_of

    runs = {(r["x"], r["seed"]): r["y"] for r in records_of(lab, "w")}
    assert runs[(16.0, 1)] == reading("exponential", 8, 32, stream=9, seed=1)
    with pytest.raises(ValueError):
        asking.world_limit(questions, lab, "v", "exponential", 9, TINY, proportion=2.0)


def test_a_square_grid_is_asked_exactly_as_before(tmp_path):
    """The files written for a square grid must not change by a byte: a question already in a
    ledger is checked against them whenever it is read back."""
    questions, lab = tmp_path / "questions", tmp_path / "lab"
    asking.world_limit(questions, lab, "w", "geometric", 7, TINY, q=0.5)
    assert (questions / "w.py").read_text() == (
        '"""Written by gridpaths.asking: the reading of one square grid."""\n\n'
        "from gridpaths import reading\n\n\n"
        "def run(side, seed):\n"
        '    return reading("geometric", side, side, stream=7, seed=seed, q=0.5)\n'
    )
    assert 'x = "side of the grid"' in (questions / "w.toml").read_text()
