import numpy as np
import pytest

from veyra.research import strategies


def _dates(n, start="2011-06-01"):
    d = np.arange(np.datetime64(start, "D"), np.datetime64(start, "D") + np.timedelta64(3 * n, "D"))
    d = d[np.isin(d.astype("datetime64[D]").view("int64") % 7, [0, 1, 4, 5, 6])]  # 5 a week
    return d[:n]


def test_refit_rows_first_and_new_years():
    d = _dates(600)
    rows = strategies.refit_rows(d, 100)
    assert rows[0] == 100
    years = d.astype("datetime64[Y]")
    for r in rows[1:]:
        assert years[r] != years[r - 1] and r > 100
    assert len(rows) == 1 + len(set(years[100:].tolist())) - 1


@pytest.fixture
def small_gbm(monkeypatch):
    monkeypatch.setitem(strategies.GBM_PARAMS, "min_data_in_leaf", 20)
    monkeypatch.setitem(strategies.GBM_PARAMS, "num_threads", 1)
    monkeypatch.setattr(strategies, "GBM_ROUNDS", 30)
    monkeypatch.setattr(strategies, "GBM_SAMPLE", 0.5)


def test_gbm_learns_a_signal_and_starts_at_first(small_gbm):
    rng = np.random.default_rng(0)
    K, R, N = 3, 500, 120
    Z = rng.normal(size=(K, R, N)).astype(np.float32)
    y = 0.01 * Z[0] + 0.005 * rng.normal(size=(R, N))
    univ = np.ones((R, N), dtype=bool)
    f = strategies.gbm_forecast(Z, y, univ, _dates(R), first=300, lag=1)
    assert np.isnan(f[:300]).all() and np.isfinite(f[300:]).all()
    c = np.corrcoef(f[300:].ravel(), Z[0, 300:].ravel())[0, 1]
    assert c > 0.8


def test_gbm_never_trains_on_unknown_targets(small_gbm, monkeypatch):
    import lightgbm as lgb

    seen = []
    real = lgb.train

    def spy(params, ds, rounds):
        seen.append(ds.get_label().copy())
        return real(params, ds, rounds)

    monkeypatch.setattr(lgb, "train", spy)
    rng = np.random.default_rng(1)
    K, R, N = 2, 400, 100
    Z = rng.normal(size=(K, R, N)).astype(np.float32)
    y = rng.normal(size=(R, N)) * 0.01
    first, lag = 250, 5
    y[first - lag + 1 :] = 99.0  # targets not yet known at the first fit
    strategies.gbm_forecast(Z, y, np.ones((R, N), dtype=bool), _dates(R, "2011-01-03"),
                            first=first, lag=lag)  # fmt: skip
    assert seen and np.all(seen[0] < 1.0)
