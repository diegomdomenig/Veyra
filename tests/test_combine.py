import numpy as np

from veyra.research import combine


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
