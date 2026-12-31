from dataclasses import replace
from types import SimpleNamespace

import numpy as np
import pytest

from veyra.research import backtest, combine, exec1530


def test_prox_matches_brute_force():
    rng = np.random.default_rng(0)
    grid = np.linspace(-3, 3, 600001)
    for _ in range(20):
        v, w0 = rng.normal(size=2)
        tc, tm = rng.uniform(0, 0.5, size=2)
        obj = (grid - v) ** 2 / 2 + tc * np.abs(grid - w0) + tm * np.abs(grid - w0) ** 1.5
        want = grid[np.argmin(obj)]
        got = combine.prox(np.array([v]), np.array([w0]), np.array([tc]), np.array([tm]))[0]
        assert abs(got - want) < 2e-5


def _day(n=200, seed=1):
    rng = np.random.default_rng(seed)
    f = rng.normal(scale=1e-3, size=n)
    s2 = rng.uniform(1e-4, 9e-4, size=n)
    groups = rng.integers(0, 8, size=n)
    X = rng.normal(size=(n, 2))
    X /= np.linalg.norm(X, axis=0)
    return f, s2, groups, X


def test_without_costs_or_penalty_the_book_is_markowitz():
    f, s2, groups, X = _day()
    z = np.zeros_like(f)
    w = combine.solve_day(f, s2, z, z, z, groups, X, lam=10.0, mu=0.0, iters=500)
    np.testing.assert_allclose(w, f / (10.0 * s2), rtol=1e-6, atol=1e-9)


def test_large_linear_costs_freeze_the_book():
    f, s2, groups, X = _day()
    w0 = np.random.default_rng(2).normal(scale=0.01, size=len(f))
    w = combine.solve_day(f, s2, np.full_like(f, 1.0), np.zeros_like(f), w0, groups, X,
                          lam=10.0, mu=0.0, iters=200)  # fmt: skip
    np.testing.assert_allclose(w, w0)


def test_neutrality_penalty_removes_industry_and_style_exposure():
    f, s2, groups, X = _day()
    f = f + 0.002 * (groups == 3)  # a forecast loaded on one industry
    lam = 10.0
    z = np.zeros_like(f)
    free = combine.solve_day(f, s2, z, z, z, groups, X, lam, 0.0, 500)
    mu = 200 * lam * float(np.median(s2))
    tied = combine.solve_day(f, s2, z, z, z, groups, X, lam, mu, 3000)
    e_free = np.abs(np.bincount(groups, weights=free)).sum()
    e_tied = np.abs(np.bincount(groups, weights=tied)).sum()
    assert e_tied < 0.05 * e_free
    assert np.abs(X.T @ tied).max() < 0.05 * np.abs(X.T @ free).max() + 1e-6


def test_costs_shrink_trading():
    f, s2, groups, X = _day()
    z = np.zeros_like(f)
    w0 = np.zeros_like(f)
    cheap = combine.solve_day(f, s2, z + 1e-5, z, w0, groups, X, 10.0, 0.0, 500)
    dear = combine.solve_day(f, s2, z + 5e-4, z + 1e-3, w0, groups, X, 10.0, 0.0, 500)
    assert np.abs(dear).sum() < np.abs(cheap).sum()
    assert (dear == 0).sum() > (cheap == 0).sum()


def test_forecast_uses_only_past_returns():
    rng = np.random.default_rng(3)
    K, R, N = 3, 400, 150
    Z = rng.normal(size=(K, R, N)).astype(np.float32)
    ret = 0.002 * Z[0] + rng.normal(scale=0.02, size=(R, N))
    # returns are earned the session after the score
    ret = np.vstack([np.zeros((1, N)), ret[:-1]])
    univ = np.ones((R, N), bool)
    sic = rng.integers(0, 5, size=(R, N)).astype(np.int16)
    sus = np.zeros((R, N), bool)
    cfg = combine.Config(horizon=5, coef_halflife=50, min_obs=30)
    cut = 300
    y = combine.target(ret, sus, univ, sic, cfg.horizon, R - 1)
    f, B = combine.forecast(Z, y, univ, cfg)
    ret2 = ret.copy()
    ret2[cut + 1 :] = rng.normal(scale=0.5, size=ret2[cut + 1 :].shape)
    y2 = combine.target(ret2, sus, univ, sic, cfg.horizon, R - 1)
    f2, B2 = combine.forecast(Z, y2, univ, cfg)
    np.testing.assert_allclose(f[: cut + 1], f2[: cut + 1])
    assert not np.allclose(f[cut + 10 :], f2[cut + 10 :])
    # the learned weight finds the informative alpha
    assert B[cut, 0] > 5 * abs(B[cut, 1])


def test_target_stops_at_the_last_row():
    R, N = 50, 120
    ret = np.random.default_rng(4).normal(scale=0.01, size=(R, N))
    y = combine.target(ret, np.zeros((R, N), bool), np.ones((R, N), bool),
                       np.zeros((R, N), np.int16), 5, 39)  # fmt: skip
    assert np.isfinite(y[34]).any()
    assert np.isnan(y[35:]).all()


def _book_world():
    """A small panel with a cost model, and a random book on it."""
    rng = np.random.default_rng(5)
    T, N = 80, 30
    p = SimpleNamespace(
        ret=rng.normal(0, 0.01, (T, N)), suspect=np.zeros((T, N), bool),
        dates=np.datetime64("2015-01-01") + np.arange(T),
    )  # fmt: skip
    cm = {"spread": np.full((T, N), 2e-4), "impact": np.full((T, N), 1e-6)}
    W = rng.normal(size=(T, N))
    W /= np.abs(W).sum(axis=1, keepdims=True)
    expo = (np.zeros((T, N)), np.zeros((T, N), np.int16), np.zeros((T, N)))
    return p, cm, W, expo


def test_assess_charges_impact_at_the_books_own_fund_size(monkeypatch):
    p, cm, W, expo = _book_world()
    rows = slice(0, len(W))
    for aum in (10e6, combine.Config().aum):
        got = combine.assess(W, p, 0, rows, cm, expo, aum=aum)
        want = backtest.run(W, p.ret, p.dates, suspect=p.suspect, aum=aum, **cm)
        assert got["cost_model_ann"] == pytest.approx(want.cost.mean() * backtest.TRADING_DAYS)
        late = backtest.run(W, p.ret, p.dates, suspect=p.suspect, aum=aum, lag=1, **cm)
        assert got["sharpe_net_model_lag1"] == pytest.approx(backtest.sharpe(late.net))


@pytest.mark.parametrize("module", [combine, exec1530])
def test_run_config_assesses_at_the_configs_aum(module, tmp_path, monkeypatch):
    p, cm, W, expo = _book_world()
    ctx = SimpleNamespace(sic=expo[1])
    seen = []
    monkeypatch.setattr(module, "OUT_DIR", tmp_path)
    if module is combine:
        monkeypatch.setattr(combine.panel, "cached", lambda: p)
        monkeypatch.setattr(combine, "Ctx", lambda p, start_row: ctx)
        monkeypatch.setattr(combine, "_inputs", lambda *a: None)
        monkeypatch.setattr(combine.costs, "model", lambda p: cm)
    else:
        s = {"p1530": p, "ctx": ctx, "pnl": {"close": p}, "cm": cm}
        monkeypatch.setattr(exec1530, "_setup", lambda: s)
        monkeypatch.setattr(exec1530, "inputs", lambda *a: None)
    monkeypatch.setattr(combine, "_window_rows", lambda p, w: (0, 0, len(W) - 1))
    monkeypatch.setattr(combine, "calibrate", lambda *a: (1.0, W))
    monkeypatch.setattr(module.risk, "exposure", lambda *a: expo[0])
    monkeypatch.setattr(combine, "assess", lambda *a, aum: seen.append(aum) or {})
    np.save(tmp_path / "f.npy", W)
    cfg = replace(combine.Config(), aum=10e6)
    args = (cfg, "is") if module is combine else (cfg, "close", "is")
    module._run_config(*args, str(tmp_path / "f.npy"))
    assert seen == [10e6]


def test_alphas_that_cannot_be_traded_are_not_combined_by_default():
    from veyra.research.not_tradable import READS_FUTURE, USES_CLOSE

    names = READS_FUTURE | USES_CLOSE
    assert names <= set(combine.REGISTRY) and not names & set(combine.default_names())


def test_alphas_that_know_something_too_early_are_named():
    from veyra.research.not_tradable import (
        NOT_POINT_IN_TIME,
        READS_FUTURE,
        REJECTIONS_SEEN_LATER,
        not_point_in_time,
    )

    diagnoses = {n for n, a in combine.REGISTRY.items() if "the edit lag is known only today" in
                 a.description or "reads the future, not tradable" in a.description
                 or "DIAGNOSTIC (decision 2, not tradable" in a.description}  # fmt: skip
    assert diagnoses == READS_FUTURE
    assert all(any(n == k or n.startswith(k + "__") for n in combine.REGISTRY)
               for k in NOT_POINT_IN_TIME)  # fmt: skip
    assert "volume" in not_point_in_time("dx_sp500_event_path__h21")
    assert not_point_in_time("mom_12_1") is None
    assert set(combine.REGISTRY) >= REJECTIONS_SEEN_LATER
    main = "r2_al1_fda_decision_reaction_drift"
    assert "FDA" in not_point_in_time(main) and "FDA" in not_point_in_time(main + "__nomap")
    assert not_point_in_time(main + "__ap") is None  # approvals alone
