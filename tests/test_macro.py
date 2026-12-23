from datetime import date

import polars as pl

from veyra.macro import asof as A
from veyra.macro import calendar as C
from veyra.macro import fred as F
from veyra.macro import known as K

D = date


def _dates(*ds):
    return pl.Series(list(ds), dtype=pl.Date)


# --------------------------------------------------------------------------- known dates


def test_sessions_and_cutoff():
    # 2024-03-29 Good Friday, weekend after: next session is Monday 2024-04-01.
    s = K.session_on_or_after(_dates(D(2024, 3, 29), D(2024, 4, 1)))
    assert s.to_list() == [D(2024, 4, 1), D(2024, 4, 1)]
    s = K.session_on_or_after(_dates(D(2024, 3, 28)), strict=True)
    assert s.to_list() == [D(2024, 4, 1)]
    assert not K.after_cutoff("08:30")
    assert not K.after_cutoff("14:00")
    assert K.after_cutoff("15:30")
    assert K.after_cutoff("16:15")
    assert K.after_cutoff(None)  # unknown time: conservative
    # half day (2024-11-29): 12:30 cutoff
    assert K.after_cutoff("14:00", D(2024, 11, 29)) and not K.after_cutoff("12:00", D(2024, 11, 29))
    assert not K.after_cutoff("14:00", D(2024, 11, 27))


def test_known_dates_release_time_on_early_close():
    # a 14:00 release on the half day 2024-12-24 counts from 2024-12-26; on 12-23 the same day
    pub = _dates(D(2024, 12, 24), D(2024, 12, 23))
    k = K.known_dates(_dates(D(2024, 11, 1), D(2024, 11, 1)), pub, late=False, release_et="14:00")
    assert k.to_list() == [D(2024, 12, 26), D(2024, 12, 23)]
    k = K.known_dates(
        _dates(D(2024, 11, 1)), _dates(D(2024, 12, 24)), late=False, release_et="08:30"
    )
    assert k.to_list() == [D(2024, 12, 24)]


def test_known_dates_release_and_close():
    # CPI for March 2024 published Wed 2024-04-10 08:30: known that day.
    k = K.known_dates(_dates(D(2024, 3, 1)), _dates(D(2024, 4, 10)), late=False)
    assert k.to_list() == [D(2024, 4, 10)]
    # H.4.1 published Thu 16:30: known Friday.
    k = K.known_dates(_dates(D(2024, 4, 10)), _dates(D(2024, 4, 11)), late=True)
    assert k.to_list() == [D(2024, 4, 12)]
    # A close on Fri 2024-04-12 that FRED dated the same day: not before Monday.
    k = K.known_dates(_dates(D(2024, 4, 12)), _dates(D(2024, 4, 12)), late=False, close=True)
    assert k.to_list() == [D(2024, 4, 15)]
    # A weekly release dated on its publication day (Freddie Mac, Thursday noon): same day.
    k = K.known_dates(_dates(D(2024, 4, 11)), _dates(D(2024, 4, 11)), late=False)
    assert k.to_list() == [D(2024, 4, 11)]
    # Weekend publication (e.g. a Saturday load) counts from Monday.
    k = K.known_dates(_dates(D(2024, 3, 1)), _dates(D(2024, 4, 13)), late=False)
    assert k.to_list() == [D(2024, 4, 15)]


def test_close_series_rules():
    assert C.is_late(17, "close")  # H.10 FX: Mondays 16:15
    assert not C.is_late(18, "close")  # H.15: FRED loads next morning
    assert not C.is_late(10, "release")  # CPI 08:30
    assert C.is_late(20, "release")  # H.4.1 16:30
    assert C.is_late(999999, "release")  # unknown release


# --------------------------------------------------------------------------- parsing


def test_windows_cover_everything():
    vds = [f"2020-01-{d:02d}" for d in range(1, 11)]
    w = F.windows(vds, size=4)
    assert w[0][0] == "1776-07-04" and w[-1][1] == "9999-12-31"
    assert w[0][1] == "2020-01-04" and w[1][0] == "2020-01-05"
    assert len(w) == 3
    assert F.windows(vds, size=100) == [F.REALTIME_ALL]


def test_parse_merges_window_edges_and_drops_missing():
    chunks = [
        {
            "observations": [
                {"date": "2020-01-01", "value": "1.0", "realtime_start": "2020-02-01",
                 "realtime_end": "2020-02-10"},
                {"date": "2020-01-02", "value": ".", "realtime_start": "2020-02-01",
                 "realtime_end": "2020-02-10"},
            ]
        },
        {
            "observations": [
                {"date": "2020-01-01", "value": "1.0", "realtime_start": "2020-02-11",
                 "realtime_end": "2020-03-01"},
                {"date": "2020-01-01", "value": "1.5", "realtime_start": "2020-03-02",
                 "realtime_end": "9999-12-31"},
            ]
        },
    ]  # fmt: skip
    df = F.parse_observations(chunks)
    assert df.height == 2
    first = df.filter(pl.col("value") == 1.0).row(0, named=True)
    assert first["realtime_start"] == D(2020, 2, 1) and first["realtime_end"] == D(2020, 3, 1)


def test_fomc_historical_parse():
    html = """
    <h5>January 21 Conference Call - 2008</h5></div><div>
      <p><a href="/newsevents/press/monetary/20080122b.htm">Statement</a></p>
    </div>
    <h5>January 29-30 Meeting - 2008</h5></div><div>
      <p><a href="/newsevents/press/monetary/20080130a.htm">Statement</a></p>
      <p>Minutes (Released Feb 20, 2008):</p>
      <a href="/monetarypolicy/files/FOMC20080130SEPcompilation.pdf">SEP</a>
    </div>
    <h5>April 30-May 1 Meeting - 2013</h5></div><div>
      <p><a href="/newsevents/press/monetary/20130501a.htm">Statement</a></p>
    </div>
    """
    rows = C.parse_historical(html, 2008)
    call, meet, cross = rows
    assert call["type"] == "call" and call["statement_date"] == D(2008, 1, 22)
    assert call["statement_et"] == "08:20"  # from UNSCHEDULED_TIMES
    assert meet["meeting_end"] == D(2008, 1, 30) and meet["statement_et"] == "14:15"
    assert meet["minutes_released"] == D(2008, 2, 20) and meet["sep"]
    assert cross["meeting_start"] == D(2008, 4, 30) and cross["meeting_end"] == D(2008, 5, 1)


def test_fomc_current_parse():
    html = """
    <h4><a id="1">2026 FOMC Meetings</a></h4>
    <div class="row fomc-meeting" ">
      <div class="fomc-meeting__month col"><strong>April/May</strong></div>
      <div class="fomc-meeting__date col">28-29*</div>
      <strong>Statement:</strong><br>
      <a href="/newsevents/pressreleases/monetary20260429a.htm">HTML</a>
      <br> (Released May 20, 2026)
    </div>
    """
    (r,) = C.parse_current(html)
    assert r["meeting_start"] == D(2026, 4, 28) and r["meeting_end"] == D(2026, 4, 29)
    assert C._meeting_days(2026, "April/May", "30-1") == (D(2026, 4, 30), D(2026, 5, 1))
    assert r["statement_date"] == D(2026, 4, 29) and r["statement_et"] == "14:00"
    assert r["sep"] and r["minutes_released"] == D(2026, 5, 20)


# --------------------------------------------------------------------------- as-of


def _payrolls() -> pl.DataFrame:
    """Synthetic monthly series, release kind, 08:30. March printed 100 on Fri 2024-04-05,
    revised to 90 with April's release on Fri 2024-05-03 (April = 110), and benchmark-revised
    to 95 on 2025-02-07."""
    rows = [
        # obs, value, realtime_start, realtime_end
        (D(2024, 2, 1), 80.0, D(2024, 3, 8), D(9999, 12, 31)),
        (D(2024, 3, 1), 100.0, D(2024, 4, 5), D(2024, 5, 2)),
        (D(2024, 3, 1), 90.0, D(2024, 5, 3), D(2025, 2, 6)),
        (D(2024, 3, 1), 95.0, D(2025, 2, 7), D(9999, 12, 31)),
        (D(2024, 4, 1), 110.0, D(2024, 5, 3), D(9999, 12, 31)),
    ]
    df = pl.DataFrame(
        rows, schema=["date", "value", "realtime_start", "realtime_end"], orient="row"
    )
    out, _ = F.add_known(df, late=False, frequency="M")
    return out.with_columns(pl.lit("TEST").alias("series_id"))


def test_revision_does_not_leak_backwards():
    v = _payrolls()
    ds = [D(2024, 4, 4), D(2024, 4, 5), D(2024, 5, 2), D(2024, 5, 3), D(2025, 3, 3)]
    r = A.asof("TEST", ds, vintages=v, backfill=False)
    assert r["value"].to_list() == [80.0, 100.0, 100.0, 110.0, 110.0]
    assert r["obs_date"].to_list() == [
        D(2024, 2, 1), D(2024, 3, 1), D(2024, 3, 1), D(2024, 4, 1), D(2024, 4, 1)
    ]  # fmt: skip
    # March as known at each date: first print, then the revision, then the benchmark.
    prev = A.asof("TEST", ds, lag=1, vintages=v, backfill=False)
    assert prev["value"].to_list() == [None, 80.0, 80.0, 90.0, 95.0]


def test_asof_before_anything_known_and_order_kept():
    v = _payrolls()
    r = A.asof("TEST", [D(2025, 3, 3), D(2020, 1, 2)], vintages=v, backfill=False)
    assert r["date"].to_list() == [D(2025, 3, 3), D(2020, 1, 2)]
    assert r["value"].to_list() == [110.0, None]


def test_vintage_and_change():
    v = _payrolls()
    snap = A.vintage("TEST", D(2024, 5, 2), vintages=v, backfill=False)
    assert snap["value"].to_list() == [80.0, 100.0]
    ch = A.asof_change("TEST", [D(2024, 5, 3)], periods=1, how="diff", vintages=v,
                       backfill=False)  # fmt: skip
    assert ch["change"].to_list() == [20.0]  # 110 - 90 (revised March), not 110 - 100


def test_after_cutoff_release_counts_next_session():
    df = pl.DataFrame(
        {
            "date": [D(2024, 4, 10)],
            "value": [1.0],
            "realtime_start": [D(2024, 4, 11)],
            "realtime_end": [D(9999, 12, 31)],
        }
    )
    v, _ = F.add_known(df, late=True, frequency="W")
    v = v.with_columns(pl.lit("X").alias("series_id"))
    r = A.asof("X", [D(2024, 4, 11), D(2024, 4, 12)], vintages=v, backfill=False)
    assert r["value"].to_list() == [None, 1.0]


def test_backfill_flag_and_estimate():
    # ALFRED's first vintage is 2010-06-01; old observations carry it as realtime_start.
    rows = [(D(2000 + i // 12, i % 12 + 1, 1), float(i), D(2010, 6, 1)) for i in range(120)]
    rows += [(D(2010, m, 1), 200.0 + m, D(2010, m + 1, 15)) for m in range(5, 10)]
    df = pl.DataFrame(rows, schema=["date", "value", "realtime_start"], orient="row").with_columns(
        pl.lit(D(9999, 12, 31)).alias("realtime_end")
    )
    v, info = F.add_known(df, late=False, frequency="M")
    assert info["median_lag_days"] is not None
    bf = v.filter("backfill")
    assert bf.height == 120 - 0 and bf["date"].max() < D(2010, 4, 1)
    v = v.with_columns(pl.lit("BF").alias("series_id"))
    strict = A.asof("BF", [D(2005, 6, 1)], vintages=v, backfill=False)
    loose = A.asof("BF", [D(2005, 6, 1)], vintages=v, backfill=True)
    assert strict["value"].to_list() == [None]
    assert loose["obs_date"].to_list() == [D(2005, 4, 1)]  # ~45-day lag after the month start


def test_superseded_same_day_row_is_never_used():
    # A close dated d by FRED and corrected the next morning: the first value was never
    # visible at any 15:30 decision (known d+1, replaced d+1).
    df = pl.DataFrame(
        {
            "date": [D(2024, 4, 10), D(2024, 4, 10)],
            "value": [1.0, 2.0],
            "realtime_start": [D(2024, 4, 10), D(2024, 4, 11)],
            "realtime_end": [D(2024, 4, 10), D(9999, 12, 31)],
        }
    )
    v, _ = F.add_known(df, late=False, frequency="D", close=True)
    v = v.with_columns(pl.lit("C").alias("series_id"))
    r = A.asof("C", [D(2024, 4, 10), D(2024, 4, 11)], vintages=v, backfill=False)
    assert r["value"].to_list() == [None, 2.0]


def test_delayed_release_is_not_backfill():
    # September 2025 payrolls, delayed by the shutdown to 2025-11-20: a real publication date.
    rows = [(D(2025, m, 1), float(m), D(2025, m + 1, 5)) for m in range(1, 9)]
    rows += [(D(2025, 9, 1), 9.0, D(2025, 11, 20))]
    df = pl.DataFrame(rows, schema=["date", "value", "realtime_start"], orient="row").with_columns(
        pl.lit(D(9999, 12, 31)).alias("realtime_end")
    )
    v, _ = F.add_known(df, late=False, frequency="M")
    assert not v["backfill"].any()
    v = v.with_columns(pl.lit("S").alias("series_id"))
    r = A.asof("S", [D(2025, 11, 19), D(2025, 11, 20)], vintages=v, backfill=True)
    assert r["value"].to_list() == [8.0, 9.0]


# --------------------------------------------------------------------------- downloads


def test_a_short_observation_answer_is_an_error_not_a_complete_series():
    import pytest

    class Client:
        def __init__(self, pages):
            self.pages = pages

        def get(self, endpoint, **params):
            return self.pages.pop(0)

    rows = [{"date": "2010-01-01"}]
    ok = Client([{"count": 2, "observations": rows}, {"count": 2, "observations": rows}])
    assert len(F._observations(ok, "X", "a", "b")) == 2
    assert F._observations(Client([{"count": 0, "observations": []}]), "X", "a", "b") == []
    with pytest.raises(F.FredError):
        short = Client([{"count": 2, "observations": rows}, {"count": 2, "observations": []}])
        F._observations(short, "X", "a", "b")


def test_a_short_release_calendar_is_an_error_and_is_not_cached(monkeypatch, tmp_path):
    import pytest

    monkeypatch.setattr(C, "RAW_RELEASES", tmp_path)

    class Client:
        def __init__(self, *pages):
            self.pages = list(pages)

        def get(self, endpoint, **params):
            return {} if endpoint == "release" else self.pages.pop(0)

    one = {"count": 2, "release_dates": [{"date": "2010-01-01"}]}
    with pytest.raises(F.FredError):
        C.download_release_dates(Client(one, {"count": 2, "release_dates": []}), [10])
    assert list(tmp_path.iterdir()) == []
    C.download_release_dates(Client(one, one), [10])
    C.download_release_dates(Client({"count": 0, "release_dates": []}), [11])  # none at all
    assert sorted(p.name for p in tmp_path.iterdir()) == ["10.json.gz", "11.json.gz"]


def test_update_of_one_series_rebuilds_the_tables_from_every_cached_series(monkeypatch, tmp_path):
    from veyra.macro import pipeline as PL

    monkeypatch.setattr(F, "RAW_DIR", tmp_path / "raw")
    monkeypatch.setattr(F, "VINTAGES_PATH", tmp_path / "vintages.parquet")
    monkeypatch.setattr(F, "SERIES_PATH", tmp_path / "series.parquet")
    two = [s.id for s in F.SERIES][:2]
    for sid in two:
        meta = {"title": sid, "units": "u", "frequency_short": "M", "last_updated": "x",
                "seasonal_adjustment_short": "SA", "observation_start": "2010-01-01",
                "observation_end": "2010-01-01"}  # fmt: skip
        obs = {"date": "2010-01-01", "value": "1.5", "realtime_start": "2010-02-05",
               "realtime_end": "9999-12-31"}  # fmt: skip
        F.write_json_gz(F.raw_path(sid, "series"), {"series": meta, "release": {"id": None}})
        F.write_json_gz(F.raw_path(sid, "vintagedates"), ["2010-02-05"])
        F.write_json_gz(F.raw_path(sid, "observations"), {"chunks": [{"observations": [obs]}]})
    monkeypatch.setattr(F, "download_all", lambda ids, refresh: {})
    for m in (PL.calendar, PL.cboe, PL.surveys, PL.margin):
        monkeypatch.setattr(m, "build", lambda **k: None)
        monkeypatch.setattr(m, "download", lambda **k: None, raising=False)
    monkeypatch.setattr(PL.report, "write", lambda: None)
    PL.update(ids=two[:1])
    assert set(pl.read_parquet(F.SERIES_PATH)["series_id"]) == set(two)
    assert set(pl.read_parquet(F.VINTAGES_PATH)["series_id"]) == set(two)


def test_cboe_rerun_keeps_the_time_of_the_oldest_file_and_missing_indexes(monkeypatch, tmp_path):
    from datetime import datetime

    from veyra.macro import cboe as B

    class Clock(datetime):
        at = None

        @classmethod
        def now(cls, tz=None):
            return cls.at

    body = {}

    def get(url):
        name = url.rsplit("/", 1)[1].removesuffix("_History.csv")
        if name not in body:
            raise B.httpx.ConnectError("down")
        return body[name].encode()

    monkeypatch.setattr(B, "datetime", Clock)
    monkeypatch.setattr(B, "RAW_DIR", tmp_path)
    monkeypatch.setattr(B, "CBOE_PATH", tmp_path / "cboe.parquet")
    monkeypatch.setattr(B, "INDEXES", ["VIX", "VVIX"])
    monkeypatch.setattr(B, "PUTCALL", {})
    monkeypatch.setattr(B, "_get", get)
    head = "DATE,OPEN,HIGH,LOW,CLOSE\n"
    # Monday evening: both files, complete
    day1 = head + "03/02/2015,1,1,1,13\n"
    body.update(VIX=day1, VVIX=day1)
    Clock.at = Clock(2015, 3, 2, 18, tzinfo=B.config.NY)
    B.download()
    # Tuesday noon: VVIX fails and VIX has a partial row for today; an evening rerun skips VIX
    body.pop("VVIX")
    body["VIX"] = day1 + "03/03/2015,1,1,1,99\n"
    for hour in (12, 18):
        Clock.at = Clock(2015, 3, 3, hour, tzinfo=B.config.NY)
        B.download()
        df = B.build()
        assert df["date"].to_list() == [date(2015, 3, 2)] * 2
        assert df["index"].to_list() == ["VIX", "VVIX"]
    # a refresh that fetches it again after the close keeps today's row
    body["VIX"] = day1 + "03/03/2015,1,1,1,14\n"
    B.download(refresh=True)
    got = B.build().filter(pl.col("index") == "VIX")
    assert got["close"].to_list() == [13.0, 14.0]
