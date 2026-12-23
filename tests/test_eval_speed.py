"""The evaluation speed-ups change no results.

- ``RankIndex`` ranks exactly like a straightforward per-row ranking.
- The rank IC equals SciPy's Spearman correlation.
- A backtest run on the window plus a margin equals the full-panel one inside the window.
- The derived-panel disk cache returns the same arrays, read-only, and is rebuilt when an
  input changes.
"""

from __future__ import annotations

from functools import partial

import numpy as np
import pytest
from scipy.stats import spearmanr
from test_alpha_harness import _fund, _panel

from veyra.research import backtest, derived, evaluate, ops, risk
from veyra.research.alphas import Ctx


def _reference_rank(x: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
    """The original per-row implementation of ``ops.cs_rank``."""
    ok = np.isfinite(x) if mask is None else np.isfinite(x) & mask
    xf = np.where(ok, x, np.inf)
    srt = np.sort(xf, axis=1)
    ranks = np.empty(x.shape)
    for t in range(x.shape[0]):
        s = srt[t]
        ranks[t] = (np.searchsorted(s, xf[t], "left") + np.searchsorted(s, xf[t], "right") - 1) / 2
    n = ok.sum(axis=1, keepdims=True).astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = ranks / (n - 1) - 0.5
    out[~ok | np.broadcast_to(n < 2, x.shape)] = np.nan
    return out


def _messy(seed: int, T: int = 60, N: int = 40) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x = np.round(rng.normal(size=(T, N)) * 3) / 3  # many ties
    x[rng.random((T, N)) < 0.3] = np.nan
    x[5] = np.nan  # an empty row
    x[6, 1:] = np.nan  # a row with a single name
    x[7] = 1.0  # a row of one value
    return x


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_rank_index_matches_reference_rank(seed):
    x = _messy(seed)
    mask = np.random.default_rng(seed + 10).random(x.shape) < 0.8
    R = ops.RankIndex(x)
    for m in (None, mask):
        ref = _reference_rank(x, m)
        np.testing.assert_array_equal(R.rank(m), ref)
        np.testing.assert_array_equal(ops.cs_rank(x, m), ref)
        # centred ranks are 2 * rank - (n - 1): proportional to the scaled rank
        c, n = R.centred(m)
        ok = np.isfinite(ref)
        np.testing.assert_allclose(c[ok], (ref * 2 * (n[:, None] - 1))[ok], atol=1e-9)
        assert (c[~ok] == 0).all()


def test_rank_ic_equals_scipy_spearman():
    rng = np.random.default_rng(3)
    T, N = 30, 120
    x = np.round(rng.normal(size=(T, N)), 1)
    f = 0.3 * x + rng.normal(size=(T, N))
    x[rng.random((T, N)) < 0.2] = np.nan
    f[rng.random((T, N)) < 0.1] = np.nan
    ic = evaluate.rank_ic(x, f)
    for t in range(T):
        m = np.isfinite(x[t]) & np.isfinite(f[t])
        assert m.sum() >= evaluate.MIN_NAMES_IC
        assert ic[t] == pytest.approx(spearmanr(x[t, m], f[t, m]).statistic, abs=1e-12)
    few = np.isfinite(x).copy()
    few[0, evaluate.MIN_NAMES_IC - 5 :] = False  # too few names that session: no IC
    assert np.isnan(evaluate.rank_ic(np.where(few, x, np.nan), f)[0])
    ic2 = evaluate.rank_ic(x, None, x_index=ops.RankIndex(x), fwd_index=ops.RankIndex(f))
    np.testing.assert_allclose(ic2, ic, atol=1e-15)


def test_windowed_backtest_equals_full_backtest():
    rng = np.random.default_rng(4)
    T, N = 200, 30
    ret = rng.normal(0, 0.02, (T, N))
    w = ops.cs_scale(rng.normal(size=(T, N)))
    dates = np.datetime64("2015-01-01", "D") + np.arange(T)
    lo, hi = 120, 180
    bt = slice(lo - evaluate.BACKTEST_MARGIN, hi + 1)
    for lag in (0, 1):
        full = backtest.run(w, ret, dates, lag=lag).window(dates[lo], dates[hi])
        part = backtest.run(w[bt], ret[bt], dates[bt], lag=lag).window(dates[lo], dates[hi])
        for k in ("net", "gross", "cost", "borrow", "turnover", "long", "short"):
            np.testing.assert_allclose(getattr(part, k), getattr(full, k), atol=1e-15)


def test_derived_cache_reuses_and_invalidates(tmp_path, monkeypatch):
    monkeypatch.setattr(derived, "ROOT", tmp_path)
    p = _panel(T=120, N=20)
    calls = []

    def build():
        calls.append(1)
        return np.arange(p.T * p.N, dtype=float).reshape(p.T, p.N)

    a = Ctx(p, persist=True).get("style_test", build)
    b = Ctx(p, persist=True).get("style_test", build)  # a new process would see the file
    assert len(calls) == 1
    np.testing.assert_array_equal(a, b)
    with pytest.raises(ValueError):
        b[0, 0] = 1.0  # memory-mapped read-only
    Ctx(p, persist=True).get("not_persisted", build)  # other keys stay in memory
    assert len(calls) == 2
    p.ret[0, 0] += 0.01  # a different panel: a new signature, so rebuilt
    Ctx(p, persist=True).get("style_test", build)
    assert len(calls) == 3
    # synthetic fundamentals (tests) never touch the disk
    Ctx(p, fund=_fund(p), persist=True).get("style_test", build)
    assert len(calls) == 4


def test_ewm_max_gap():
    from veyra.research import ops

    x = np.array([[1.0, 1.0, np.nan, np.nan, np.nan, 3.0, 3.0]]).T
    carry = ops.ewm(x, 2)
    assert np.allclose(carry[2:5, 0], 1.0)  # default: carried through the gap
    g = ops.ewm(x, 2, max_gap=1)
    assert g[2, 0] == 1.0 and np.isnan(g[3:5, 0]).all()
    assert g[5, 0] == 3.0  # history dropped after the gap: a new mean starts
    assert np.isnan(ops.ewm(x, 2, max_gap=0)[2, 0])
    y = np.array([[1.0, np.nan, 2.0]]).T
    assert np.array_equal(ops.ewm(y, 3, max_gap=5), ops.ewm(y, 3))  # short gaps unchanged


# --------------------------------------------------------------------------- 2026-12-17 speed-ups
# Each change must give the same numbers to the bit as the code it replaced.


def _univ_panel(T: int = 260, N: int = 90, seed: int = 11):
    """A synthetic panel whose universe changes over time (about half the names a day)."""
    rng = np.random.default_rng(seed)
    p = _panel(T=T, N=N)
    univ = rng.random((T, N)) < 0.5
    univ[:, :40] = True  # enough names for the IC every day
    p.member, p.primary = univ.copy(), univ.copy()
    return p


def test_packed_layout_round_trips_and_ranks_the_same():
    rng = np.random.default_rng(1)
    x = _messy(3, T=50, N=60)
    m = rng.random(x.shape) < 0.6
    P = ops.Packed(m)
    assert P.cols.shape[1] == m.sum(axis=1).max()
    np.testing.assert_array_equal(P.scatter(P.gather(x)), np.where(m, x, np.nan))
    ranked = P.scatter(ops.cs_rank(P.gather(x), P.gather(m, False)))
    np.testing.assert_array_equal(ranked, ops.cs_rank(x, m))
    # centred ranks in blocks of rows, packed or not, are the same integers
    R, Rp = ops.RankIndex(x), ops.RankIndex(P.gather(x))
    full, n_full = R.centred(m)
    for block in (1, 7, 128):
        Rp.BLOCK = block
        c, n = Rp.centred(P.gather(m, False))
        np.testing.assert_array_equal(P.scatter(c, 0), np.where(m, full, 0))
        np.testing.assert_array_equal(n, n_full)
    c, n = R.centred(m[10:20], rows=slice(10, 20))
    np.testing.assert_array_equal(c, full[10:20])


def test_forward_rank_index_matches_the_full_one():
    p = _univ_panel()
    rows, last = slice(30, 200), 180
    P = ops.Packed(p.primary).rows(rows)
    for k in (1, 5, 20):
        idx = ops.forward_rank_index(p.ret, P, rows, k, last)
        f = evaluate._forward(p.ret, k, last)[rows]
        ref = ops.RankIndex(P.gather(f))
        np.testing.assert_array_equal(idx.ok, ref.ok)
        np.testing.assert_array_equal(idx.packed(), ref.packed())
        again = ops.RankIndex.from_arrays(idx.ok, idx.packed())
        np.testing.assert_array_equal(again.centred()[0], ref.centred()[0])


def test_packed_ic_equals_full_width_ic():
    p = _univ_panel()
    ctx = Ctx(p, fund=_fund(p))
    rng = np.random.default_rng(2)
    x = evaluate.prepare(rng.normal(size=p.ret.shape), ctx, "industry")
    rows, last = slice(30, 200), 199
    P = evaluate.univ_packed(ctx).rows(rows)
    full = evaluate.rank_ic(x[rows], evaluate._forward(p.ret, 1, last)[rows])
    fi = evaluate._forward_ranked(ctx, 1, rows, last)
    packed = evaluate.rank_ic(P.gather(x[rows]), None, fwd_index=fi)
    np.testing.assert_array_equal(packed, full)
    raw = np.where(rng.random(p.ret.shape) < 0.2, rng.normal(size=p.ret.shape), 0.0)
    xs = evaluate.prepare(raw, ctx, "industry")
    xw = xs[rows]
    a = evaluate.sparse_stats(
        raw,
        xw,
        ops.RankIndex(xw),
        ctx,
        rows,
        evaluate._forward_ranked(ctx, 1, rows, last, packed=False),
    )
    xp = P.gather(xw)
    b = evaluate.sparse_stats(raw, xp, ops.RankIndex(xp), ctx, rows, fi, P)
    assert a == b


def test_blocked_backtest_matches_a_plain_run():
    rng = np.random.default_rng(4)
    T, N = 120, 40
    ret = np.where(rng.random((T, N)) < 0.9, rng.normal(0, 0.02, (T, N)), np.nan)
    ret = np.asfortranarray(ret)  # the panel's order
    w = ops.cs_scale(rng.normal(size=(T, N)))
    w[70, 3] = np.nan  # a missing weight holds nothing
    sus = rng.random((T, N)) < 0.05
    dates = np.datetime64("2015-01-01", "D") + np.arange(T)
    spread, impact = rng.random((T, N)) * 1e-3, rng.random((T, N)) * 1e-6
    shared = {"returns": backtest.prepare_returns(ret)}
    assert shared["returns"].r.flags.c_contiguous and T % backtest.BLOCK
    for kw in ({}, {"lag": 1}, {"lag": backtest.BLOCK + 3}, {"suspect": sus},
               {"spread": spread, "impact": impact}, {"spread": spread}):  # fmt: skip
        for weights in (w, np.asfortranarray(w)):
            a = backtest._run_reference(weights, ret, dates, kw.get("cost_bps", 5.0), 50.0,
                                        kw.get("lag", 0), kw.get("suspect"), kw.get("spread"),
                                        kw.get("impact"), 100e6)  # fmt: skip
            for extra in ({}, shared):
                b = backtest.run(weights, ret, dates, **kw, **extra)
                for k in ("net", "gross", "cost", "borrow", "turnover", "long", "short",
                          "n_long", "n_short", "suspect_pnl"):  # fmt: skip
                    np.testing.assert_array_equal(getattr(b, k), getattr(a, k))


def _reference_ewm(x, halflife, min_periods=1, max_gap=None):
    """The original ``ops.ewm``: every column updated on every row."""
    a = 1.0 - 0.5 ** (1.0 / halflife)
    b = 1 - a
    T, N = x.shape
    out = np.full((T, N), np.nan, dtype=ops.out_dtype(x))
    num, den, cnt = np.zeros(N), np.zeros(N), np.zeros(N)
    last = np.full(N, -(10**9))
    for t in range(T):
        ok = np.isfinite(x[t])
        if max_gap is not None:
            fresh = ok & (t - last - 1 > max_gap)
            num[fresh] = den[fresh] = cnt[fresh] = 0.0
            last[ok] = t
        num = np.where(ok, b * num + a * x[t], num)
        den = np.where(ok, b * den + a, den)
        cnt += ok
        with np.errstate(invalid="ignore", divide="ignore"):
            out[t] = np.where(cnt >= min_periods, num / den, np.nan)
        if max_gap is not None:
            out[t, t - last > max_gap] = np.nan
    return out


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_ewm_matches_the_reference_to_the_bit(dtype):
    x = _messy(4, T=150, N=30).astype(dtype)
    x[40:60, :10] = np.nan  # long gaps
    for hl in (1, 5, 21):
        for mp in (1, 4):
            for gap in (None, 0, 3, 30):
                np.testing.assert_array_equal(
                    ops.ewm(x, hl, mp, gap), _reference_ewm(x, hl, mp, gap)
                )


def _reference_xs_regress(y, X, mask, groups):
    """The original ``risk._xs_regress``."""
    T, k = y.shape[0], len(X)
    coef, resid = np.full((T, k), np.nan), np.full(y.shape, np.nan, dtype=ops.out_dtype(y))
    for t in range(T):
        o = mask[t]
        if o.sum() < k + 10:
            continue
        Y = np.column_stack([y[t, o]] + [x[t, o] for x in X]).astype(np.float64)
        if groups is None:
            Y -= Y.mean(axis=0)
        else:
            g = groups[t, o].astype(np.int64)
            g -= g.min()
            c = np.bincount(g).astype(np.float64)
            for j in range(k + 1):
                s = np.bincount(g, weights=Y[:, j])
                Y[:, j] -= np.divide(s, c, out=np.zeros_like(s), where=c > 0)[g]
        b, *_ = np.linalg.lstsq(Y[:, 1:], Y[:, 0], rcond=None)
        coef[t] = b
        resid[t, o] = Y[:, 0] - Y[:, 1:] @ b
    return coef, resid


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_style_regression_matches_the_reference_to_the_bit(dtype):
    rng = np.random.default_rng(8)
    T, N = 40, 200
    y, *X = (rng.normal(size=(T, N)).astype(dtype) for _ in range(4))
    mask = rng.random((T, N)) < 0.6
    mask[3] = False  # nobody
    mask[4, 12:] = False  # too few names
    sic = np.asfortranarray(rng.choice([-1, 10, 11, 50, 73], size=(T, N)).astype(np.int16))
    for groups in (None, sic):
        for got, want in zip(risk._xs_regress(y, X, mask, groups),
                             _reference_xs_regress(y, X, mask, groups), strict=True):  # fmt: skip
            np.testing.assert_array_equal(got, want)


def test_cs_scale_blocks_match_one_pass():
    x = _messy(5, T=50, N=40).astype(np.float32)
    x[9, 0] = np.inf
    for gross in (1.0, 0.5):
        got = ops.cs_scale(x, gross)
        np.testing.assert_array_equal(got, ops._cs_scale(x, gross))
        assert got.dtype == np.float32 and (got[5] == 0).all()


def test_ewm_rows_and_weights_rows_match_the_full_arrays():
    p = _univ_panel()
    ctx = Ctx(p, fund=_fund(p), start_row=20)
    x = evaluate.prepare(np.random.default_rng(5).normal(size=p.ret.shape), ctx, "industry")
    rows = slice(60, 200)
    for hl in (0, 2, 10):
        np.testing.assert_array_equal(ops.ewm(x, hl, max_gap=3, rows=rows),
                                      ops.ewm(x, hl, max_gap=3)[rows])  # fmt: skip
    for neutral in ("industry", "market", "industry+style"):
        for scale in ("rank", "vol"):
            full = evaluate.weights(x, ctx, neutral, 5, scale, first_row=rows.start)[rows]
            part = evaluate.weights(x, ctx, neutral, 5, scale, first_row=rows.start, rows=rows)
            np.testing.assert_array_equal(part, full)


def test_scores_are_stored_compactly_and_read_back(tmp_path):
    from veyra.research import combine, library

    p = _univ_panel()
    ctx = Ctx(p, fund=_fund(p), start_row=25)
    x = evaluate.prepare(np.random.default_rng(6).normal(size=p.ret.shape), ctx, "industry+style")
    library.save_score("a", x, ctx, tmp_path)
    assert not (tmp_path / "a.npy").exists()
    want = x.astype(np.float32)
    want[:25] = np.nan
    np.testing.assert_array_equal(library.load_score("a", scores_dir=tmp_path), want)
    np.testing.assert_array_equal(library.load_score("a", slice(10, 90), tmp_path), want[10:90])
    np.testing.assert_array_equal(library.load_score("a", slice(40, 41), tmp_path), want[40:41])
    np.save(tmp_path / "b.npy", x.astype(np.float32))  # the old format still reads
    np.testing.assert_array_equal(library.load_score("b", slice(30, 60), tmp_path),
                                  x[30:60].astype(np.float32))  # fmt: skip
    za = combine.load_scores(["a", "b"], ctx.univ, 30, 120, tmp_path)
    np.testing.assert_array_equal(za[0], za[1])
    with pytest.raises(FileNotFoundError):
        library.load_score("c", scores_dir=tmp_path)


def test_batches_keep_ideas_together_and_contiguous(monkeypatch):
    from veyra.research import library

    names = [f"i{i // 3}__v{i % 3}" for i in range(14)]
    monkeypatch.setattr(library, "idea_of", lambda n: n.split("__")[0])
    for k in (1, 2, 3, 5, 20):
        bs = library.batches(names, k)
        assert [n for b in bs for n in b] == names and len(bs) <= k
        for b in bs[1:]:
            assert b[0].endswith("__v0")  # a batch starts at the first alpha of an idea


def test_evict_keeps_shared_panels():
    p = _panel(T=50, N=10)
    ctx = Ctx(p)
    _ = ctx.lr, ctx.liq_rank(63)
    keep = ctx.cached_keys()
    ctx.get("dx_px_idea_w5", lambda: np.zeros(3))
    ctx.get("vol63", lambda: np.zeros(3))
    ctx.get("fwdrank_1_0_10_9_ok", lambda: np.zeros(3))
    ctx.evict(keep)
    assert {"lr", "vol63", "fwdrank_1_0_10_9_ok", "liq_rank63"} <= ctx.cached_keys()
    assert "dx_px_idea_w5" not in ctx.cached_keys()


def test_panel_file_is_memory_mapped_read_only(tmp_path):
    from veyra.research import panel

    p = _panel(T=30, N=8)
    path = tmp_path / "p.npz"
    panel.save(p, path)
    q = panel.load_file(path)
    for k in ("ret", "dv", "member", "sic2", "close", "dates"):
        np.testing.assert_array_equal(getattr(q, k), getattr(p, k))
        assert not getattr(q, k).flags.writeable
    with pytest.raises(ValueError):
        q.ret[0, 0] = 1.0
    assert q.ids == p.ids


def test_each_alpha_is_recorded_as_it_finishes_and_failures_are_skipped(monkeypatch):
    from veyra.research import library

    p = _panel(T=30, N=5)
    ctx = Ctx(p)
    recorded, evicted = [], []
    monkeypatch.setattr(library, "_setup", lambda: (p, ctx, {}))
    monkeypatch.setattr(library, "idea_of", lambda n: n[0])
    monkeypatch.setattr(ctx, "evict", lambda keep: evicted.append(1))

    def work(name, window, v, two_way):
        if name == "b2":
            raise RuntimeError("broken alpha")
        return f"ev_{name}"

    monkeypatch.setattr(library, "_work", work)
    monkeypatch.setattr(library.evaluate, "record", lambda ev: recorded.append(ev))
    monkeypatch.setattr(library, "write_tearsheet", lambda ev: None)
    out = library._evaluate_batch(["a1", "b1", "b2", "b3"], "ex", None, None)
    assert recorded == ["ev_a1", "ev_b1", "ev_b3"]  # recorded one by one, b2 skipped
    assert [n for n, ev, err in out if err] == ["b2"]
    assert len(evicted) >= 2  # after each idea


def _add(x, y):
    return x + y


def test_fingerprint_sees_every_part_of_a_function():
    """The walk keeps the temporary objects it meets alive: a freed one's id, used again by
    the next, made the second partial or object array look already seen."""

    def build(a, b):
        f, g = partial(_add, a), partial(_add, b)
        x, y = np.array([a, "s"], dtype=object), np.array([b, "s"], dtype=object)
        return lambda v: (f(v), g(v), x, y)

    base = evaluate.fn_fingerprint(build(1, 2))
    assert evaluate.fn_fingerprint(build(1, 2)) == base
    assert evaluate.fn_fingerprint(build(1, 3)) != base
    assert evaluate.fn_fingerprint(build(3, 2)) != base

    def partials(b):
        f, g = partial(_add, 1), partial(_add, b)
        return lambda v: (f(v), g(v))

    def arrays(b):
        x, y = np.array([1, "s"], dtype=object), np.array([b, "s"], dtype=object)
        return lambda: (x, y)

    for make in (partials, arrays):
        assert evaluate.fn_fingerprint(make(2)) != evaluate.fn_fingerprint(make(3)), make
