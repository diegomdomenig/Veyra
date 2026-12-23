"""The round-3 engine (``veyra.research.intraday.r3``) on a small made-up market, checked
against prices worked out by hand or by a plain loop."""

import json
from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3
from veyra.research.intraday import r3_ref as R

IDS = ["AAA", "BBB", "CCC", "SPYX"]
D15 = [date(2015, 12, d) for d in (24, 28, 29, 30, 31)]  # the 24th closes early
D16 = [date(2016, 1, d) for d in (4, 5, 6, 7, 8)]
HS = 5e-4


def _year(tmp, year, dates, s0, rng, edit=None):
    n = len(IDS)
    shape = (len(dates), n, MP.NMIN)
    base = np.array([50.0, 20.0, 10.0, 200.0])[None, :, None]
    px = base * np.exp(np.cumsum(rng.normal(0, 5e-4, shape), axis=2))
    vol = rng.integers(1_000, 9_000, shape).astype(float)
    hole = rng.random(shape) < 0.15
    hole[:, 3] = hole[:, :, ::3] = False  # any three minutes hold a trade
    px[hole], vol[hole] = np.nan, 0
    early = np.array([d == date(2015, 12, 24) for d in dates])
    px[early, :, 210:], vol[early, :, 210:] = np.nan, 0
    m = {"px": px, "high": px * 1.0004, "low": px * 0.9996, "volume": vol}
    rows = []
    for i, d in enumerate(dates):
        for j, a in enumerate(IDS):
            rows.append({
                "security_id": a, "date": d, "s": s0 + i, "j": j, "member": j < 3,
                "etf": "SPY" if j == 3 else None, "close": float(base[0, j, 0] * (1 + 0.01 * i)),
                "open": float(base[0, j, 0] * (1 + 0.005 * i)), "open_ok": True, "open_t": 1,
                "open_vol": 50_000.0, "close_vol": 100_000.0, "split": 1.0, "div": 0.0,
                "sigma": 0.02, "adv": 50e6, "rank": [10, 700, 1500, -1][j], "borrow": 0.04,
                "cutoff": 750 if early[i] else 950, "sic2": 10, "early": bool(early[i]),
                "ssr_prev": False, "dlret": None,
            })  # fmt: skip
    df = pl.DataFrame(rows, schema_overrides={"s": pl.Int32, "j": pl.Int32, "dlret": pl.Float64})
    if edit:
        df = edit(df, m)
    d = tmp / "bars1" / str(year)
    d.mkdir(parents=True)
    for k, v in m.items():
        np.save(d / f"{k}.npy", v.astype(np.float32))
    meta = {"version": MP.VERSION, "dates": [str(x) for x in dates], "ids": IDS,
            "etf": {"SPY": 3}, "early": early.tolist()}  # fmt: skip
    (d / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
    (tmp / "r3" / "hs").mkdir(parents=True, exist_ok=True)
    np.save(tmp / "r3" / "hs" / f"{year}.npy", np.full((len(dates), 13, n), HS, np.float32))
    return df, {k: v.astype(np.float32).astype(float) for k, v in m.items()}


def _world(tmp, monkeypatch, edit15=None, edit16=None):
    for f in (r3.days, r3._hs, r3._minutes, r3.calendar, r3._first_s, r3.known_etfs):
        f.cache_clear()
    monkeypatch.setattr(MP, "ROOT", tmp / "bars1")
    monkeypatch.setattr(R, "ROOT", tmp / "r3")
    monkeypatch.setattr(r3, "RUNS", tmp / "r3" / "runs.parquet")
    monkeypatch.setattr(r3, "CUTS", tmp / "r3" / "cuts")
    rng = np.random.default_rng(0)
    a, m15 = _year(tmp, 2015, D15, 100, rng, edit15)
    b, m16 = _year(tmp, 2016, D16, 105, rng, edit16)
    x = pl.concat([a, b]).sort("security_id", "s")
    me = "security_id"
    x = x.with_columns(pl.col("close").shift(1).over(me).alias("pc")).with_columns(
        (pl.col("pc") / pl.col("split")).alias("ref"),
        ((pl.col("close") * pl.col("split") + pl.col("div")) / pl.col("pc")).fill_null(1.0)
        .cum_prod().over(me).alias("tr"),
    ).with_columns(pl.col("tr").shift(1).over(me).alias("trp"))  # fmt: skip
    (tmp / "r3" / "days").mkdir(parents=True, exist_ok=True)
    for y in (2015, 2016):
        x.filter(pl.col("date").dt.year() == y).write_parquet(R.days_path(y))
    return x, {2015: m15, 2016: m16}


@pytest.fixture
def world(tmp_path, monkeypatch):
    yield _world(tmp_path, monkeypatch)
    for f in (r3.days, r3._hs, r3._minutes, r3.calendar, r3._first_s):
        f.cache_clear()


def _tr(*rows, **cols):
    df = pl.DataFrame(rows, schema=["security_id", "session", "t", "side"], orient="row")
    return df.with_columns(*[pl.Series(k, v) for k, v in cols.items()])


def _vwap(m, i, j, a, w):
    v = m["volume"][i, j, a : a + w]
    return np.nansum(m["px"][i, j, a : a + w] * v) / v.sum()


def _day(x, sid, d):
    return x.filter((pl.col("security_id") == sid) & (pl.col("date") == d)).row(0, named=True)


def test_hold_prices_costs_and_hedge(world):
    x, m = world
    tr = _tr(("AAA", D15[1], 30, 1), ("BBB", D15[1], 30, -1), ("CCC", D15[2], 100, 1))
    r = r3.run(tr, r3.Spec(exit="hold", hold=30))
    t = r.trades
    assert t.height == 3 and not r.drops
    for q in t.iter_rows(named=True):
        j, i = IDS.index(q["security_id"]), D15.index(q["session"])
        want = _vwap(m[2015], i, j, q["t"] + 30, 3) / _vwap(m[2015], i, j, q["t"], 3) - 1
        h = _vwap(m[2015], i, 3, q["t"] + 30, 3) / _vwap(m[2015], i, 3, q["t"], 3) - 1
        assert q["ret"] == pytest.approx(want, abs=1e-9)
        assert q["gross"] == pytest.approx(q["side"] * (want - h), abs=1e-9)
        imp = 0.5 * 0.02 * np.sqrt(25_000 / 50e6)
        # AAA long and BBB short are one batch: no net hedge; CCC pays for its own
        hc = 0.0 if q["security_id"] != "CCC" else 2 * (HS + 0.2e-4)
        assert q["cost"] == pytest.approx(2 * (HS + 0.2e-4 + imp) + hc, rel=1e-5)
        assert q["cost_100k"] - q["cost"] == pytest.approx(2 * imp, rel=1e-5)


def test_window_without_volume(tmp_path, monkeypatch):
    def edit(df, m):
        m["px"][1, 0, 30:33], m["volume"][1, 0, 30:33] = np.nan, 0  # no entry
        m["px"][1, 1, 60:70], m["volume"][1, 1, 60:70] = np.nan, 0  # the exit rolls to 70
        m["px"][1, 1, 70], m["volume"][1, 1, 70] = 21.0, 500
        m["px"][1, 2, 60:], m["volume"][1, 2, 60:] = np.nan, 0  # no trade again: the close
        return df

    x, m = _world(tmp_path, monkeypatch, edit)
    tr = _tr(("AAA", D15[1], 30, 1), ("BBB", D15[1], 30, 1), ("CCC", D15[1], 30, 1))
    r = r3.run(tr, r3.Spec(exit="hold", hold=30, hedge=None))
    assert r.drops == {"no volume at entry": 1}
    b, c = r.trades.sort("security_id").iter_rows(named=True)
    assert b["px_x"] == pytest.approx(21.0) and b["x_kind"] == r3.VWAP
    assert c["px_x"] == _day(x, "CCC", D15[1])["close"] and c["x_kind"] == r3.CLOSE


def test_close_exit_and_cutoff(world):
    x, m = world
    # the cut-off is 15:50 (minute 380): an entry done before it can still send a closing order
    tr = _tr(("AAA", D15[1], 376, 1), ("BBB", D15[1], 377, 1), ("CCC", D15[1], 384, 1))
    r = r3.run(tr, r3.Spec(exit="close", hedge=None))
    a, b = r.trades.sort("security_id").iter_rows(named=True)
    assert a["px_x"] == _day(x, "AAA", D15[1])["close"]
    assert b["px_x"] == pytest.approx(_vwap(m[2015], 1, 1, 385, 5), rel=1e-6)
    assert r.drops == {"exit before the entry is done": 1}


def test_early_close_and_members(world):
    x, m = world
    tr = _tr(("AAA", D15[0], 30, 1), ("SPYX", D15[1], 30, 1), ("ZZZ", D15[1], 30, 1))
    r = r3.run(tr, r3.Spec(hedge=None))
    assert r.drops == {"early close": 1, "not a member": 1}
    assert r.trades["tier"].to_list() == ["ETF"] and D15[0] not in r.sessions.tolist()
    r = r3.run(tr, r3.Spec(hedge=None, early=True))
    q = r.trades.filter(pl.col("security_id") == "AAA").row(0, named=True)
    assert q["px_x"] == _day(x, "AAA", D15[0])["close"]


def test_overnight_total_return_over_a_split_and_the_year_end(tmp_path, monkeypatch):
    def edit(df, m):  # AAA splits 2 for 1 and pays 0.3 on 2016-01-04; the ETF pays 1
        first = pl.col("date") == D16[0]
        a, h = pl.col("security_id") == "AAA", pl.col("security_id") == "SPYX"
        return df.with_columns(
            pl.when(first & a).then(2.0).otherwise(pl.col("split")).alias("split"),
            pl.when(first & a).then(0.3).when(first & h).then(1.0).otherwise(0.0).alias("div"),
            pl.when(a).then(pl.col("open") / 2).otherwise(pl.col("open")).alias("open"),
            pl.when(a).then(pl.col("close") / 2).otherwise(pl.col("close")).alias("close"),
        )  # fmt: skip

    x, m = _world(tmp_path, monkeypatch, edit16=edit)
    tr = _tr(("AAA", D15[4], 100, -1))
    pe, he = _vwap(m[2015], 4, 0, 100, 3), _vwap(m[2015], 4, 3, 100, 3)
    r = r3.run(tr, r3.Spec(exit="open", days=1))
    q = r.trades.row(0, named=True)
    o, h = _day(x, "AAA", D16[0])["open"], _day(x, "SPYX", D16[0])["open"]
    assert q["ret"] == pytest.approx((2 * o + 0.3) / pe - 1, rel=1e-6)
    assert q["hedge_ret"] == pytest.approx((h + 1) / he - 1, rel=1e-6)
    assert q["cost_borrow"] == pytest.approx(0.04 * 4 / 365)  # Thursday to Monday
    # two sessions on, at a minute: the first night's split and dividend are compounded
    r = r3.run(tr, r3.Spec(exit="minute", at=60, days=2, hedge=None))
    c = _day(x, "AAA", D16[0])["close"]
    want = (2 * c + 0.3) / pe * _vwap(m[2016], 1, 0, 60, 3) / c - 1
    assert r.trades["ret"][0] == pytest.approx(want, rel=1e-6)


def test_name_that_stops_trading_is_kept(tmp_path, monkeypatch):
    def edit(df, m):  # BBB's last bar is the 29th; CCC misses the 30th
        gone = (pl.col("security_id") == "BBB") & (pl.col("date") > D15[2])
        miss = (pl.col("security_id") == "CCC") & (pl.col("date") == D15[3])
        last = (pl.col("security_id") == "BBB") & (pl.col("date") == D15[2])
        return df.with_columns(pl.when(last).then(-0.3).alias("dlret")).filter(~gone & ~miss)

    x, m = _world(tmp_path, monkeypatch, edit,
                  lambda df, m: df.filter(pl.col("security_id") != "BBB"))  # fmt: skip
    tr = _tr(("BBB", D15[2], 30, 1), ("CCC", D15[2], 30, 1))
    r = r3.run(tr, r3.Spec(exit="open", days=1))
    b, c = r.trades.sort("security_id").iter_rows(named=True)
    assert b["x_flag"] == "gone" and c["x_flag"] == "late"
    want = _day(x, "BBB", D15[2])["close"] / _vwap(m[2015], 2, 1, 30, 3) * 0.7 - 1
    assert b["ret"] == pytest.approx(want, rel=1e-6)
    want = _day(x, "CCC", D15[4])["close"] / _vwap(m[2015], 2, 2, 30, 3) - 1
    assert c["ret"] == pytest.approx(want, rel=1e-6)


def test_auctions_and_limit_on_open(world):
    x, m = world
    o = _day(x, "AAA", D15[1])["open"]
    r = r3.run(_tr(("AAA", D15[1], -5, 1), ("BBB", D15[1], -4, 1)),
               r3.Spec(entry="moo", exit="close", hedge=None))  # fmt: skip
    assert r.drops == {"too late for the auction": 1}
    assert r.trades["ret"][0] == pytest.approx(_day(x, "AAA", D15[1])["close"] / o - 1)
    assert r.trades["cost"][0] == pytest.approx(2 * 1.2e-4)
    tr = _tr(("AAA", D15[1], -5, 1), ("AAA", D15[2], -5, 1), limit=[o, 60.0])
    r = r3.run(tr, r3.Spec(entry="loo", hedge=None))  # at the limit: no fill
    assert r.drops == {"limit not filled": 1} and r.trades["session"].to_list() == [D15[2]]
    assert r.trades["frac"][0] == 1.0
    with pytest.raises(ValueError):
        r3.Spec(entry="moc")


def test_a_late_opening_auction(tmp_path, monkeypatch):
    def edit(df, m):  # AAA opens at 10:15 on the 28th
        q = (pl.col("security_id") == "AAA") & (pl.col("date") == D15[1])
        return df.with_columns(pl.when(q).then(45).otherwise(1).cast(pl.Int64).alias("open_t"))

    x, m = _world(tmp_path, monkeypatch, edit)
    d, M15 = D15[1], m[2015]
    tr = _tr(("AAA", d, -5, 1), ("BBB", d, -5, 1), limit=[1e3, 1e3])
    r = r3.run(tr, r3.Spec(entry="loo", exit="minute", at=60))
    a, b = r.trades.sort("security_id").iter_rows(named=True)
    # hedged from the minute after the auction printed: the fill is not known before
    for q, t in ((a, 45), (b, 1)):
        h = _vwap(M15, 1, 3, 60, 3) / _vwap(M15, 1, 3, t, 1) - 1
        assert q["hedge_ret"] == pytest.approx(h, rel=1e-6)
    # a planned exit before the auction becomes one right after it
    r = r3.run(tr, r3.Spec(entry="moo", exit="minute", at=30, hedge=None))
    a, b = r.trades.sort("security_id").iter_rows(named=True)
    assert (a["x_t"], b["x_t"]) == (45, 30)


def test_limit_on_close_is_hedged_from_the_next_open(world):
    x, m = world
    tr = _tr(("AAA", D15[1], 370, 1), limit=[1e3])
    r = r3.run(tr, r3.Spec(entry="loc", exit="open", days=1, loc_hedge="open"))
    q = r.trades.row(0, named=True)
    assert q["hedge_ret"] == 0 and q["cost_hedge"] == 0 and q["gross"] == q["gross_u"]
    r = r3.run(tr, r3.Spec(entry="loc", exit="close", days=1, loc_hedge="open"))
    h = _day(x, "SPYX", D15[2])
    assert r.trades["hedge_ret"][0] == pytest.approx(h["close"] / h["open"] - 1)


def test_limit_on_close_is_hedged_at_the_close(world):
    x, m = world
    tr = _tr(("AAA", D15[1], 370, 1), limit=[1e3])
    a, b = _day(x, "SPYX", D15[1]), _day(x, "SPYX", D15[2])
    for leave in ("open", "close"):
        loc = r3.run(tr, r3.Spec(entry="loc", exit=leave, days=1)).trades.row(0, named=True)
        assert loc["hedge_ret"] == pytest.approx(b[leave] / a["close"] - 1)
        moc = r3.run(tr.drop("limit"), r3.Spec(entry="moc", exit=leave, days=1))
        moc = moc.trades.row(0, named=True)
        assert loc["hedge_ret"] == pytest.approx(moc["hedge_ret"])
        assert loc["cost_hedge"] > moc["cost_hedge"]  # it pays a spread, the auction does not
    with pytest.raises(ValueError, match="loc_hedge"):
        r3.Spec(entry="loc", exit="open", days=1, loc_hedge="never")


def test_a_limit_on_close_at_the_year_end_is_hedged_on_next_years_grid(world):
    x, _ = world
    p = R.ROOT / "hs" / "2015.npy"
    np.save(p, np.load(p)[:, :, :3])  # the year's spreads end before the ETF's 2016 column
    r3._hs.cache_clear()
    r = r3.run(
        _tr(("AAA", D15[-1], 370, 1), limit=[1e3]),
        r3.Spec(entry="loc", exit="close", days=1, loc_hedge="open"),
    )
    h = _day(x, "SPYX", D16[0])
    assert r.trades["hedge_ret"][0] == pytest.approx(h["close"] / h["open"] - 1)


def test_an_unknown_hedge_is_refused(world):
    with pytest.raises(ValueError, match="unknown hedge"):
        r3.run(_tr(("AAA", D15[1], 30, 1), hedge=["XLKK"]))


def test_a_timed_exit_after_the_cutoff_is_not_an_auction(world):
    x, m = world
    r = r3.run(_tr(("AAA", D15[1], 382, 1)), r3.Spec(exit="hold", hold=30, hedge=None, width=1))
    q = r.trades.row(0, named=True)
    assert q["x_kind"] == r3.VWAP and q["px_x"] == pytest.approx(_vwap(m[2015], 1, 0, 385, 5))


def test_resting_limit_fills_only_when_traded_through(tmp_path, monkeypatch):
    def edit(df, m):
        for k in ("px", "low", "high"):
            m[k][1, 0, :] = 50.0
        m["volume"][1, 0, :] = 100
        m["low"][1, 0, 30] = 40.0  # the posting minute never fills
        m["low"][1, 0, 45] = 49.0  # touches the limit only
        m["low"][1, 0, 50] = 48.9
        return df

    x, m = _world(tmp_path, monkeypatch, edit)
    s = r3.Spec(entry="limit", exit="minute", at=300)
    r = r3.run(_tr(("AAA", D15[1], 30, 1), limit=[49.0]), s)
    q = r.trades.row(0, named=True)
    assert q["px_e"] == 49.0 and q["e_t"] == 50
    assert q["frac"] == pytest.approx(0.1 * 100 * 49 / 25_000)
    he = _vwap(m[2015], 1, 3, 51, 1)
    assert q["hedge_ret"] == pytest.approx(_vwap(m[2015], 1, 3, 300, 3) / he - 1, rel=1e-6)
    r = r3.run(_tr(("AAA", D15[1], 30, 1), limit=[49.0], expire=[49]), s)
    assert r.drops == {"limit not filled": 1}
    # single precision may store a touch a hair below it: still a touch
    lim = next(p for p in np.arange(4801, 4899) / 100 if float(np.float32(p)) < p)
    m2 = r3._minutes(2015)
    low = np.array(m2.low)
    low[1, 0, 45:51] = np.float32(lim)
    m2.data["low"] = low
    r = r3.run(_tr(("AAA", D15[1], 41, 1), limit=[lim]), s)
    assert r.drops == {"limit not filled": 1}


def test_an_order_already_passed_fills_at_the_market(tmp_path, monkeypatch):
    def edit(df, m):
        for j in (0, 1):
            for k in ("px", "low", "high"):
                m[k][1, j, :30] = 50.0
                m[k][1, j, 30:] = 47.0  # falls in the minute before the order is live
            m["volume"][1, j, :] = 5_000
        for k in ("px", "low", "high"):
            m[k][1, 2, :] = 50.0
            m[k][1, 2, 31] = 47.0  # falls while the order rests
        m["volume"][1, 2, :] = 5_000
        return df

    _world(tmp_path, monkeypatch, edit)
    s = r3.Spec(entry="limit", exit="minute", at=300, hedge=None)
    ids = (("AAA", D15[1], 30, 1), ("BBB", D15[1], 30, -1), ("CCC", D15[1], 30, 1))
    t = r3.run(_tr(*ids, limit=[49.0, 48.0, 49.0]), s).trades.sort("security_id")
    assert t["security_id"].to_list() == ["AAA", "CCC"]  # the sell above the market keeps resting
    assert t["px_e"].to_list() == pytest.approx([47.0, 49.0])
    assert t["cost"][0] > t["cost"][1]  # pays the spread, the resting one does not
    # a profit target behind the price at the entry: out at the market, not at the target
    tr = _tr(("AAA", D15[1], 40, 1), ("BBB", D15[1], 40, -1), target=[45.0, 46.0])
    t = r3.run(tr, r3.Spec(exit="close", hedge=None)).trades.sort("security_id")
    assert t["px_x"][0] == pytest.approx(47.0) and t["x_kind"][0] == r3.VWAP
    assert t["x_why"].to_list() == [2, 0]


def test_stop_and_target(tmp_path, monkeypatch):
    def edit(df, m):
        for j in (0, 1, 2):
            for k in ("px", "low", "high"):
                m[k][1, j, :] = 50.0
            m["volume"][1, j, :] = 5_000
        m["low"][1, 0, 80], m["px"][1, 0, 81] = 49.4, 49.2  # stop, filled a minute later
        m["high"][1, 1, 90] = 50.6  # target
        m["low"][1, 2, 70], m["high"][1, 2, 70], m["px"][1, 2, 71] = 49.0, 51.0, 49.3  # both
        return df

    x, m = _world(tmp_path, monkeypatch, edit)
    tr = _tr(("AAA", D15[1], 30, 1), ("BBB", D15[1], 30, 1), ("CCC", D15[1], 30, 1))
    r = r3.run(tr, r3.Spec(exit="close", stop_bps=100, target_bps=100, hedge=None))
    a, b, c = r.trades.sort("security_id").iter_rows(named=True)
    assert a["px_x"] == pytest.approx(49.2, rel=1e-6) and a["x_why"] == 1 and a["x_t"] == 81
    assert b["px_x"] == pytest.approx(50.5) and b["x_why"] == 2
    assert c["px_x"] == pytest.approx(49.3, rel=1e-6) and c["x_why"] == 1


def test_rule_201(tmp_path, monkeypatch):
    def edit(df, m):
        m["low"][2, 0, 60] = 1.0  # AAA is down more than 10% at minute 60 on the 29th
        hit = (pl.col("security_id") == "BBB") & (pl.col("date") == D15[2])
        hit |= (pl.col("security_id") == "AAA") & (pl.col("date") == D15[3])
        return df.with_columns(pl.when(hit).then(True).otherwise(False).alias("ssr_prev"))

    _world(tmp_path, monkeypatch, edit)
    tr = _tr(("AAA", D15[2], 60, -1), ("AAA", D15[2], 61, -1), ("AAA", D15[2], 62, 1),
             ("BBB", D15[2], 30, -1))  # fmt: skip
    r = r3.run(tr, r3.Spec(hedge=None))
    assert r.drops == {"Rule 201": 2} and r.trades["t"].to_list() == [60, 62]


def test_window_and_holdout_are_guarded(world):
    tr = _tr(("AAA", D15[1], 30, 1))
    for w in ("is", "ho"):
        with pytest.raises(ValueError):
            r3.run(tr, window=w)
    with pytest.raises((PermissionError, ValueError, RuntimeError)):
        r3.run(tr, window="cf")
    with pytest.raises(PermissionError):
        r3.days(2024)


def test_an_exit_after_the_window_is_dropped(world, monkeypatch):
    from veyra.research import ph

    monkeypatch.setattr(ph, "window", lambda w: (D15[0], D15[4]))
    r = r3.run(_tr(("AAA", D15[4], 30, 1), ("AAA", D15[3], 30, 1)), r3.Spec(exit="open", days=1))
    assert r.drops == {"exit after the window": 1} and r.trades.height == 1


def test_cluster_t_stat_and_sharpe():
    rng = np.random.default_rng(1)
    s = np.sort(rng.integers(0, 40, 300))
    v = rng.normal(0.001, 0.01, 300) + 0.01 * rng.normal(size=40)[s]
    c = r3.cut_stats(v, v - 1e-3, np.ones(300), s, 40, 0)
    meat = sum((v[s == k] - v.mean()).sum() ** 2 for k in range(40))
    g = len(set(s.tolist()))
    assert c["t"] == pytest.approx(v.mean() / (np.sqrt(meat) / 300 * np.sqrt(g / (g - 1))))
    d = np.array([v[s == k].sum() for k in range(40)])
    assert c["sharpe"] == pytest.approx(d.mean() / d.std() * np.sqrt(252))


def test_ledger_counts_tries_and_cf_is_checked_once(world):
    r = r3.run(_tr(("AAA", D15[1], 30, 1)), name="x")
    r3.log_result(r, "F0", "T1", "base")
    r3.log_result(r, "F0", "T1", "base")
    r3.log_result(r, "F0", "T1", "other")
    led = pl.read_parquet(r3.RUNS)
    assert dict(led.select("variant", "tries").iter_rows()) == {"base": 2, "other": 1}
    r.window = "cf"
    r3.log_result(r, "F0", "T1", "base")
    with pytest.raises(PermissionError):
        r3.log_result(r, "F0", "T1", "other")
    assert set(r.cuts["cut"]) >= {"all", "year", "tier", "side"}


def test_the_confirmation_plan_names_variants_that_were_explored():
    from veyra.research.intraday import r3_confirm as C

    got = [(t, C.variant(m, t, n).name) for m, t, n in C.PLAN]
    assert len(got) == len(set(got)) == 13


def test_a_second_variant_on_the_check_years_needs_the_plan(tmp_path, monkeypatch):
    monkeypatch.setattr(r3, "RUNS", tmp_path / "runs.parquet")
    monkeypatch.setattr(r3, "CUTS", tmp_path / "cuts")
    cuts = pl.DataFrame({"value": ["hedged"], "cut": ["all"], "key": ["all"], "n": [1]})
    res = r3.Result("x", r3.Spec(), "cf", pl.DataFrame(), {}, np.array([]), cuts)
    r3.log_result(res, "F1", "A1", "one")
    with pytest.raises(PermissionError):
        r3.log_result(res, "F1", "A1", "two")
    both = frozenset({("A1", "one"), ("A1", "two")})
    r3.log_result(res, "F1", "A1", "two", planned=both)
    with pytest.raises(PermissionError):
        r3.log_result(res, "F1", "A1", "three", planned=both)
