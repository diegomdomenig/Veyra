"""Tests for the pseudo-holdout guard (``veyra.research.ph``) and the PH paths that use it:
2022+ is unreachable, PH runs need allow_ph and run once, the log is one line per run, the
daily evaluator never chooses a half-life on the PH and its in-sample results are unchanged."""

from __future__ import annotations

import sys
import warnings
from datetime import UTC, date, datetime
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import evaluate, library, panel, ph
from veyra.research.alphas import REGISTRY, Alpha, Ctx
from veyra.research.intraday import events as E
from veyra.research.intraday import minute_events as ME

sys.path.insert(0, str(Path(__file__).parent))
from test_alpha_harness import _fund, _panel  # noqa: E402

# --------------------------------------------------------------------------- windows


def test_window_values():
    assert ph.window("is") == (date(2012, 1, 3), date(2019, 12, 31))
    assert ph.window("ph") == (date(2020, 1, 2), date(2021, 12, 31))
    assert ph.window("is") == panel.WINDOWS["is"] and ph.window("ph") == panel.WINDOWS["ph"]
    assert date(2022, 1, 1) == ph.HARD_STOP
    assert ph.years("ph") == [2020, 2021] and ph.years("is") == list(range(2012, 2020))
    with pytest.raises(ValueError):
        ph.window("holdout")


def test_a_window_reaching_2022_is_refused(monkeypatch):
    monkeypatch.setitem(panel.WINDOWS, "ph", (date(2020, 1, 2), date(2022, 1, 3)))
    with pytest.raises(PermissionError):
        ph.window("ph")


# --------------------------------------------------------------------------- guard


@pytest.mark.parametrize(
    "x",
    [
        date(2022, 1, 3),
        date(2022, 1, 1),
        datetime(2022, 1, 3, 10, 0),
        "2022-01-03",
        np.datetime64("2022-01-03"),
        2022,
        2030,
        np.int64(2022),
        np.array(["2021-12-30", "2022-01-03"], dtype="datetime64[D]"),
        np.array([2020, 2022]),
        pl.Series([date(2021, 12, 31), date(2022, 1, 3)]),
        pl.Series([2021, 2022]),
        pl.DataFrame({"id": [1, 2], "session": [date(2021, 12, 31), date(2022, 1, 3)]}),
        [date(2020, 1, 2), 2022],
        # 15:00 New York on 2022-01-03
        datetime(2022, 1, 3, 20, 0, tzinfo=UTC),
    ],
)
def test_guard_refuses_2022(x):
    with pytest.raises(PermissionError):
        ph.guard(x)


def test_guard_passes_2021_and_judges_tz_aware_times_in_new_york():
    for x in (date(2021, 12, 31), "2021-12-31", 2021, np.datetime64("2021-12-31"),
              pl.Series([date(2020, 1, 2), date(2021, 12, 31)]), None,
              np.array([], dtype="datetime64[D]")):  # fmt: skip
        assert ph.guard(x) is x
    # 2022-01-01 00:30 UTC is 2021-12-31 19:30 in New York: still 2021
    ph.guard(datetime(2022, 1, 1, 0, 30, tzinfo=UTC))
    s = pl.Series([datetime(2022, 1, 1, 0, 30)]).dt.replace_time_zone("UTC")
    ph.guard(s)
    with pytest.raises(PermissionError):
        ph.guard(pl.Series([datetime(2022, 1, 1, 6, 0)]).dt.replace_time_zone("UTC"))


# --------------------------------------------------------------------------- clip


def test_clip_ranges_and_frames():
    assert ph.clip((date(2019, 6, 1), date(2021, 12, 31)), "ph") == (
        date(2020, 1, 2), date(2021, 12, 31))  # fmt: skip
    assert ph.clip(("2019-06-01", "2020-06-30"), "ph", start=date(2019, 1, 1)) == (
        date(2019, 6, 1), date(2020, 6, 30))  # fmt: skip
    with pytest.raises(PermissionError):
        ph.clip((date(2020, 1, 1), date(2022, 6, 30)), "ph")
    df = pl.DataFrame({"date": [date(2019, 12, 31), date(2020, 1, 2), date(2021, 12, 31),
                                date(2022, 1, 3)], "x": [1, 2, 3, 4]})  # fmt: skip
    assert ph.clip(df, "ph")["x"].to_list() == [2, 3]
    assert ph.clip(df, "is")["x"].to_list() == [1]
    lazy = ph.clip(df.lazy(), "ph", start=date(2019, 1, 1))
    assert isinstance(lazy, pl.LazyFrame) and lazy.collect()["x"].to_list() == [1, 2, 3]
    ts = pl.DataFrame({"ts": [datetime(2021, 12, 31, 20, 0), datetime(2022, 1, 1, 15, 0)]})
    ts = ts.with_columns(pl.col("ts").dt.replace_time_zone("America/New_York"))
    assert ph.clip(ts, "ph", col="ts").height == 1


# --------------------------------------------------------------------------- allow_ph, paths


def test_require_ph():
    with pytest.raises(PermissionError):
        ph.require_ph(False)
    with pytest.raises(PermissionError):
        ph.require("ph")
    assert ph.require("ph", allow_ph=True) == ph.window("ph")
    assert ph.require("is") == ph.window("is")


def test_ph_paths_are_apart_from_in_sample(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    root = tmp_path / "research" / "intraday" / "ph"
    assert ph.root() == root
    assert ph.path("auction", "v2") == root / "auction" / "v2"
    assert ph.path("x", "y.parquet", mkdir=True).parent.is_dir()
    base = tmp_path / "research" / "intraday" / "auction" / "v2"
    assert ph.cache_root(base, "is") == base
    assert ph.cache_root(base, "ph") == root / "auction" / "v2"
    assert ph.cache_root(tmp_path / "research" / "ix", "ph") == root / "ix"
    assert ph.cache_root(Path("C:/elsewhere/cache"), "ph") == root / "cache"
    assert ph.tag({"z": 3}, "ph") == {"z": 3, "window": "ph"}


# --------------------------------------------------------------------------- log


@pytest.fixture
def ph_log(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "REPORTS_DIR", tmp_path)
    monkeypatch.setattr(ph, "commit", lambda: "abc1234")
    return tmp_path / "pseudo_holdout_log.md"


def _log(name="book_a", **kw):
    args = dict(
        gross={"sharpe": 1.234, "bps": 12.5}, net={"sharpe": 0.5, "bps": 8.25},
        by_year={2020: {"net_bps": 3.0, "gross_bps": 5.0}, 2021: {"gross_bps": -1.0, "net_bps": -2.0}},
        frozen={"z": 4, "regex": "a|b"}, variants=["k=1", "k=3"], family="test",
    )  # fmt: skip
    return ph.log_ph_run(name, **{**args, **kw})


def test_log_format(ph_log):
    line = _log()
    text = ph_log.read_text(encoding="utf-8")
    assert text.startswith(ph.LOG_TITLE)
    assert "| " + " | ".join(ph.LOG_COLUMNS) + " |" in text
    assert text.rstrip().endswith(line)
    rows = ph.logged_runs(ph_log)
    assert len(rows) == 1
    r = rows[0]
    assert r["name"] == "book_a" and r["family"] == "test" and r["commit"] == "abc1234"
    assert r["gross"] == "sharpe 1.23; bps 12.50" and r["net"] == "sharpe 0.50; bps 8.25"
    assert r["2020"] == "gross_bps 5.00; net_bps 3.00"  # gross first
    assert r["2021"] == "gross_bps -1.00; net_bps -2.00"
    assert r["frozen parameters"] == '{"z": 4, "regex": "a\\|b"}'  # pipes escaped
    assert r["variants"] == "k=1, k=3" and r["note"] == "-"
    datetime.strptime(r["when (UTC)"], "%Y-%m-%d %H:%M")


def test_second_run_is_refused_unless_a_reason_is_given(ph_log):
    _log()
    with pytest.raises(ph.AlreadyRun):
        _log()
    with pytest.raises(ph.AlreadyRun):
        ph.check_not_run("book_a")
    ph.check_not_run("book_b")
    _log(rerun_reason="data fix: 2021 bars rebuilt")
    rows = ph.logged_runs(ph_log)
    assert len(rows) == 2 and rows[1]["note"] == "RERUN: data fix: 2021 bars rebuilt"
    _log("book_b")
    assert [r["name"] for r in ph.logged_runs(ph_log)] == ["book_a", "book_a", "book_b"]


def test_log_needs_both_years_and_no_2022(ph_log):
    with pytest.raises(ValueError):
        _log(by_year={2020: {"gross": 1.0}})
    with pytest.raises(PermissionError):
        _log(by_year={2020: {"g": 1}, 2021: {"g": 1}, 2022: {"g": 1}})
    with pytest.raises(ValueError):
        _log(net={})
    assert not ph_log.exists()


# --------------------------------------------------------------------------- daily library


@pytest.fixture
def golden_windows(monkeypatch):
    monkeypatch.setitem(panel.WINDOWS, "is", (date(2011, 8, 1), date(2012, 6, 29)))


def _golden_panel():
    rng = np.random.default_rng(20261213)
    T, N = 420, 90
    e = rng.normal(0, 1, (T, N))
    sig = np.empty((T, N))
    sig[0] = e[0]
    for t in range(1, T):
        sig[t] = 0.97 * sig[t - 1] + np.sqrt(1 - 0.97**2) * e[t]
    r = rng.normal(0, 0.02, (T, N))
    r[1:] += 0.0006 * sig[:-1]  # a slow signal: smoothing pays after costs
    return _panel(T, N, r), sig


# The evaluator's output before the PH changes (commit 7c1f3bb), same panel and alpha.
GOLDEN = {
    "market": {
        "ic_mean": 0.030037915431173855, "halflife": 10.0, "sharpe_net": 4.715861997736285,
        "sharpe_gross": 4.943749865734449, "sharpe_gross_h0": 4.4751285329012775,
        "turnover": 0.04876344293226195, "sharpe_net_lag1": 4.677356917772173,
        "long_leg_ann": 0.08748220552585613, "style_r2": 0.06131275444994999,
        "net_by_h": [3.673361165887173, 4.212147418192606, 4.627394838609375,
                     4.715861997736285, 4.446953908318327],
        "pnl_net_sum": 0.23711563801772573, "by_year_gross": [4.187205233275614, 5.564105487041021],
    },
    "industry+style": {
        "ic_mean": 0.029639393684337503, "halflife": 10.0, "sharpe_net": 4.575478677415245,
        "sharpe_gross": 4.818024276361292, "sharpe_gross_h0": 4.485636559030244,
        "turnover": 0.05370192553830493, "sharpe_net_lag1": 4.537163127645958,
        "long_leg_ann": 0.08022486352330095, "style_r2": 0.08385985478019897,
        "net_by_h": [3.6756338221310094, 4.187169641608462, 4.53762037005238,
                     4.575478677415245, 4.351807272302928],
        "pnl_net_sum": 0.23153873882811565, "by_year_gross": [4.278916958362705, 5.242366524983189],
    },
}  # fmt: skip


@pytest.mark.parametrize("neutral", list(GOLDEN))
def test_in_sample_evaluation_is_unchanged(golden_windows, neutral):
    p, sig = _golden_panel()
    a = Alpha("golden", "T", "-", "test", lambda p_, c_: sig, neutral)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ev = evaluate.evaluate(a, p, Ctx(p, fund=_fund(p)), "is")
    g = GOLDEN[neutral]
    for k, v in g.items():
        if k in ("net_by_h", "pnl_net_sum", "by_year_gross"):
            continue
        assert ev.summary[k] == pytest.approx(v, rel=1e-9, abs=1e-12), k
    assert [r["sharpe_net"] for r in ev.by_halflife] == pytest.approx(g["net_by_h"], rel=1e-9)
    assert float(ev.pnl["net_best"].sum()) == pytest.approx(g["pnl_net_sum"], rel=1e-9)
    assert [r["sharpe_gross"] for r in ev.by_year] == pytest.approx(g["by_year_gross"], rel=1e-9)
    assert (ev.start, ev.end) == ("2011-08-01", "2012-06-29")


@pytest.fixture
def synthetic_ph(monkeypatch):
    monkeypatch.setitem(panel.WINDOWS, "is", (date(2011, 8, 1), date(2012, 1, 31)))
    monkeypatch.setitem(panel.WINDOWS, "ph", (date(2012, 2, 1), date(2012, 6, 29)))


def test_ph_headline_is_the_frozen_half_life(synthetic_ph):
    p, sig = _golden_panel()
    a = Alpha("golden", "T", "-", "test", lambda p_, c_: sig, "market")
    ctx = Ctx(p, fund=_fund(p))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        free = evaluate.evaluate(a, p, ctx, "ph")
        frozen_h = 20.0 if free.summary["halflife"] != 20 else 2.0
        ev = evaluate.evaluate(a, p, ctx, "ph", halflives=library._ph_halflives(frozen_h),
                               headline=frozen_h)  # fmt: skip
        with pytest.raises(ValueError):
            evaluate.evaluate(a, p, ctx, "ph", halflives=(0.0,), headline=5.0)
    assert ev.summary["halflife"] == frozen_h != free.summary["halflife"]
    assert [r["halflife"] for r in ev.by_halflife] == [0.0, frozen_h]
    want = next(r for r in free.by_halflife if r["halflife"] == frozen_h)
    assert ev.summary["sharpe_net"] == pytest.approx(want["sharpe_net"], rel=1e-12)
    assert ev.summary["sharpe_gross_h0"] == pytest.approx(free.summary["sharpe_gross_h0"])
    assert library._ph_halflives(0.0) == (0.0,)


def test_evaluator_refuses_a_panel_window_reaching_2022(monkeypatch):
    p = _panel(40, 60)
    p.dates = np.arange(np.datetime64("2021-11-20", "D"), np.datetime64("2021-11-20", "D") + 40).astype(
        "datetime64[D]")  # fmt: skip
    monkeypatch.setitem(panel.WINDOWS, "ph", (date(2021, 12, 1), date(2022, 6, 30)))
    with pytest.raises(PermissionError):
        evaluate.evaluate(Alpha("t", "T", "-", "t", lambda p_, c_: p_.ret, "market"), p,
                          Ctx(p, fund=_fund(p)), "ph")  # fmt: skip


def test_ph_tearsheet_never_overwrites_the_in_sample_one(synthetic_ph, tmp_path, monkeypatch):
    monkeypatch.setattr(library, "ALPHA_REPORTS", tmp_path / "alphas")
    monkeypatch.setattr(library, "PH_ALPHA_REPORTS", tmp_path / "pseudo_holdout" / "alphas")
    p, sig = _golden_panel()
    a = Alpha("golden", "T", "-", "test", lambda p_, c_: sig, "market")
    ctx = Ctx(p, fund=_fund(p))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ev_is = evaluate.evaluate(a, p, ctx, "is")
        ev_ph = evaluate.evaluate(a, p, ctx, "ph", halflives=(0.0, 5.0), headline=5.0)
    library.write_tearsheet(ev_is)
    is_text = (tmp_path / "alphas" / "golden.md").read_text(encoding="utf-8")
    library.write_tearsheet(ev_ph)
    assert (tmp_path / "alphas" / "golden.md").read_text(encoding="utf-8") == is_text
    ph_text = (tmp_path / "pseudo_holdout" / "alphas" / "golden.md").read_text(encoding="utf-8")
    assert "Pseudo-holdout run" in ph_text and "frozen from in-sample" in ph_text
    assert "best smoothing half-life" in is_text and "Pseudo-holdout" not in is_text


def test_library_ph_needs_allow_ph_and_runs_once(tmp_path, monkeypatch, ph_log):
    name = sorted(REGISTRY)[0]
    with pytest.raises(PermissionError):
        library.run([name], "ph")
    _log(name)  # pretend it already ran
    with pytest.raises(ph.AlreadyRun):  # refused before anything is loaded
        library.run([name], "ph", allow_ph=True)
    with pytest.raises(PermissionError):
        library.report("ph")


def test_frozen_half_life_comes_from_the_in_sample_registry(tmp_path, monkeypatch):
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path)
    with pytest.raises(LookupError):
        library.frozen_halflife("x")
    pl.DataFrame({"alpha": ["x", "y"], "halflife": [10.0, 0.0], "config": ["c1", "c2"],
                  "created": ["t", "t"], "git": ["g", "g"]}).write_parquet(
        tmp_path / "summary_is.parquet")  # fmt: skip
    assert library.frozen_halflife("x") == {"halflife": 10.0, "config": "c1", "created": "t",
                                            "git": "g"}  # fmt: skip


# --------------------------------------------------------------------------- intraday engine


def test_intraday_engine_needs_allow_ph():
    with pytest.raises(PermissionError):
        E.run(lambda b, p: None, window="ph")
    with pytest.raises(PermissionError):
        ME.run_many(pl.DataFrame(), [ME.MSpec()], window="ph")
    with pytest.raises(ValueError):
        E.run(lambda b, p: None, window="oos")


def _result(days):
    days = np.array(days, dtype="datetime64[D]")
    tr = pl.DataFrame({"session": days[:2], "gross": [0.001, -0.0005], "net": [0.0, -0.001],
                       "cost": [0.001, 0.0005], "capped": [False, False]})  # fmt: skip
    return E.summarise("x", E.Spec(), tr, days, 0)


def test_run_log_keeps_ph_runs_apart(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    is_runs = tmp_path / "research" / "intraday" / "runs.parquet"
    r_is = _result(["2015-03-02", "2015-03-03", "2015-03-04"])
    r_ph = _result(["2021-03-01", "2021-03-02", "2021-03-03"])
    E.log_run(r_is, "test", "idea", {"z": 3})
    with pytest.raises(ValueError):  # a PH result is not an in-sample trial
        E.log_run(r_ph, "test", "idea", {"z": 3})
    E.log_run(r_ph, "test", "idea", {"z": 3}, window="ph")
    runs = pl.read_parquet(is_runs)
    assert runs.height == 1 and runs["window"].to_list() == ["is"]
    ph_runs = pl.read_parquet(ph.path("runs.parquet"))
    assert ph_runs.height == 1 and ph_runs["window"].to_list() == ["ph"]
    with pytest.raises(PermissionError):
        E.log_run(_result(["2021-12-31", "2022-01-03", "2022-01-04"]), "t", window="ph")
