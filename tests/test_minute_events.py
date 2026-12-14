from datetime import UTC, date, datetime

import numpy as np
import polars as pl

from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_events as ME


def _bars(rows):
    return pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "ts": pl.Datetime("ms"),
                "session_date": pl.Date, "regular": pl.Boolean, "high": pl.Float32,
                "low": pl.Float32, "close": pl.Float32, "volume": pl.Float64,
                "vwap": pl.Float32},
        orient="row",
    ).with_columns(pl.col("ts").dt.replace_time_zone("America/New_York"))  # fmt: skip


def _ny(h, m):
    return datetime(2015, 3, 2, h, m).replace(tzinfo=None)


def test_windows_start_after_the_decision():
    # 14:30:20 UTC = 09:30:20 New York -> minute 0.33; +1 min -> first bar starting >= 1.33 is 2
    ev = pl.DataFrame({"ts": [datetime(2015, 3, 2, 14, 30, 20, tzinfo=UTC),
                              datetime(2015, 3, 2, 14, 31, 0, tzinfo=UTC)]})  # fmt: skip
    w = ME._windows(ev, ME.MSpec(delay=1))
    assert w["session"].to_list() == [date(2015, 3, 2)] * 2
    assert w["a"].to_list() == [2, 2]  # 09:31:00 + 1 min = 09:32:00 exactly -> bar 2


def test_minute_price_drops_out_of_range_vwap():
    df = pl.DataFrame({"high": [10.0, 10.0, 10.0], "low": [9.0, 9.0, 9.0],
                       "close": [9.5, 9.5, 9.5], "vwap": [9.2, 10.5, None]})  # fmt: skip
    got = df.select(B.minute_price())["vwap"].to_list()
    assert got[0] == 9.2 and abs(got[1] - 28.5 / 3) < 1e-9 and abs(got[2] - 28.5 / 3) < 1e-9


def test_cum_and_vwap_windows():
    d = date(2015, 3, 2)
    rows = [("X", _ny(9, 30 + i), d, True, 11.0, 9.0, 10.0, 100.0 * (i + 1), 10.0 + i * 0.0)
            for i in range(5)]  # fmt: skip
    rows[2] = ("X", _ny(9, 32), d, True, 12.0, 11.0, 11.5, 300.0, 11.5)
    rows.append(("X", _ny(9, 29), d, False, 50.0, 50.0, 50.0, 1e6, 50.0))  # pre-market: ignored
    pairs = pl.DataFrame({"security_id": ["X"], "session": [d]})
    cpv, cv = ME._cum(_bars(rows), pairs)
    pid = np.array([0])
    # minutes 1..3: volumes 200, 300, 400 at 10, 11.5, 10
    v = ME._vwap(cpv, cv, pid, np.array([1]), 3)[0]
    assert abs(v - (200 * 10 + 300 * 11.5 + 400 * 10) / 900) < 1e-9
    assert np.isnan(ME._vwap(cpv, cv, pid, np.array([10]), 3)[0])  # no volume
