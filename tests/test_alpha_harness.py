"""Tests for the alpha research harness: operators never look ahead, the evaluator finds a
planted signal and finds nothing in noise, and costs and statistics behave."""

from __future__ import annotations

from datetime import date

import numpy as np
import pytest

from veyra.research import backtest, evaluate, library, ops, risk, stats
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

RNG = np.random.default_rng(7)


def _fund(p: Panel) -> dict[str, np.ndarray]:
    """Fundamentals for a synthetic panel: market cap at 1% daily turnover, and accounts
    that drift slowly (the same for any panel of this shape)."""
    rng = np.random.default_rng(7)
    T, N = p.ret.shape

    def drift(level: float, scale: float) -> np.ndarray:
        x = level * np.exp(rng.normal(0, scale, (1, N)) + np.cumsum(rng.normal(0, 0.01, (T, N)), 0))
        return np.repeat(x[::63], 63, axis=0)[:T]  # a new value each quarter

    mcap = p.dv * 100.0
    assets = drift(1e9, 1.0)
    return {
        "mcap": mcap, "assets": assets, "equity": assets * drift(0.4, 0.3),
        "liabilities": assets * drift(0.6, 0.2), "revenue_ttm": assets * drift(0.8, 0.5),
        "net_income_ttm": assets * drift(0.05, 0.5), "cfo_ttm": assets * drift(0.08, 0.5),
    }  # fmt: skip


def _panel(T: int = 400, N: int = 120, ret: np.ndarray | None = None) -> Panel:
    dates = np.arange(np.datetime64("2011-06-01"), np.datetime64("2011-06-01") + T).astype(
        "datetime64[D]"
    )
    r = RNG.normal(0, 0.02, (T, N)) if ret is None else ret
    member = np.ones((T, N), bool)
    sic2 = np.tile((np.arange(N) % 6 + 20).astype(np.int16), (T, 1))
    logp = np.cumsum(np.log1p(r), 0)
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=r, logp=logp,
        dv=np.full((T, N), 1e8), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=sic2, cik=[None] * N, formation=np.zeros(T, bool),
        close=(50 * np.exp(logp)).astype(np.float32), split=np.ones((T, N), np.float32),
        div=np.zeros((T, N), np.float32),
    )  # fmt: skip


# --------------------------------------------------------------------------- operators

TS_OPS = [
    lambda x: ops.ts_sum(x, 10),
    lambda x: ops.ts_mean(x, 10),
    lambda x: ops.ts_std(x, 10),
    lambda x: ops.ts_corr(x, x**2, 10),
    lambda x: ops.ts_beta(x, x[:, 0], 10),
    lambda x: ops.ts_max(x, 10),
    lambda x: ops.ts_min(x, 10),
    lambda x: ops.ts_rank(x, 10),
    lambda x: ops.ts_topk_mean(x, 10, 3),
    lambda x: ops.ewm(x, 5),
    lambda x: ops.decay_linear(x, 5),
    lambda x: ops.delay(x, 3),
    lambda x: ops.ffill(x),
    lambda x: ops.cs_rank(x),
    lambda x: ops.cs_zscore(x),
    lambda x: ops.cs_demean(x, groups=np.tile(np.arange(x.shape[1]) % 3, (x.shape[0], 1))),
]


@pytest.mark.parametrize("op", TS_OPS)
def test_operators_do_not_look_ahead(op):
    x = RNG.normal(size=(60, 8))
    x[RNG.random(x.shape) < 0.05] = np.nan
    base = op(x)
    y = x.copy()
    y[40:] = RNG.normal(size=(20, 8)) * 100  # change the future only
    np.testing.assert_array_equal(op(y)[:40], base[:40])


def test_rolling_ops_match_naive():
    x = RNG.normal(size=(50, 4))
    x[5, 1] = np.nan
    w = 7
    for t in range(w - 1, 50):
        win = x[t - w + 1 : t + 1]
        np.testing.assert_allclose(ops.ts_mean(x, w)[t], np.nanmean(win, 0), rtol=1e-10)
        np.testing.assert_allclose(ops.ts_std(x, w)[t], np.nanstd(win, 0, ddof=1), rtol=1e-8)
        np.testing.assert_allclose(ops.ts_max(x, w)[t], np.nanmax(win, 0))


def test_cs_rank_ties_and_mask():
    x = np.array([[3.0, 1.0, 1.0, np.nan, 5.0]])
    r = ops.cs_rank(x)
    # four valid values: ranks 2, 0.5, 0.5, -, 3 over n-1 = 3
    np.testing.assert_allclose(r[0, [0, 1, 2, 4]], [2 / 3 - 0.5, 0.5 / 3 - 0.5, 0.5 / 3 - 0.5, 0.5])
    assert np.isnan(r[0, 3])
    m = np.array([[True, True, False, True, True]])
    assert np.isnan(ops.cs_rank(x, m)[0, 2])


def test_cs_demean_groups():
    x = np.array([[1.0, 3.0, 10.0, 20.0]])
    g = np.array([[0, 0, 1, 1]])
    np.testing.assert_allclose(ops.cs_demean(x, groups=g), [[-1, 1, -5, 5]])


# --------------------------------------------------------------------------- evaluator


def _alpha(fn, neutral="market") -> Alpha:
    return Alpha("t", "T", "-", "test", fn, neutral)


@pytest.fixture
def windows(monkeypatch):
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))


def test_evaluator_finds_a_planted_signal(windows):
    T, N = 400, 120
    r = RNG.normal(0, 0.02, (T, N))
    sig = RNG.normal(0, 1, (T, N))
    r[1:] += 0.004 * sig[:-1]  # today's signal predicts tomorrow's return
    p = _panel(T, N, r)
    ev = evaluate.evaluate(
        _alpha(lambda p_, c_: sig), p, Ctx(p, fund=_fund(p)), "is", halflives=(0,)
    )
    assert ev.summary["ic_mean"] > 0.1
    assert ev.summary["sharpe_gross"] > 3
    assert ev.decay[0] > 5 * abs(ev.decay[3])  # one-session signal: no IC at longer horizons


def test_future_return_shows_huge_ic_and_noise_shows_none(windows):
    p = _panel()
    fut = np.full(p.ret.shape, np.nan)
    fut[:-1] = p.ret[1:]  # the leak: tomorrow's return
    ev = evaluate.evaluate(
        _alpha(lambda p_, c_: fut), p, Ctx(p, fund=_fund(p)), "is", halflives=(0,)
    )
    assert ev.summary["ic_mean"] > 0.9
    noise = RNG.normal(size=p.ret.shape)
    ev = evaluate.evaluate(
        _alpha(lambda p_, c_: noise), p, Ctx(p, fund=_fund(p)), "is", halflives=(0,)
    )
    assert abs(ev.summary["ic_mean"]) < 0.02
    assert abs(ev.summary["ic_t_nw"]) < 3


def test_forward_returns_stop_at_the_window_end():
    ret = np.arange(10, dtype=float)[:, None] * np.ones((1, 2))
    f = evaluate._forward(ret, 2, last_row=6)
    assert f[4, 0] == 6 and np.isnan(f[5, 0]) and np.isnan(f[8, 0])


def test_weights_are_neutral_and_unit_gross(windows):
    p = _panel()
    ctx = Ctx(p, fund=_fund(p))
    x = evaluate.prepare(RNG.normal(size=p.ret.shape), ctx, "industry")
    w = evaluate.weights(x, ctx, "industry", 5)
    np.testing.assert_allclose(np.abs(w[10:]).sum(1), 1.0)
    for g in np.unique(p.sic2):
        np.testing.assert_allclose(w[10:, p.sic2[0] == g].sum(1), 0.0, atol=1e-12)


# --------------------------------------------------------------------------- costs and stats


def test_model_costs_grow_with_size():
    T, N = 3, 2
    w = np.array([[0, 0], [0.5, -0.5], [0.5, -0.5]])
    ret = np.zeros((T, N))
    d = np.arange(T).astype("datetime64[D]")
    spread = np.full((T, N), 5e-4)
    impact = np.full((T, N), 1e-6)
    small = backtest.run(w, ret, d, spread=spread, impact=impact, aum=1e6)
    big = backtest.run(w, ret, d, spread=spread, impact=impact, aum=1e9)
    flat = backtest.run(w, ret, d, cost_bps=5)
    assert small.cost[2] == pytest.approx(5e-4 + 1e-6 * np.sqrt(0.5 * 1e6), rel=1e-9)
    assert big.cost[2] > small.cost[2] > flat.cost[2] * 0.99


def test_deflated_sharpe_penalises_many_trials():
    z = np.random.default_rng(0).normal(size=2000)
    r = 0.001 + 0.01 * (z - z.mean()) / z.std()  # daily Sharpe exactly 0.1, about 1.6 a year
    assert stats.probabilistic_sharpe(r) > 0.99
    sr_var = 0.05**2  # trials spread so widely that the best of 500 should beat 0.1 by luck
    assert stats.deflated_sharpe(r, 1, sr_var) > stats.deflated_sharpe(r, 500, sr_var)
    assert stats.deflated_sharpe(r, 500, sr_var) < 0.5


def test_newey_west_matches_plain_t_for_iid():
    x = RNG.normal(0.1, 1, 5000)
    plain = x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))
    assert stats.newey_west_t(x, 0) == pytest.approx(plain, rel=1e-3)


# --------------------------------------------------------------------------- style risk


def test_style_neutral_scores_carry_no_style_or_industry():
    p = _panel()
    p.dv = np.exp(RNG.normal(18, 1, (1, p.N))) * np.exp(RNG.normal(0, 0.1, p.ret.shape))
    ctx = Ctx(p, fund=_fund(p))
    # neutral to the exposures known when the weight is decided (through t-1)
    assert ctx.style_lag == 1
    exp = {s: risk.exposure(ctx, s, ctx.style_lag) for s in risk.NEUTRAL_STYLES}
    raw = 2 * exp["beta"] - exp["size"] + RNG.normal(size=p.ret.shape)
    x = evaluate.prepare(raw, ctx, "industry+style")
    t = 300
    ok = np.isfinite(x[t])
    for e in exp.values():
        assert abs(np.corrcoef(x[t, ok], e[t, ok])[0, 1]) < 1e-8
    for g in np.unique(p.sic2):
        assert abs(x[t, ok & (p.sic2[t] == g)].sum()) < 1e-8


def test_factor_returns_recover_a_planted_style_premium():
    p = _panel(T=400, N=300)
    p.dv = np.exp(RNG.normal(18, 1, (1, p.N))) * np.ones(p.ret.shape)
    size_prev = ops.delay(risk.exposure(Ctx(p, fund=_fund(p)), "size"), 1)
    ret = p.ret + 0.002 * np.nan_to_num(size_prev)  # size pays 20 bps per z per day
    p2 = _panel(T=400, N=300, ret=ret)
    p2.dv = p.dv  # same size exposure
    ctx2 = Ctx(p2, fund=_fund(p2))
    F = risk.factor_returns(ctx2)
    j = risk.FACTORS.index("size")
    assert np.nanmean(F[300:, j]) == pytest.approx(0.002, abs=5e-4)
    att = risk.attribute(F[300:, j], F[300:, j], F[300:])
    assert att["style_r2"] > 0.99 and att["corr_size"] > 0.99


def test_factor_sets_and_neutral_strings():
    assert risk.factor_set(None) == risk.FACTOR_SETS["core"] == ("beta", "vol", "size")
    assert risk.factor_set("barra") == tuple(x for x in risk.STYLES if x not in ("vol", "dvsize"))
    assert set(risk.FACTOR_SETS["fund"]) <= set(risk.FACTOR_SETS["barra"])
    assert risk.factor_set("beta, size") == ("beta", "size")
    with pytest.raises(ValueError):
        risk.factor_set("beta,value")
    assert evaluate.parse_neutral("industry") == ("industry", ())
    assert evaluate.parse_neutral("market+style:barra") == ("market", risk.FACTOR_SETS["barra"])
    with pytest.raises(ValueError):
        evaluate.parse_neutral("industry+sector")
    a = _alpha(lambda p_, c_: None, neutral="market+style")
    assert library.variant(a, None) is a
    assert library.variant(a, "plain").neutral == "market"
    assert library.variant(a, "barra").neutral == "market+style:barra"
    assert library.variant(a, "beta,size").name == "t.beta-size"


def _rich_panel(T: int = 900, N: int = 60) -> Panel:
    p = _panel(T, N)
    p.dv = np.exp(RNG.normal(18, 1, (1, N)) + RNG.normal(0, 0.2, (T, N)))
    p.div = np.where(RNG.random((T, N)) < 0.016, 0.5, 0.0).astype(np.float32)
    return p


def test_style_exposures_do_not_look_ahead():
    p = _rich_panel()
    base = {s: risk.exposure(Ctx(p, fund=_fund(p)), s) for s in risk.STYLES}
    q = _rich_panel()
    for f in ("ret", "logp", "dv", "suspect", "member", "primary", "sic2", "close", "split", "div"):
        setattr(q, f, getattr(p, f).copy())
    cut = 800
    q.ret[cut:] = RNG.normal(0, 0.05, q.ret[cut:].shape)
    q.dv[cut:] *= 3
    q.div[cut:] = 2.0
    q.close[cut:] *= 2
    ctx = Ctx(q, fund=_fund(q))
    for s in risk.STYLES:
        np.testing.assert_array_equal(risk.exposure(ctx, s)[:cut], base[s][:cut], err_msg=s)
        assert np.abs(base[s][cut - 1]).sum() > 0, s  # every style is populated by then


def test_dividend_yield_is_rebased_for_splits():
    p = _panel(T=400, N=3)
    p.close[:] = 100.0
    p.div[:] = 0.0
    p.div[[100, 163, 226], 0] = 1.0  # $1 a quarter before a 2:1 split
    p.split[250, 0] = 2.0
    p.close[250:, 0] = 50.0
    p.div[289, 0] = 0.5  # the same dividend per new share
    dy = risk._trailing_dividends(Ctx(p, fund=_fund(p))) / p.close
    assert dy[300, 0] == pytest.approx(4 * 0.5 / 50)  # 4%, not 7% from unadjusted cents


def test_barra_neutral_scores_carry_no_style():
    p = _rich_panel(T=900, N=200)
    ctx = Ctx(p, fund=_fund(p))
    exp = {s: risk.exposure(ctx, s, ctx.style_lag) for s in risk.STYLES}
    raw = exp["mom"] - exp["divyld"] + 0.5 * exp["nlsize"] + RNG.normal(size=p.ret.shape)
    x = evaluate.prepare(raw, ctx, "industry+style:barra")
    t = 850
    ok = np.isfinite(x[t])
    for name in risk.FACTOR_SETS["barra"]:
        assert abs(np.corrcoef(x[t, ok], exp[name][t, ok])[0, 1]) < 1e-8, name
    for name, others in risk.ORTHOGONAL_TO.items():  # as in Barra, after clipping
        for o in others:
            assert abs(np.corrcoef(exp[name][t], exp[o][t])[0, 1]) < 1e-8, (name, o)


def test_vol_scaled_weights_stay_neutral_and_shrink_risky_names():
    T, N = 400, 200
    ret = RNG.normal(0, 0.02, (T, N))
    ret[:, : N // 2] *= 3  # the first half is three times as volatile
    p = _panel(T, N, ret=ret)
    p.dv = np.exp(RNG.normal(18, 1, (1, N)) + RNG.normal(0, 0.2, (T, N)))
    ctx = Ctx(p, fund=_fund(p))
    x = evaluate.prepare(RNG.normal(size=(T, N)), ctx, "industry+style")
    w = evaluate.weights(x, ctx, "industry+style", 0, "vol")
    t = 350
    ok = np.isfinite(w[t])
    assert np.nansum(np.abs(w[t])) == pytest.approx(1.0)
    for s in risk.NEUTRAL_STYLES:
        e = risk.exposure(ctx, s, ctx.style_lag)[t, ok]
        assert abs(np.corrcoef(w[t, ok], e)[0, 1]) < 1e-8, s
    for g in np.unique(p.sic2):
        assert abs(w[t, ok & (p.sic2[t] == g)].sum()) < 1e-10
    big, small = np.abs(w[t, : N // 2]).mean(), np.abs(w[t, N // 2 :]).mean()
    assert big < 0.6 * small  # about a third, as vol is three times higher
