"""Minute bars: windowed fetch by ticker range, session flags, daily features. No network."""

from __future__ import annotations

import gzip
import os
from datetime import date, datetime, timedelta
from urllib.parse import unquote, urlparse

import httpx
import polars as pl
import pytest

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import features as F
from veyra.intraday import flat as FL
from veyra.intraday import minute as M
from veyra.massive.client import MassiveClient

NY = config.NY


def _ms(y: int, mo: int, d: int, h: int, mi: int) -> int:
    return int(datetime(y, mo, d, h, mi, tzinfo=NY).timestamp() * 1000)


def _bars(stamps: list[datetime]) -> pl.DataFrame:
    df = pl.DataFrame({"ts": [int(t.timestamp() * 1000) for t in stamps]})
    df = df.with_columns(
        pl.from_epoch("ts", time_unit="ms")
        .dt.replace_time_zone("UTC")
        .dt.convert_time_zone(M.NY_TZ)
    )
    return M.with_session_flags(df)


# --------------------------------------------------------------------------- calendar / flags


def test_early_closes():
    ec = M.early_closes(2015, 2026)
    assert date(2019, 11, 29) in ec  # day after Thanksgiving
    assert date(2019, 7, 3) in ec and date(2019, 12, 24) in ec
    assert date(2015, 7, 3) not in ec  # a holiday (July 4 on a Saturday)
    assert date(2021, 12, 24) not in ec  # a holiday (Christmas on a Saturday)
    assert date(2020, 7, 3) not in ec
    assert date(2026, 7, 3) not in ec
    assert date(2024, 7, 3) in ec and date(2025, 12, 24) in ec


@pytest.mark.parametrize(
    ("stamp", "session", "regular"),
    [
        # winter (EST): 09:30 ET = 14:30 UTC
        (datetime(2019, 3, 8, 9, 29, tzinfo=NY), date(2019, 3, 8), False),
        (datetime(2019, 3, 8, 9, 30, tzinfo=NY), date(2019, 3, 8), True),
        (datetime(2019, 3, 8, 15, 59, tzinfo=NY), date(2019, 3, 8), True),
        (datetime(2019, 3, 8, 16, 0, tzinfo=NY), date(2019, 3, 8), False),
        # first session after the spring-forward Sunday (EDT): 09:30 ET = 13:30 UTC
        (datetime(2019, 3, 11, 9, 30, tzinfo=NY), date(2019, 3, 11), True),
        (datetime(2019, 3, 11, 9, 29, tzinfo=NY), date(2019, 3, 11), False),
        (datetime(2019, 3, 11, 15, 59, tzinfo=NY), date(2019, 3, 11), True),
        # after fall-back (EST again)
        (datetime(2019, 11, 4, 9, 30, tzinfo=NY), date(2019, 11, 4), True),
        (datetime(2019, 11, 4, 16, 0, tzinfo=NY), date(2019, 11, 4), False),
        # early close: 13:00
        (datetime(2019, 11, 29, 12, 59, tzinfo=NY), date(2019, 11, 29), True),
        (datetime(2019, 11, 29, 13, 0, tzinfo=NY), date(2019, 11, 29), False),
        (datetime(2019, 12, 24, 13, 30, tzinfo=NY), date(2019, 12, 24), False),
        # the day before an early close is a full day
        (datetime(2019, 12, 23, 15, 30, tzinfo=NY), date(2019, 12, 23), True),
        # overnight session (from 2026-12-07): 21:00 ET belongs to the next session
        (datetime(2026, 12, 6, 21, 0, tzinfo=NY), date(2026, 12, 7), False),
        (datetime(2026, 12, 7, 19, 59, tzinfo=NY), date(2026, 12, 7), False),
        (datetime(2026, 12, 7, 20, 0, tzinfo=NY), date(2026, 12, 8), False),
    ],
)
def test_session_flags(stamp, session, regular):
    row = _bars([stamp]).row(0, named=True)
    assert row["session_date"] == session
    assert row["regular"] is regular


def test_regular_minutes_per_day_across_dst():
    days = [date(2019, 3, 8), date(2019, 3, 11), date(2019, 11, 4), date(2019, 11, 29)]
    stamps = []
    for d in days:
        t = datetime(d.year, d.month, d.day, 4, 0, tzinfo=NY)
        while t.hour < 20:
            stamps.append(t)
            t += timedelta(minutes=1)
    df = _bars(stamps).filter("regular").group_by("session_date").len().sort("session_date")
    assert df["len"].to_list() == [390, 390, 390, 210]


# --------------------------------------------------------------------------- planning


def _ticker_map() -> pl.DataFrame:
    # "WM" was Washington Mutual until 2008-09-26 and Waste Management (ex "WMI") later.
    return pl.DataFrame(
        {
            "security_id": ["WM@2004-01-02", "WMI@2004-01-02", "WMI@2004-01-02"],
            "ticker": ["WM", "WMI", "WM"],
            "start_date": [date(2004, 1, 2), date(2004, 1, 2), date(2008, 10, 1)],
            "end_date": [date(2008, 9, 26), date(2008, 9, 30), date(2026, 12, 8)],
        }
    )


def _sessions(a: date, b: date) -> list[date]:
    out, d = [], a
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def _universe() -> pl.DataFrame:
    rows = [
        # Washington Mutual: member Sep 2008 (fails mid-month)
        ("WM@2004-01-02", date(2008, 9, 2), date(2008, 9, 30)),
        # Waste Management: member Sep-Oct 2008, across its ticker change WMI -> WM
        ("WMI@2004-01-02", date(2008, 9, 2), date(2008, 9, 30)),
        ("WMI@2004-01-02", date(2008, 10, 1), date(2008, 10, 31)),
        # and again in 2012
        ("WMI@2004-01-02", date(2012, 3, 1), date(2012, 3, 30)),
    ]
    df = pl.DataFrame(
        rows, schema=["security_id", "effective_start", "effective_end"], orient="row"
    )
    return df.with_columns(pl.lit(True).alias("member"))


def test_member_windows_respect_ticker_ranges():
    sessions = _sessions(date(2008, 1, 1), date(2012, 12, 31))
    w = M.member_windows(_universe(), _ticker_map(), sessions, end_cap=date(2026, 12, 8))
    got = {(r["security_id"], r["ticker"], r["start"], r["end"]) for r in w.iter_rows(named=True)}
    assert got == {
        # WaMu: 5 sessions of margin before Sep 2, but no further than its last WM bar
        ("WM@2004-01-02", "WM", date(2008, 8, 26), date(2008, 9, 26)),
        # Waste Management under WMI until the change, then WM; 5 sessions after Oct 31
        ("WMI@2004-01-02", "WMI", date(2008, 8, 26), date(2008, 9, 30)),
        ("WMI@2004-01-02", "WM", date(2008, 10, 1), date(2008, 11, 7)),
        ("WMI@2004-01-02", "WM", date(2012, 2, 23), date(2012, 4, 6)),
    }


def test_fetch_queries_each_ticker_only_in_its_range():
    sessions = _sessions(date(2008, 1, 1), date(2012, 12, 31))
    w = M.member_windows(_universe(), _ticker_map(), sessions, end_cap=date(2026, 12, 8))
    tasks = M.plan_tasks(w, "stock", years=[2008])
    assert {(t.security_id, t.year) for t in tasks} == {
        ("WM@2004-01-02", 2008),
        ("WMI@2004-01-02", 2008),
    }
    wmi = next(t for t in tasks if t.security_id == "WMI@2004-01-02")
    assert wmi.spec == "WMI:2008-08-26:2008-09-30;WM:2008-10-01:2008-11-07"

    seen: list[tuple[str, int, int, dict]] = []

    def handler(req: httpx.Request) -> httpx.Response:
        parts = unquote(urlparse(str(req.url)).path).split("/")
        tk, frm, to = parts[4], int(parts[8]), int(parts[9])
        seen.append((tk, frm, to, dict(req.url.params)))
        # one regular bar at 10:00 ET on each requested session, plus one outside the window
        rows = []
        d = datetime.fromtimestamp(frm / 1000, NY).date() + timedelta(days=1)
        last = datetime.fromtimestamp(to / 1000, NY).date()
        while d <= last:
            if d.weekday() < 5:
                rows.append({"t": _ms(d.year, d.month, d.day, 10, 0), "o": 1, "h": 1, "l": 1,
                             "c": 1, "v": 100, "vw": 1, "n": 1})  # fmt: skip
            d += timedelta(days=1)
        rows.append({"t": to + 3_600_000, "o": 9, "h": 9, "l": 9, "c": 9, "v": 1, "vw": 9, "n": 1})
        return httpx.Response(200, json={"status": "OK", "results": rows})

    client = MassiveClient(api_key="k", transport=httpx.MockTransport(handler))
    df, n = M.fetch_task(client, wmi)
    assert n == 2
    assert [s[0] for s in seen] == ["WMI", "WM"]
    # each request starts at 20:00 ET the evening before and ends before 20:00 ET on the last day
    assert seen[0][1] == _ms(2008, 8, 25, 20, 0) and seen[0][2] == _ms(2008, 9, 30, 20, 0) - 1
    assert seen[1][1] == _ms(2008, 9, 30, 20, 0) and seen[1][2] == _ms(2008, 11, 7, 20, 0) - 1
    assert seen[0][3]["adjusted"] == "false" and seen[0][3]["limit"] == str(M.PAGE_LIMIT)
    # WM bars only from October; the stray bar after the window is dropped
    wm = df.filter(pl.col("ticker") == "WM")
    assert wm["session_date"].min() == date(2008, 10, 1)
    assert df["session_date"].max() == date(2008, 11, 7)
    assert (df["close"] == 1).all()
    assert df.schema == pl.Schema(M.BAR_SCHEMA)


def test_pagination_and_resume(tmp_path):
    t0 = _ms(2019, 3, 8, 9, 30)
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(str(req.url))
        if "cursor" in str(req.url):
            rows = [{"t": t0 + 60_000, "o": 2, "h": 2, "l": 2, "c": 2, "v": 5.5, "vw": 2, "n": 3}]
            return httpx.Response(200, json={"results": rows})
        rows = [{"t": t0, "o": 1, "h": 1, "l": 1, "c": 1, "v": 10, "vw": 1, "n": 2}]
        nxt = "https://api.massive.com/v2/aggs/next?cursor=abc"
        return httpx.Response(200, json={"results": rows, "next_url": nxt})

    client = MassiveClient(api_key="k", transport=httpx.MockTransport(handler))
    task = M.Task("X@2004-01-02", 2019, "stock", (("X", date(2019, 3, 8), date(2019, 3, 8)),))
    s = M.download([task], workers=2, client=client, root=tmp_path)
    assert s["tasks"] == 1 and s["bars"] == 2 and s["remaining"] == 0
    df = pl.read_parquet(M.partition_path(task.security_id, 2019, tmp_path))
    assert df["volume"].to_list() == [10.0, 5.5]
    assert df["regular"].all()
    n = len(calls)
    M.download([task], workers=2, client=client, root=tmp_path)
    assert len(calls) == n  # already done: nothing fetched
    task2 = M.Task("X@2004-01-02", 2019, "stock", (("X", date(2019, 3, 8), date(2019, 3, 11)),))
    M.download([task2], workers=2, client=client, root=tmp_path)
    assert len(calls) == n + 2  # the window changed: refetched


# --------------------------------------------------------------------------- features


def _session(d: date, early: bool = False) -> pl.DataFrame:
    """A synthetic session: 1 share per minute at 100 before 15:30, 3 shares at 110 after,
    plus pre-market, the closing cross at 16:00 and after-hours bars."""
    close = 13 * 60 if early else 16 * 60
    rows = []
    for m in range(4 * 60, 20 * 60):
        if m < 9 * 60 + 30:
            px, v = 99.0, 7.0
        elif m < close - 30:
            px, v = 100.0, 1.0
        elif m < close:
            px, v = 110.0, 3.0
        elif m == close:
            px, v = 111.0, 50.0
        else:
            px, v = 112.0, 2.0
        t = datetime(d.year, d.month, d.day, m // 60, m % 60, tzinfo=NY)
        rows.append({"t": int(t.timestamp() * 1000), "o": px, "h": px + 0.5, "l": px - 0.5,
                     "c": px, "v": v, "vw": px, "n": 1})  # fmt: skip
    return M.bars_frame(rows, "X@2004-01-02", "X")


def test_last30_vwap_and_features():
    bars = pl.concat([_session(date(2019, 11, 27)), _session(date(2019, 11, 29), early=True)])
    f = F.session_features(bars).sort("session_date")
    full, early = f.row(0, named=True), f.row(1, named=True)

    assert full["n_minutes"] == 390 and early["n_minutes"] == 210
    assert not full["early_close"] and early["early_close"]
    # 360 minutes x 1 share @100, 30 x 3 @110
    assert full["volume"] == 360 + 90
    assert full["vwap"] == pytest.approx((360 * 100 + 90 * 110) / 450)
    assert full["vwap_last30"] == pytest.approx(110.0)
    assert full["volume_last30"] == 90
    assert full["share_last30"] == pytest.approx(90 / 450)
    assert full["open"] == 100 and full["close"] == 110 and full["last_min_close"] == 110
    assert full["high"] == 110.5 and full["low"] == 99.5
    assert full["close_auction"] == 111 and full["close_auction_volume"] == 50
    assert full["pre_volume"] == 330 * 7
    assert full["post_volume"] == 50 + 239 * 2
    assert full["ret_first30"] == pytest.approx(0.0)
    # early close: the window is 12:30-13:00
    assert early["volume"] == 180 + 90 and early["vwap_last30"] == pytest.approx(110.0)
    assert early["close_auction"] == 111


def test_snapshot_1530_uses_only_bars_before_the_cutoff():
    bars = pl.concat([_session(date(2019, 11, 27)), _session(date(2019, 11, 29), early=True)])
    f = F.session_features(bars).sort("session_date")
    full, early = f.row(0, named=True), f.row(1, named=True)
    # 09:30-15:29: 360 bars of 1 share at 100 (high 100.5, low 99.5); nothing from 15:30 on
    assert full["n_minutes_1530"] == 360 and full["volume_1530"] == 360
    assert full["trades_1530"] == 360
    assert full["last_1530"] == 100 and full["high_1530"] == 100.5 and full["low_1530"] == 99.5
    assert full["vwap_1530"] == pytest.approx(100.0) and full["vwap_1530_method"] == "bar"
    # early close: the cutoff is 12:30, 180 bars
    assert early["n_minutes_1530"] == 180 and early["volume_1530"] == 180
    assert early["last_1530"] == 100
    # pre-market volume is not in the snapshot
    assert full["pre_volume"] == 330 * 7


def test_snapshot_1530_is_null_without_a_bar_before_the_cutoff():
    d = date(2019, 3, 11)
    rows = []
    for m, px in ((9 * 60, 40.0), (15 * 60 + 30, 50.0), (15 * 60 + 45, 51.0)):
        t = datetime(d.year, d.month, d.day, m // 60, m % 60, tzinfo=NY)
        rows.append({"t": int(t.timestamp() * 1000), "o": px, "h": px, "l": px, "c": px,
                     "v": 10.0, "n": 2})  # fmt: skip
    f = F.session_features(M.bars_frame(rows, "X", "X")).row(0, named=True)
    assert f["n_minutes"] == 2 and f["n_minutes_1530"] == 0 and f["close"] == 51
    for c in F.SNAPSHOT_COLS:
        assert f[c] is None, c


def test_build_month_in_chunks_matches_one_pass_and_rebuilds_old_versions(tmp_path, monkeypatch):
    flat = pl.concat(
        [_session(date(2019, 11, 26)).with_columns(pl.lit(sid).alias("security_id"))
         for sid in ("A@1", "B@1", "C@1")]
    ).with_columns(pl.lit(None, pl.Float32).alias("vwap"), pl.lit("flat").alias("source"))  # fmt: skip
    write_parquet_atomic(flat, FL.month_path(2019, 11, tmp_path / "flat"))
    kw = {"flat_root": tmp_path / "flat", "rest_root": tmp_path / "rest"}
    one = F.session_features(FL.month_bars(2019, 11, **{"root": kw["flat_root"],
                                                         "rest_root": kw["rest_root"]}))  # fmt: skip
    monkeypatch.setattr(F, "_attach_daily", lambda df: df)  # the clean layer is not needed
    out = F.build_month(2019, 11, tmp_path / "parts", chunks=2, **kw)
    assert F.part_version(out) == F.VERSION
    got = pl.read_parquet(out).sort("security_id")
    assert got.equals(one.sort("security_id").select(got.columns))
    # a part written by an older version is rebuilt even though it is newer than the bars
    write_parquet_atomic(pl.DataFrame({"x": [1]}), out)
    assert F.part_version(out) == 0
    F.build_month(2019, 11, tmp_path / "parts", **kw)
    assert pl.read_parquet(out).height == 3


def test_last30_vwap_is_volume_weighted():
    d = date(2019, 3, 11)  # first session after the DST change
    rows = []
    for m, (px, v) in {15 * 60 + 29: (50.0, 1000.0), 15 * 60 + 30: (10.0, 1.0),
                       15 * 60 + 45: (20.0, 3.0), 15 * 60 + 59: (30.0, 0.0)}.items():  # fmt: skip
        t = datetime(d.year, d.month, d.day, m // 60, m % 60, tzinfo=NY)
        rows.append({"t": int(t.timestamp() * 1000), "o": px, "h": px, "l": px, "c": px,
                     "v": v, "vw": px, "n": 1})  # fmt: skip
    f = F.session_features(M.bars_frame(rows, "X", "X")).row(0, named=True)
    assert f["vwap_last30"] == pytest.approx((10 + 60) / 4)
    assert f["volume_last30"] == 4
    assert f["last_min_close"] == 30


# --------------------------------------------------------------------------- flat files


def _csv(rows: list[tuple[str, int, float]]) -> bytes:
    lines = ["ticker,volume,open,close,high,low,window_start,transactions"]
    for tk, ms, px in rows:
        lines.append(f"{tk},100,{px},{px},{px + 1},{px - 1},{ms * 1_000_000},5")
    return gzip.compress("\n".join(lines).encode())


def test_flat_day_maps_tickers_by_date():
    w = M.member_windows(
        _universe(), _ticker_map(), _sessions(date(2008, 1, 1), date(2012, 12, 31)),
        end_cap=date(2026, 12, 8),
    )  # fmt: skip
    raw = _csv([("WM", _ms(2008, 9, 15, 10, 0), 5.0), ("WMI", _ms(2008, 9, 15, 10, 0), 30.0),
                ("ZZZ", _ms(2008, 9, 15, 10, 0), 1.0)])  # fmt: skip
    df = FL.parse_day(raw, date(2008, 9, 15), w)
    assert dict(zip(df["ticker"], df["security_id"], strict=True)) == {
        "WM": "WM@2004-01-02",  # Washington Mutual, not Waste Management
        "WMI": "WMI@2004-01-02",
    }
    assert df.schema == pl.Schema(FL.FLAT_SCHEMA)
    assert df["regular"].all() and df["vwap"].is_null().all() and (df["source"] == "flat").all()
    # after the change, "WM" is Waste Management
    df = FL.parse_day(_csv([("WM", _ms(2008, 10, 2, 10, 0), 30.0)]), date(2008, 10, 2), w)
    assert df["security_id"].to_list() == ["WMI@2004-01-02"]
    # and outside any window nothing is kept
    df = FL.parse_day(_csv([("WM", _ms(2010, 6, 1, 10, 0), 30.0)]), date(2010, 6, 1), w)
    assert df.is_empty()


def test_month_bars_prefer_rest_and_vwap_method(tmp_path):
    d1, d2 = date(2019, 11, 26), date(2019, 11, 27)
    flat = pl.concat([_session(d1), _session(d2)]).with_columns(
        pl.lit(None, pl.Float32).alias("vwap"), pl.lit("flat").alias("source")
    )
    write_parquet_atomic(flat, FL.month_path(2019, 11, tmp_path / "flat"))
    # REST has d1 only, with a per-bar VWAP that differs from (h+l+c)/3
    rest = _session(d1).with_columns((pl.col("close") + 0.25).cast(pl.Float32).alias("vwap"))
    write_parquet_atomic(rest, M.partition_path("X@2004-01-02", 2019, tmp_path))

    bars = FL.month_bars(2019, 11, tmp_path / "flat", tmp_path)
    by = bars.group_by("session_date").agg(pl.col("source").unique()).sort("session_date")
    assert by["source"].to_list() == [["rest"], ["flat"]]
    assert bars.height == flat.height

    # filters applied while reading give the same rows as filtering the whole month
    cols = ["security_id", "session_date", "ts", "vwap", "source"]
    for day, src in ((d1, "rest"), (d2, "flat")):
        pairs = pl.DataFrame({"security_id": ["X@2004-01-02", "Z@1"], "session_date": [day] * 2})
        got = FL.month_bars(2019, 11, tmp_path / "flat", tmp_path, pairs=pairs, columns=cols)
        assert got.equals(bars.filter(pl.col("session_date") == day).select(cols))
        assert got["source"].unique().to_list() == [src]
    none = FL.month_bars(2019, 11, tmp_path / "flat", tmp_path, pairs=pairs.clear())
    assert none.is_empty() and none.columns == bars.columns

    f = F.session_features(bars).sort("session_date")
    a, b = f.row(0, named=True), f.row(1, named=True)
    assert a["vwap_method"] == "bar" and b["vwap_method"] == "hlc3"
    assert a["vwap_last30"] == pytest.approx(110.25)  # Massive's VWAP
    # flat bars: high = px + 0.5, low = px - 0.5, close = px, so (h+l+c)/3 = px
    assert b["vwap_last30"] == pytest.approx(110.0)
    assert a["vwap_last30_hlc3"] == pytest.approx(110.0)


def test_build_with_years_keeps_every_year_in_the_combined_files(tmp_path):
    """``build(years=...)`` rebuilds only those months but rewrites each combined file from
    every part on disk for its years, so a partial run never drops the other years."""
    flat_root, out = tmp_path / "flat", tmp_path / "out"
    write_parquet_atomic(pl.DataFrame({"x": [1]}), FL.month_path(2023, 1, flat_root))
    man = pl.DataFrame(
        {"year": [2023], "month": [1], "n_bars": [1]},
        schema={"year": pl.Int32, "month": pl.Int32, "n_bars": pl.Int64},
    )
    write_parquet_atomic(man, flat_root / "_manifest.parquet")
    for y in (2012, 2023, 2024):  # parts written after the flat file: up to date, not rebuilt
        part = pl.DataFrame({"session_date": [date(y, 1, 3)], "security_id": ["A@1"]})
        write_parquet_atomic(part, out / "parts" / str(y) / f"{y}-01.parquet",
                             metadata={"veyra_features_version": str(F.VERSION)})  # fmt: skip
    paths = F.build([2023], flat_root=flat_root, rest_root=tmp_path / "rest", out_dir=out)
    assert paths == [out / F.FEATURES.name]
    years = pl.read_parquet(paths[0])["session_date"].dt.year().sort().to_list()
    assert years == [2012, 2023]  # 2024 is the holdout: never in the research file


def test_an_empty_answer_never_replaces_bars_on_disk(tmp_path):
    client = MassiveClient(api_key="k", transport=httpx.MockTransport(
        lambda req: httpx.Response(200, json={"results": []})))  # fmt: skip
    task = M.Task("X@1", 2019, "stock", (("X", date(2019, 3, 8), date(2019, 3, 8)),))
    path = M.partition_path("X@1", 2019, tmp_path)
    write_parquet_atomic(pl.DataFrame({"x": [1]}), path)
    s = M.download([task], workers=1, client=client, root=tmp_path)
    assert s["errors"] == 1 and s["remaining"] == 1  # asked again next time
    assert pl.read_parquet(path)["x"].to_list() == [1]
    path.unlink()  # nothing on disk: no bars is an answer
    s = M.download([task], workers=1, client=client, root=tmp_path)
    assert s["errors"] == 0 and s["remaining"] == 0


def test_default_years_reach_the_last_session(monkeypatch):
    monkeypatch.setattr(M, "trading_sessions", lambda: [date(2026, 12, 31), date(2028, 1, 3)])
    assert M._years(None) == [*M.PRIORITY_YEARS, 2027, 2028]
    monkeypatch.setattr(M, "trading_sessions", lambda: [date(2026, 12, 8)])
    assert M._years(None) == list(M.PRIORITY_YEARS)
    assert M._years("2012-2013,2027") == [2012, 2013, 2027]


def test_combined_features_wait_for_a_reader_to_let_go(tmp_path, monkeypatch):
    """Windows refuses to replace a file somebody reads: the rename is tried again."""
    out = tmp_path / "out"
    write_parquet_atomic(pl.DataFrame({"x": [1]}), FL.month_path(2023, 1, tmp_path / "flat"))
    man = pl.DataFrame({"year": [2023], "month": [1], "n_bars": [1]},
                       schema={"year": pl.Int32, "month": pl.Int32, "n_bars": pl.Int64})  # fmt: skip
    write_parquet_atomic(man, tmp_path / "flat" / "_manifest.parquet")
    part = pl.DataFrame({"session_date": [date(2023, 1, 3)], "security_id": ["A@1"]})
    write_parquet_atomic(part, out / "parts" / "2023" / "2023-01.parquet",
                         metadata={"veyra_features_version": str(F.VERSION)})  # fmt: skip
    real, tries = os.replace, []

    def held(a, b):
        tries.append(b)
        if len(tries) == 1:
            raise PermissionError(5, "held")
        real(a, b)

    monkeypatch.setattr(os, "replace", held)
    F.build([2023], flat_root=tmp_path / "flat", rest_root=tmp_path / "rest", out_dir=out)
    assert len(tries) == 2 and pl.read_parquet(out / F.FEATURES.name).height == 1
