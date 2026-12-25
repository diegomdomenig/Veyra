"""The compiled loops of ``fast_ops`` give the numbers of the array code in ``ops``, on data with
gaps, ties, zeros of both signs, infinities, empty columns and empty rows."""

from __future__ import annotations

import sys

import numpy as np
import pytest

from veyra.research import ops
from veyra.research.alphas import Ctx

pytest.importorskip("numba")

T, N = 330, 150  # more columns than one block of the loops


def messy(dtype, seed: int = 0, inf: bool = True) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(T, N)) * 10 ** rng.uniform(-3, 3, size=N)
    x[:, 10:20] = np.round(rng.normal(size=(T, 10)))  # ties
    x[:, 20:25] = rng.choice([0.0, -0.0, 1.0], size=(T, 5))
    x[rng.random((T, N)) < 0.15] = np.nan
    x[:, 30:60][rng.random((T, 30)) < 0.9] = np.nan  # a value now and then
    x[:, 60] = np.nan
    x[:, 61] = 3.25  # no variation
    x[100:180, 62:70] = np.nan
    x[200] = np.nan
    x[201, 1:] = np.nan
    x[202, 2:] = np.nan
    if inf:
        x[rng.random((T, N)) < 0.003] = np.inf
        x[rng.random((T, N)) < 0.003] = -np.inf
    return x.astype(dtype)


def both(monkeypatch, fn):
    """(compiled, array code)."""
    with monkeypatch.context() as m, np.errstate(all="ignore"):
        fast = fn()
        m.setattr(ops, "COMPILED", False)
        return fast, fn()


def same(a, b, rel: float = 0.0) -> None:
    assert a.dtype == b.dtype and a.shape == b.shape
    if not rel:
        np.testing.assert_array_equal(a, b)
        return
    np.testing.assert_array_equal(np.isfinite(a), np.isfinite(b))
    scale = np.nanmax(np.abs(np.where(np.isfinite(b), b, np.nan)), axis=0, initial=0)
    ok = np.isfinite(b)
    assert np.all((np.abs(a - b) <= rel * np.maximum(np.abs(b), 1e-3 * scale))[ok])


X, Y = 1, 2
WINDOWS = [(1, None), (2, None), (5, 1), (21, None), (63, 40), (252, None), (400, None)]
DTYPES = [np.float32, np.float64]


@pytest.mark.parametrize("dtype", DTYPES)
@pytest.mark.parametrize(("w", "mp"), WINDOWS)
def test_windows_are_equal(monkeypatch, dtype, w, mp):
    x, y = messy(dtype, X), messy(dtype, Y)
    m = y[:, 3]
    for fn in (ops.ts_sum, ops.ts_mean, ops.ts_std, ops.ts_max, ops.ts_min, ops.ts_rank):
        same(*both(monkeypatch, lambda fn=fn: fn(x, w, mp)))
    for fn in (ops.ts_corr, ops.ts_beta):
        same(*both(monkeypatch, lambda fn=fn: fn(x, y, w, mp)))
    same(*both(monkeypatch, lambda: ops.ts_beta(x, m, w, mp)))
    same(
        *both(monkeypatch, lambda: ops.decay_linear(x, w)),
        rel=1e-12 if dtype == np.float64 else 2e-7,
    )


@pytest.mark.parametrize("dtype", DTYPES)
def test_topk_ffill_ewm(monkeypatch, dtype):
    x = messy(dtype, X)
    for w, k, largest in (
        (21, 1, True),
        (21, 5, True),
        (21, 5, False),
        (6, 6, True),
        (63, 10, False),
    ):
        same(*both(monkeypatch, lambda w=w, k=k, g=largest: ops.ts_topk_mean(x, w, k, g)),
             rel=1e-12 if dtype == np.float64 else 2e-7)  # fmt: skip
    for limit in (None, 0, 1, 7):
        same(*both(monkeypatch, lambda q=limit: ops.ffill(x, q)))
    for h in (0, 0.5, 3, 21):
        for mp in (1, 5):
            for gap in (None, 0, 4):
                for rows in (None, slice(40, 300)):
                    same(*both(monkeypatch, lambda a=(h, mp, gap, rows): ops.ewm(x, *a)))
    same(*both(monkeypatch, lambda: ops.gate(x, x > 0, 3)))


@pytest.mark.parametrize("dtype", DTYPES)
def test_across_names(monkeypatch, dtype):
    x = messy(dtype, X)
    rng = np.random.default_rng(3)
    mask = rng.random((T, N)) < 0.7
    groups = rng.integers(-1, 12, size=(T, N)).astype(np.int16)
    for m in (None, mask):
        same(*both(monkeypatch, lambda m=m: ops.cs_rank(x, m)))
        for q in (0.01, 0.05, 0.3):
            for nz in (False, True):
                same(*both(monkeypatch, lambda a=(q, m, nz): ops.cs_winsorize(x, *a)))
        for g, first in ((None, 0), (groups, 0), (groups, 50), (groups.astype(np.int64) * 7, 0)):
            same(*both(monkeypatch, lambda a=(m, g, first): ops.cs_demean(x, *a)))
        same(*both(monkeypatch, lambda m=m: ops.cs_zscore(x, m)),
             rel=1e-10 if dtype == np.float64 else 1e-6)  # fmt: skip


@pytest.mark.parametrize("dtype", DTYPES)
def test_equal_values_have_no_zscore(monkeypatch, dtype):
    """The deviation of equal values is rounding (1e-17), not a scale; a small true one is."""
    rng = np.random.default_rng(1)
    x = np.full((200, 300), np.nan, dtype=dtype)
    for t in range(200):
        x[t, rng.choice(300, 3 + t, replace=False)] = rng.random() * 10.0 ** rng.integers(-6, 7)
    for z in both(monkeypatch, lambda: ops.cs_zscore(x)):
        assert np.isnan(z).all()
    y = (rng.standard_normal((50, 300)) * 1e-6 + 1.0).astype(np.float64)
    for z in both(monkeypatch, lambda: ops.cs_zscore(y)):
        np.testing.assert_allclose(np.std(z, axis=1), 1.0, atol=0.02)
    for z in both(monkeypatch, lambda: ops.cs_zscore(np.zeros((2, 5), dtype=dtype))):
        assert np.isnan(z).all()


@pytest.mark.parametrize("dtype", DTYPES)
def test_group_mean(monkeypatch, dtype):
    from test_alpha_harness import _panel

    p = _panel(T=T, N=N)
    x = messy(dtype, X, inf=False)
    same(*both(monkeypatch, lambda: Ctx(p, fund={}).group_mean(x)))


def test_other_inputs_take_the_array_code(monkeypatch):
    x = messy(np.float64, X, inf=False)
    seen = []
    for v in (x, x.astype(np.float16), np.nan_to_num(x).astype(np.int32), x > 0):
        seen.append(ops._fast(v) is not None)
        same(*both(monkeypatch, lambda v=v: ops.ts_mean(v, 21)))
        same(*both(monkeypatch, lambda v=v: ops.cs_rank(v)))
    assert seen == [True, False, False, False]
    # any memory order, read-only arrays and views give the same numbers and stay as they were
    ro = x.copy()
    ro.flags.writeable = False
    want = ops.ts_std(x, 21)
    for v in (ro, np.asfortranarray(x), np.repeat(x, 2, axis=1)[:, ::2]):
        same(ops.ts_std(v, 21), want)
        same(ops.cs_rank(v), ops.cs_rank(x))
    assert not ro.flags.writeable and x.flags.writeable


def test_without_numba(monkeypatch):
    """The operators work where numba is not installed."""
    x = messy(np.float32, X)
    want = ops.ts_mean(x, 21)
    monkeypatch.setitem(sys.modules, "veyra.research.fast_ops", None)
    ops._loops.cache_clear()
    try:
        assert ops._fast(x) is None
        same(ops.ts_mean(x, 21), want)
    finally:
        ops._loops.cache_clear()
