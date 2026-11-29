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
