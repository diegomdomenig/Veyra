"""Decision 12 (2026-12-17): panel start 4 years before the first evaluated session, single
precision, and the 4-year look-back check. Synthetic data only."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research import backtest, evaluate, leak, ops, panel, risk
from veyra.research.alphas import Alpha, Ctx

# --------------------------------------------------------------------------- panel start


def test_panel_start_is_four_years_before_the_first_evaluated_session():
    assert panel.panel_start(date(2012, 1, 3)) == date(2008, 1, 2)
    # 2012-2015 has fewer than 1,008 sessions (Hurricane Sandy): the session cap wins
    s = panel.panel_start(date(2016, 1, 4))
    assert s == date(2011, 12, 29)
    cal = panel.nyse_sessions(date(2011, 1, 1), date(2016, 1, 4))
    assert len(cal) - 1 - int(np.searchsorted(cal, np.datetime64(s, "D"))) == 1008
    assert panel.panel_start(date(2024, 1, 2)) <= date(2020, 1, 2)


def test_default_start_follows_the_windows(monkeypatch):
    assert panel.default_start() == date(2008, 1, 2)
    monkeypatch.setattr(panel, "WINDOWS", {"wf": (date(2016, 1, 4), date(2017, 12, 29))})
    assert panel.default_start() == panel.panel_start(date(2016, 1, 4))


def _fake_inputs(monkeypatch):
    """Tiny calendar, universe and bars for ``panel.load``: A is a member in December 2007
    only, B from 2007-12-31 on."""
    from veyra import universe
    from veyra.clean import delistings, identity, prices

    days = [date(2007, 12, 27), date(2007, 12, 28), date(2007, 12, 31), date(2008, 1, 2),
            date(2008, 1, 3), date(2008, 1, 4)]  # fmt: skip
    monkeypatch.setattr(identity, "load_calendar",
                        lambda: pl.DataFrame({"date": days}).with_row_index("di"))  # fmt: skip
    u = pl.DataFrame({
        "formation_date": [date(2007, 11, 30), date(2007, 12, 31)],
        "effective_start": [date(2007, 12, 3), date(2008, 1, 2)],
        "effective_end": [date(2007, 12, 31), date(2008, 1, 31)],
        "security_id": ["A", "B"], "member": [True, True], "rank": [1, 1],
        "cik": ["1", "2"], "sic_code": ["2834", "7372"],
    })  # fmt: skip
    monkeypatch.setattr(universe, "load", lambda size=None: u)
    daily = pl.DataFrame({
        "date": [d for d in days if d <= date(2007, 12, 31)] + [d for d in days if d >= date(2008, 1, 2)],
        "security_id": ["A"] * 3 + ["B"] * 3,
        "formation_date": [date(2007, 11, 30)] * 3 + [date(2007, 12, 31)] * 3,
    })  # fmt: skip
    monkeypatch.setattr(universe, "daily", lambda size=None: daily)
    rows = []
    for sid in ("A", "B"):
        for i, d in enumerate(days):
            px = 10.0 + i
            rows.append({
                "security_id": sid, "date": d, "close_clean": px, "open": px - 0.5, "vwap": px,
                "split_factor": 1.0, "dividend": 0.0, "ret": 0.01 * (i + 1),
                "tr_index": 1.0 + i, "dollar_volume": 1e6, "ret_suspect": False, "high": px,
                "low": px - 1, "volume": 1e5, "transactions": 100, "identity_break": False,
            })  # fmt: skip
    bars = pl.DataFrame(rows)
    monkeypatch.setattr(prices, "scan_research", lambda: bars.lazy())
    monkeypatch.setattr(
        panel,
        "_session_vwap",
        lambda *a, **k: pl.DataFrame(
            schema={"security_id": pl.String, "date": pl.Date, "_rth_vwap": pl.Float64}
        ).lazy(),
    )
    monkeypatch.setattr(delistings, "load", lambda: None)


def test_load_starts_at_the_start_and_drops_earlier_members(monkeypatch):
    _fake_inputs(monkeypatch)
    p = panel.load(end=date(2008, 1, 4), size=2000, start=date(2008, 1, 2))
    assert p.dates[0] == np.datetime64("2008-01-02") and p.T == 3
    assert p.ids == ["B"]  # A has no member day from the start on
    assert p.ret.dtype == np.float32 and p.dv.dtype == np.float32
    assert p.r_on.dtype == np.float32 and p.close.dtype == np.float32
    assert p.logp.dtype == np.float64  # a long cumulative sum stays double
    np.testing.assert_allclose(p.ret[:, 0], [0.04, 0.05, 0.06], rtol=1e-6)
    q = panel.load(end=date(2008, 1, 4), size=2000, start=date(2008, 1, 2), precision="f64")
    assert q.ret.dtype == np.float64 and q.r_on.dtype == np.float64
    full = panel.load(end=date(2008, 1, 4), size=2000, start=date(2007, 1, 1))
    assert full.ids == ["A", "B"] and full.T == 6


def test_cache_path_names_start_and_precision(tmp_path, monkeypatch):
    monkeypatch.setattr(panel, "input_stamp", lambda *a, **k: "stamp")
    monkeypatch.setattr(panel.config, "DATA_DIR", tmp_path)
    a = panel.cache_path(date(2023, 12, 31), 2000)
    assert a.name == f"panel_v{panel.CACHE_VERSION}_2008-01-02_2023-12-31_stamp.npz"
    b = panel.cache_path(date(2023, 12, 31), 2000, precision="f64")
    assert b.name == f"panel_v{panel.CACHE_VERSION}_2008-01-02_2023-12-31_stamp_f64.npz"
    c = panel.cache_path(date(2023, 12, 31), 2000, start=date(2019, 12, 30))
    assert "_2019-12-30_2023-12-31_" in c.name


# --------------------------------------------------------------------------- ops in float32


def _x(T=300, N=37, seed=0, nan=0.1):
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 0.02, (T, N))
    x[rng.random((T, N)) < nan] = np.nan
    return x


@pytest.mark.parametrize("fn", [
    lambda x: ops.ts_sum(x, 20), lambda x: ops.ts_mean(x, 20), lambda x: ops.ts_std(x, 63),
    lambda x: ops.ts_corr(x, x[::-1].copy(), 20), lambda x: ops.ts_beta(x, x[:, 0], 40),
    lambda x: ops.delay(x, 3), lambda x: ops.ewm(x, 5), lambda x: ops.ewm(x, 5, max_gap=3),
    lambda x: ops.ts_max(x, 10), lambda x: ops.ts_rank(x, 10), lambda x: ops.decay_linear(x, 5),
    lambda x: ops.cs_rank(x), lambda x: ops.cs_demean(x),
    lambda x: ops.cs_demean(x, groups=np.tile(np.arange(x.shape[1]) % 4, (x.shape[0], 1))),
    lambda x: ops.cs_zscore(x), lambda x: ops.cs_winsorize(x, 0.05),
    lambda x: ops.cs_winsorize(x, 0.05, nonzero=True),
    lambda x: ops.cs_neutralize(x, [np.abs(x[::-1].copy())]), lambda x: ops.cs_scale(x),
    lambda x: ops.ffill(x), lambda x: ops.gate(x, np.isfinite(x) & (x > 0), hold=2),
])  # fmt: skip
def test_ops_keep_float32_and_match_float64(fn):
    x = _x()
    a = fn(x)
    b = fn(x.astype(np.float32))
    assert a.dtype == np.float64
    assert b.dtype == np.float32
    np.testing.assert_array_equal(np.isfinite(a), np.isfinite(b))
    ok = np.isfinite(a)
    np.testing.assert_allclose(b[ok], a[ok], rtol=2e-4, atol=2e-6)


def test_column_and_row_blocks_change_nothing(monkeypatch):
    x = _x(T=200, N=600, seed=3)
    y = _x(T=200, N=600, seed=4)
    whole = [ops.ts_std(x, 20), ops.ts_corr(x, y, 30), ops.ts_beta(x, y[:, 0], 40),
             ops.ts_mean(x, 5), ops.cs_rank(x)]  # fmt: skip
    monkeypatch.setattr(ops, "COL_BLOCK", 7)
    monkeypatch.setattr(ops.RankIndex, "INIT_BLOCK", 3)
    blocked = [ops.ts_std(x, 20), ops.ts_corr(x, y, 30), ops.ts_beta(x, y[:, 0], 40),
               ops.ts_mean(x, 5), ops.cs_rank(x)]  # fmt: skip
    for a, b in zip(whole, blocked, strict=True):
        np.testing.assert_array_equal(a, b)
    lay = ops.Packed(np.isfinite(x))
    monkeypatch.setattr(ops.RankIndex, "INIT_BLOCK", 256)
    lay2 = ops.Packed(np.isfinite(x))
    np.testing.assert_array_equal(lay.cols, lay2.cols)


def test_ts_std_of_float32_is_computed_in_double():
    # a large mean and a small spread: float32 sums of squares would cancel badly
    rng = np.random.default_rng(1)
    x = (100.0 + rng.normal(0, 1e-3, (500, 3))).astype(np.float32)
    s32 = ops.ts_std(x, 63)
    s64 = ops.ts_std(x.astype(np.float64), 63)
    np.testing.assert_allclose(s32[100:], s64[100:], rtol=1e-5)


# --------------------------------------------------------------------------- context and evaluator


def _panel32(p):
    from dataclasses import replace

    f = {k: getattr(p, k).astype(np.float32) for k in ("ret", "dv", "r_on", "r_id", "r_vwap")}
    return replace(p, **f)


def test_ctx_keeps_its_panels_in_the_panels_precision():
    p, snap, fd = leak.synthetic(T=300, N=30)
    c64 = Ctx(p, fund=fd, snapshot=snap)
    assert c64.lr.dtype == np.float64 and c64.vol63.dtype == np.float64
    p32 = _panel32(p)
    c = Ctx(p32, fund=fd, snapshot=snap)
    assert c.float_dtype == np.float32
    assert c.lr.dtype == np.float32 and c.vol63.dtype == np.float32
    assert c.beta.dtype == np.float32 and c.ind_lr.dtype == np.float32
    assert c.get("mine", lambda: np.zeros(p.ret.shape)).dtype == np.float32
    assert c.get("cum", lambda: np.zeros(p.ret.shape), double=True).dtype == np.float64
    assert c.get("row", lambda: np.zeros(p.T)).dtype == np.float64  # not a (T, N) panel
    assert risk.exposure(c, "size", 1).dtype == np.float32


def _planted(p_, c):
    """A score that knows a bit of tomorrow's return (so the Sharpe is large and stable)."""
    nxt = np.vstack([p_.ret[1:], np.full((1, p_.N), np.nan)])
    rng = np.random.default_rng(7)
    return (0.3 * nxt + rng.normal(0, 0.02, p_.ret.shape)).astype(p_.ret.dtype)


def test_evaluation_in_float32_matches_float64(monkeypatch):
    p, snap, fd = leak.synthetic(T=600, N=80, seed=2)
    d0 = np.datetime64("2019-01-02")
    p.dates = d0 + np.arange(p.T).astype("timedelta64[D]")
    monkeypatch.setattr(evaluate, "WINDOWS", {"is": (date(2019, 6, 1), date(2020, 8, 1))})
    import veyra.research.panel as P

    monkeypatch.setattr(P, "WINDOWS", {"is": (date(2019, 6, 1), date(2020, 8, 1))})
    a = Alpha("planted", "T", "-", "planted", _planted)
    out = {}
    for tag, q in (("f64", p), ("f32", _panel32(p))):
        ctx = Ctx(q, fund=fd, snapshot=snap)
        raw = a.fn(q, ctx)
        x = evaluate.prepare(raw, ctx, a.neutral)
        assert x.dtype == (np.float32 if tag == "f32" else np.float64)
        w = evaluate.weights(x, ctx, a.neutral, 5)
        assert w.dtype == x.dtype
        ev = evaluate.evaluate(a, q, ctx, "is", halflives=(0, 5), two_way=False)
        out[tag] = ev.summary
    for m in ("sharpe_gross_h0", "sharpe_gross_best", "sharpe_net"):
        assert abs(out["f32"][m] - out["f64"][m]) < 0.01, m
    assert abs(out["f32"]["ic_mean"] - out["f64"]["ic_mean"]) < 1e-3


def test_backtest_sums_in_double_on_float32_books():
    rng = np.random.default_rng(0)
    w = rng.normal(0, 1e-3, (50, 400))
    r = rng.normal(0, 0.02, (50, 400))
    dates = np.arange(50).astype("datetime64[D]")
    a = backtest.run(w, r, dates)
    b = backtest.run(w.astype(np.float32), r.astype(np.float32), dates,
                     work=backtest.workspace(w.shape, np.float32))  # fmt: skip
    assert b.gross.dtype == np.float64
    np.testing.assert_allclose(b.gross, a.gross, rtol=1e-5, atol=1e-10)
    np.testing.assert_allclose(b.turnover, a.turnover, rtol=1e-5)


# --------------------------------------------------------------------------- the look-back check


@pytest.fixture(scope="module")
def long_data():
    return leak.synthetic(T=1150, N=25, seed=3)


def _rev20(p_, c):
    return -ops.ts_sum(ops.delay(c.lr, 1), 20)


def test_a_short_window_alpha_passes(long_data):
    p, snap, fd = long_data
    cuts = leak.assert_lookback_cap(_rev20, p, snap, fd)
    assert len(cuts) == 2 and all(c + 1008 < p.T for c in cuts)


def test_a_window_of_exactly_the_cap_passes(long_data):
    p, snap, fd = long_data
    leak.assert_lookback_cap(lambda p_, c: ops.ts_mean(c.lr, 1009, 2), p, snap, fd, cuts=[50])


def test_an_expanding_window_fails(long_data):
    p, snap, fd = long_data

    def expanding(p_, c):
        cum = np.cumsum(np.nan_to_num(c.lr), axis=0, dtype=np.float64)
        return cum / np.arange(1, p_.T + 1)[:, None]

    with pytest.raises(AssertionError, match="more than 1008 sessions back"):
        leak.assert_lookback_cap(expanding, p, snap, fd)


def test_a_window_one_row_too_long_fails(long_data):
    p, snap, fd = long_data
    with pytest.raises(AssertionError):
        leak.assert_lookback_cap(lambda p_, c: ops.ts_mean(c.lr, 1010, 2), p, snap, fd,
                                 cuts=[50])  # fmt: skip


def test_old_fundamentals_and_seeded_inputs_are_checked(long_data):
    p, snap, fd = long_data
    with pytest.raises(AssertionError):  # the all-history mean of a fundamental
        leak.assert_lookback_cap(lambda p_, c: np.cumsum(c.fund("equity"), axis=0), p, snap, fd)
    seeded = np.random.default_rng(1).normal(size=p.ret.shape)
    with pytest.raises(AssertionError):
        leak.assert_lookback_cap(
            lambda p_, c: np.cumsum(c.get("events", lambda: None), axis=0), p, snap, fd,
            seed={"events": seeded})  # fmt: skip
    leak.assert_lookback_cap(
        lambda p_, c: ops.ts_sum(c.get("events", lambda: None), 63), p, snap, fd,
        seed={"events": seeded})  # fmt: skip


def test_an_ewma_without_a_cutoff_fails_unless_loosened(long_data):
    p, snap, fd = long_data

    def smooth(h):
        return lambda p_, c: ops.ewm(ops.delay(c.lr, 1), h)

    with pytest.raises(AssertionError):  # weight 0.5 ** (1008 / 63): 1.5e-5
        leak.assert_lookback_cap(smooth(63), p, snap, fd)
    leak.assert_lookback_cap(smooth(63), p, snap, fd, rtol=0, atol=1e-6)
    leak.assert_lookback_cap(smooth(21), p, snap, fd)  # 4e-15: rounding


def test_a_short_panel_is_an_error():
    p, snap, fd = leak.synthetic(T=400, N=10)
    with pytest.raises(AssertionError, match="too short"):
        leak.assert_lookback_cap(_rev20, p, snap, fd)


# --------------------------------------------------------------------------- the rebuild check


def test_precision_check_table_separates_start_and_precision(tmp_path, monkeypatch):
    import json

    from veyra.research import precision_check as pc

    monkeypatch.setattr(pc, "out_dir", lambda: tmp_path)
    st = {"sharpe_gross_h0": 1.0, "sharpe_gross_best": 1.2, "ic_mean": 0.003,
          "other_sharpe_gross_best": 0.9}  # fmt: skip
    monkeypatch.setattr(pc, "stored", lambda n: st if n == "a" else None)
    f64 = {"a": dict(st, sharpe_gross_h0=0.95), "b": {"error": "KeyError: x"}}
    f32 = {"a": dict(st, sharpe_gross_h0=0.97, sharpe_gross_best=1.2001, peak_gb=1.9)}
    for tag, d in (("f64", f64), ("f32", f32)):
        (tmp_path / f"{tag}.json").write_text(json.dumps({"meta": {}, "alphas": d}))
    out = pc.table(("a", "b")).splitlines()
    h0 = next(x for x in out if x.startswith("a ") and "sharpe_gross_h0" in x)
    assert h0.split()[-3:] == ["-0.050", "0.020", "!"]  # start effect, precision effect, flag
    best = next(x for x in out if x.startswith("a ") and " sharpe_gross_best" in x)
    assert not best.endswith("!")
    assert any("f64 error: KeyError" in x for x in out)
    assert any("f32 1.9 GB" in x for x in out)
