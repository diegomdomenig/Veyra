"""Tests for the auction-order engineering batch (``r2_auction_orders``): the auction limit-order
fill model, the cut-off regimes, the evaluator's hedge cost, and the decision times of every
signal (changing data after the decision time leaves the orders unchanged)."""

from __future__ import annotations

import numpy as np
import polars as pl
import pytest

from veyra.research import ph
from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research.intraday.alphas import auction as A
from veyra.research.intraday.alphas import r2_auction_orders as R

# --------------------------------------------------------------------------- fill model


def test_limit_price_rounds_away_from_the_market():
    p0, s = np.array([100.0]), np.array([0.01])
    assert R.limit_price(p0, 2.0, s, +1)[0] == pytest.approx(98.01)  # 98.0199 -> down
    assert R.limit_price(p0, 2.0, s, -1)[0] == pytest.approx(102.03)  # 102.0201 -> up
    # on-grid prices stay put
    assert R.limit_price(np.array([10.0]), 0.0, np.array([0.0]), +1)[0] == pytest.approx(10.0)
    # sub-dollar names use the $0.0001 tick
    assert R.tick_size(np.array([0.5, 1.0]))[0] == 0.0001


def test_auction_fill_needs_a_full_tick_beyond_the_limit():
    lim = np.array([10.00, 10.00, 10.00, 10.00, np.nan])
    px = np.array([9.99, 10.00, 9.996, np.nan, 9.0])
    assert R.auction_fill(lim, +1, px).tolist() == [True, False, False, False, False]
    px = np.array([10.01, 10.00, 10.004, np.nan, 11.0])
    assert R.auction_fill(lim, -1, px).tolist() == [True, False, False, False, False]
    # a tie at the limit (possible partial fill) is never a fill
    assert not R.auction_fill(np.array([25.37]), +1, np.array([25.37]))[0]


def test_regime_minutes():
    d = np.array(["2019-03-29", "2019-04-01", "2018-10-26", "2018-10-29", "2019-11-01",
                  "2019-11-04"], dtype="datetime64[D]")  # fmt: skip
    ny = R.regime_minute(R.NYSE, d)
    nq = R.regime_minute(R.NASDAQ, d)
    assert ny.tolist()[:2] == [R.hm(15, 45), R.hm(15, 50)]
    assert nq.tolist()[2:] == [R.hm(15, 50), R.hm(15, 55), R.hm(15, 55), R.hm(15, 50)]
    lx = np.array([[R.NYSE, R.NASDAQ, R.ARCA]] * len(d))
    early = np.zeros(len(d), bool)
    early[0] = True
    cut = R.cutoff_minutes(d, lx, early)
    assert np.isnan(cut[0]).all() and np.isnan(cut[1:, 2]).all()
    assert cut[3, 1] == R.hm(15, 55)


# --------------------------------------------------------------------------- rolling helpers


def test_robust_scale_uses_only_past_rows():
    rng = np.random.default_rng(0)
    x = rng.standard_normal((80, 3)).astype(np.float32)
    s = R.robust_scale(x, 20, 10)
    d = 50
    w = x[d - 20 : d, 0].astype(np.float64)
    want = 1.4826 * np.median(np.abs(w - np.median(w)))
    assert s[d, 0] == pytest.approx(want, rel=1e-5)
    y = x.copy()
    y[d:] = 99.0  # the future (and row d itself)
    assert np.array_equal(R.robust_scale(y, 20, 10)[: d + 1], s[: d + 1], equal_nan=True)
    assert np.isnan(s[:10]).all()
    m = R.rolling_median(x, 20, 10)
    assert m[d, 1] == pytest.approx(np.median(x[d - 20 : d, 1]))


# --------------------------------------------------------------------------- synthetic data


def make_data(T: int = 150, N: int = 4, seed: int = 0) -> tuple[AD.AData, R.MData]:
    rng = np.random.default_rng(seed)
    dates = np.busday_offset(np.datetime64("2015-01-02"), np.arange(T), roll="forward")
    dates = dates.astype("datetime64[D]")
    ret = rng.normal(0, 0.01, (T, N))
    close = 50 * np.exp(np.cumsum(ret, axis=0))
    r_on = rng.normal(0, 0.004, (T, N))
    oa = np.vstack([close[:1], close[:-1]]) * (1 + r_on)
    # minute prices: a walk from the open to the close in the last half hour
    p = close[:, :, None] * np.exp(rng.normal(0, 0.001, (T, N, R.NCL)).cumsum(axis=2)[:, :, ::-1]
                                   - 0.0)  # fmt: skip
    p[:, :, -1] = close
    ca = close * np.exp(rng.normal(0, 0.002, (T, N)))
    a = {
        "member": np.ones((T, N), np.float32), "suspect": np.zeros((T, N), np.float32),
        "r_on_a": r_on.astype(np.float32), "r_id_a": (close / oa - 1).astype(np.float32),
        "ret": ret.astype(np.float32), "close": close.astype(np.float32),
        "oa": oa.astype(np.float32), "oa_ok": np.ones((T, N), np.float32),
        "dv": np.full((T, N), 1e8, np.float32), "ca": ca.astype(np.float32),
        "ca_vol": np.full((T, N), 1e5, np.float32), "oa_vol": np.full((T, N), 1e5, np.float32),
        "earn": np.zeros((T, N), np.float32), "nw_on": np.zeros((T, N), np.float32),
        "last_reg": close.astype(np.float32),
    }  # fmt: skip
    spy_close = 200 * np.exp(np.cumsum(rng.normal(0, 0.008, T)))
    spy = {"close": spy_close, "oa": np.r_[spy_close[0], spy_close[:-1]] * 1.001,
           "c1545": spy_close}  # fmt: skip
    ad = AD.AData(dates, [f"S{i}" for i in range(N)], np.arange(N), a, spy, np.zeros(T, bool))
    lx = np.tile(np.array([R.NYSE, R.NASDAQ, R.NYSE, R.NASDAQ][:N], np.int8), (T, 1))
    pm_vwap = oa * np.exp(rng.normal(0, 0.003, (T, N)))
    o = oa[:, :, None] * np.exp(rng.normal(0, 0.001, (T, N, R.NOP)).cumsum(axis=2))
    otime = np.full((T, N), 9 * 60 + 30.0)
    otime[::7, 0] = 9 * 60 + 33.5  # some delayed NYSE opens
    md = R.MData(
        p=p.astype(np.float32), v=rng.uniform(100, 1000, (T, N, R.NCL)).astype(np.float32),
        o=o.astype(np.float32), ov=np.full((T, N, R.NOP), 500.0, np.float32),
        pm_vwap=pm_vwap.astype(np.float32), pm_vol=np.full((T, N), 1000.0, np.float32), lx=lx,
        otime=otime.astype(np.float32), ctime=np.full((T, N), 960.0, np.float32),
        csrc=np.ones((T, N), np.int8),
        spy={"p": spy_close[:, None] * np.exp(rng.normal(0, 3e-4, (T, R.NCL)).cumsum(1)),
             "v": np.ones((T, R.NCL)), "o": spy_close[:, None] * np.ones((T, R.NOP)),
             "pm_vwap": spy_close},
    )  # fmt: skip
    return ad, md


def ctx_of(ad: AD.AData, md: R.MData) -> R.Ctx:
    return R.Ctx(v=A.View(ad), md=md, root=R.Path("unused"))


def copy_data(ad: AD.AData, md: R.MData) -> tuple[AD.AData, R.MData]:
    a = {k: np.array(v) for k, v in ad.a.items()}
    spy = {k: np.array(v) for k, v in ad.spy.items()}
    ad2 = AD.AData(ad.dates.copy(), list(ad.ids), ad.pcol.copy(), a, spy, ad.early.copy())
    md2 = R.MData(**{k: (np.array(getattr(md, k)) if k != "spy" else
                         {kk: np.array(vv) for kk, vv in md.spy.items()})
                     for k in R.MData.__dataclass_fields__})  # fmt: skip
    return ad2, md2


D = 120  # the decision row the look-ahead tests perturb around


def test_loc_orders_ignore_data_after_the_decision():
    ad, md = make_data()
    lb, ls, ok = R.loc_orders(ctx_of(ad, md), 2.0)
    assert ok[D].all() and np.isfinite(lb[D]).all()
    ad2, md2 = copy_data(ad, md)
    cut = R.cutoff_minutes(ad.dates, md.lx, ad.early)
    for j in range(ad.N):
        i = int(cut[D, j]) - R.CL0
        md2.p[D, j, i - 1 :] *= 1.05  # minutes from the decision (cut - 1) on
        md2.v[D, j, i - 1 :] *= 3
    ad2.a["ca"][D:] *= 0.9  # the closing print and everything later
    ad2.a["close"][D + 1 :] *= 1.1
    ad2.a["r_on_a"][D + 1 :] += 0.05
    md2.p[D + 1 :] *= 1.2
    lb2, ls2, ok2 = R.loc_orders(ctx_of(ad2, md2), 2.0)
    assert np.array_equal(lb[: D + 1], lb2[: D + 1], equal_nan=True)
    assert np.array_equal(ls[: D + 1], ls2[: D + 1], equal_nan=True)
    # but the fills do respond to the print
    f = R.loc_fills(ctx_of(ad2, md2), 2.0)
    assert (f["d"] == D).sum() >= 1 and (f["side"][f["d"] == D] == 1).all()


def test_loc_fill_end_to_end():
    ad, md = make_data()
    ctx = ctx_of(ad, md)
    lb, ls, _ = R.loc_orders(ctx, 2.0)
    ad.a["ca"][D, 1] = ls[D, 1] + 0.01  # one tick through the sell limit (float32 storage)
    ad.a["ca"][D, 2] = ls[D, 2]  # at the limit: no fill
    ad.a["ca"][D, 3] = lb[D, 3] - 0.02
    f = R.loc_fills(ctx_of(ad, md), 2.0)
    got = {(int(d), int(j)): int(s) for d, j, s in zip(f["d"], f["j"], f["side"], strict=True)}
    assert got.get((D, 1)) == -1 and (D, 2) not in got and got.get((D, 3)) == 1


def test_loo_orders_ignore_data_after_the_decision():
    ad, md = make_data()
    lb, ls, ok = R.loo_orders(ctx_of(ad, md), 2.0)
    assert ok[D].all()
    ad2, md2 = copy_data(ad, md)
    ad2.a["oa"][D:] *= 1.1  # the opening print and later
    ad2.a["close"][D:] *= 0.9
    md2.o[D:] *= 1.3
    md2.pm_vwap[D + 1 :] *= 1.2
    lb2, ls2, _ = R.loo_orders(ctx_of(ad2, md2), 2.0)
    assert np.array_equal(lb[: D + 1], lb2[: D + 1], equal_nan=True)
    assert np.array_equal(ls[: D + 1], ls2[: D + 1], equal_nan=True)


def test_footprint_ignores_data_after_t0_plus_1():
    ad, md = make_data()
    fp = R.footprint(ctx_of(ad, md))
    ad2, md2 = copy_data(ad, md)
    cut = R.cutoff_minutes(ad.dates, md.lx, ad.early)
    for j in range(ad.N):
        i0 = int(cut[D, j]) - R.CL0
        md2.p[D, j, i0 + 1 :] *= 1.1  # minutes after the publication minute
        md2.v[D, j, i0 + 1 :] *= 5
    md2.p[D + 1 :] *= 0.8
    ad2.a["ca"][D:] *= 1.2
    fp2 = R.footprint(ctx_of(ad2, md2))
    for k in ("J", "zJ", "vr"):
        assert np.array_equal(fp[k][: D + 1], fp2[k][: D + 1], equal_nan=True), k


def test_open_events_ignore_the_rest_of_the_day():
    ad, md = make_data()
    news = pl.DataFrame(schema={"security_id": pl.String, "ny": pl.Datetime("ms")})
    ev = R.open_events(ctx_of(ad, md), news, 0.0)
    ad2, md2 = copy_data(ad, md)
    ad2.a["close"][D] *= 1.3  # the close of the event day
    md2.o[D, :, 6:] *= 1.2  # minutes long after the print
    ev2 = R.open_events(ctx_of(ad2, md2), news, 0.0)
    a = ev.filter(pl.col("d") == D).select("j", "g", "otime", "entry", "delayed")
    b = ev2.filter(pl.col("d") == D).select("j", "g", "otime", "entry", "delayed")
    assert a.height > 0 and a.equals(b)


def test_news_in_window():
    ev = pl.DataFrame(
        {
            "security_id": ["A", "B", "C"],
            "t_lo": np.array(["2015-01-05T15:00"] * 3, dtype="datetime64[ms]"),
            "t_hi": np.array(["2015-01-05T15:30"] * 3, dtype="datetime64[ms]"),
        }
    )
    news = pl.DataFrame({"security_id": ["A", "B", "C"],
                         "ny": np.array(["2015-01-05T15:10", "2015-01-05T15:30",
                                         "2015-01-05T14:59"], dtype="datetime64[ms]")})  # fmt: skip
    assert R.news_in_window(ev, news).to_list() == [True, False, False]


# --------------------------------------------------------------------------- evaluator


def test_book_shares_the_hedge_cost_by_net_exposure():
    ad, md = make_data(T=40)
    ctx = ctx_of(ad, md)
    lab = np.array([30, 30, 31, 31])
    d = np.array([30, 30, 31, 31])
    j = np.array([0, 1, 0, 1])
    side = np.array([1, 1, 1, -1])
    ret = np.array([0.01, 0.02, 0.0, 0.0])
    rh = np.array([0.005, 0.005, 0.0, 0.0])
    cost = np.full(4, 2e-4)
    # the window filter: book only keeps sessions inside 2012-2019, which 2015 dates are
    r = R.book(ctx, d, j, side, ret, rh, cost, 2e-4, np.full(4, 1e9), lab, "t", log_it=False)
    tl = r.trades.sort("session", "col")
    assert tl["cost_hedge"].to_list() == pytest.approx([2e-4, 2e-4, 0.0, 0.0])
    assert tl["gross"].to_list()[:2] == pytest.approx([0.005, 0.015])
    assert not tl["capped"].any()
    sub = R.resummarise(ctx, r, pl.col("col") == 0, "sub", 2e-4)
    # alone, the long on session 31 now needs a full hedge
    assert sub.trades.sort("session")["cost_hedge"].to_list() == pytest.approx([2e-4, 2e-4])


def test_research_window_only():
    assert R.LAST == ph.IS_END
    with pytest.raises(ValueError):
        R.build(months=[(ph.IS_END.year + 1, 1)])
