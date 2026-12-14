"""Pseudo-holdout ports of the group-C books (L1/L2, A6/A7, N5, N6): the PH path needs
``allow_ph``, nothing reaches 2022, PH data never lands in in-sample caches, and the PH
J-C event rebuild reproduces the in-sample log on a slice."""

from __future__ import annotations

from datetime import UTC, date, datetime

import numpy as np
import polars as pl
import pytest

from veyra.research import ph
from veyra.research.intraday import ph_other_books as OB
from veyra.research.intraday.alphas import news as N
from veyra.research.intraday.alphas import r2_sharpen as R


@pytest.mark.parametrize(
    "call",
    [
        lambda: OB.liq_fades("ph"),
        lambda: OB.spy_momentum("ph"),
        lambda: OB.close_seasonality("ph"),
        lambda: OB.jc_books("ph"),
        lambda: OB.jc_event_log("ph"),
        lambda: OB.earnings_open("ph"),
        lambda: N.backtest({}, window="ph"),
    ],
)
def test_ph_books_need_allow_ph(call):
    with pytest.raises(PermissionError):
        call()


def test_unknown_window_is_refused():
    with pytest.raises(ValueError):
        OB.spy_momentum("holdout", allow_ph=True)


def test_news_build_refuses_2022_and_the_in_sample_cache():
    with pytest.raises(PermissionError):
        N.build([2021, 2022], root=ph.cache_root(N.CACHE, "ph"))
    with pytest.raises(PermissionError):
        N.build([2020, 2021], root=N.CACHE)  # PH years never go into the in-sample cache


def test_ph_cache_roots_are_apart():
    assert ph.cache_root(N.CACHE, "ph") == ph.root() / "ix_news"
    assert ph.cache_root(R.JEV_NEWS, "ph") == ph.root() / "jev_news"
    assert ph.cache_root(N.CACHE, "is") == N.CACHE


def test_in_sample_open_book_is_not_rebuilt():
    with pytest.raises(PermissionError):
        OB.earnings_open("is", build=True)


class _Bars:
    def __init__(self, year: int):
        self.dates = np.array([f"{year}-01-04", f"{year}-12-31"], dtype="datetime64[D]")
        self.early = np.zeros(2, bool)
        self.ids = ["a", "b"]


@pytest.mark.parametrize("window,year,last", [("is", 2019, date(2019, 12, 31)),
                                               ("ph", 2021, date(2021, 12, 31)),
                                               ("is", 2021, date(2019, 12, 31))])  # fmt: skip
def test_no_news_filter_reads_items_to_the_window_end(monkeypatch, window, year, last):
    """The trap: with the in-sample cap a 2020-21 run had no news items at all, so C1'/C2'
    silently became C1/C2. The window's end is the cap now."""
    seen = {}

    def flags(ids, lo, hi):
        seen["hi"] = hi
        return pl.DataFrame({"security_id": [], "published": [], "informative_wide": []},
                            schema={"security_id": pl.String,
                                    "published": pl.Datetime("us", "UTC"),
                                    "informative_wide": pl.Boolean})  # fmt: skip

    monkeypatch.setattr(R, "article_flags", flags)
    R._year_items(_Bars(year), "jev_wide", False, window)
    assert seen["hi"] == last


def test_jc_events_window(tmp_path):
    ts = [datetime(2019, 12, 31, 15, tzinfo=UTC), datetime(2020, 6, 1, 15, tzinfo=UTC),
          datetime(2021, 12, 31, 15, tzinfo=UTC), datetime(2022, 1, 3, 15, tzinfo=UTC)]  # fmt: skip
    df = pl.DataFrame({
        "id": [1, 2, 3, 4], "security_id": ["a"] * 4, "published": ts, "ts": ts,
        "session": [t.date() for t in ts], "side": [1, -1, 1, 1],
        "category": ["product"] * 4, "materiality": [2] * 4, "novelty": ["new"] * 4,
        "direction_conf": [0.9] * 4, "gross": [0.0] * 4, "net": [0.0] * 4, "cost": [0.0] * 4,
    })  # fmt: skip
    path = tmp_path / "log.parquet"
    df.write_parquet(path)
    out = R.jc_events(window="ph", path=path)
    assert out["id"].to_list() == [2, 3]
    with pytest.raises(ValueError):
        R.jc_events(window="ph")  # the in-sample log is never read for the PH


@pytest.mark.skipif(not (R.JEV_NEWS / "trades_d1_w3_h60.parquet").exists(),
                    reason="in-sample Jev log not present")  # fmt: skip
def test_jc_event_rebuild_reproduces_the_in_sample_log_on_a_month(monkeypatch):
    """The PH J-C log is rebuilt by ``jev_events`` + ``minute_events.run(MSpec(1, 3, 60))``;
    on an in-sample month the same code gives the archived ``jev/sweep.py`` log."""
    from veyra.research import panel
    from veyra.research.intraday import minute_events as ME

    month = (date(2016, 3, 1), date(2016, 3, 31))
    monkeypatch.setitem(panel.WINDOWS, "is", month)  # one month of bars, not eight years
    old = pl.read_parquet(R.JEV_NEWS / "trades_d1_w3_h60.parquet").filter(
        pl.col("session").is_between(*month)
    )
    ev = OB.jev_events("is").filter(
        pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
        .is_between(*month))  # fmt: skip
    new = ME.run(ev, ME.MSpec(delay=1, width=3, hold=60), "is", "d1_w3_h60").trades
    key = ["id", "security_id"]
    assert old.height > 100
    assert sorted(new.select(key).rows()) == sorted(old.select(key).rows())
    j = old.select(*key, "gross").join(new.select(*key, pl.col("gross").alias("g2")), on=key)
    assert np.allclose(j["gross"].to_numpy(), j["g2"].to_numpy(), atol=1e-12)
