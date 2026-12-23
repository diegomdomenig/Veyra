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
    closes = pl.DataFrame({"security_id": "b", "date": days, "close_shares": [float(k) for k in range(100)]})
    info = pl.DataFrame({"security_id": ["a", "b", "spy"], "listed": [True, True, False]})
    sectors = pl.DataFrame({"security_id": ["a"], "date": [days[0]], "sic": ["7372"], "sector": ["XLK"]})
    x = N.compute(bars, ahead, opens, closes, info, sectors, {"SPY": "spy"}, days)
    a, b, spy = (
        x.row(by_predicate=pl.col("security_id") == s, named=True) for s in ("a", "b", "spy")
    )
    last = bars.filter(pl.col("security_id") == "a")["close_clean"][-1]
    assert a["ref"] == pytest.approx(last / 2) and a["dps"] == 0.1  # in the new shares
    assert a["beta"] == pytest.approx(2.0) and b["beta"] == pytest.approx(0.5)
    assert a["sigma"] == pytest.approx(np.std(2 * market[-63:], ddof=1))
    assert a["open_vol20"] == 89.5 and b["open_vol20"] is None  # the last 20 sessions
    assert b["close_vol20"] == 89.5 and a["close_vol20"] is None and (a["sic"], b["sic"]) == ("7372", "")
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


def test_auctions_in_texas_replace_the_small_prints_of_other_exchanges():
    days = [DAY - timedelta(days=i) for i in (2, 1)]
    opens = pl.DataFrame({"security_id": ["D", "D", "A"], "date": [*days, DAY], "price": [9.0, 9.1, 5.0],
                          "shares": [700.0, 6.0, 80.0]})  # fmt: skip
    new = pl.DataFrame({"security_id": ["D"], "date": [days[1]], "price": [9.2], "shares": [616.0]})
    x = N._instead(opens, new).sort("security_id", "date")
    assert x["shares"].to_list() == [80.0, 700.0, 616.0] and x["price"].to_list() == [5.0, 9.0, 9.2]
    assert N.px.venue("XNYS") == 10 and N.px.venue("OTCX") == 0


def test_a_ticker_goes_to_one_security_the_one_with_the_best_proof():
    """After a takeover the dead company can pass by its name while the buyer has its ticker."""
    names = pl.DataFrame(
        [("dead", "PSN", "Parsons Corp", "F1", "1"), ("buyer", "OLD", "Another Co", "F2", "2"),
         ("one", "X", "Same Name Inc", "F3", "3"), ("two", "X", "Same Name Inc", "F4", "4")],
        schema=["security_id", "ticker", "name", "figi", "cik"], orient="row")  # fmt: skip
    active = pl.DataFrame([("PSN", "Parsons Corp", "F2", "2"), ("X", "Same Name Inc", "F8", "8")],
                          schema=["ticker", "name", "composite_figi", "cik"], orient="row")  # fmt: skip
    got = dict(N.current_tickers(names, active).select("security_id", "now").iter_rows())
    assert got == {"dead": None, "buyer": "PSN", "one": None, "two": None}


def table(**over):
    """What ``_check`` gets: three members and the ETFs, all well."""
    funds = [*N.FUNDS]
    x = {"ticker": ["A", "B", "C", *funds], "listed": [True] * 3 + [False] * len(funds)}
    n = len(x["ticker"])
    x |= {"symbol": list(x["ticker"]), "was": list(x["ticker"]), "member": list(x["listed"]), "last_bar": [DAY] * n,
          "sector": ["XLK", "XLK", None] + [None] * len(funds), "fund": ["XLK", "XBI", "SPY"] + [""] * len(funds),
          "ref": [50.0] * n, "split": [1.0] * n, "n_splits": [0] * n, "dps": [0.0] * n, "cik": ["1"] * n,
          **{c: [1.0] * n for c in ("beta", "beta_sec", "sigma", "sig_on", "adv", "open_vol20", "close_vol20", "mcap")}}  # fmt: skip
    for k, v in over.items():
        x[k][: len(v)] = v
    d = pl.DataFrame(x)
    return d.with_columns(N._why_not(DAY, ["C"] if over.get("spun") else []).alias("why")).with_columns(
        (pl.col("member") & pl.col("why").is_null()).alias("member"))  # fmt: skip


def test_a_table_with_a_stock_in_it_twice_is_refused():
    with pytest.raises(N.NotReady, match="two securities"):
        N._check(table(ticker=["A", "A", "C"], symbol=["A", "A", "C"]), {}, [DAY])


def test_an_etf_that_nobody_needs_may_be_missing():
    notes = {}
    N._check(table().filter(pl.col("ticker") != "XOP"), notes, [DAY])
    assert notes["etfs_missing"] == ["XOP"]
    for needed in ("XLK", "XBI", "SPY"):  # a sector's, a drug maker's, everybody's
        with pytest.raises(N.NotReady, match=needed):
            N._check(table().filter(pl.col("ticker") != needed), {}, [DAY])


def test_half_a_list_of_tradable_stocks_makes_no_table():
    with pytest.raises(N.NotReady, match="can be traded"):
        N._check(table(split=[1.061, 1.061]), {}, [DAY])


def test_a_day_with_an_unclear_split_is_not_traded(monkeypatch):
    monkeypatch.setattr(N, "LEAST_BARS", 0.1)
    ratios = [2.0, 1 / 20, 1.5, 1.0, 1.061, 1.05, 0.3713]
    x = pl.DataFrame({"split": ratios}).select(N._nice(pl.col("split")))["split"].to_list()
    assert x == [True, True, True, True, False, False, False]
    notes = {}
    t = table(split=[2.0, 1.061, 1.0], n_splits=[1, 1, 2])
    N._check(t, notes, [DAY])
    assert t["why"].to_list()[:3] == [None, "unclear split today", "two split records today"]
    assert notes["unclear_splits_today"] == ["B", "C"] and set(notes["unusable"]) == {"B", "C"}


def test_a_spinoff_is_not_traded_on_its_day(monkeypatch):
    def get(url, params, **k):
        rows = [{"source_symbol": "HON", "new_symbol": "SOLS", "ex_date": str(DAY)},
                {"source_symbol": "X", "new_symbol": "Y", "ex_date": str(DAY + timedelta(days=1))}]  # fmt: skip
        first = "page_token" not in params
        return N.httpx.Response(200, request=N.httpx.Request("GET", url), json={
            "corporate_actions": {"spin_offs": rows if first else []}, "next_page_token": "p" if first else None})  # fmt: skip

    monkeypatch.setattr(N, "secret", lambda name: "x")
    monkeypatch.setattr(N.httpx, "get", get)
    notes = {}
    assert N._spinoffs(DAY, notes) == {"HON": "SOLS"} and notes == {"spinoffs_today": {"HON": "SOLS"}}
    x = pl.DataFrame({"ticker": ["HON", "A"], "symbol": ["HON", "A"], "last_bar": DAY, "ref": 1.0, "split": 1.0, "n_splits": 0})
    assert x.select(N._why_not(DAY, ["HON"]))["literal"].to_list() == ["a spinoff today", None]


def test_a_list_of_spinoffs_that_does_not_come_is_noted(monkeypatch):
    def get(*a, **k):
        raise N.httpx.ConnectError("down")

    monkeypatch.setattr(N, "secret", lambda name: "x")
    monkeypatch.setattr(N.httpx, "get", get)
    notes = {}
    assert N._spinoffs(DAY, notes) == {} and "not available" in notes["spinoff_list"]


def test_funds():
    """Drug makers go with XBI and oil producers with XOP, at their slope of 60 sessions; the others with their sector."""
    rng = np.random.default_rng(2)
    days = [DAY - timedelta(days=k) for k in range(80, 0, -1)]
    f = {"XBI": rng.normal(0, 0.02, 80), "XOP": rng.normal(0, 0.02, 80)}
    r = {"drug": 1.5 * f["XBI"], "oil": 9 * f["XOP"], "new": f["XBI"], "bank": f["XOP"], **{k.lower(): v for k, v in f.items()}}
    bars = pl.concat([pl.DataFrame({"security_id": k, "date": days, "ret": v}) for k, v in r.items()])
    bars = bars.filter((pl.col("security_id") != "new") | (pl.col("date") >= days[-20]))
    x = pl.DataFrame({"security_id": ["drug", "oil", "new", "bank", "none", "xbi"], "listed": [True] * 5 + [False],
                      "sic": ["2834", "1311", "2836", "6021", "", ""], "sector": ["XLV", "XLE", "XLV", "XLF", None, None],
                      "beta_sec": [1.0, 1.0, 1.0, 0.7, None, None]})  # fmt: skip
    y = N.own_funds(x, bars, {"XBI": "xbi", "XOP": "xop"}, days)
    assert y["fund"].to_list() == ["XBI", "XOP", "XBI", "XLF", "SPY", ""]
    assert y["beta_fund"].to_list() == pytest.approx([1.5, 3.0, 1.0, 0.7, 1.0, None])


def test_a_closing_auction(monkeypatch):
    c, o = min(N.CLOSING_PRINT), min(N.OFFICIAL_CLOSE)
    rows = [{"exchange": 10, "size": 5, "conditions": [], "sip_timestamp": 1},
            {"exchange": 10, "size": 400, "conditions": [o], "sip_timestamp": 2},
            {"exchange": 12, "size": 900, "conditions": [c], "sip_timestamp": 3}]  # fmt: skip
    monkeypatch.setattr(N.px, "get", lambda path, params: {"results": rows})
    assert N._closing("A", DAY, 10, False) == 400  # no print of its own exchange, but its official close
    rows.append({"exchange": 10, "size": 1200, "conditions": [c], "sip_timestamp": 4})
    assert N._closing("A", DAY, 10, False) == 1200
    assert math.isnan(N._closing("A", DAY, 11, False))


def test_this_mornings_file_and_last_evenings(tmp_path, monkeypatch):
    monkeypatch.setattr(N, "NORMS", tmp_path)
    x = pl.DataFrame([row("A")], infer_schema_length=None)
    assert N.built(DAY) is None and not N.fresh(DAY)
    for at, fresh in (("2021-06-15T00:45:00+00:00", False), ("2021-06-15T11:08:00+00:00", True)):
        N._write(x, N.norms_path(DAY), {"session": str(DAY), "built_at": at})
        assert N.fresh(DAY) is fresh and N.load(DAY)
    # a file from before the fields were added is read as well
    n = N.load(DAY)["A"]
    assert math.isnan(n.close_vol20) and n.fund == "" and n.cap_rank == N.NO_RANK
    assert N.built(DAY + timedelta(days=1)) is None


@pytest.mark.parametrize("error, code", [(N.NotReady("half"), 6), (N.httpx.ConnectError("down"), 6), (ConnectionError("x"), 6), (N.Closed("x"), 5)])
def test_how_the_build_ends(monkeypatch, error, code):
    def build(session):
        raise error

    monkeypatch.setattr(N, "build", build)
    monkeypatch.setattr(sys, "argv", ["norms", "--session", "2030-01-02"])
    with pytest.raises(SystemExit) as e:
        N.main()
    assert e.value.code == code
