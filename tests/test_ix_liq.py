from datetime import date

import numpy as np
import polars as pl

from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import liq


def _paths(vals):
    a = np.full((1, B.NB), np.nan)
    a[0, : len(vals)] = vals
    return a


def test_path_exit_horizon_stop_and_target():
    # stock path relative to entry; no hedge
    pc = _paths([0.0, -0.001, -0.004, 0.002, 0.003, 0.006, 0.004])
    pv = _paths([0.0, -0.0005, -0.003, 0.001, 0.0025, 0.005, 0.0045])
    zero = np.zeros((1, B.NB))
    side = np.array([1])
    g, h = liq.path_exit(pc, pv, side, zero, zero, 4)
    assert h[0] == 4 and np.isclose(g[0], 0.0025)
    # stop at 30 bp: the mark is -40 bp at the end of bucket 2 -> exit at the VWAP of bucket 3
    g, h = liq.path_exit(pc, pv, side, zero, zero, 6, stop=0.003)
    assert h[0] == 3 and np.isclose(g[0], 0.001)
    # target of 25 bp: first reached at bucket 4 (30 bp) -> exit at bucket 5's VWAP
    g, h = liq.path_exit(pc, pv, side, zero, zero, 6, target=np.array([0.0025]))
    assert h[0] == 5 and np.isclose(g[0], 0.005)
    # a short is the mirror image; a hedge path is subtracted before the sign
    g, _ = liq.path_exit(pc, pv, np.array([-1]), zero, pv, 4)
    assert np.isclose(g[0], 0.0)


def test_path_exit_ignores_triggers_after_horizon():
    pc = _paths([0.0, 0.0, 0.0, -0.01])
    pv = _paths([0.0, 0.0, 0.0, -0.01])
    zero = np.zeros((1, B.NB))
    g, h = liq.path_exit(pc, pv, np.array([1]), zero, zero, 2, stop=0.005)
    assert h[0] == 2 and g[0] == 0.0


def test_first_per_session_keeps_earliest_bucket():
    ev = pl.DataFrame({
        "session": [date(2015, 1, 2)] * 3 + [date(2015, 1, 5)],
        "security_id": ["A", "A", "B", "A"],
        "bucket": [12, 5, 7, 30],
        "x": [1, 2, 3, 4],
    })  # fmt: skip
    out = liq.first_per_session(ev).sort("session", "security_id")
    assert out["x"].to_list() == [2, 3, 4]
