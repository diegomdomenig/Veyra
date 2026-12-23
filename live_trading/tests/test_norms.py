"""Norms: reading only the right session's file, renames, and the trailing windows."""

import math
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import polars as pl
import pytest
from veyra_live import norms as N

DAY = date(2021, 6, 15)


def row(sid, **kw):
    x = {"security_id": sid, "symbol": sid, "ticker": sid, "cik": "0000000001", "member": True, "rank": 5,
         "ref": 50.0, "dps": 0.5, "sector": "XLK", "beta": 1.0, "beta_sec": None, "sigma": 0.02,
         "sig_on": 0.01, "adv": 1e7, "ssr_prev": False, "open_vol20": None, "ciks": ["0000000001"]}  # fmt: skip
    return x | kw


@pytest.fixture
def stored(tmp_path, monkeypatch):
    monkeypatch.setattr(N, "NORMS", tmp_path)
    rows = [row("GOOG"), row("GOOGL", ciks=["0000000001", "0000000002"]),
            row("GONE", member=False, symbol=""), row("SPY", member=False, rank=-1, sector=None, ciks=[])]  # fmt: skip
    N._write(pl.DataFrame(rows, infer_schema_length=None), N.norms_path(DAY), {"session": str(DAY)})
    return tmp_path


def test_reading(stored):
    x = N.load(DAY)
    assert len(x) == 4 and x["GOOG"].pc == 49.5
    assert math.isnan(x["GOOG"].beta_sec) and math.isnan(x["GOOG"].open_vol20)
    c = N.names_by_cik(DAY)
    assert [n.symbol for n in c["0000000001"]] == [
        "GOOG",
        "GOOGL",
    ]  # both classes, not the dead name
    assert [n.symbol for n in c["0000000002"]] == ["GOOGL"]
    assert list(N.etfs(DAY)) == ["SPY"]


def test_another_sessions_file_is_refused(stored):
    other = DAY + timedelta(days=1)
    with pytest.raises(FileNotFoundError):
        N.load(other)
    N.norms_path(DAY).rename(N.norms_path(other))
    with pytest.raises(ValueError, match="another session"):
        N.load(other)


def test_reading_does_not_need_veyra():
    import subprocess

    code = "import sys, veyra_live.norms, veyra_live.prices; sys.exit('veyra' in sys.modules)"
    subprocess.run(
        [sys.executable, "-c", code], check=True, cwd=Path(__file__).resolve().parents[1]
    )


def test_current_tickers():
    names = pl.DataFrame(
        [("same", "A", "Alpha Inc", "F1", "1"), ("moved", "OLD", "Beta Corp", "F2", "2"),
         ("taken", "C", "Gamma Inc", "F3", "3"), ("holdco", "D", "Sysco Corporation", "F4", "4"),
         ("gone", "E", "Epsilon Inc", "F5", "5")],
        schema=["security_id", "ticker", "name", "figi", "cik"], orient="row")  # fmt: skip
    active = pl.DataFrame(
        [("A", "Alpha Inc", "F1", "1"), ("NEW", "Beta Corp", "F2", "2"), ("C", "Other Company", "F9", "9"),
         ("D", "Sysco Holdings Corporation", "F8", "8")],
        schema=["ticker", "name", "composite_figi", "cik"], orient="row")  # fmt: skip
    got = dict(N.current_tickers(names, active).select("security_id", "now").iter_rows())
    assert got == {"same": "A", "moved": "NEW", "taken": None, "holdco": "D", "gone": None}


def test_segments_follow_a_rename_after_the_map_ends():
    d = [date(2021, 6, k) for k in (1, 2, 3)]
    tmap = pl.DataFrame({"security_id": ["x", "y"], "ticker": ["OLD", "Y"], "start_date": [d[0]] * 2,
                         "end_date": [d[0], d[0]]})  # fmt: skip
    bars = pl.DataFrame({"date": [d[1], d[2]], "ticker": ["OLD", "NEW"]})
    renamed = pl.DataFrame({"security_id": ["x"], "ticker": ["OLD"], "now": ["NEW"]})
    s = {(i, t): (a, b) for i, t, a, b in N._segments(tmap, bars, renamed).iter_rows()}
    assert s[("x", "OLD")][1] == d[1] and s[("x", "NEW")] == (d[2], date.max)
    assert s[("y", "Y")][1] == date.max


def test_compute():
    rng = np.random.default_rng(1)
    days = [date(2021, 1, 1) + timedelta(days=k) for k in range(100)]
    market = rng.normal(0, 0.01, 100)
    frames = []
    for sid, b, dv in (("a", 2.0, 1e6), ("b", 0.5, 3e6), ("spy", 1.0, 1e9)):
        close = 50 * np.cumprod(1 + b * market)
        frames.append(pl.DataFrame({
            "security_id": sid, "date": days, "open": close, "low": close * 0.99, "dollar_volume": dv,
            "close_clean": close, "split_factor": 1.0, "dividend": 0.0,
            "ret": [None, *(close[1:] / close[:-1] - 1)]}))  # fmt: skip
    bars = pl.concat(frames)
    fell = (pl.col("security_id") == "b") & (pl.col("date") == days[-1])
    bars = bars.with_columns(pl.when(fell).then(1.0).otherwise(pl.col("low")).alias("low"))
    ahead = pl.DataFrame({"security_id": ["a", "b", "spy"], "split": [2.0, 1.0, 1.0],
                          "n_splits": [1, 0, 0], "dps": [0.1, 0.0, 0.0]})  # fmt: skip
    opens = pl.DataFrame({"security_id": "a", "date": days, "price": 50.0,
                          "shares": [float(k) for k in range(100)]})  # fmt: skip
    info = pl.DataFrame({"security_id": ["a", "b", "spy"], "listed": [True, True, False]})
    sectors = pl.DataFrame({"security_id": ["a"], "date": [days[0]], "sector": ["XLK"]})
    x = N.compute(bars, ahead, opens, info, sectors, {"SPY": "spy"}, days)
    a, b, spy = (
        x.row(by_predicate=pl.col("security_id") == s, named=True) for s in ("a", "b", "spy")
    )
    last = bars.filter(pl.col("security_id") == "a")["close_clean"][-1]
    assert a["ref"] == pytest.approx(last / 2) and a["dps"] == 0.1  # in the new shares
    assert a["beta"] == pytest.approx(2.0) and b["beta"] == pytest.approx(0.5)
    assert a["sigma"] == pytest.approx(np.std(2 * market[-63:], ddof=1))
    assert a["open_vol20"] == 89.5 and b["open_vol20"] is None  # the last 20 sessions
    assert (b["rank"], a["rank"], spy["rank"]) == (0, 1, -1)
    assert b["ssr_prev"] and not a["ssr_prev"]
    assert (a["member"], spy["member"], a["sector"], b["sector"]) == (True, False, "XLK", None)


def test_next_session():
    from datetime import datetime

    assert N.next_session(datetime(2026, 12, 23, 7, 0)) == date(2026, 12, 23)
    assert N.next_session(datetime(2026, 12, 24, 20, 0)) == date(2026, 12, 28)  # Christmas, weekend


def test_form_keeps_seats_and_moves_on(monkeypatch):
    from veyra import universe as U

    days = [date(2020, 1, 1) + timedelta(days=k) for k in range(260)]
    prev = pl.DataFrame({
        "security_id": ["in", "out", "adr", "cheap"], "adv": [2.0, 9.0, 99.0, 50.0],
        "rank": [1, 2, None, None], "member": [True, False, False, False],
        "reason": [None, None, "adr", "price"], "eligible": [True, True, False, False],
    }, schema_overrides={"rank": pl.Int32})  # fmt: skip
    fill = {c: pl.lit(None) for c in U.OUT_COLS if c not in prev.columns}
    prev = prev.with_columns(**fill).with_columns(pl.lit(days[0]).alias("formation_date"),
                                                  pl.lit(False).alias("new_member")).select(U.OUT_COLS)  # fmt: skip
    bars = pl.concat([
        pl.DataFrame({"security_id": s, "date": days, "di": range(260), "dollar_volume": v,
                      "ret_suspect": False, "close_clean": 10.0}, schema_overrides={"di": pl.UInt32})
        for s, v in (("in", 2.0), ("out", 9.0), ("adr", 99.0), ("cheap", 1.0))
    ])  # fmt: skip
    real = U.select_members
    monkeypatch.setattr(U, "select_members", lambda r: real(r, size=1, buffer=2))
    x = N.form(prev, bars, days, days[-1], days[-1])
    got = {
        s: (m, r, why)
        for s, m, r, why in x.select("security_id", "member", "rank", "reason").iter_rows()
    }
    # "in" keeps its only seat within the buffer although "out" trades more; "cheap" is eligible now
    assert got == {"in": (True, 2, None), "out": (False, 1, None), "adr": (False, None, "adr"),
                   "cheap": (False, 3, None)}  # fmt: skip


def test_auctions_in_texas_replace_the_small_prints_of_other_exchanges(monkeypatch):
    days = [DAY - timedelta(days=i) for i in (2, 1)]
    opens = pl.DataFrame({"security_id": ["D", "D", "A"], "date": [*days, DAY], "price": [9.0, 9.1, 5.0],
                          "shares": [700.0, 6.0, 80.0]})  # fmt: skip
    bars = pl.DataFrame({"security_id": ["D", "D"], "ticker": ["DDS", "DDS"], "date": days})
    o = N.px.Opening
    held = {days[0]: o(math.nan, math.nan, None), days[1]: o(9.2, 616.0, None)}  # it moved in between
    monkeypatch.setattr(N.px, "opens", lambda names, day, venues: {"DDS": held[day]})
    x = N._texas(opens, bars, {"DDS": N.px.venue(None)}).sort("security_id", "date")
    assert x["shares"].to_list() == [80.0, 700.0, 616.0] and x["price"].to_list() == [5.0, 9.0, 9.2]
    assert N.px.venue("XNYS") == 10 and N.px.venue("OTCX") == 0
