"""Tests for the holdout seal (``veyra.research.ph``): 2024+ is unreachable in the sealed
mode, windows other than the in-sample one need an explicit permission, and the daily
evaluator's in-sample results are unchanged."""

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

sys.path.insert(0, str(Path(__file__).parent))
from test_alpha_harness import _fund, _panel  # noqa: E402

# --------------------------------------------------------------------------- windows


def test_window_values():
    assert ph.window("is") == (date(2012, 1, 3), date(2023, 12, 31)) == panel.WINDOWS["is"]
    assert date(2024, 1, 1) == ph.HARD_STOP
    assert ph.years("is") == list(range(2012, 2024))
    for retired in ("ph", "holdout"):
        with pytest.raises(ValueError):
            ph.window(retired)


def test_a_window_reaching_the_holdout_is_refused(monkeypatch):
    monkeypatch.setitem(panel.WINDOWS, "is", (date(2012, 1, 3), date(2024, 1, 2)))
    with pytest.raises(PermissionError):
        ph.window("is")


# --------------------------------------------------------------------------- guard


@pytest.mark.parametrize(
    "x",
    [
        date(2024, 1, 2),
        date(2024, 1, 1),
        datetime(2024, 1, 2, 10, 0),
        "2024-01-02",
        np.datetime64("2024-01-02"),
        2024,
        2030,
        np.int64(2024),
        np.array(["2023-12-29", "2024-01-02"], dtype="datetime64[D]"),
        np.array([2020, 2024]),
        pl.Series([date(2023, 12, 29), date(2024, 1, 2)]),
        pl.Series([2023, 2024]),
        pl.DataFrame({"id": [1, 2], "session": [date(2023, 12, 29), date(2024, 1, 2)]}),
        [date(2020, 1, 2), 2024],
        # 15:00 New York on 2024-01-02
        datetime(2024, 1, 2, 20, 0, tzinfo=UTC),
    ],
)
def test_guard_refuses_the_holdout(x):
    with pytest.raises(PermissionError):
        ph.guard(x)


def test_guard_passes_2023_and_judges_tz_aware_times_in_new_york():
    for x in (date(2023, 12, 31), "2023-12-31", 2023, np.datetime64("2023-12-31"),
              pl.Series([date(2020, 1, 2), date(2023, 12, 29)]), None,
              np.array([], dtype="datetime64[D]")):  # fmt: skip
        assert ph.guard(x) is x
    # 2024-01-01 00:30 UTC is 2023-12-31 19:30 in New York: still 2023
    ph.guard(datetime(2024, 1, 1, 0, 30, tzinfo=UTC))
    s = pl.Series([datetime(2024, 1, 1, 0, 30)]).dt.replace_time_zone("UTC")
    ph.guard(s)
    with pytest.raises(PermissionError):
        ph.guard(pl.Series([datetime(2024, 1, 1, 6, 0)]).dt.replace_time_zone("UTC"))


# --------------------------------------------------------------------------- clip


def test_clip_ranges_and_frames():
    assert ph.clip((date(2011, 6, 1), date(2023, 12, 31)), "is") == (
        date(2012, 1, 3), date(2023, 12, 31))  # fmt: skip
    assert ph.clip(("2011-06-01", "2013-06-30"), "is", start=date(2011, 1, 1)) == (
        date(2011, 6, 1), date(2013, 6, 30))  # fmt: skip
    with pytest.raises(PermissionError):
        ph.clip((date(2020, 1, 1), date(2024, 6, 30)), "is")
    df = pl.DataFrame({"date": [date(2011, 12, 30), date(2012, 1, 3), date(2023, 12, 29),
                                date(2024, 1, 2)], "x": [1, 2, 3, 4]})  # fmt: skip
    assert ph.clip(df, "is")["x"].to_list() == [2, 3]
    lazy = ph.clip(df.lazy(), "is", start=date(2011, 1, 1))
    assert isinstance(lazy, pl.LazyFrame) and lazy.collect()["x"].to_list() == [1, 2, 3]
    ts = pl.DataFrame({"ts": [datetime(2023, 12, 29, 20, 0), datetime(2024, 1, 2, 15, 0)]})
    ts = ts.with_columns(pl.col("ts").dt.replace_time_zone("America/New_York"))
    assert ph.clip(ts, "is", col="ts").height == 1


# --------------------------------------------------------------------------- require, paths


@pytest.fixture
def open_window(monkeypatch):
    """A second window, as the holdout window "ho" exists in open mode."""
    monkeypatch.setitem(panel.WINDOWS, "ho", (date(2020, 1, 2), date(2021, 12, 31)))


def test_require(open_window):
    assert ph.require("is") == ph.window("is")
    with pytest.raises(PermissionError):
        ph.require("ho")
    assert ph.require("ho", True) == ph.window("ho")


def test_out_of_sample_paths_are_apart_from_in_sample(tmp_path, monkeypatch, open_window):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    root = tmp_path / "research" / "intraday" / "ph"
    assert ph.root() == root
    assert ph.path("auction", "v2") == root / "auction" / "v2"
    assert ph.path("x", "y.parquet", mkdir=True).parent.is_dir()
    base = tmp_path / "research" / "intraday" / "auction" / "v2"
    assert ph.cache_root(base, "is") == base
    assert ph.cache_root(base, "ho") == root / "auction" / "v2"
    assert ph.cache_root(tmp_path / "research" / "ix", "ho") == root / "ix"
    assert ph.cache_root(Path("C:/elsewhere/cache"), "ho") == root / "cache"
    assert ph.tag({"z": 3}, "ho") == {"z": 3, "window": "ho"}


def test_research_dir_is_per_universe(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    assert panel.research_dir(1000) == tmp_path / "research"
    assert panel.research_dir(2000) == tmp_path / "research" / "u2000"
    end = date(2023, 12, 31)
    assert panel.cache_path(end, 1000) != panel.cache_path(end, 2000)
    assert panel.cache_path(end, 2000).parent == tmp_path / "research" / "u2000"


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
    # re-baselined 2026-12-17: the styles the weights of t are neutralised to are those of
    # t-1 (decision 1); the market version above did not change
    "industry+style": {
        "ic_mean": 0.030024171597205305, "halflife": 10.0, "sharpe_net": 4.589849984109051,
        "sharpe_gross": 4.8323284383826275, "sharpe_gross_h0": 4.498069479893013,
        "turnover": 0.05362475273054984, "sharpe_net_lag1": 4.553819555396342,
        "long_leg_ann": 0.08051698204067019, "style_r2": 0.08354889374525987,
        "net_by_h": [3.687457484682839, 4.197243228854951, 4.551371799734094,
                     4.589849984109051, 4.360587896512634],
        "pnl_net_sum": 0.2322800413597611, "by_year_gross": [4.254418004196599, 5.288508860938236],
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
    # half-lives 40 and 60 were added on 2026-12-17; the first five are unchanged (but for the order of adding in the compiled kernels: 2e-9)
    net_by_h = [r["sharpe_net"] for r in ev.by_halflife][: len(g["net_by_h"])]
    assert net_by_h == pytest.approx(g["net_by_h"], rel=1e-8)
    assert float(ev.pnl["net_best"].sum()) == pytest.approx(g["pnl_net_sum"], rel=1e-9)
    assert [r["sharpe_gross"] for r in ev.by_year] == pytest.approx(g["by_year_gross"], rel=1e-9)
    assert (ev.start, ev.end) == ("2011-08-01", "2012-06-29")


def test_evaluator_refuses_a_panel_window_reaching_the_holdout(monkeypatch):
    p = _panel(40, 60)
    p.dates = np.arange(np.datetime64("2023-11-20", "D"), np.datetime64("2023-11-20", "D") + 40).astype(
        "datetime64[D]")  # fmt: skip
    monkeypatch.setitem(panel.WINDOWS, "is", (date(2023, 12, 1), date(2024, 6, 30)))
    with pytest.raises(PermissionError):
        evaluate.evaluate(Alpha("t", "T", "-", "t", lambda p_, c_: p_.ret, "market"), p,
                          Ctx(p, fund=_fund(p)), "is")  # fmt: skip


def test_library_is_in_sample_only(open_window):
    name = sorted(REGISTRY)[0]
    with pytest.raises(PermissionError):
        library.run([name], "ho")
    with pytest.raises(PermissionError):
        library.report("ho")
