from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.research import backtest as bt
from veyra.research import pairs, pca
from veyra.research.panel import Panel


def _panel(ret: np.ndarray, sic2: int = 35, cik=None, formation_every: int = 21) -> Panel:
    T, N = ret.shape
    logp = np.cumsum(np.log1p(np.nan_to_num(ret)), axis=0)
    logp[~np.isfinite(ret)] = np.nan
    base = np.datetime64("2010-01-01")
    formation = np.zeros(T, dtype=bool)
    formation[251::formation_every] = True
    member = np.ones((T, N), dtype=bool)
    return Panel(
        dates=base + np.arange(T),
        ids=[f"S{i}" for i in range(N)],
        ret=ret,
        logp=logp,
        dv=np.full((T, N), 1e8),
        suspect=np.zeros((T, N), dtype=bool),
        member=member,
        primary=member.copy(),
        sic2=np.full((T, N), sic2, dtype=np.int16),
        cik=cik or [f"{i}" for i in range(N)],
        formation=formation,
    )


# --------------------------------------------------------------------------- backtest


def test_accounting_returns_costs_and_borrow():
    dates = np.datetime64("2020-01-01") + np.arange(4)
    ret = np.array([[0.0, 0.0], [0.10, -0.05], [0.0, 0.0], [0.0, 0.0]])
    w = np.array([[0.5, -0.5], [0.5, -0.5], [0.0, 0.0], [0.0, 0.0]])
    r = bt.run(w, ret, dates, cost_bps=10, borrow_bps=252)
    # Session 1 earns the book held at close 0: 0.5 * 10% + (-0.5) * (-5%) = 7.5%.
    assert r.gross[1] == pytest.approx(0.075)
    # Close 0 traded 1.0 of capital at 10 bps; borrow on 0.5 short at 252 bps/yr = 0.5 bp/day.
    assert r.cost[1] == pytest.approx(1.0 * 0.001)
    assert r.borrow[1] == pytest.approx(0.5 * 0.0001)
    # Close 1 rebalances the drifted book (0.55, -0.475) back to (0.5, -0.5).
    assert r.turnover[2] == pytest.approx(0.05 + 0.025)
    # Close 2 liquidates.
    assert r.turnover[3] == pytest.approx(1.0)
    assert r.net[1] == pytest.approx(0.075 - 0.001 - 0.00005)


def test_lag_delays_the_book_by_a_session():
    dates = np.datetime64("2020-01-01") + np.arange(3)
    ret = np.array([[0.0], [0.10], [0.20]])
    w = np.array([[1.0], [0.0], [0.0]])
    assert bt.run(w, ret, dates, cost_bps=0, borrow_bps=0).gross.tolist() == [0.0, 0.10, 0.0]
    lagged = bt.run(w, ret, dates, cost_bps=0, borrow_bps=0, lag=1)
    assert lagged.gross.tolist() == [0.0, 0.0, 0.20]


def test_max_drawdown():
    assert bt.max_drawdown(np.array([0.1, -0.5, 0.2])) == pytest.approx(-0.5)


# --------------------------------------------------------------------------- PCA


def _factor_returns(T=400, N=60, seed=0):
    rng = np.random.default_rng(seed)
    mkt = rng.normal(0, 0.01, T)
    load = rng.uniform(0.5, 1.5, N)
    # Mean-reverting idiosyncratic prices: AR(1) residual levels, differenced into returns.
    lvl = np.zeros((T, N))
    for t in range(1, T):
        lvl[t] = 0.8 * lvl[t - 1] + rng.normal(0, 0.01, N)
    idio = np.diff(lvl, axis=0, prepend=0.0)
    return np.outer(mkt, load) + idio


def test_pca_finds_mean_reversion_and_trades_the_sign():
    R = _factor_returns()
    params = pca.Params(min_obs=200)
    sc = pca.scores(R[-252:], params)
    assert sc["valid"].mean() > 0.9
    # Push one stock's residual far down on the last day: its s-score drops below zero (a
    # buy signal). The cumulative residual ends at 0 by construction (the regression has an
    # intercept), so the shock shows up through the fitted equilibrium level.
    R2 = R.copy()
    R2[-1, 3] -= 0.08
    s2 = pca.scores(R2[-252:], params)["s"]
    assert s2[3] < -0.5 and s2[3] < sc["s"][3] - 0.5


def test_pca_weights_never_look_ahead():
    R = _factor_returns(T=330)
    p = _panel(R)
    W, _ = pca.weights(p, pca.Params(min_obs=200), start_row=260)
    R2 = R.copy()
    R2[300:] = np.random.default_rng(9).normal(0, 0.05, R2[300:].shape)
    W2, _ = pca.weights(_panel(R2), pca.Params(min_obs=200), start_row=260)
    assert np.array_equal(W[:300], W2[:300])
    assert not np.array_equal(W[300:], W2[300:])


def test_pca_dollar_book_is_neutral_and_fully_invested():
    p = _panel(_factor_returns(T=330, N=200))
    W, _ = pca.weights(p, pca.Params(min_obs=200, min_names=10), start_row=260)
    held = W[261:]
    active = np.abs(held).sum(axis=1) > 0
    assert active.any()
    longs, shorts = np.clip(held, 0, None).sum(1), np.clip(-held, 0, None).sum(1)
    both = active & (longs > 0) & (shorts > 0)
    assert np.allclose(longs[both], 0.5) and np.allclose(shorts[both], 0.5)


def test_pca_closes_names_that_leave_the_universe():
    p = _panel(_factor_returns(T=330))
    W, _ = pca.weights(p, pca.Params(min_obs=200), start_row=260)
    held = np.flatnonzero(W[300])
    assert len(held)
    p.primary[301:, held[0]] = False
    W2, _ = pca.weights(p, pca.Params(min_obs=200), start_row=260)
    assert (W2[301:, held[0]] == 0).all()


# --------------------------------------------------------------------------- pairs


def _cointegrated(T=520, seed=1):
    """S0/S1 share a random walk plus a spread with a half-life of about 4 sessions; S2, S3 are independent."""
    rng = np.random.default_rng(seed)
    common = np.cumsum(rng.normal(0, 0.01, T))
    spread = np.zeros(T)
    for t in range(1, T):
        spread[t] = 0.85 * spread[t - 1] + rng.normal(0, 0.01)
    lp = np.column_stack(
        [
            common + spread,
            common,
            np.cumsum(rng.normal(0, 0.01, T)),
            np.cumsum(rng.normal(0, 0.01, T)),
        ]
    )
    return np.vstack([np.zeros((1, 4)), np.expm1(np.diff(lp, axis=0))])


def test_engle_granger_separates_cointegrated_from_independent():
    rng = np.random.default_rng(3)
    x = np.cumsum(rng.normal(0, 0.01, (300, 2)), axis=0)
    s = np.zeros(300)
    for t in range(1, 300):
        s[t] = 0.7 * s[t - 1] + rng.normal(0, 0.01)
    y = np.column_stack([x[:, 0] + s, np.cumsum(rng.normal(0, 0.01, 300))])
    eg = pairs.engle_granger(y, x)
    assert eg["t"][0] < -5 and eg["t"][1] > -3.34
    assert 1 < eg["hl"][0] < 5
    assert eg["beta"][0] == pytest.approx(1.0, abs=0.1)


def test_pairs_form_the_cointegrated_pair_only():
    p = _panel(_cointegrated())
    chosen = pairs.form(p, 251, pairs.Params(min_corr=0.0))
    assert {(c["y"], c["x"]) for c in chosen} <= {(0, 1), (1, 0)}
    assert len(chosen) == 1


def test_pairs_skip_two_lines_of_one_company():
    p = _panel(_cointegrated(), cik=["A", "A", "B", "C"])
    assert pairs.form(p, 251, pairs.Params(min_corr=0.0)) == []


def test_pairs_trade_and_never_look_ahead():
    R = _cointegrated()
    params = pairs.Params(min_corr=0.0, min_pairs=1)
    W, _ = pairs.weights(_panel(R), params, start_row=252)
    assert np.abs(W[252:]).sum() > 0
    # Hedged: each open pair is long one leg and short the other.
    open_rows = np.abs(W).sum(axis=1) > 0
    assert (np.sign(W[open_rows, 0]) == -np.sign(W[open_rows, 1])).all()
    R2 = R.copy()
    R2[400:] *= -3
    W2, _ = pairs.weights(_panel(R2), params, start_row=252)
    assert np.array_equal(W[:400], W2[:400])


def test_panel_index():
    p = _panel(np.zeros((10, 2)))
    assert p.index(date(2010, 1, 1)) == 0
    assert p.index(date(2010, 1, 1) + timedelta(days=4)) == 4


def test_panel_sic2_carries_the_last_known_code_forward_only():
    from veyra.research.panel import sic2_asof

    f = [date(2010, 1, 29), date(2010, 2, 26), date(2010, 3, 31), date(2010, 4, 30)]
    u = pl.DataFrame(
        {
            "formation_date": f + f,
            "security_id": ["A"] * 4 + ["B"] * 4,
            "sic_code": [None, "7372", None, "3571", None, None, "6798", None],
        }
    )
    got = sic2_asof(u).sort("security_id", "formation_date")["sic2"].to_list()
    assert got == [-1, 73, 73, 35, -1, -1, 67, 67]
