"""Strategy 1 (``veyra.research.strategy_ml``) on synthetic panels with a planted signal: the
walk-forward never learns from targets unknown at the refit, the target is aligned with the
library's timing, nothing after 2023 is read, and the borrow rules hold."""

from __future__ import annotations

import os
import re
import threading
import time
from dataclasses import replace
from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import borrow, combine, evaluate, library, strategies
from veyra.research import strategy_ml as sm
from veyra.research.alphas import Ctx
from veyra.research.panel import Panel

NAMES = ["sig", "noise", "sparse"]
SMALL_XGB = {"max_depth": 2, "learning_rate": 0.1, "n_estimators": 30, "min_child_weight": 50,
             "subsample": 0.8, "colsample_bytree": 1.0, "reg_lambda": 1.0}  # fmt: skip


def _sessions(start: str, end: str) -> np.ndarray:
    d = np.arange(np.datetime64(start, "D"), np.datetime64(end, "D") + np.timedelta64(1, "D"))
    return d[np.is_busday(d)]


def _world(tmp_path, start="2011-09-01", end="2015-12-31", N=150, beta=0.004, same_day=False,
           seed=0):  # fmt: skip
    """(panel, ctx, scores dir): feature "sig" at row t earns ``beta`` per unit in the return
    of row t+1 (or, ``same_day``, of row t itself: already realised, so worthless)."""
    rng = np.random.default_rng(seed)
    dates = _sessions(start, end)
    T = len(dates)
    sig = rng.normal(size=(T, N))
    ret = 0.02 * rng.normal(size=(T, N))
    if same_day:
        ret += beta * sig
    else:
        ret[1:] += beta * sig[:-1]
    ret = ret.astype(np.float32)
    member = rng.random((T, N)) > 0.03
    dv = np.exp(rng.normal(18, 1, (1, N))).repeat(T, 0).astype(np.float32)
    logp = np.cumsum(np.log1p(ret.astype(np.float64)), 0)
    p = Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp, dv=dv,
        suspect=np.zeros((T, N), bool), member=member, primary=member.copy(),
        sic2=np.tile((np.arange(N) % 6 + 20).astype(np.int16), (T, 1)), cik=[None] * N,
        formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
    )  # fmt: skip
    ctx = Ctx(p, start_row=int(np.searchsorted(dates, np.datetime64("2012-01-03"))),
              fund={"mcap": dv.astype(np.float64) * 100})  # fmt: skip
    sparse = sig + rng.normal(size=(T, N))
    sparse[rng.random((T, N)) < 0.3] = np.nan
    d = tmp_path / "scores"
    for name, x in zip(NAMES, (sig, rng.normal(size=(T, N)), sparse), strict=True):
        library.save_score(name, x.astype(np.float32), ctx, scores_dir=d)
    return p, ctx, d


def _data(p, ctx, d, names=NAMES) -> sm.Data:
    data = sm.setup(names, p=p, ctx=ctx, scores_dir=d)
    data.rate = np.full(p.ret.shape, borrow.GC_RATE, dtype=np.float32)
    data.listed = np.zeros(p.ret.shape, bool)
    return data


def _spec(model="xgb", **kw) -> sm.Spec:
    params = SMALL_XGB if model == "xgb" else {}
    kw = {"first_test_year": 2014, "sample": 0.5, "features": tuple(NAMES)} | kw
    return sm.Spec.make(model, params, **kw)


@pytest.fixture(autouse=True)
def _tmp_outputs(tmp_path, monkeypatch):
    monkeypatch.setattr(evaluate, "current_panel", lambda: "synthetic")
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path / "registry")
    monkeypatch.setattr(evaluate, "RUNS_PATH", tmp_path / "registry" / "runs.parquet")
    monkeypatch.setattr(sm, "OUT_DIR", tmp_path / "strategy1")
    monkeypatch.setattr(sm, "RESULTS", tmp_path / "strategy1" / "results.parquet")


@pytest.fixture(scope="module")
def world(tmp_path_factory):
    return _world(tmp_path_factory.mktemp("world"))


def _ic(d: sm.Data, f: np.ndarray, spec: sm.Spec) -> float:
    first = d.row(spec.first_test_year)
    yz = sm.target(d, spec.horizon)[0]
    return float(np.nanmean(evaluate.rank_ic(f[first:], yz[first:], d.lay.valid[first:])))


# --------------------------------------------------------------------------- spec and features


def test_feature_set_is_the_owners_list():
    doc = (config.PROJECT_ROOT / "docs/alpha_research/strategy1_features.md").read_text("utf-8")
    listed = re.findall(r"^\| \d+ \| \w+ \| `(r2_\w+)` \|", doc, flags=re.M)
    assert tuple(listed) == sm.FEATURE_SETS["strategy1"] and len(listed) == 35


def test_spec_round_trip_label_and_holdout_years_refused():
    s = sm.Spec.make("xgb", sm.XGB_CENTRE, horizon=5, seed=2)
    assert sm.Spec.from_json(s.to_json()) == s
    assert s.label() == "strategy1_xgb_h5_cs0.7_lr0.05_d4_mcw4000_n300_l10_ss0.7_s2"
    assert replace(s, features=s.features[:-1]).label().startswith("strategy1_k34x")
    with pytest.raises(PermissionError, match="holdout"):
        sm.Spec.make("xgb", first_test_year=2024)
    with pytest.raises(ValueError, match="unknown model"):
        sm.Spec.make("nn")


def test_features_are_clipped_z_scores_in_the_universe_layout(world):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    assert d.Z.shape == (3, d.hi - d.lo + 1, d.lay.valid.shape[1]) and d.Z.dtype == np.float32
    assert np.nanmax(np.abs(d.Z)) <= 3.0 + 1e-6
    assert np.isnan(d.Z[:, ~d.lay.valid]).all()
    share_nan = np.isnan(d.Z[2][d.lay.valid]).mean()
    assert 0.25 < share_nan < 0.35  # the sparse score's gaps stay missing
    t = 100
    row = d.Z[0, t, d.lay.valid[t]]
    assert abs(row.mean()) < 1e-5 and abs(row.std() - 1) < 0.02
    cov = sm.coverage(d)
    assert cov["sig"].to_numpy() == pytest.approx(cov["universe"].to_numpy())


# --------------------------------------------------------------------------- target and timing


def test_target_is_the_next_sessions_return_z_scored(world):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    for H in (1, 5):
        yz, yr = sm.target(d, H)
        assert np.nanmax(np.abs(yz)) <= 3.0 + 1e-6
        R = yz.shape[0]
        assert (
            np.isnan(yz[R - H :]).all() and np.isfinite(yz[R - H - 1][d.lay.valid[R - H - 1]]).all()
        )
        t = 300
        o = d.lay.valid[t]
        cols = d.lay.cols[t, o].astype(int)
        fwd = p.ret[d.lo + t + 1 : d.lo + t + 1 + H][:, cols].mean(axis=0)
        assert np.corrcoef(fwd, yr[t, o])[0, 1] > 0.97  # industry-demeaned, clipped
        assert np.corrcoef(yr[t, o], yz[t, o])[0, 1] > 0.99


def test_xgb_learns_the_planted_signal_from_the_first_test_year(world):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    s = _spec()
    f = sm.fit_predict(d, s)
    first = d.row(2014)
    assert np.isnan(f[:first]).all()
    assert np.isfinite(f[first:][d.lay.valid[first:]]).all()
    assert _ic(d, f, s) > 0.08


def test_accuracy_collapses_without_a_real_signal(tmp_path):
    # the feature explains the return of its own session, already realised at the decision
    p, ctx, sd = _world(tmp_path, same_day=True, beta=0.02)
    d = _data(p, ctx, sd)
    for s in (_spec(), _spec("linear")):
        assert abs(_ic(d, sm.fit_predict(d, s), s)) < 0.02
    # randomised features: the planted signal is shuffled across names within each session
    p, ctx, sd = _world(tmp_path / "b")
    d = _data(p, ctx, sd)
    rng = np.random.default_rng(3)
    for t in range(d.Z.shape[1]):
        o = np.nonzero(d.lay.valid[t])[0]
        d.Z[:, t, o] = d.Z[:, t, rng.permutation(o)]
    s = _spec()
    assert abs(_ic(d, sm.fit_predict(d, s), s)) < 0.02


@pytest.mark.parametrize("H", [1, 5])
def test_tree_fits_learn_only_targets_known_at_the_refit(world, monkeypatch, H):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    s = _spec(horizon=H, sample=1.0)
    first = d.row(2014)
    yz, yr = sm.target(d, H)
    yz = yz.copy()
    yz[first - H - 1][d.lay.valid[first - H - 1]] = 50.0  # known at the first refit (purge H+1)
    yz[first - H :][d.lay.valid[first - H :]] = 99.0  # not yet known
    d.targets[(H, "industry")] = (yz, yr)
    seen = []
    fit, predict = sm._tree_fit(s)
    monkeypatch.setattr(sm, "_tree_fit", lambda spec: (lambda X, y: seen.append(y) or fit(X, y),
                                                       predict))  # fmt: skip
    sm.fit_predict(d, s)
    assert seen and (seen[0] == 50.0).any() and not (seen[0] == 99.0).any()
    assert len(seen) == 2  # refits at the first sessions of 2014 and 2015


def test_linear_fit_ignores_targets_unknown_at_the_refit(world):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    s = _spec("linear", horizon=5)
    first, nxt = d.row(2014), d.row(2015)
    f = sm.fit_predict(d, s)
    yz, yr = sm.target(d, 5)
    bad = yz.copy()
    bad[first - 5 :] = np.where(d.lay.valid[first - 5 :], 9.0, np.nan)
    d.targets[(5, "industry")] = (bad, yr)
    d.grams.clear()
    g = sm.fit_predict(d, s)
    np.testing.assert_array_equal(f[first:nxt], g[first:nxt])
    assert not np.allclose(f[nxt:], g[nxt:], equal_nan=True)


def test_ew_is_the_mean_with_missing_as_zero(world):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    s = _spec("ew")
    f = sm.fit_predict(d, s)
    first = d.row(2014)
    t = first + 10
    o = d.lay.valid[t]
    np.testing.assert_allclose(f[t, o], np.nan_to_num(d.Z[:, t, o]).sum(0) / 3, rtol=1e-6)
    assert np.isnan(f[:first]).all() and _ic(d, f, s) > 0.05


def test_nothing_after_2023_is_read(tmp_path):
    p, ctx, sd = _world(tmp_path, start="2021-06-01", end="2024-03-28")
    s = _spec(first_test_year=2023)

    def run(p, ctx, sd):
        d = _data(p, ctx, sd)
        assert d.dates[-1] <= np.datetime64("2023-12-31")
        f = sm.fit_predict(d, s)
        lib = sm.library_books(d, f, d.row(2023), (0,))[0]
        return f, sm.target(d, 1)[0], lib["net"]

    a = run(p, ctx, sd)
    late = p.dates >= np.datetime64("2024-01-01")
    p2 = replace(p, ret=p.ret.copy())
    p2.ret[late] = np.random.default_rng(9).normal(0, 0.1, p2.ret[late].shape)
    ctx2 = Ctx(p2, start_row=0, fund={"mcap": p.dv.astype(np.float64) * 100})
    b = run(p2, ctx2, sd)
    for x, y in zip(a, b, strict=True):
        np.testing.assert_array_equal(x, y)
    with pytest.raises(PermissionError, match="sealed"):
        sm.setup(NAMES, holdout=True, allow_ho=True, p=p, ctx=ctx, scores_dir=sd)


def test_trade_profile_of_a_hand_built_book(world):
    """Names held, opened, closed and flipped, trades by size, legs, concentration, hard to
    borrow and volume participation on a four-session book whose trades are known."""
    p, ctx, _ = world
    a, N = 100, p.ret.shape[1]
    bt = slice(a, a + 4)
    ret = p.ret.copy()
    ret[bt] = 0.0
    ret[a + 1, 0] = 0.10
    rate = np.full(p.ret.shape, borrow.GC_RATE, dtype=np.float32)
    rate[:, 2] = borrow.HTB_RATE
    d = SimpleNamespace(p=replace(p, ret=ret), ctx=ctx, rate=rate)
    W = np.zeros((4, N), dtype=np.float32)
    W[0, :2] = W[1, :2] = (0.5, -0.5)
    W[2, :4] = W[3, :4] = (-0.25, 0.0, -0.25, 0.5)
    pr = sm.trade_profile(d, W, bt)
    r1 = float(ret[a + 1, 0])
    assert pr["n_long"].tolist() == [0, 1, 1, 1] and pr["n_short"].tolist() == [0, 1, 1, 2]
    assert np.allclose(pr["long"][1:], 0.5) and np.allclose(pr["short"][1:], 0.5)
    assert pr["opened"].tolist() == [0, 2, 0, 2]
    assert pr["closed"].tolist() == [0, 0, 0, 1]
    assert pr["flipped"].tolist() == [0, 0, 0, 1]
    # close 1 (row 2): only S0 trades, back from 0.5 * (1 + r) to 0.5 ($500k at $10M)
    assert pr["traded"].tolist() == [0, 2, 1, 4]
    assert pr["traded_1000"].tolist() == [0, 2, 1, 4] and pr["traded_5000"].tolist() == [0, 2, 1, 4]
    # close 2 (row 3): trades of 0.75, 0.5, 0.5 and 0.25 of $10M
    assert pr["trade_p50"][3] == pytest.approx(5e6) and pr["trade_p50"][2] == pytest.approx(
        0.5 * r1 * sm.AUM
    )
    assert pr["trade_p90"][3] == pytest.approx(np.quantile([7.5e6, 5e6, 5e6, 2.5e6], 0.9))
    assert pr["trade_p50"][0] == 0.0
    assert pr["n50"].tolist() == [0, 1, 1, 2] and pr["n90"].tolist() == [0, 2, 1, 4]
    assert pr["pnl_long"][1] == pytest.approx(0.5 * r1) and pr["pnl_short"][1] == 0.0
    assert np.allclose(pr["max_pos"][1:], 0.5) and np.allclose(pr["top10"][1:], 1.0)
    assert pr["htb_short"].tolist() == [0.0, 0.0, 0.0, 0.25]
    adv0 = float(np.mean(p.dv[a - borrow.ADV_WINDOW : a + 1, 0]))  # dv is flat over time
    assert pr["part_max"][2] == pytest.approx(0.5 * r1 * sm.AUM / adv0, rel=1e-5)
    u = ctx.univ[a + 1]
    assert pr["mkt"][1] == pytest.approx(r1 * u[0] / u.sum())
    assert pr["mkt"][2] == 0.0


def test_holdout_run_refused_when_sealed(tmp_path):
    with pytest.raises(PermissionError, match="sealed"):
        sm.run_holdout(tmp_path / "frozen.json", allow_ho=True)


# --------------------------------------------------------------------------- borrow


def test_threshold_lists_bind_from_their_known_session():
    dates = _sessions("2020-01-06", "2020-01-17")
    known = [
        dates[2].item(),
        date(2020, 1, 11),
        dates[3].item(),
        (dates[-1] + np.timedelta64(5, "D")).item(),
    ]
    df = pl.DataFrame({"security_id": ["A", "B", "Z", "A"], "known": known})
    on = borrow.on_sessions(df, dates, ["A", "B"], "known")
    assert on.sum() == 2 and on[2, 0]
    assert on[np.searchsorted(dates, np.datetime64("2020-01-13")), 1]  # Saturday -> Monday


def test_borrow_rate_and_charge():
    si = np.array([[0.0, 20.0, 5.0, np.nan]])
    r = borrow.rate_from(
        si, np.array([[100.0, 100.0, 100.0, 100.0]]), np.array([[1, 10, 0.4, 1.0]])
    )
    np.testing.assert_allclose(
        r, [[borrow.GC_RATE, borrow.HTB_RATE, borrow.HTB_RATE, borrow.GC_RATE]]
    )
    W = np.array([[0.5, -0.5], [0.2, -0.3], [0.0, 0.0]])
    rate = np.array([[0.005, 0.04]] * 3)
    np.testing.assert_allclose(borrow.charge(W, rate), [0, 0.5 * 0.04 / 252, 0.3 * 0.04 / 252])


def test_borrow_rates_use_shares_and_volume_known_before_the_session(monkeypatch):
    from veyra.research.alphas.dx import fl_short

    T = 30
    p = Panel(
        dates=_sessions("2019-01-02", "2019-03-01")[:T], ids=["A", "B"],
        ret=np.zeros((T, 2), np.float32), logp=np.zeros((T, 2)), dv=np.ones((T, 2), np.float32),
        suspect=np.zeros((T, 2), bool), member=np.ones((T, 2), bool), primary=np.ones((T, 2), bool),
        sic2=np.full((T, 2), 20, np.int16), cik=[None, None], formation=np.zeros(T, bool),
        close=np.full((T, 2), 10, np.float32), volume=np.tile(np.float32([1.0, 0.4]), (T, 1)),
    )  # fmt: skip
    ctx = Ctx(p, fund={"mcap": np.full((T, 2), 1000.0)})  # 100 shares
    monkeypatch.setattr(fl_short, "short_interest", lambda p_, c_: np.tile([20.0, 5.0], (T, 1)))
    r = borrow.rates(p, ctx)
    assert r[0, 0] == borrow.GC_RATE and (r[1:, 0] == borrow.HTB_RATE).all()  # 20% of shares
    first = borrow.ADV_WINDOW // 2  # 12.5 days to cover once the volume mean exists, a session late
    assert (r[:first, 1] == borrow.GC_RATE).all() and (r[first:, 1] == borrow.HTB_RATE).all()


def test_no_new_shorts_on_threshold_names():
    W = np.array([[0.1, -0.2, 0.3], [0.1, -0.4, -0.3], [0.1, -0.1, -0.5], [0.0, -0.3, 0.2]])
    ret = np.zeros_like(W)
    ret[1, 1] = 0.5  # the short loses: its drifted weight is -0.3
    restricted = np.zeros(W.shape, bool)
    restricted[1:, 1] = restricted[1:, 2] = True
    out = borrow.no_new_shorts(W, ret, restricted)
    np.testing.assert_allclose(out[:, 0], W[:, 0])
    np.testing.assert_allclose(out[:, 1], [-0.2, -0.3, -0.1, -0.1])  # held or cut, never added
    np.testing.assert_allclose(out[:, 2], [0.3, 0.0, 0.0, 0.2])  # never opened


def test_optimiser_never_adds_to_restricted_shorts():
    rng = np.random.default_rng(0)
    R, N = 40, 80
    no_short = np.zeros((R, N), bool)
    no_short[10:, :20] = True
    inp = combine.Inputs(
        lo=0, f=rng.normal(0, 1e-3, (R, N)), s2=rng.uniform(1e-4, 4e-4, (R, N)),
        hs=np.full((R, N), 5e-4), im=np.full((R, N), 1e-8), ret=rng.normal(0, 0.02, (R, N)),
        univ=np.ones((R, N), bool), sic=rng.integers(0, 5, (R, N)), X=rng.normal(size=(3, R, N)),
        no_short=no_short,
    )  # fmt: skip
    W = combine.run_book(inp, combine.Config(iters=80), 1.0)
    drift = np.vstack([np.zeros(N), W[:-1] * (1 + inp.ret[1:])])
    assert (W[no_short] >= np.minimum(drift[no_short], 0) - 1e-12).all()
    free = combine.run_book(replace(inp, no_short=None), combine.Config(iters=80), 1.0)
    drift = np.vstack([np.zeros(N), free[:-1] * (1 + inp.ret[1:])])
    assert (free[no_short] < np.minimum(drift[no_short], 0) - 1e-6).any()


# --------------------------------------------------------------------------- runs and report


def test_neighbourhood_average():
    g = pl.DataFrame({"a": [1, 1, 2, 2, 3], "b": [1, 2, 1, 2, 1], "m": [1.0, 2, 3, 4, 5]})
    nb = sm_report().neighbourhood(g, ["a", "b"], "m")
    # (1,1): itself, (2,1), (1,2); (2,2): itself, (1,2), (2,1); (3,1): itself, (2,1)
    np.testing.assert_allclose(nb, [2.0, 7 / 3, 13 / 4, 3.0, 4.0])


def sm_report():
    from veyra.research import strategy_ml_report

    return strategy_ml_report


def test_search_records_trials_results_and_report(world, tmp_path, monkeypatch):
    p, ctx, sd = world
    d = _data(p, ctx, sd)
    monkeypatch.setattr(library, "SCORES_DIR", sd)  # where the results look for the scores
    monkeypatch.setattr(sm, "XGB_CENTRE", SMALL_XGB)
    monkeypatch.setattr(sm, "XGB_COARSE", {"max_depth": (1, 2), "n_estimators": (10, 30),
                                           "min_child_weight": (50,)})  # fmt: skip
    kw = {"first_test_year": 2014, "sample": 0.5, "features": tuple(NAMES)}
    plan = sm.xgb_plan((1,), sm.XGB_CENTRE, sm.XGB_COARSE, ({"subsample": 0.5},), **kw)
    assert len(plan) == 5
    specs = [*plan, *sm.baseline_plan((1,), **kw)[:2]]
    sm.run_specs(d, specs)
    sm.run_specs(d, specs)  # resumes: nothing run twice
    res = pl.read_parquet(sm.RESULTS)
    assert res["label"].n_unique() == 7
    assert set(res["book"]) == {"ic", *(f"lib_h{h}" for h in sm.HALFLIVES)}
    assert set(res["period"]) == {"2014", "2015", "is"}
    runs = pl.read_parquet(evaluate.RUNS_PATH)
    assert runs.height == 7 and runs["alpha"].str.starts_with("strategy1_").all()
    centre = sm.Spec.make("xgb", SMALL_XGB, **kw)
    sm.append_results(sm.evaluate_optimiser(d, centre, (0.5,)))
    seeds = sm.seed_specs([centre.label()], (1,))
    assert seeds[0].seed == 1 and seeds[0].settings == SMALL_XGB
    sm.run_specs(d, seeds)
    out = sm_report().write(out=tmp_path / "report.md")
    text = out.read_text(encoding="utf-8")
    for part in (
        "neighbourhood average",
        "Seed spread",
        "Smoothing against cost",
        "Cost-aware optimiser",
        "Strategy-1 trials recorded in the registry (window `is`): **9**",
    ):
        assert part in text, part
    assert pl.read_parquet(evaluate.RUNS_PATH).height == 9
    monkeypatch.setattr(evaluate, "current_panel", lambda: "rebuilt")
    assert not sm.done() and not sm.result_specs()  # a rebuilt panel starts a new search


# --------------------------------------------------------------------------- results and forecasts


def test_results_appended_at_the_same_time_are_all_kept(monkeypatch):
    """Two runs appending at once: neither loses the other's rows, and a reader waits."""
    real = evaluate.write_parquet_atomic

    def slow(df, path):  # widens the gap between the read and the write
        time.sleep(0.02)
        real(df, path)

    monkeypatch.setattr(evaluate, "write_parquet_atomic", slow)
    errors = []

    def work(k):
        try:
            for i in range(6):
                sm.append_results(pl.DataFrame({"run": [k], "i": [i], "panel": ["synthetic"]}))
                sm.load_results()
        except Exception as e:
            errors.append(e)

    threads = [threading.Thread(target=work, args=(k,)) for k in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors
    assert pl.read_parquet(sm.RESULTS).select("run", "i").n_unique() == 12


def test_rescored_features_make_forecasts_and_results_old(tmp_path, monkeypatch):
    p, ctx, sd = _world(tmp_path)
    monkeypatch.setattr(library, "SCORES_DIR", sd)
    spec = _spec("ew")
    d = _data(p, ctx, sd)
    f = sm.forecast_of(d, spec)
    sm.append_results(sm.evaluate_setting(d, spec, f))
    assert (spec.label(), "ic") in sm.done()
    assert np.array_equal(sm.forecast_of(_data(p, ctx, sd), spec), f, equal_nan=True)

    rng = np.random.default_rng(9)
    library.save_score("sig", rng.normal(size=p.ret.shape).astype(np.float32), ctx, scores_dir=sd)
    st = (sd / "sig.npz").stat()
    os.utime(sd / "sig.npz", ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))  # a coarse clock
    assert not sm.done() and not sm.result_specs()
    d = _data(p, ctx, sd)
    new = sm.forecast_of(d, spec)
    assert np.array_equal(new, sm.fit_predict(d, spec), equal_nan=True)
    assert not np.array_equal(new, f, equal_nan=True)

    sm.append_results(sm.evaluate_setting(d, spec, new))
    assert (spec.label(), "ic") in sm.done()
    rows = pl.read_parquet(sm.RESULTS)
    rows.with_columns(scores=pl.lit(None, pl.String)).write_parquet(sm.RESULTS)
    assert not sm.done()  # no stamp: old
    rows.drop("scores").write_parquet(sm.RESULTS)
    assert not sm.done() and not sm.result_specs()  # a file from before the stamp


def test_grids_of_different_searches_are_kept_apart(world, tmp_path, monkeypatch):
    """Two targets searched on one grid: each has its own tables, averaged over its own
    neighbours; one mixed grid is refused."""
    p, ctx, sd = world
    monkeypatch.setattr(library, "SCORES_DIR", sd)
    monkeypatch.setattr(sm, "XGB_CENTRE", SMALL_XGB)
    monkeypatch.setattr(sm, "XGB_COARSE", {"max_depth": (1, 2), "n_estimators": (10, 30),
                                           "min_child_weight": (50,)})  # fmt: skip
    kw = {"first_test_year": 2014, "sample": 0.5, "features": tuple(NAMES)}
    plan = [s for tn in ("industry", "industry+style")
            for s in sm.xgb_plan((1,), sm.XGB_CENTRE, sm.XGB_COARSE, (), target_neutral=tn, **kw)]
    stamp = sm.scores_stamp(NAMES)
    for i, s in enumerate(plan):
        for book, h in (("ic", None), ("lib_h0", 0.0)):
            row = {"period": "is", "halflife": h, "ic_mean": 0.01, "ic_t": 1.0, "sr_gross": i + 1.0,
                   "sr_net": float(i), "turnover": 0.1, "cost_ann": 0.01,
                   "borrow_ann": 0.0, "names": 100.0}  # fmt: skip
            for period in ("is", "2014"):
                sm.append_results(sm._rows_frame(s, book, [row | {"period": period}])
                                  .with_columns(scores=pl.lit(stamp)))  # fmt: skip
    rep = sm_report()
    summ = rep.summary(sm.load_results())
    assert summ.height == 8 and summ["search"].n_unique() == 2
    with pytest.raises(ValueError, match="twice"):
        rep._grid(summ, 1)
    for _, one in summ.group_by("search"):
        g = rep._grid(one, 1)
        nb = g["sr_net_best_nb"].to_numpy()
        assert len(nb) == 4 and np.isfinite(nb).all()
        lo = g["sr_net_best"].min()
        assert (nb >= lo).all() and (nb <= lo + 3).all()  # only its own points
    text = rep.write(out=tmp_path / "report.md").read_text(encoding="utf-8")
    for tn in ("industry", "industry+style"):
        assert f"horizon 1 (seed 0): target {tn}, " in text


def test_holdout_log_line_is_the_shared_one(tmp_path, monkeypatch):
    monkeypatch.setattr(strategies, "HOLDOUT_LOG", tmp_path / "log.md")
    monkeypatch.setattr(strategies.ph, "commit", lambda: "abc1234")
    st = [{"period": k, "sr_gross": g, "sr_net": n, "turnover": 0.1234}
          for k, g, n in (("is", 2.0, 1.111), ("2023", 9.0, 9.0), ("ho", 1.5, 0.755),
                          ("2024", 1.0, 0.5), ("2025", 1.0, -0.25))]  # fmt: skip
    sm._log_holdout("made_up", st, 1.2)
    sm._log_holdout("made_up", st, None)
    a, b = (tmp_path / "log.md").read_text(encoding="utf-8").splitlines()[-2:]
    tail = "| 1.50 | **0.76** | - | 12.3% | 2024:0.50 2025:-0.25 |"
    assert a.endswith(f"| made_up | abc1234 | 1.11 (frozen 1.20) {tail}")
    assert b.endswith(f"| made_up | abc1234 | 1.11 (frozen nan) {tail}")
