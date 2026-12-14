"""Tests for the eod intraday family helpers (synthetic data only)."""

from datetime import date

import numpy as np
import polars as pl

from veyra.research.intraday import bars as B
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import eod


def _bars(v, hi, lo, c) -> B.Bars:
    a = lambda x: np.asarray(x, dtype=np.float32).reshape(1, 1, -1)  # noqa: E731
    data = {"vwap": a(v), "high": a(hi), "low": a(lo), "close": a(c), "open": a(c)}
    return B.Bars(2015, np.array(["2015-01-02"], "datetime64[D]"), ["x", "y", "z"],
                  np.array([0, 1, 2]), {}, np.array([False]), data)  # fmt: skip


def test_clean_vwap_replaces_only_out_of_range():
    b = _bars(v=[10.0, 12.0, np.nan], hi=[10.5, 11.0, 5.0], lo=[9.5, 10.0, 4.0], c=[10, 10.5, 4.5])
    out = eod.clean_vwap(b).vwap[0, 0]
    assert out[0] == np.float32(10.0)  # inside the range: kept
    assert np.isclose(out[1], (11.0 + 10.0 + 10.5) / 3)  # above the high: (h + l + c) / 3
    assert np.isnan(out[2])
    assert b.vwap[0, 0, 1] == np.float32(12.0)  # the input is untouched


def test_calendar_flags():
    s = pl.Series("session", [date(2019, 6, d) for d in (3, 4, 20, 21, 24, 27, 28)])
    f = eod.calendar_flags(s).sort("session")
    row = {d: r for d, r in zip(f["session"], f.iter_rows(named=True), strict=True)}
    assert row[date(2019, 6, 21)]["opex"] and row[date(2019, 6, 21)]["quad"]
    assert row[date(2019, 6, 20)]["opex_week"] and not row[date(2019, 6, 20)]["opex"]
    assert row[date(2019, 6, 28)]["russell"] and row[date(2019, 6, 28)]["tom"]  # last session
    assert row[date(2019, 6, 3)]["tom"] and not row[date(2019, 6, 24)]["tom"]


def test_subset_recomputes_hedge_cost():
    unit = 2e-4  # hedge cost per unit of net exposure
    t = pl.DataFrame({
        "session": [date(2015, 1, 2)] * 4, "bucket": [71] * 4, "col": [0, 1, 2, 3],
        "side": [1, 1, -1, 1], "beta": [1.0] * 4, "gross": [1e-4] * 4,
        "cost_hedge": [2 / 4 * unit] * 4, "capped": [False] * 4,
    }).with_columns(pl.col("side").cast(pl.Int8))  # fmt: skip
    t = t.with_columns((pl.col("cost_hedge") + 3e-4).alias("cost"))
    t = t.with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
    daily = pl.DataFrame({"session": [date(2015, 1, 2)]})
    base = E.Result("b", E.Spec(), t, daily, {}, None)
    r = eod.subset(base, pl.Series([True, False, True, False]), "s")  # balanced: no hedge
    assert np.allclose(r.trades["cost_hedge"].to_numpy(), 0.0)
    assert np.allclose(r.trades["cost"].to_numpy(), 3e-4)
    r = eod.subset(base, pl.Series([True, True, False, False]), "s")  # net 2 over 2 trades
    assert np.allclose(r.trades["cost_hedge"].to_numpy(), unit)
