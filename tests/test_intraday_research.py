from datetime import datetime

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.panel import Panel


def test_bucket_clock():
    assert B.NB == 78 and B.NB_EARLY == 42
    assert B.bucket_end(0) == "09:35" and B.bucket_end(77) == "16:00"
    assert B.bucket_of("15:30") == 71 and B.bucket_of("10:00") == 5
    with pytest.raises(ValueError):
        B.bucket_of("10:02")


def _minutes(rows):
    ts = [datetime(2015, 3, 2, h, m) for h, m, *_ in rows]
    return pl.DataFrame({
        "security_id": ["A"] * len(rows),
        "ts": pl.Series(ts).dt.replace_time_zone("America/New_York"),
        "session_date": [datetime(2015, 3, 2).date()] * len(rows),
        "regular": [True] * len(rows),
        "open": [float(r[2]) for r in rows], "high": [float(r[3]) for r in rows],
        "low": [float(r[4]) for r in rows], "close": [float(r[5]) for r in rows],
        "volume": [100.0] * len(rows), "vwap": [None] * len(rows), "trades": [1] * len(rows),
    })  # fmt: skip


def test_bucketise_and_ar_products():
    rows = [(9, 30, 10, 10.2, 9.9, 10.1), (9, 31, 10.1, 10.3, 10.0, 10.0),
            (9, 34, 10, 10, 10, 10.0), (9, 35, 10, 10.1, 9.9, 10.05)]  # fmt: skip
    b = B._bucketise(_minutes(rows))
    assert b["k"].to_list() == [0, 0, 0, 1]
    ar = B._ar_products(b)
    # only the consecutive pair 09:30 -> 09:31 counts (09:31 -> 09:34 has a gap)
    c, m0, m1 = np.log(10.1), np.log(10.05), np.log(10.15)
    assert ar["ar_n"].to_list() == [2]  # 09:30->09:31 and 09:34->09:35
    first = 4 * (c - m0) * (c - m1)
    second = 4 * (np.log(10.0) - np.log(10.0)) * (np.log(10.0) - np.log(10.0))
    assert ar["ar_num"][0] == pytest.approx(first + second)


def _bars(D=4, N=3, etf=True):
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
    m[:, 1] = False  # B is never a member
    return Panel(
        dates=b.dates, ids=["A", "Bx"], ret=z.copy(), logp=z.copy(), dv=z + 1e9,
        suspect=np.zeros((T, N), bool), member=m, primary=m.copy(),
        sic2=np.full((T, N), 10, np.int16), cik=[None] * N, formation=np.zeros(T, bool),
        close=np.full((T, N), 103.0, np.float32), r_on=np.full((T, N), 0.01),
    )  # fmt: skip


def test_daily_refuses_a_panel_with_other_columns():
    b = _bars()
    p = _panel(b)
    assert b.daily(p, p.close)[0, :2].tolist() == [103.0, 103.0]
    p.ids = ["Bx", "A"]  # the same names in other columns (a rebuilt universe)
    b2 = _bars()
    with pytest.raises(ValueError, match="another daily panel"):
        b2.daily(p, p.close)


def test_simulate_returns_costs_and_hedge():
    b = _bars()
    b.data["vwap"][1, 11, 0] = 100.0  # entry (bucket 10 signal -> bucket 11)
    b.data["vwap"][1, 14, 0] = 102.0  # exit after 3 buckets
    b.data["vwap"][1, 11, 2] = 200.0  # SPY entry
    b.data["vwap"][1, 14, 2] = 202.0  # SPY +1%
    p = _panel(b)
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[1, 10, 0] = 1
    sig[1, 10, 1] = 1  # not a member: ignored
    sig[2, 77, 0] = 1  # last bucket: no next bucket, dropped
    hs = np.full((b.D, B.NH, b.N), 0.0002, np.float32)  # 2 bp half-spread
    risk = (np.zeros((b.D, 2)), np.full((b.D, 2), 1e9))
    cm = C.CostModel(impact_coef=0.0, fee_bps=0.0, auction_bps=1.0)
    lo, hi = b.dates[0], b.dates[-1]
    spec = E.Spec(exit=3, hedge="SPY", cost=cm)
    df, dropped = E.simulate(b, p, sig, spec, hs, risk, lo, hi)
    assert df.height == 1 and dropped == 1
    t = df.row(0, named=True)
    assert t["ret"] == pytest.approx(0.02) and t["hedge_ret"] == pytest.approx(0.01)
    assert t["gross"] == pytest.approx(0.01)
    assert t["cost"] == pytest.approx(0.0002 * 2 + 0.0002 * 2)  # stock + ETF round trips
    # exit at the official close (auction) and short side
    sig2 = np.zeros_like(sig)
    sig2[1, 10, 0] = -1
    df2, _ = E.simulate(b, p, sig2, E.Spec(exit="close", hedge=None, cost=cm), hs, risk, lo, hi)
    t2 = df2.row(0, named=True)
    assert t2["gross"] == pytest.approx(-(103 / 100 - 1))
    assert t2["cost"] == pytest.approx(0.0002 + 0.0001)
    # overnight: close -> next open with r_on
    df3, _ = E.simulate(b, p, sig2, E.Spec(exit="next_open", hedge=None, cost=cm), hs, risk,
                        lo, hi)  # fmt: skip
    assert df3["gross"][0] == pytest.approx(-(1.03 * 1.01 - 1))


def test_half_spread_uses_only_past_sessions():
    b = _bars(D=30)
    num, n = b.data["ar_num"], b.data["ar_n"]
    n[:] = 10
    num[:] = 10 * (0.0004**2)  # full spread 4 bp -> half 2 bp
    hs = C.half_spread(b, window=5, profile_window=5)
    assert np.isnan(hs[0]).all() or (hs[0] == 0).all() or not np.isfinite(hs[0]).any()
    assert hs[10, 3, 0] == pytest.approx(0.0002, rel=1e-5)
    num[20:] = 10 * (0.01**2)  # a jump from session 20 on
    hs2 = C.half_spread(b, window=5, profile_window=5)
    assert np.allclose(hs2[:21], hs[:21], equal_nan=True)  # session 20 not yet seen
    assert hs2[21, 3, 0] > hs[21, 3, 0]


def test_news_counts_maps_articles_to_sessions(tmp_path, monkeypatch):
    from veyra.research.intraday import calibrate as K

    b = _bars(D=4)  # sessions Mon 2015-03-02 .. Thu 03-05 (EST: UTC-5)
    utc = ["2015-03-02 15:07:30", "2015-03-02 22:00:00", "2015-03-04 13:00:00",
           "2015-03-04 15:00:00"]  # fmt: skip
    nt = pl.DataFrame({
        "id": [1, 2, 3, 4], "ticker": ["A", "A", "A", "A"], "security_id": ["A", "A", "A", "A"],
        "published": pl.Series(utc).str.to_datetime().dt.replace_time_zone("UTC"),
        "known": [None] * 4, "n_tickers": [1, 1, 1, 5],
    })  # fmt: skip
    path = tmp_path / "nt.parquet"
    nt.write_parquet(path)
    monkeypatch.setattr(K, "NEWS_TICKERS", path)
    intra, over = K.news_counts(b, max_tickers=2)
    assert intra[0, 7, 0] == 1 and intra.sum() == 1  # 10:07 -> bucket 7; 5-ticker one dropped
    assert over[1, 0] == 1  # 17:00 on Monday -> before Tuesday's open
    assert over[2, 0] == 1  # 08:00 Wednesday -> before Wednesday's open
    assert over.sum() == 2


def test_slot_profile_uses_past_sessions_only():
    from veyra.research.intraday import features as F

    b = _bars(D=10)
    x = np.ones((b.D, B.NB, b.N))
    x[5] = 100.0  # a spike on session 5
    prof = F.slot_profile(x, b, "mean", window=3, min_obs=1)
    assert np.isnan(prof[0]).all() and prof[1, 0, 0] == 1.0
    assert prof[5, 0, 0] == 1.0  # session 5 does not see itself
    assert prof[6, 0, 0] == pytest.approx(34.0)  # sessions 3, 4, 5
    assert prof[9, 0, 0] == 1.0  # spike out of the window
    r = F.slot_profile(np.full((b.D, B.NB, b.N), 2.0), b, "rms", window=3, min_obs=1)
    assert r[4, 10, 1] == pytest.approx(2.0)


def test_log_run_appends(tmp_path, monkeypatch):
    from veyra import config

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    days = np.array(["2015-03-02", "2015-03-03", "2015-03-04"], dtype="datetime64[D]")
    tr = pl.DataFrame({"session": days[:2], "gross": [0.001, -0.0005], "net": [0.0, -0.001],
                       "cost": [0.001, 0.0005], "capped": [False, False]})  # fmt: skip
    r = E.summarise("x", E.Spec(), tr, days, 0)
    assert r.summary["n_trades"] == 2 and r.summary["gross_bps"] == pytest.approx(2.5)
    E.log_run(r, "test", "idea", {"z": 3})
    E.log_run(r, "test", "idea", {"z": 4})
    runs = pl.read_parquet(tmp_path / "research" / "intraday" / "runs.parquet")
    assert runs.height == 2 and runs["params"].to_list() == ['{"z": 3}', '{"z": 4}']


def test_log_run_records_a_confirmation_view(tmp_path, monkeypatch):
    from veyra import config
    from veyra.research import views

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(views, "PATH", tmp_path / "cf_views.jsonl")
    for days, window in (
        (["2021-12-30", "2021-12-31"], "ex"),
        (["2021-12-31", "2022-01-03"], "is"),
    ):
        s = np.array(days, dtype="datetime64[D]")
        tr = pl.DataFrame({"session": s, "gross": [0.001, 0.002], "net": [0.0, 0.001],
                           "cost": [0.001, 0.001], "capped": [False, False]})  # fmt: skip
        E.log_run(E.summarise(window, E.Spec(), tr, s, 0), "test", window=window)
    v = views.load()
    assert v["name"].to_list() == ["is"] and v["cf_years"].to_list() == [[2022]]


def test_quote_calibrated_spread():
    est, floor = np.array([2e-4, 2e-4]), np.array([0.5e-4, 0.5e-4])
    got = C.calibrated(est, floor, np.array([50, 700]), np.array([0, 12]))
    want_bps = [np.exp(-0.064 + 0 + 0.908 * np.log(2) - 0.216 * np.log(0.5)) * 1.077,
                np.exp(0.402 - 0.264 + 0.908 * np.log(2) - 0.216 * np.log(0.5)) * 1.077]  # fmt: skip
    np.testing.assert_allclose(got * 1e4, want_bps, rtol=1e-12)
    # less liquid names and the morning cost more
    assert C.calibrated(est[:1], floor[:1], np.array([700]), np.array([1]))[0] > got[0]
    with pytest.raises(ValueError):
        C.spread_table(None, None, None, "nope")  # type: ignore[arg-type]


def test_quote2_calibrated_spread():
    est, floor = np.full(3, 2e-4), np.full(3, 0.5e-4)
    got = C.calibrated(est, floor, np.array([50, 1200, 1800]), np.array([0, 12, 1]), "quote2")
    f = C.QUOTE_FITS["quote2"]
    want_bps = [np.exp(f.group[g] + f.hh[h] + f.est * np.log(2) + f.tick * np.log(0.5)) * f.smear
                for g, h in ((0, 0), (4, 12), (5, 1))]  # fmt: skip
    np.testing.assert_allclose(got * 1e4, want_bps, rtol=1e-12)
    # version 1 is unchanged by default; version 2 charges the 1,500+ group more
    np.testing.assert_allclose(C.calibrated(est, floor, np.array([50, 1200, 1800]),
                                            np.array([0, 12, 1])),
                               C.calibrated(est, floor, np.array([50, 1200, 1800]),
                                            np.array([0, 12, 1]), "quote"))  # fmt: skip
    assert got[2] > C.calibrated(est[2:], floor[2:], np.array([1800]), np.array([1]))[0]
    assert f.group.size == f.edges.size + 1 and f.hh.size == 13 and f.hh[0] == 0
