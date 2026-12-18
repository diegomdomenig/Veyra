"""Round-2 px_risk (alphas/r2/px_risk.py): the 4-year look-back cap of the PR3 HAR variant and
the double-precision sums (decision 12), on synthetic data."""

from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

from veyra.research import leak
from veyra.research.alphas import REGISTRY, Ctx
from veyra.research.alphas.r2 import px_risk as PR


def _business_days(p):
    d = np.busday_offset(np.datetime64("2011-01-03"), np.arange(p.T), roll="forward")
    return replace(p, dates=d.astype(p.dates.dtype))


def _f32(p):
    return replace(p, **{k: v.astype(np.float32) for k, v in vars(p).items()
                         if isinstance(v, np.ndarray) and v.ndim == 2
                         and v.dtype == np.float64 and k != "logp"})  # fmt: skip


@pytest.fixture(scope="module")
def long_data():
    p, snap, fund = leak.synthetic(T=1300, N=120, seed=2)
    return _f32(_business_days(p)), snap, fund


def test_har_fits_a_rolling_window_within_the_cap(long_data):
    p, snap, fund = long_data
    alpha = REGISTRY["r2_pr3_ivol_term_structure__har"]
    leak.assert_lookback_cap(alpha, p, snap, fund, cuts=[30, 200])


def test_an_expanding_har_fit_fails_the_cap(long_data, monkeypatch):
    p, snap, fund = long_data
    monkeypatch.setattr(PR, "HAR_WINDOW", 10_000)  # longer than the panel: expanding
    with pytest.raises(AssertionError, match="changed"):
        leak.assert_lookback_cap(REGISTRY["r2_pr3_ivol_term_structure__har"], p, snap, fund,
                                 cuts=[30])  # fmt: skip


def test_har_window_matches_a_direct_pooled_fit(long_data):
    """The coefficients at row s come from the targets on rows s-21-HAR_WINDOW+1 .. s-21."""
    p, snap, fund = long_data
    c = Ctx(p, fund=fund, snapshot=snap)
    got = PR._har_surprise(p, c)
    with np.errstate(divide="ignore"):
        y = np.log(PR.iv(p, c, 21))
        xs = [PR.ops.delay(np.log(PR.iv(p, c, w)), 21) for w in (5, 21, 126)]
    s = p.T - 1
    A, b = [], []
    for t in range(s - 21 - PR.HAR_WINDOW + 1, s - 20):
        X = np.column_stack([np.ones(p.N), *(x[t] for x in xs)])
        ok = p.primary[t] & np.isfinite(y[t]) & np.isfinite(X).all(axis=1)
        if ok.sum() >= 30:
            A.append(X[ok])
            b.append(y[t, ok])
    coef = np.linalg.lstsq(np.vstack(A), np.concatenate(b), rcond=None)[0]
    X = np.column_stack([np.ones(p.N), *(x[s] for x in xs)])
    np.testing.assert_allclose(got[s], y[s] - X @ coef, rtol=1e-6, atol=1e-9)


def test_residuals_of_a_float32_panel_match_float64():
    """The rolling two-factor fit forms its normal equations in double precision: a float32
    panel (decision 12) gives the float64 panel's residuals to about 1e-6."""
    p, _, _ = leak.synthetic(T=4600, N=30, seed=3)
    p64 = _business_days(p)
    p32 = _f32(p64)
    p64 = replace(p64, ret=p32.ret.astype(np.float64))  # same values, double precision
    e64 = PR.resid(p64, Ctx(p64))
    e32 = PR.resid(p32, Ctx(p32))
    ok = np.isfinite(e64)
    assert ok[-1000:].all()
    np.testing.assert_array_equal(ok, np.isfinite(e32))
    np.testing.assert_allclose(e32[ok], e64[ok], rtol=1e-6, atol=1e-8)


def test_a_small_industry_group_gets_the_same_residuals_on_float32():
    """A stock whose 2-digit SIC group has fewer than 5 other members uses the market return
    as its industry return, so I - m is exactly 0 and the two-factor fit has no solution (NaN),
    on a float32 panel as on float64 (a float32 copy of the industry return once left rounding
    noise there and the fit ran on it)."""
    p, _, _ = leak.synthetic(T=600, N=30, seed=4)
    sic = p.sic2.copy()
    sic[:, :3] = 99  # a group of three
    p64 = replace(_business_days(p), sic2=sic)
    p32 = _f32(p64)
    p64 = replace(p64, ret=p32.ret.astype(np.float64))
    c32 = Ctx(p32)
    assert PR._ind_loo(p32, c32).dtype == np.float64
    e64, e32 = PR.resid(p64, Ctx(p64)), PR.resid(p32, c32)
    assert not np.isfinite(e64[:, :3]).any()
    np.testing.assert_array_equal(np.isfinite(e64), np.isfinite(e32))
    ok = np.isfinite(e64)
    np.testing.assert_allclose(e32[ok], e64[ok], rtol=1e-6, atol=1e-8)


def test_pr17_value_sums_stay_exact_over_a_long_history():
    """The running sum over calendar days that PR17 differences over two-week windows is in
    double precision (it was float32)."""
    p, _, _ = leak.synthetic(T=4600, N=20, seed=4)
    p = _business_days(p)
    rng = np.random.default_rng(0)
    val = np.where(rng.random((p.T, p.N)) < 0.05, rng.lognormal(1, 0.5, (p.T, p.N)), 0.0)
    val32 = val.astype(np.float32)
    C = PR._pr17_cum(p, val32, np.float64)
    d, _, D = PR._pr17_days(p)
    lo, hi = D - 14, D  # the last two weeks
    want = val32.astype(np.float64)[(d >= lo) & (d < hi)].sum(axis=0)
    np.testing.assert_allclose(C[hi] - C[lo], want, rtol=1e-12, atol=1e-12)
