"""Fixes from the correctness audit of 2026-12-16: decisions at 15:30 never see the close of
their session (forecast coefficients, costs, volatility scaling), smoothed scores expire, the
trial hash tells closure-built variants apart and every evaluation counts as a trial, the
fundamentals cache follows the panel file, and tests never write into the real data root.
Synthetic data only."""

from __future__ import annotations

import os
import warnings
from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import combine, costs, evaluate, fund, ops
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

RNG = np.random.default_rng(11)


def _panel(T: int = 300, N: int = 80) -> Panel:
    ret = RNG.normal(0, 0.02, (T, N))
    logp = np.cumsum(np.log1p(ret), 0)
    member = np.ones((T, N), bool)
    return Panel(
        dates=(np.datetime64("2011-06-01") + np.arange(T)).astype("datetime64[D]"),
        ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=np.exp(RNG.normal(18, 1, (T, N))), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)),
        cik=[None] * N, formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _changed_at(p: Panel, t: int) -> Panel:
    """``p`` with session t's return, close and dollar volume changed."""
    ret, dv, close = p.ret.copy(), p.dv.copy(), p.close.copy()
    ret[t] += 0.1
    dv[t] *= 3
    close[t] *= 1.1
    return Panel(**{**vars(p), "ret": ret, "dv": dv, "close": close})


# --------------------------------------------------------------------------- close of t


def test_forecast_ignores_the_close_of_its_row():
    """The forecast of row t (decided at 15:30 of t) does not move when the return of t,
    which closes at t, changes: before 2026-12-17 the coefficients known at t used it."""
    rng = np.random.default_rng(3)
    K, R, N = 2, 260, 150
    Z = rng.normal(size=(K, R, N)).astype(np.float32)
    ret = 0.002 * np.vstack([np.zeros((1, N)), Z[0, :-1]]) + rng.normal(0, 0.02, (R, N))
    univ, sus = np.ones((R, N), bool), np.zeros((R, N), bool)
    sic = rng.integers(0, 5, size=(R, N)).astype(np.int16)
    cfg = combine.Config(horizon=3, coef_halflife=50, min_obs=30)
    t = 200
    f, _ = combine.forecast(Z, combine.target(ret, sus, univ, sic, 3, R - 1), univ, cfg)
    ret2 = ret.copy()
    ret2[t:] = rng.normal(0, 0.5, ret2[t:].shape)
    f2, _ = combine.forecast(Z, combine.target(ret2, sus, univ, sic, 3, R - 1), univ, cfg)
    np.testing.assert_array_equal(f[: t + 1], f2[: t + 1])
    assert not np.allclose(f[t + 1 :], f2[t + 1 :])


def test_cost_model_uses_the_previous_session():
    p = _panel()
    t = 250
    p2 = _changed_at(p, t)
    a, b = costs.model(p), costs.model(p2)
    for k in ("spread", "impact"):
        np.testing.assert_array_equal(a[k][: t + 1], b[k][: t + 1], err_msg=k)
        assert not np.allclose(a[k][t + 1], b[k][t + 1]), k


def test_inverse_vol_and_combiner_variance_use_the_previous_session():
    p = _panel()
    t = 250
    p2 = _changed_at(p, t)
    for f in (evaluate.inverse_vol, combine.variance):
        a, b = f(Ctx(p, fund={})), f(Ctx(p2, fund={}))
        np.testing.assert_array_equal(a[: t + 1], b[: t + 1], err_msg=f.__name__)
        assert not np.allclose(a[t + 1], b[t + 1], equal_nan=True), f.__name__


# --------------------------------------------------------------------------- EWMA gaps


def test_smoothed_score_expires_after_two_halflives():
    p = _panel(T=200, N=60)
    x = np.full(p.ret.shape, np.nan)
    x[:100] = RNG.normal(size=(100, p.N))
    x[100:, :30] = RNG.normal(size=(100, 30))  # names 30.. lose their score at row 100
    ctx = Ctx(p, fund={})
    h = 5
    assert evaluate.max_gap(h) == 10 and evaluate.max_gap(0.4) == 1
    w = evaluate.weights(x, ctx, "market", h)
    gap = evaluate.max_gap(h)
    # carried through the gap, then dropped
    assert np.all(w[100 + gap - 1, 30:] != 0) and np.all(np.isfinite(w[100 + gap - 1, 30:]))
    assert np.all(np.nan_to_num(w[100 + gap :, 30:]) == 0)
    assert np.all(w[150, :30] != 0)


# --------------------------------------------------------------------------- trial hash


def _closure_alpha(k: int, name: str = "t_grid") -> Alpha:
    def fn(p, c):
        return ops.ts_sum(p.ret, k)

    return Alpha(name, "T", "-", "grid", fn)


def _from_source(body: str, helper: str) -> Alpha:
    g = {"__name__": "veyra.research.alphas._hash_probe", "np": np}
    exec(helper, g)  # noqa: S102 - a helper whose body changes between two versions
    exec(body, g)  # noqa: S102
    return Alpha("t_helper", "T", "-", "helper", g["fn"])


def test_config_hash_covers_closures_defaults_and_helpers():
    h = evaluate.config_hash
    assert h(_closure_alpha(5), (0,)) != h(_closure_alpha(10), (0,))
    assert h(_closure_alpha(5), (0,)) == h(_closure_alpha(5), (0,))  # deterministic

    def with_default(w):
        def fn(p, c, w=w):
            return ops.ts_sum(p.ret, w)

        return Alpha("t_default", "T", "-", "d", fn)

    assert h(with_default(3), (0,)) != h(with_default(4), (0,))
    body = "def fn(p, c):\n    return helper(p.ret)\n"
    one = _from_source(body, "def helper(x):\n    return x * 2\n")
    two = _from_source(body, "def helper(x):\n    return x * 3\n")
    assert h(one, (0,)) != h(two, (0,))
    # a captured array is hashed by content
    a1, a2 = np.zeros((3, 4)), np.ones((3, 4))
    assert h(Alpha("t", "T", "-", "", lambda p, c: a1), (0,)) != h(
        Alpha("t", "T", "-", "", lambda p, c: a2), (0,)
    )


@pytest.fixture
def registry(tmp_path, monkeypatch):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    monkeypatch.setattr(evaluate, "_git_rev", lambda: "test")
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 9, 1), date(2012, 3, 1)))
    return reg


def test_reruns_are_appended_and_counted(registry):
    p = _panel()
    ctx = Ctx(p, fund={})
    evs = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for k in (5, 10, 5):  # the third run repeats the first configuration
            a = _closure_alpha(k)
            a = Alpha(a.name, a.family, a.idea, a.description, a.fn, "market")
            ev = evaluate.evaluate(a, p, ctx, "is", halflives=(0, 2))
            evaluate._record(ev, (0, 2))
            evs.append(ev)
    runs = pl.read_parquet(evaluate.RUNS_PATH)
    assert runs.height == 6 and runs["config"].n_unique() == 2
    assert evaluate.trials("is").height == 6  # every evaluation is a trial
    assert evaluate.trial_counts("is") == {
        "n_trials": 6, "prior_u1000_is": evaluate.PRIOR_U1000_IS_TRIALS,
    }  # fmt: skip
    line = evaluate.trial_line("is")
    assert "**6**" in line and "11,336" in line
    summ = pl.read_parquet(registry / "summary_is.parquet")
    assert summ.height == 3  # nothing dropped
    latest = evaluate.summary("is")
    assert latest.height == 1
    assert latest["created"][0] == summ["created"][-1]
    assert latest["sharpe_net"][0] == pytest.approx(evs[-1].summary["sharpe_net"])


# --------------------------------------------------------------------------- caches


def test_fund_cache_is_stale_when_the_panel_file_is_another(tmp_path, monkeypatch):
    item = tmp_path / "mcap.npy"
    np.save(item, np.zeros(1))
    pf = tmp_path / "panel.npz"
    pf.write_bytes(b"x")
    monkeypatch.setattr(fund, "_panel_file", lambda: pf)
    os.utime(pf, (2e9, 2e9))
    assert pf in fund._sources()
    assert not fund._fresh(item)  # nobody wrote down what it was made from
    fund.write_text(fund._made_from(item), fund._stamp())
    assert fund._fresh(item)
    for t in (3e9, 1e9):  # the panel was rebuilt, or an older one renamed into its place
        os.utime(pf, (t, t))
        assert not fund._fresh(item)
    os.utime(pf, (2e9, 2e9))
    assert fund._fresh(item)
    item.unlink()
    assert not fund._fresh(item)


def test_fund_arrays_are_made_again_after_an_exchange_of_their_table(tmp_path, monkeypatch):
    from veyra.sec import fundamentals

    table, made = tmp_path / "table.parquet", []
    table.write_bytes(b"x")
    monkeypatch.setattr(fund, "_dir", lambda p: tmp_path / "fund")
    monkeypatch.setattr(fund, "_sources", lambda: [table])
    monkeypatch.setattr(fundamentals, "panel_arrays", lambda p, items: made.append(list(items)) or {
        it: np.full(2, len(made)) for it in items})  # fmt: skip
    fund.ensure(None, ["a", "b"])
    fund.ensure(None, ["a", "b"])
    assert made == [["a", "b"]]
    os.utime(table, (1e9, 1e9))
    fund.ensure(None, ["a"])
    assert made == [["a", "b"], ["a"]]
    assert np.load(tmp_path / "fund" / "a.npy").tolist() == [2, 2]
    fund.ensure(None, ["a", "b"])
    assert made[2:] == [["b"]]


def test_the_data_folder_is_spelled_as_on_the_disk(tmp_path):
    d = tmp_path / "Data"
    d.mkdir()
    real = config.spelled(d)
    assert str(real).endswith("Data")
    if os.name == "nt":  # the panel's stamp holds these paths
        for other in (str(d).lower(), str(d).upper(), d.as_posix().lower()):
            assert str(config.spelled(other)) == str(real)
        assert str(config.spelled("c:/nowhere/x")).startswith("C:")
    link = tmp_path / "link"
    try:
        link.symlink_to(d, target_is_directory=True)
    except OSError:
        return
    assert config.spelled(link).name == "link"


def test_tests_cannot_write_into_the_real_data_root():
    probe = config.DATA_DIR / "__veyra_guard_probe__" / "x.npy"  # never created
    with pytest.raises(PermissionError, match="real data root"):
        np.save(probe, np.zeros(1))
    with pytest.raises(PermissionError, match="real data root"):
        probe.parent.mkdir(parents=True)
    assert not probe.parent.exists()


def test_ownership_quarter_mcaps_stop_at_the_development_end(tmp_path, monkeypatch):
    from veyra.links import ownership
    from veyra.research import panel

    path = tmp_path / "mcap.parquet"
    pl.DataFrame({
        "security_id": ["A", "A"], "period": [date(2023, 12, 31), date(2024, 3, 31)],
        "mcap": [1.0, 2.0],
    }).write_parquet(path)  # fmt: skip
    monkeypatch.setattr(ownership, "MCAP_PATH", path)
    monkeypatch.setattr(ownership, "_inputs_changed", lambda: False)
    out = ownership.quarter_mcaps()
    assert out["period"].max() <= panel.DEV_END
    asked = {}

    def load(end=panel.DEV_END, **k):
        asked["end"] = end
        raise RuntimeError("stop")

    monkeypatch.setattr(panel, "load", load)
    with pytest.raises(RuntimeError, match="stop"):
        ownership.quarter_mcaps(refresh=True)
    assert asked["end"] == panel.DEV_END
