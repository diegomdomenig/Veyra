"""Review fixes of 2026-12-17 (round 3, research harness): confirmation views logged before
any number, cache keys that tell panels apart, registry rows stamped with their panel, the
``ex`` window by default everywhere, the fundamentals of the 15:30 panel read from the close
panel, atomic report and score writes, and the retail check cut at its window's end.
Synthetic data only."""

from __future__ import annotations

import os
import warnings
from dataclasses import replace
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra.research import combine, derived, evaluate, fund, library, relations, sources, views
from veyra.research.alphas import REDUNDANT_OF, REGISTRY, Alpha, Ctx
from veyra.research.panel import Panel


def _panel(start: str = "2021-06-01", T: int = 320, N: int = 80, seed: int = 5) -> Panel:
    rng = np.random.default_rng(seed)
    ret = rng.normal(0, 0.02, (T, N))
    logp = np.cumsum(np.log1p(ret), 0)
    member = np.ones((T, N), bool)
    return Panel(
        dates=(np.datetime64(start) + np.arange(T)).astype("datetime64[D]"),
        ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=np.exp(rng.normal(18, 1, (T, N))), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)),
        cik=[None] * N, formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _alpha(name: str = "t_rev") -> Alpha:
    return Alpha(name, "T", "-", "test reversal", lambda p, c: -p.ret, "market")


@pytest.fixture
def registry(tmp_path, monkeypatch):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    monkeypatch.setattr(evaluate, "_git_rev", lambda: "test")
    monkeypatch.setattr(evaluate, "current_panel", lambda: "panel_v9_new")
    return reg


def _evaluate(p, window, name="t_rev"):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return evaluate.evaluate(_alpha(name), p, Ctx(p, fund={}), window, halflives=(0, 2))


# --------------------------------------------------------------------------- item 3: cf view first


def test_a_cf_view_is_logged_before_any_number_is_computed(registry, monkeypatch):
    p = _panel("2021-06-01")
    monkeypatch.setitem(evaluate.WINDOWS, "cf", (date(2021, 9, 1), date(2022, 3, 31)))

    def dies(*a, **k):  # the evaluation fails (or is killed) after it has started looking
        assert views.load().height == 1  # already on record when the first number is made
        raise RuntimeError("killed")

    monkeypatch.setattr(evaluate, "_evaluate", dies)
    with pytest.raises(RuntimeError):
        _evaluate(p, "cf")
    v = views.load()
    assert v["source"].to_list() == ["evaluate"] and v["window"].to_list() == ["cf"]
    assert v["cf_years"][0].to_list() == [2022]


# --------------------------------------------------------------------------- item 4: cache keys


def test_panel_tag_follows_the_universe_industries_and_panel_version(monkeypatch):
    from veyra.research import panel as P

    p = _panel(T=30, N=10)
    tag = sources.panel_tag(p)
    prim = p.primary.copy()
    prim[5, 3] = False
    assert sources.panel_tag(replace(p, primary=prim)) != tag
    sic = p.sic2.copy()
    sic[5, 3] = 99
    assert sources.panel_tag(replace(p, sic2=sic)) != tag
    sources.clear()
    monkeypatch.setattr(P, "CACHE_VERSION", P.CACHE_VERSION + 1)
    assert sources.panel_tag(p) != tag


def test_derived_signature_covers_evaluate_and_skips_a_running_fund_build(tmp_path, monkeypatch):
    assert "veyra.research.evaluate" in derived.CODE_MODULES
    p = _panel(T=30, N=10)
    d = tmp_path / "fund"
    d.mkdir()
    np.save(d / "mcap.npy", np.zeros(3))
    monkeypatch.setattr(fund, "_dir", lambda p: d)
    ctx = Ctx(p)
    sig = derived.signature(ctx)
    np.save(d / f"equity.{os.getpid()}.tmp.npy", np.zeros(3))  # another process building
    assert derived.signature(ctx) == sig
    np.save(d / "equity.npy", np.zeros(3))  # its build done: a new signature
    assert derived.signature(ctx) != sig


# --------------------------------------------------------------------------- item 5: panel stamps


def test_rows_carry_their_panel_and_summary_leaves_out_other_panels(registry, monkeypatch):
    p = _panel("2011-06-01")
    monkeypatch.setitem(evaluate.WINDOWS, "ex", (date(2011, 9, 1), date(2012, 3, 1)))
    # a row recorded before the stamp existed (an old panel's), then one of another panel
    pl.DataFrame([{"alpha": "t_older", "sharpe_net": 1.0, "created": "2026-12-01"}]).pipe(
        lambda df: (registry.mkdir(parents=True), df.write_parquet(registry / "summary_ex.parquet"))
    )
    monkeypatch.setattr(evaluate, "current_panel", lambda: "panel_v8_old")
    evaluate.record(_evaluate(p, "ex", "t_old"))
    monkeypatch.setattr(evaluate, "current_panel", lambda: "panel_v9_new")
    evaluate.record(_evaluate(p, "ex", "t_new"))

    runs = pl.read_parquet(evaluate.RUNS_PATH)
    assert set(runs["panel"]) == {"panel_v8_old", "panel_v9_new"}
    assert evaluate.summary("ex")["alpha"].to_list() == ["t_new"]
    every = evaluate.summary("ex", all_panels=True)
    assert dict(zip(every["alpha"], every["other_panel"], strict=True)) == {
        "t_older": True, "t_old": True, "t_new": False}  # fmt: skip
    # trials are looks at the data whatever the panel: all counted
    assert evaluate.trials("ex").height == runs.height
    with pytest.raises(KeyError, match="current panel"):
        evaluate.load("t_old", "ex")
    assert evaluate.load("t_old", "ex", all_panels=True).alpha == "t_old"
    # an evaluation re-run on the current panel is back in
    evaluate.record(_evaluate(p, "ex", "t_old"))
    assert sorted(evaluate.summary("ex")["alpha"]) == ["t_new", "t_old"]


def test_a_score_from_another_panel_is_refused(tmp_path):
    p = _panel(T=60, N=12)
    ctx = Ctx(p, fund={}, start_row=10)
    x = np.random.default_rng(1).normal(size=p.ret.shape)
    library.save_score("a", x, ctx, tmp_path)
    ok = library.load_score("a", scores_dir=tmp_path, ids=p.ids, shape=(p.T, p.N))
    assert ok.shape == (p.T, p.N)
    with pytest.raises(library.StaleScore, match="other securities"):
        library.load_score("a", scores_dir=tmp_path, ids=[*p.ids[1:], "NEW"])
    with pytest.raises(library.StaleScore, match="another panel"):
        library.load_score("a", scores_dir=tmp_path, shape=(p.T + 5, p.N))
    with pytest.raises(library.StaleScore, match="another panel"):
        combine.load_scores(["a"], np.ones((p.T, p.N + 1), bool), 10, 50, tmp_path)
    # a score saved before the stamp existed (no ids hash) is refused when ids are asked for
    with np.load(tmp_path / "a.npz") as z:
        old = {k: z[k] for k in z.files if k not in ("ids_hash", "panel")}
    np.savez_compressed(tmp_path / "old.npz", **old)
    with pytest.raises(library.StaleScore, match="no ids stamp"):
        library.load_score("old", scores_dir=tmp_path, ids=p.ids)
    np.testing.assert_array_equal(library.load_score("old", scores_dir=tmp_path), ok)
    # a full .npy (exec1530's format) is checked on its shape
    np.save(tmp_path / "b.npy", np.zeros((p.T - 1, p.N), np.float32))
    with pytest.raises(library.StaleScore):
        combine.load_scores(["b"], np.ones((p.T, p.N), bool), 10, 50, tmp_path)


def test_library_report_leaves_out_or_marks_old_panel_alphas(registry, tmp_path, monkeypatch):
    names = sorted(n for n in REGISTRY if not n.startswith("dx_") and n not in REDUNDANT_OF)[:3]
    monkeypatch.setattr(library, "LIBRARY_REPORT", tmp_path / "reports" / "alpha_library.md")
    dates = [date(2012, 1, 3) + timedelta(days=i) for i in range(60)]
    rng = np.random.default_rng(3)
    (registry / "pnl" / "ex").mkdir(parents=True)
    rows, runs = [], []
    for i, n in enumerate(names):
        g = rng.normal(0, 0.01, 60)
        pl.DataFrame({"date": dates, "net_best": g - 1e-4, "gross_best": g}).write_parquet(
            registry / "pnl" / "ex" / f"{n}.parquet")  # fmt: skip
        stamp = "panel_v9_new" if i else "panel_v8_old"  # the first alpha: an old panel's
        rows.append({
            "alpha": n, "family": "F", "idea": "-", "neutral": "industry", "panel": stamp,
            "created": "2026-12-17", "ic_mean": 0.01, "ic_t_nw": 1.0, "ic_pos_years": 0.5,
            "halflife": 2.0, "turnover": 0.3, "sharpe_gross_h0": 0.5, "sharpe_gross": 0.5,
            "sharpe_net": 0.2, "sharpe_net_lag1": 0.1, "sharpe_net_model": 0.1,
        })  # fmt: skip
        runs.append({"alpha": n, "window": "ex", "created": "2026-12-17", "sharpe_net": 0.2})
    pl.DataFrame(rows).write_parquet(registry / "summary_ex.parquet")
    pl.DataFrame(runs).write_parquet(evaluate.RUNS_PATH)

    class Stub:
        summary = {"sharpe_gross": 0.4, "sharpe_net": 0.3, "halflife": 2.0, "turnover": 0.2,
                   "sharpe_net_model": 0.1}  # fmt: skip

    monkeypatch.setattr(library, "signal_combo", lambda *a, **k: Stub())
    monkeypatch.setattr(evaluate, "record", lambda ev: None)
    text = Path(library.report("ex")).read_text(encoding="utf-8")
    assert f"[{names[0]}]" not in text and f"[{names[1]}]" in text
    assert "1 alphas evaluated only on another panel" in text
    text = Path(library.report("ex", all_panels=True)).read_text(encoding="utf-8")
    assert f"[{names[0]}](alphas/ex/{names[0]}.md) (old panel)" in text
    assert not list((tmp_path / "reports").glob("*.tmp"))  # written through a temp file


# --------------------------------------------------------------------------- item 6: ex defaults


def test_window_defaults_are_ex(registry, monkeypatch):
    import inspect

    from veyra.dashboard import build

    for fn in (evaluate.evaluate, evaluate.summary, evaluate.trials, evaluate.trial_counts,
               evaluate.trial_line, combine.select, relations.screen):  # fmt: skip
        assert inspect.signature(fn).parameters["window"].default == "ex", fn.__name__
    assert build.WINDOW == "ex"
    registry.mkdir(parents=True)
    a, b = sorted(combine.default_names())[:2]
    pl.DataFrame({"alpha": [a, b], "sharpe_net": [0.5, -0.5], "panel": ["panel_v9_new"] * 2}
                 ).write_parquet(registry / "summary_ex.parquet")  # fmt: skip
    pl.DataFrame({"alpha": [a, b], "sharpe_net": [-0.5, 0.5], "panel": ["panel_v9_new"] * 2}
                 ).write_parquet(registry / "summary_is.parquet")  # fmt: skip
    assert combine.select(net_positive=True) == [a]
    assert combine.select(net_positive=True, window="is") == [b]


def test_relations_screen_defaults_to_ex_and_cuts_returns_there(monkeypatch):
    p = _panel("2021-06-01", T=420)
    monkeypatch.setattr(relations, "IS_START", date(2021, 7, 1))
    monkeypatch.setattr(relations, "EX_END", date(2021, 12, 31))
    monkeypatch.setattr(relations, "IS_END", date(2022, 6, 30))
    ctx = Ctx(p, fund={})
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        a = relations.screen(-p.ret, ctx, name="peer", horizons=(1, 5), neutral="market",
                             residual=False)  # fmt: skip
        assert views.load().is_empty()  # ex: no 2022-2023, nothing logged
        # 2022 returns changed: an ex screen cannot see it
        later = p.index(date(2022, 1, 1))
        ret = p.ret.copy()
        ret[later:] = -ret[later:]
        q = replace(p, ret=ret)
        b = relations.screen(-p.ret, Ctx(q, fund={}), name="peer", horizons=(1, 5),
                             neutral="market", residual=False)  # fmt: skip
        assert a["ic1"] == b["ic1"] and a["ic5"] == b["ic5"]
        relations.screen(-p.ret, ctx, name="peer", horizons=(1,), neutral="market",
                         residual=False, window="is")  # fmt: skip
    assert views.load()["window"].to_list() == ["is"]
    with pytest.raises(PermissionError):
        relations.screen(-p.ret, ctx, window="cf")


# --------------------------------------------------------------------------- item 7: fund keys


def test_fund_cache_is_keyed_on_prices_and_ctx1530_reads_the_close_panel(monkeypatch):
    from veyra.research import exec1530

    p = _panel(T=40, N=6)
    q = np.full((p.T, p.N), 1.01)
    p1530 = replace(p, close=(p.close * q).astype(np.float32), ret=p.ret + 1e-4)
    assert fund._dir(p) != fund._dir(p1530)  # same sessions and securities, other prices
    assert fund._dir(p) == fund._dir(replace(p, close=p.close.copy()))
    seen = []

    def load(panel, items):
        seen.append(panel)
        return {it: np.full((panel.T, panel.N), 100.0) for it in items}

    monkeypatch.setattr(fund, "load", load)
    ctx = exec1530.Ctx1530(p1530, 0, q, p)
    np.testing.assert_allclose(ctx.fund("mcap"), 101.0)  # close-panel mcap moved by q once
    np.testing.assert_allclose(ctx.fund("equity"), 100.0)
    assert seen and all(s is p for s in seen)
    with pytest.raises(ValueError):
        exec1530.Ctx1530(p1530, 0, q, replace(p, ids=p.ids[::-1]))


# --------------------------------------------------------------------------- item 8: atomic writes


def test_a_tearsheet_write_that_dies_leaves_the_old_file(tmp_path, monkeypatch):
    path = tmp_path / "sheet.md"
    path.write_text("old", encoding="utf-8")
    real = Path.write_text

    def dies(self, text, *a, **k):
        real(self, text[:3], *a, **k)
        raise KeyboardInterrupt

    monkeypatch.setattr(Path, "write_text", dies)
    with pytest.raises(KeyboardInterrupt):
        library.write_text_atomic(path, "new text")
    monkeypatch.setattr(Path, "write_text", real)
    assert path.read_text(encoding="utf-8") == "old"
    assert [f.name for f in tmp_path.iterdir()] == ["sheet.md"]
    library.write_text_atomic(path, "new text")
    assert path.read_text(encoding="utf-8") == "new text"


# --------------------------------------------------------------------------- item 9: retail check


def _retail_inputs(n_names: int = 110):
    days = [d for d in (date(2021, 11, 1) + timedelta(days=i) for i in range(120))
            if d.weekday() < 5]  # fmt: skip
    rng = np.random.default_rng(0)
    rows, px = [], []
    for j in range(n_names):
        level = 100 * np.cumprod(1 + rng.normal(0, 0.02, len(days)))
        for i, d in enumerate(days):
            px.append({"security_id": f"S{j}", "date": d, "tr_index": float(level[i])})
            nxt = days[min(i + 1, len(days) - 1)]
            rows.append({"security_id": f"S{j}", "session_date": d, "known": nxt,
                         "retail_oib": rng.normal(), "retail_oib_1530": rng.normal()})  # fmt: skip
    return days, pl.DataFrame(rows), pl.DataFrame(px)


def test_retail_check_reads_research_bars_cut_at_its_window(monkeypatch):
    from veyra.clean import prices
    from veyra.intraday import trades

    days, df, px = _retail_inputs()
    monkeypatch.setattr(prices, "scan_research", lambda: px.lazy())

    def refused():
        raise AssertionError("prices.scan reads the holdout")

    monkeypatch.setattr(prices, "scan", refused)
    out = trades.retail_check(df, horizon=5)  # ex: through 2021-12-31
    assert out["year"].unique().to_list() == [2021]
    d21 = [d for d in days if d.year == 2021]
    got = out.filter(pl.col("signal") == "retail_oib_1530")["days"][0]
    assert got == len(d21) - 5  # the last 5 sessions of 2021 have no return inside the window
    assert views.load().is_empty()
    out = trades.retail_check(df, horizon=5, window="is")
    assert sorted(out["year"].unique()) == [2021, 2022]
    v = views.load()
    assert v["source"].to_list() == ["trades.retail_check"] and v["window"].to_list() == ["is"]
    with pytest.raises(PermissionError):
        trades.retail_check(df, window="cf")
