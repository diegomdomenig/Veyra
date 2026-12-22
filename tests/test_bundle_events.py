"""Event backtester additions: explicit scatter dedup, per-trade exits, day-weighted means,
minute-event auction exits, a panel-free spread table."""

from datetime import UTC, date, datetime

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import minute_events as ME
from veyra.research.panel import Panel


def _bars(D=4, N=3):
    """Synthetic year: columns 0, 1 are stocks (panel cols 0, 1), column 2 is SPY."""
    shape = (D, B.NB, N)
    px = np.full(shape, 100.0, np.float32)
    data = {
        "open": px.copy(), "high": px.copy(), "low": px.copy(), "close": px.copy(),
        "vwap": px.copy(), "volume": np.full(shape, 1e6, np.float32),
        "trades": np.full(shape, 10, np.float32),
        "ar_num": np.zeros((D, B.NH, N), np.float32), "ar_n": np.zeros((D, B.NH, N), np.float32),
    }  # fmt: skip
    d0 = np.datetime64("2015-03-02", "D")
    dates = d0 + np.arange(D).astype("timedelta64[D]")
    return B.Bars(year=2015, dates=dates, ids=["A", "Bx", "SPY"], col=np.array([0, 1, -1]),
                  etf={"SPY": 2}, early=np.zeros(D, bool), data=data)  # fmt: skip


def _panel(b):
    T, N = b.D, 2
    z = np.zeros((T, N))
    m = np.ones((T, N), bool)
    m[:, 1] = False  # Bx is never a member
    return Panel(
        dates=b.dates, ids=["A", "Bx"], ret=z.copy(), logp=z.copy(), dv=z + 1e9,
        suspect=np.zeros((T, N), bool), member=m, primary=m.copy(),
        sic2=np.full((T, N), 10, np.int16), cik=[None] * N, formation=np.zeros(T, bool),
        close=np.full((T, N), 103.0, np.float32), r_on=np.full((T, N), 0.01),
    )  # fmt: skip


HS = 0.0002
CM = C.CostModel(impact_coef=0.0, fee_bps=0.0, auction_bps=1.0, spread_model="bar")


def _risk(b):
    return np.zeros((b.D, 2)), np.full((b.D, 2), 1e9)


# --------------------------------------------------------------------------- first_per_cell


def test_first_per_cell_picks_one_row_per_cell_by_rule():
    r = np.array([0, 1, 0, 0, 2])
    c = np.array([1, 1, 1, 1, 0])
    assert E.first_per_cell((r, c), (3, 2)).tolist() == [0, 1, 4]  # first in row order
    last = E.first_per_cell((r, c), (3, 2), order=np.arange(5)[::-1])
    assert last.tolist() == [1, 3, 4]  # last in row order
    score = np.array([0.1, 0.5, -0.9, 0.3, 0.2])
    big = E.first_per_cell((r, c), (3, 2), order=np.lexsort((np.arange(5), -np.abs(score))))
    assert big.tolist() == [1, 2, 4]  # largest |score|
    assert E.first_per_cell((np.array([], int), np.array([], int)), (3, 2)).size == 0


def test_signal_builders_deduplicate_cells():
    from veyra.research.intraday.alphas import r2_flows as RF

    b = _bars()
    t = pl.DataFrame({"session": [date(2015, 3, 3)] * 3, "security_id": ["A", "A", "Bx"],
                      "side": [1, -1, -1]})  # fmt: skip
    sig = RF.bucket_signal(t, 71)(b, None)
    assert sig[1, 71, 0] == 1 and sig[1, 71, 1] == -1 and np.count_nonzero(sig) == 2


# --------------------------------------------------------------------------- events


def test_simulate_per_trade_exit_and_liquidity_columns():
    b = _bars()
    b.data["vwap"][1, 11, 0] = 100.0
    b.data["vwap"][1, 14, 0] = 102.0
    b.data["vwap"][1, 11, 2] = 200.0
    b.data["vwap"][1, 14, 2] = 202.0
    p = _panel(b)
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[1, 10, 0] = 1
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    lo, hi = b.dates[0], b.dates[-1]
    want, _ = E.simulate(b, p, sig, E.Spec(exit=3, hedge="SPY", cost=CM), hs, _risk(b), lo, hi)
    ex = np.full(sig.shape, -1, np.int16)
    ex[1, 10, 0] = 14  # exit during bucket 14 = entry 11 + 3
    got, _ = E.simulate(b, p, sig, E.Spec(exit="close", hedge="SPY", cost=CM), hs, _risk(b),
                        lo, hi, exit_bucket=ex)  # fmt: skip
    for col in ("ret", "hedge_ret", "gross", "cost"):
        assert got[col][0] == pytest.approx(want[col][0])
    assert got["exit_bucket"][0] == 14
    # -1 keeps the spec's exit (the official close)
    ex[1, 10, 0] = -1
    cl, _ = E.simulate(b, p, sig, E.Spec(exit="close", hedge=None, cost=CM), hs, _risk(b), lo, hi,
                       exit_bucket=ex)  # fmt: skip
    assert cl["ret"][0] == pytest.approx(0.03) and cl["exit_bucket"][0] == -1
    # past the session's end -> the official close, priced as an auction
    ex[1, 10, 0] = B.NB
    pe, _ = E.simulate(b, p, sig, E.Spec(exit="close", hedge=None, cost=CM), hs, _risk(b), lo, hi,
                       exit_bucket=ex)  # fmt: skip
    assert pe["ret"][0] == pytest.approx(0.03) and pe["cost"][0] == pytest.approx(HS + 1e-4)
    ex[1, 10, 0] = 5  # before the entry bucket
    with pytest.raises(ValueError):
        E.simulate(b, p, sig, E.Spec(exit="close", cost=CM), hs, _risk(b), lo, hi, exit_bucket=ex)
    # liquidity columns
    assert want["dv_rank"][0] == 0 and want["dv_entry"][0] == pytest.approx(1e6 * 100.0)


def test_next_session_after_the_window_is_never_read():
    b = _bars()
    p = _panel(b)
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[1, 10, 0] = 1
    sig[2, 10, 0] = 1
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    spec = E.Spec(exit="next_open", hedge=None, cost=CM)
    df, _ = E.simulate(b, p, sig, spec, hs, _risk(b), b.dates[0], b.dates[2])
    assert df["session"].to_list() == [date(2015, 3, 3)]  # 03-04's next session is outside


def test_unknown_overnight_return_counts_as_dropped():
    b = _bars()
    p = _panel(b)
    p.r_on[2, 0] = np.nan
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[0, 10, 0] = sig[1, 10, 0] = 1  # the second one's next open has no return
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    spec = E.Spec(exit="next_open", hedge=None, cost=CM)
    df, dropped = E.simulate(b, p, sig, spec, hs, _risk(b), b.dates[0], b.dates[-1])
    assert df["session"].to_list() == [date(2015, 3, 2)] and dropped == 1


def test_hedge_exits_at_the_stock_price_type():
    b = _bars()
    b.data["open"][1, 11, 2] = 200.0  # SPY's first trade in the entry bucket
    b.data["open"][1, 14, 2] = 210.0
    b.data["vwap"][1, 14, 2] = 202.0
    p = _panel(b)
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[1, 10, 0] = 1
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    spec = E.Spec(exit=3, entry="open", hedge="SPY", cost=CM)
    df, _ = E.simulate(b, p, sig, spec, hs, _risk(b), b.dates[0], b.dates[-1])
    assert df["hedge_ret"][0] == pytest.approx(0.01)  # out at the VWAP, like the stock


def _actions(monkeypatch):
    """SPY pays 0.50 on 2015-03-04 and splits 2-for-1 on 03-05."""
    from veyra.clean import prices

    days = [date(2015, 3, d) for d in (2, 3, 4, 5)]
    t = pl.DataFrame({"security_id": ["SPY"] * 4, "date": days,
                      "split_factor": [None, 1.0, 1.0, 2.0],
                      "dividend": [None, 0.0, 0.5, 0.0]})  # fmt: skip
    monkeypatch.setattr(prices, "scan_research", lambda: t.lazy())


def test_overnight_hedge_total_return(monkeypatch):
    _actions(monkeypatch)
    b = _bars()
    b.data["open"][3, 0, 2] = 50.0  # after the split
    p = _panel(b)
    split, div = E.etf_actions(b, "SPY", b.dates[-1])
    assert split.tolist() == [1, 1, 2, 1] and div.tolist() == [0, 0.5, 0, 0]
    assert E.etf_actions(b, "SPY", b.dates[2])[0].tolist() == [1, 1, 1, 1]  # not past the end
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[:3, 10, 0] = 1
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    args = (hs, _risk(b), b.dates[0], b.dates[-1])
    raw, _ = E.simulate(b, p, sig, E.Spec(exit="next_open", cost=CM), *args)
    assert raw["hedge_ret"].to_list() == pytest.approx([0.0, 0.0, -0.5])
    spec = E.Spec(exit="next_open", cost=CM, hedge_total_return=True)
    tot, _ = E.simulate(b, p, sig, spec, *args)
    assert tot["hedge_ret"].to_list() == pytest.approx([0.0, 0.005, 0.0])
    assert "total return" in spec.describe() and "total return" not in E.Spec().describe()


def test_run_many_equals_separate_runs(monkeypatch):
    b = _bars(D=30)
    b.data["ar_n"][:] = 10
    b.data["ar_num"][:] = 10 * (0.0004**2)
    b.data["vwap"][:, 20:, 0] = 101.0
    p = _panel(b)
    monkeypatch.setattr(E, "_window_years", lambda w: (b.dates[0], b.dates[-1], [2015]))
    monkeypatch.setattr(B, "load_year", lambda y: b)
    monkeypatch.setattr(B, "years_built", lambda: [2015])
    calls = []

    def rule(k):
        def fn(b, p):
            calls.append(k)
            sig = np.zeros((b.D, B.NB, b.N), np.int8)
            sig[:, k, 0] = 1
            return sig

        return fn

    f, g = rule(10), rule(30)
    cm2 = C.CostModel(spread_model="quote2")
    variants = [("a", f, E.Spec(exit=12, cost=cm2)), ("b", f, E.Spec(exit="next_open")),
                ("c", g, E.Spec(exit=3, cost=CM))]  # fmt: skip
    many = E.run_many(variants, p=p)
    assert calls == [10, 30]  # one call a year for consecutive specs of the same rule
    for r, (name, fn, spec) in zip(many, variants, strict=True):
        one = E.run(fn, spec, name=name, p=p)
        assert r.trades.equals(one.trades) and repr(r.summary) == repr(one.summary)
        assert r.summary["n_trades"] > 0


def test_exploration_window_needs_no_permission():
    E.open_window("is")
    E.open_window("ex")
    with pytest.raises(PermissionError):
        E.open_window("cf")
    E.open_window("cf", True)
    with pytest.raises(ValueError):
        E.open_window("nope")


def test_summarise_day_weighted_mean_and_sign_flip():
    days = np.array(["2015-03-02", "2015-03-03", "2015-03-04"], dtype="datetime64[D]")
    g = [0.0002] * 9 + [-0.001]  # 9 trades at +2 bp on day 1, one at -10 bp on day 2
    tr = pl.DataFrame({"session": [days[0]] * 9 + [days[1]], "gross": g, "cost": [0.0] * 10,
                       "net": g, "capped": [False] * 10})  # fmt: skip
    r = E.summarise("x", E.Spec(), tr, days, 0)
    s = r.summary
    assert s["gross_bps"] == pytest.approx(0.8) and s["gross_bps_day"] == pytest.approx(-4.0)
    assert s["net_bps_day"] == pytest.approx(-4.0) and s["sign_flip"] is True
    assert "disagree" in repr(r)
    assert r.by_year["gross_bps_day"][0] == pytest.approx(-4.0)
    same = E.summarise("y", E.Spec(), tr.with_columns(pl.col("gross").abs()), days, 0)
    assert same.summary["sign_flip"] is False


def test_summarise_empty_trade_log():
    days = np.array(["2015-03-02", "2015-03-03"], dtype="datetime64[D]")
    r = E.summarise("none", E.Spec(), pl.DataFrame(), days, 7)
    assert r.summary["n_trades"] == 0 and r.summary["dropped"] == 7
    assert r.summary["sign_flip"] is False and r.daily.height == 2


def test_spread_table_takes_the_rank_without_the_panel():
    b = _bars(D=30)
    b.data["ar_n"][:] = 10
    b.data["ar_num"][:] = 10 * (0.0004**2)
    p = _panel(b)
    rank = C.liquidity_rank(b, p)
    _, adv = C.daily_risk(p)
    assert np.array_equal(rank, C.rank_of(b.daily(p, p.member, False), b.daily(p, adv)))
    want = C.spread_table(b, None, p, "quote")
    got = C.spread_table(b, None, model="quote", rank=rank)
    np.testing.assert_array_equal(got, want)
    np.testing.assert_array_equal(C.spread_table(b, None, model="bar"), C.half_spread(b))
    with pytest.raises(ValueError):
        C.spread_table(b, None, model="quote")


# --------------------------------------------------------------------------- minute events


def _minute_bars(sessions, last_px=None):
    rows = []
    for s in sessions:
        for i in range(390):
            ts = datetime(s.year, s.month, s.day, 9, 30) + (i * np.timedelta64(1, "m")).item()
            a = last_px if last_px is not None and i >= 387 else 100.0
            rows.append(("A", ts, s, True, a, a, a, 100.0, a))
            rows.append(("SPY", ts, s, True, 200.0, 200.0, 200.0, 1000.0, 200.0))
    return pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "ts": pl.Datetime("ms"), "session_date": pl.Date,
                "regular": pl.Boolean, "high": pl.Float32, "low": pl.Float32,
                "close": pl.Float32, "volume": pl.Float64, "vwap": pl.Float32},
        orient="row",
    ).with_columns(pl.col("ts").dt.replace_time_zone("America/New_York"))  # fmt: skip


@pytest.fixture
def minute_world(monkeypatch):
    b = _bars()
    p = _panel(b)
    sessions = [d.item() for d in b.dates]
    mb = _minute_bars(sessions, last_px=101.0)
    monkeypatch.setattr(ME.FL, "month_bars", lambda y, m, **kw: mb)
    monkeypatch.setattr(C, "spread_table", lambda b, prev, p, m="bar", rank=None: np.full(
        (b.D, B.NH, b.N), HS, np.float32))  # fmt: skip
    monkeypatch.setattr(ME, "official_prints", lambda b, t, nxt=False: (
        np.full(b.D, 202.0), np.full(b.D, 204.0)))  # fmt: skip
    monkeypatch.setattr(E, "_window_years", lambda w: (b.dates[0], b.dates[-1], [2015]))
    monkeypatch.setattr(B, "load_year", lambda y: b)
    monkeypatch.setattr(B, "years_built", lambda: [2015])
    return b, p


def test_minute_events_auction_and_last_exits(minute_world):
    b, p = minute_world
    # 10:00 New York on 2015-03-03 (EST): entry window minutes 31-33
    ev = pl.DataFrame({"security_id": ["A"], "ts": [datetime(2015, 3, 3, 15, 0, tzinfo=UTC)],
                       "side": [1]})  # fmt: skip
    specs = [ME.MSpec(exit="close", cost=CM), ME.MSpec(exit="next_open", cost=CM),
             ME.MSpec(exit="last", cost=CM), ME.MSpec(hold=30, cost=CM),
             ME.MSpec(hold=10_000, cost=CM)]  # fmt: skip
    moc, moo, last, hold, none = ME.run_many(ev, specs, p=p)
    t = moc.trades.row(0, named=True)
    assert t["ret"] == pytest.approx(0.03) and t["hedge_ret"] == pytest.approx(0.01)
    assert t["gross"] == pytest.approx(0.02)
    assert t["cost"] == pytest.approx(HS + 1e-4 + 2 * HS)  # entry, MOC, SPY both ways
    assert t["dv_rank"] == 10**6  # no 21-day ADV yet on the second session
    assert t["dv_entry"] == pytest.approx(300 * 100.0)
    m = moo.trades.row(0, named=True)
    assert m["gross"] == pytest.approx((1.03 * 1.01 - 1) - (204 / 200 - 1))
    la = last.trades.row(0, named=True)
    assert la["exit_min"] == 387 and la["gross"] == pytest.approx(0.01)
    assert la["cost"] == pytest.approx(4 * HS)  # spread in and out + SPY both ways
    assert hold.trades["gross"][0] == pytest.approx(0.0)
    assert none.summary["n_trades"] == 0 and none.summary["dropped"] == 1
    assert ME.MSpec(exit="close").tag() == "d1_w3_close"
    with pytest.raises(ValueError):
        ME.MSpec(exit="open")


def test_minute_events_overnight_hedge_total_return(minute_world, monkeypatch):
    b, p = minute_world
    _actions(monkeypatch)
    ev = pl.DataFrame({"security_id": ["A"], "ts": [datetime(2015, 3, 3, 15, 0, tzinfo=UTC)],
                       "side": [1]})  # fmt: skip
    raw, tot = ME.run_many(ev, [
        ME.MSpec(exit="next_open", cost=CM),
        ME.MSpec(exit="next_open", cost=CM, hedge_total_return=True)], p=p)  # fmt: skip
    assert raw.trades["hedge_ret"][0] == pytest.approx(204 / 200 - 1)
    assert tot.trades["hedge_ret"][0] == pytest.approx(204.5 / 200 - 1)


def test_close_exit_auto_after_the_moc_cutoff(monkeypatch):
    assert E.Spec().close_exit == "auto" and ME.MSpec().close_exit == "auto"  # the default
    b = _bars()
    b.data["vwap"][1, 77, 0] = 101.0  # last bucket (15:55-16:00)
    p = _panel(b)
    cut = np.full((b.D, b.N), 15 * 60 + 45.0)  # NYSE before April 2019
    monkeypatch.setattr(E, "moc_cutoff", lambda b: cut)
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[1, 72, 0] = 1  # decided 15:35, entry bucket 73 ends 15:40: MOC still possible
    sig[1, 73, 0] = 1  # entry bucket 74 ends 15:45: at the cut-off, still possible
    sig[1, 74, 0] = 1  # entry bucket 75 ends 15:50: too late for the MOC
    hs = np.full((b.D, B.NH, b.N), HS, np.float32)
    lo, hi = b.dates[0], b.dates[-1]
    old, _ = E.simulate(
        b, p, sig, E.Spec(exit="close", hedge=None, cost=CM, close_exit="moc"), hs, _risk(b), lo, hi
    )
    assert "moc_late" not in old.columns and np.allclose(old["ret"], 0.03)
    spec = E.Spec(exit="close", hedge=None, cost=CM, close_exit="auto")
    new, _ = E.simulate(b, p, sig, spec, hs, _risk(b), lo, hi)
    assert new["moc_late"].to_list() == [False, False, True]
    assert new["ret"].to_list()[:2] == pytest.approx([0.03, 0.03])
    assert new["ret"][2] == pytest.approx(0.01)
    assert new["cost"][2] == pytest.approx(2 * HS)  # spread in and out, no auction fee
    assert new["cost"][0] == pytest.approx(HS + 1e-4)
    # an int exit that runs past the close is treated the same way; overnight exits are not
    over, _ = E.simulate(b, p, sig, E.Spec(exit=10, hedge=None, cost=CM, close_exit="auto"), hs,
                         _risk(b), lo, hi)  # fmt: skip
    assert over["moc_late"].to_list() == [False, False, True]
    nxt, _ = E.simulate(b, p, sig, E.Spec(exit="next_open", hedge=None, cost=CM,
                                          close_exit="auto"), hs, _risk(b), lo, hi)  # fmt: skip
    assert not nxt["moc_late"].any()
    with pytest.raises(ValueError):
        E.Spec(close_exit="maybe")


def test_minute_events_late_moc_falls_back_to_the_last_minutes(minute_world, monkeypatch):
    b, p = minute_world
    cut = np.full((b.D, b.N), 15 * 60 + 45.0)
    monkeypatch.setattr(E, "moc_cutoff", lambda b: cut)
    # 15:30 and 15:50 New York (EST) on 2015-03-03: entry windows end 15:34 and 15:54
    ev = pl.DataFrame({"security_id": ["A", "A"],
                       "ts": [datetime(2015, 3, 3, 20, 30, tzinfo=UTC),
                              datetime(2015, 3, 3, 20, 50, tzinfo=UTC)], "side": [1, 1]})  # fmt: skip
    moc, auto = ME.run_many(ev, [ME.MSpec(exit="close", cost=CM, close_exit="moc"),
                                 ME.MSpec(exit="close", cost=CM, close_exit="auto")], p=p)  # fmt: skip
    assert "moc_late" not in moc.trades.columns and np.allclose(moc.trades["gross"], 0.02)
    t = auto.trades.sort("entry_min")
    assert t["moc_late"].to_list() == [False, True]
    assert t["gross"].to_list() == pytest.approx([0.02, (100.0 * 2 + 101.0 * 3) / 5 / 100 - 1])
    assert t["cost"][1] == pytest.approx(4 * HS)  # spread in and out + SPY, no auction fee
    with pytest.raises(ValueError):
        ME.MSpec(close_exit="never")
