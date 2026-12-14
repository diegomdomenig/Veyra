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


# --------------------------------------------------------------------------- pseudo-holdout


def test_finalists_are_frozen_and_named_like_their_in_sample_trials():
    from dataclasses import replace

    from veyra.research import combine

    assert len(strategies.DX_NET) == 70 and len(set(strategies.DX_NET)) == 70
    for name, fz in strategies.FINALISTS.items():
        assert fz.is_label == name and fz.names == strategies.DX_NET
        assert fz.kind in ("pipeline", "opt") and fz.fill in ("moc", "vwap")
        if fz.kind == "opt":
            cfg = replace(combine.Config(), horizon=fz.horizon, kappa=fz.kappa,
                          tag=f"_{fz.tag}_{fz.method}")  # fmt: skip
            assert "strategy" + cfg.label().removeprefix("combiner") + f"_x1530{fz.fill}" == name
        else:
            assert fz.halflife is not None
            assert name == f"strategy_{fz.tag}_{fz.method}_x1530{fz.fill}_pipeline_h{fz.horizon}"


def test_ph_run_needs_allow_ph_and_runs_once(tmp_path, monkeypatch):
    from veyra import config
    from veyra.research import ph

    name = next(iter(strategies.FINALISTS))
    with pytest.raises(PermissionError):
        strategies.run_ph(name)
    monkeypatch.setattr(config, "REPORTS_DIR", tmp_path)
    monkeypatch.setattr(ph, "commit", lambda: "abc1234")
    yr = {"sharpe_gross": 1.0, "sharpe_net": 0.5}
    ph.log_ph_run(name, gross={"sharpe": 1.0}, net={"sharpe": 0.5}, by_year={2020: yr, 2021: yr})
    with pytest.raises(ph.AlreadyRun):
        strategies.run_ph(name, allow_ph=True)


def test_book_with_a_fixed_neutrality_scale():
    from veyra.research import combine

    rng = np.random.default_rng(0)
    R, N = 30, 80
    inp = combine.Inputs(
        lo=0, f=rng.normal(0, 1e-3, (R, N)), s2=rng.uniform(1e-4, 4e-4, (R, N)),
        hs=np.full((R, N), 5e-4), im=np.full((R, N), 1e-3), ret=rng.normal(0, 0.02, (R, N)),
        univ=np.ones((R, N), bool), sic=rng.integers(0, 5, (R, N)), X=rng.normal(size=(3, R, N)),
    )  # fmt: skip
    cfg = combine.Config(iters=50)
    W = combine.run_book(inp, cfg, 10.0)
    assert np.array_equal(W, combine.run_book(inp, cfg, 10.0, med_s2=combine.median_s2(inp)))
    assert not np.allclose(W, combine.run_book(inp, cfg, 10.0, med_s2=1e-2), rtol=1e-6, atol=0)


def test_composites_cover_the_frozen_alphas_once():
    from veyra.research import composites as cx

    flat = lambda cs: [a for c in cs for a in c]  # noqa: E731
    assert sorted(flat(cx.COMPOSITES_ALL)) == sorted(strategies.DX_NET)
    both = flat(cx.COMPOSITES_FAST) + flat(cx.COMPOSITES_SLOW)
    assert sorted(both) == sorted(strategies.DX_NET)
    for cs in (cx.COMPOSITES_ALL, cx.COMPOSITES_FAST, cx.COMPOSITES_SLOW):
        w = cx.weights(cs)
        assert np.isclose(sum(w.values()), 1.0)
        for c in cs:  # every composite carries the same total weight
            assert np.isclose(sum(w[a] for a in c), 1 / len(cs))
    with pytest.raises(ValueError, match="more than one"):
        cx.weights((("a", "b"), ("b",)))


def test_composite_strategies_are_frozen():
    for name, cs in strategies.COMPOSITE_STRATEGIES.items():
        assert np.isclose(sum(b.share for b in cs.books), 1.0)
        assert np.isfinite(cs.is_net_model), name
        assert name.startswith("strategy_dx_net_") and f"x1530{cs.fill}" in name


def test_holdout_run_refused_when_sealed():
    name = next(iter(strategies.COMPOSITE_STRATEGIES))
    with pytest.raises(PermissionError, match="sealed"):
        strategies.run_composite(name, allow_ho=True)
