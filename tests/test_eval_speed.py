"""The evaluation speed-ups change no results.

- ``RankIndex`` ranks exactly like a straightforward per-row ranking.
- The rank IC equals SciPy's Spearman correlation.
- A backtest run on the window plus a margin equals the full-panel one inside the window.
- The derived-panel disk cache returns the same arrays, read-only, and is rebuilt when an
  input changes.
"""

from __future__ import annotations

import numpy as np
import pytest
from scipy.stats import spearmanr
from test_alpha_harness import _fund, _panel

from veyra.research import backtest, derived, evaluate, ops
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
