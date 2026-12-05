"""
After the verdict, not registered: the registered run's worlds beside the rule and its rival.

    python studies/lower-tail/after.py      (about a minute)

Prints, for each world of the run, its limit, the rule's, the raw distance in errors (the
test's errors before the registered widening), its distance from the bell curve, its two
reaches and the upper-tail-only rival's value, and the raw chi-square over the six.
Everything is read from the run's own record.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from research_loop.study import sibling
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
study = sibling(__file__, "study")  # WORLDS, rule, rival, look

if __name__ == "__main__":
    record = json.loads((HERE / "records.jsonl").read_text().splitlines()[-1])
    bell = study.look.above.cubic(0.0, 1.0)[0]
    total = 0.0
    for wid, settings in study.WORLDS:
        d = next(x for x in record["detail"] if x["id"] == wid)
        pred, pred_error = study.rule(settings)
        z = (d["limit"] - pred) / math.hypot(d["error"], pred_error)
        total += z * z
        up, low = study.look.reach("two_piece", settings, study.N)
        print(f"{wid:4s} found {d['limit']:.4f} ± {d['error']:.4f} rule {pred:.4f} raw z {z:+.2f} "
              f"minus bell {d['limit'] - bell:+.4f} reach above {up:+.3f} below {low:+.3f} "
              f"rival {study.rival(settings):.4f}")  # fmt: skip
    print(f"raw chi-square {total:.1f} over 6 ({total / 6:.2f} per world, chance "
          f"{chi2.sf(total, 6):.4f})")  # fmt: skip
