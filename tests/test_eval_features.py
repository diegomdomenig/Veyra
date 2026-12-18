"""Evaluator features of 2026-12-17 (decision 11): residual Sharpe after momentum and
reversal, gross P&L attribution, the best-gross headline, evaluations read back as data,
tear sheets per window and conditioning on a subset (``Alpha.gated``). Synthetic data only."""

from __future__ import annotations

import warnings
from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research import evaluate, library, mrfactors, ops
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

T, N = 460, 200


@pytest.fixture
def windows(monkeypatch):
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))


def _panel(ret: np.ndarray, dv: np.ndarray) -> Panel:
    dates = np.arange(
        np.datetime64("2011-03-01"), np.datetime64("2011-03-01") + np.timedelta64(T, "D")
    ).astype("datetime64[D]")
    member = np.ones((T, N), bool)
    logp = np.cumsum(np.log1p(ret), 0)
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=dv, suspect=np.zeros((T, N), bool), member=member, primary=member.copy(),
        sic2=np.tile((np.arange(N) % 6 + 20).astype(np.int16), (T, 1)), cik=[None] * N,
        formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _ctx(p: Panel) -> Ctx:
    return Ctx(p, fund={"mcap": p.dv * 100.0})


@pytest.fixture(scope="module")
def planted() -> tuple[Panel, np.ndarray]:
    """A signal that predicts the next session's return, and one huge return (a bad bar)
    on a name the signal holds long."""
    rng = np.random.default_rng(12)
    sig = rng.normal(0, 1, (T, N))
    ret = rng.normal(0, 0.02, (T, N))
    ret[1:] += 0.003 * sig[:-1]
    sig[299, 7] = 10.0  # held long into row 300
    ret[300, 7] = 1.5
    dv = np.exp(rng.normal(18, 1, (1, N)) + rng.normal(0, 0.1, (T, N)))
    return _panel(ret, dv), sig


def _eval(a: Alpha, p: Panel, **kw) -> evaluate.Evaluation:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return evaluate.evaluate(a, p, _ctx(p), "is", **kw)


def test_halflives_include_40_and_60():
    assert evaluate.HALFLIVES == (0, 2, 5, 10, 20, 40, 60)


def test_factor_scores_use_closes_before_t(planted):
    p, _ = planted
    ctx = _ctx(p)
    q = _panel(p.ret.copy(), p.dv)
    q.ret[350] += 0.5  # the close of row 350
    q.logp = np.cumsum(np.log1p(q.ret), 0)
    c2 = _ctx(q)
    for k in mrfactors.KINDS:
        a, b = mrfactors.score(ctx, k), mrfactors.score(c2, k)
        np.testing.assert_array_equal(a[:351], b[:351])  # row 350 does not see it
        assert not np.allclose(np.nan_to_num(a[351:]), np.nan_to_num(b[351:]))


def test_momentum_alpha_is_all_momentum(windows, planted):
    """An alpha that is the momentum score itself has a beta of 1 to the momentum book at
    h0 and an R² of 1."""
    p, _ = planted
    a = Alpha("t_mom", "T", "-", "momentum", lambda p_, c_: mrfactors.score(c_, "mom"))
    ev = _eval(a, p, halflives=(0, 5))
    s = ev.summary
    assert s["mr_beta_mom_h0"] == pytest.approx(1.0, abs=1e-9)
    assert s["mr_beta_rev_h0"] == pytest.approx(0.0, abs=1e-9)
    assert s["mr_r2_h0"] == pytest.approx(1.0, abs=1e-9)


def test_planted_signal_keeps_its_sharpe_after_momentum_and_reversal(windows, planted):
    p, sig = planted
    ev = _eval(Alpha("t_sig", "T", "-", "planted", lambda p_, c_: sig), p, halflives=(0, 5))
    s = ev.summary
    assert s["mr_r2"] < 0.1
    assert s["mr_resid_sharpe"] == pytest.approx(s["sharpe_gross_best"], rel=0.15)


def test_best_gross_headline_by_year_and_attribution(windows, planted):
    p, sig = planted
    ev = _eval(Alpha("t_sig", "T", "-", "planted", lambda p_, c_: sig), p, halflives=(0, 2, 5))
    s = ev.summary
    gross = {r["halflife"]: r["sharpe_gross"] for r in ev.by_halflife}
    assert s["halflife_gross"] == max(gross, key=gross.get)
    assert s["sharpe_gross_best"] == pytest.approx(max(gross.values()))
    assert list(s)[:3] == ["sharpe_gross_best", "halflife_gross", "sharpe_gross_h0"]
    for r in ev.by_year:  # by year at h0 and at the best-gross half-life too
        assert {"sharpe_gross_bg", "sharpe_net_bg", "sharpe_gross_h0", "sharpe_net_h0"} <= set(r)

    b = ev.attribution["best_gross"]
    assert b["halflife"] == s["halflife_gross"]
    assert b["sharpe_gross"] == pytest.approx(s["sharpe_gross_best"], rel=1e-9)
    # the bad bar is the largest name-day and the clipped check removes most of it
    top = b["name_days"][0]
    assert (top["id"], top["date"], top["ret"]) == ("S7", str(p.dates[300]), 1.5)
    assert ev.attribution["h0"]["name_days"][0]["id"] == "S7"
    assert b["names"][0]["id"] == "S7"
    assert s["sharpe_gross_clip30"] > s["sharpe_gross_best"]
    # sides and size terciles add up to the gross P&L
    sd = b["sides"]
    assert sd["long_ann"] + sd["short_ann"] == pytest.approx(b["clipped"]["ann_gross_unclipped"])
    assert sd["long_raw_ann"] + sd["short_raw_ann"] == pytest.approx(
        b["clipped"]["ann_gross_unclipped"])  # fmt: skip
    assert sum(z["share"] for z in b["size"]) == pytest.approx(1.0)
    assert 0 < b["top1pct_share"] < 1 and 0 < b["top1pct_abs_share"] < 1


def test_gate_holds_and_gated_names_take_no_weight(windows, planted):
    p, sig = planted
    rng = np.random.default_rng(3)
    mask = ops.ewm(rng.normal(0, 1, (T, N)), 10) > 0.05  # a persistent subset, about 40%
    g = ops.gate(sig, mask)
    assert np.isnan(g[~mask]).all() and (g[mask] == sig[mask]).all()
    h = ops.gate(sig, mask, hold=2)
    t, i = next((t, i) for t in range(1, T) for i in range(N) if mask[t - 1, i] and not mask[t, i])
    assert h[t, i] == sig[t - 1, i]  # kept at its last value inside the subset
    since = np.full(N, 99)
    for r in range(T):  # never kept more than 2 sessions after leaving
        since = np.where(mask[r], 0, since + 1)
        assert np.isnan(h[r, since > 2]).all()

    ctx = _ctx(p)
    xn = evaluate.prepare(g, ctx, "industry+style")
    xg = evaluate.prepare(g, ctx, "industry+style", gated=True)
    r = 300
    np.testing.assert_array_equal(xg[r][mask[r]], xn[r][mask[r]])  # the subset as before
    assert (xg[r][~mask[r]] == 0).all()  # no view outside it
    wn = evaluate.weights(xn, ctx, "industry+style", 0)
    wg = evaluate.weights(xg, ctx, "industry+style", 0, gated=True)
    np.testing.assert_allclose(wg[ctx.start_row + 1 :], wn[ctx.start_row + 1 :], atol=1e-12)
    assert (wg[r][~mask[r]] == 0).all()
    # smoothed: a name that left the subset fades out instead of being carried at full
    # strength for two half-lives and then dropped
    sn = evaluate.weights(xn, ctx, "industry+style", 5)
    sg = evaluate.weights(xg, ctx, "industry+style", 5, gated=True)
    t, i = next((t, i) for t in range(320, T - 12) for i in range(N)
                if mask[t - 1, i] and not mask[t : t + 12, i].any())  # fmt: skip
    assert sn[t + 11, i] == 0 and abs(sg[t + 11, i]) > 0
    assert abs(sg[t + 11, i]) < abs(sg[t, i])

    churn = Alpha("t_nan", "T", "-", "subset as NaN", lambda p_, c_: g)
    held = Alpha("t_held", "T", "-", "subset, held 3", lambda p_, c_: ops.gate(sig, mask, 3),
                 gated=True)  # fmt: skip
    e1, e2 = _eval(churn, p, halflives=(0,)), _eval(held, p, halflives=(0,))
    assert e2.by_halflife[0]["turnover"] < e1.by_halflife[0]["turnover"]  # less churn
    gated = Alpha("t_gated", "T", "-", "subset, gated", lambda p_, c_: g, gated=True)
    assert evaluate.config_hash(gated, (0,)) != evaluate.config_hash(churn, (0,))


def test_record_load_and_tearsheets_per_window(windows, planted, tmp_path, monkeypatch):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    monkeypatch.setattr(evaluate, "_git_rev", lambda: "test")
    monkeypatch.setattr(library, "ALPHA_REPORTS", tmp_path / "alphas")
    p, sig = planted
    a = Alpha("r2_t_sig", "T", "-", "planted", lambda p_, c_: sig)
    ev = _eval(a, p, halflives=(0, 5))  # r2_: two-way
    evaluate._record(ev, (0, 5))
    library.write_tearsheet(ev)

    st = evaluate.load("r2_t_sig", "is")
    assert st.headline == "styled" and set(st.versions) == {"styled", "plain"}
    h = st.head
    assert h.summary["sharpe_gross_best"] == pytest.approx(ev.summary["sharpe_gross_best"])
    assert h.by_year.height == len(ev.by_year) and "sharpe_gross_bg" in h.by_year.columns
    assert h.decay.height == evaluate.DECAY_MAX and h.by_halflife.height == 2
    assert isinstance(h.attribution["best_gross"]["names"], pl.DataFrame)
    assert h.attribution["h0"]["name_days"]["id"][0] == "S7"
    assert st.versions["plain"].summary["sharpe_net"] == pytest.approx(
        ev.other.summary["sharpe_net"])  # fmt: skip
    assert "corr" in h.factors.columns and st.pnl is not None
    summ = evaluate.summary("is")
    assert summ.columns[:3] == ["alpha", "sharpe_gross_best", "halflife_gross"]
    assert "styled_mr_resid_sharpe" in summ.columns and "plain_sharpe_gross_best" in summ.columns

    sheet = (tmp_path / "alphas" / "is" / "r2_t_sig.md").read_text(encoding="utf-8")
    for part in ("best-gross half-life", "## After momentum and short-term reversal",
                 "## Attribution of the gross P&L", "largest name-days"):  # fmt: skip
        assert part in sheet
    # another window writes its own sheet and leaves this one alone
    ev.window = "cf"
    library.write_tearsheet(ev)
    assert (tmp_path / "alphas" / "cf" / "r2_t_sig.md").exists()
    assert (tmp_path / "alphas" / "is" / "r2_t_sig.md").read_text(encoding="utf-8") == sheet


def test_load_reads_records_written_before_the_detail_files(tmp_path, monkeypatch):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    reg.mkdir()
    created = "2026-12-01T00:00:00+00:00"
    pl.DataFrame([{
        "created": created, "git": "old", "alpha": "old_alpha", "family": "A", "idea": "A1",
        "window": "ex", "config": "abc", "neutral": "industry+style", "neutral_role": "headline",
        "halflife": 0.0, "headline": True, "sharpe_net": 0.5, "sharpe_gross": 0.9,
        "turnover": 0.3, "ic_mean": 0.01, "ic_t_nw": 2.0,
    }]).write_parquet(evaluate.RUNS_PATH)  # fmt: skip
    pl.DataFrame([{
        "alpha": "old_alpha", "family": "A", "idea": "A1", "neutral": "industry+style",
        "config": "abc", "created": created, "git": "old", "sharpe_net": 0.5,
        "sharpe_gross": 0.9, "ic_mean": 0.01, "halflife": 0.0, "decay": "[0.01, 0.005]",
        "by_size": '{"low": 0.01, "mid": 0.0, "high": 0.02}',
        "by_year": '[{"year": 2012, "ic": 0.01, "sharpe_net": 0.4, "sharpe_gross": 0.8}]',
    }]).write_parquet(reg / "summary_ex.parquet")  # fmt: skip
    # recorded before the panel stamp: an old panel's row, left out unless asked for
    with pytest.raises(KeyError, match="current panel"):
        evaluate.load("old_alpha", "ex")
    st = evaluate.load("old_alpha", "ex", all_panels=True)
    assert st.headline == "styled" and st.head.attribution == {}
    assert st.head.decay["ic"].to_list() == [0.01, 0.005]
    assert st.head.by_year["sharpe_gross"][0] == 0.8 and st.head.by_halflife.height == 1
    with pytest.raises(KeyError):
        evaluate.load("nope", "ex")
