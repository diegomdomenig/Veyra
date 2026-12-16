"""Tests for the ix (intraday-derived daily) alpha helpers: realised moments, laying long
frames onto the panel, and the evaluator's handling of signals that exist only on some rows
(bar-based signals cover only the years the bar panel is built)."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research import evaluate
from veyra.research.alphas import Alpha, Ctx
from veyra.research.alphas.ix import _ix_data as X
from veyra.research.panel import Panel

RNG = np.random.default_rng(11)


def _panel(T: int = 400, N: int = 120, ret: np.ndarray | None = None) -> Panel:
    dates = np.arange(np.datetime64("2011-06-01"), np.datetime64("2011-06-01") + T).astype(
        "datetime64[D]"
    )
    r = RNG.normal(0, 0.02, (T, N)) if ret is None else ret
    member = np.ones((T, N), bool)
    sic2 = np.tile((np.arange(N) % 6 + 20).astype(np.int16), (T, 1))
    logp = np.cumsum(np.log1p(r), 0)
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=r, logp=logp,
        dv=np.full((T, N), 1e8), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=sic2, cik=[None] * N, formation=np.zeros(T, bool),
        close=(50 * np.exp(logp)).astype(np.float32), split=np.ones((T, N), np.float32),
        div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _fund(p: Panel) -> dict[str, np.ndarray]:
    """Synthetic fundamentals, so the evaluator's context never reads data/."""
    T, N = p.ret.shape
    rng = np.random.default_rng(3)
    assets = np.repeat(rng.lognormal(20, 1, (T // 63 + 1, N)), 63, axis=0)[:T]
    return {"mcap": p.dv * 100.0, "assets": assets, "equity": 0.4 * assets,
            "liabilities": 0.6 * assets, "revenue_ttm": 0.8 * assets,
            "net_income_ttm": 0.05 * assets, "cfo_ttm": 0.08 * assets}  # fmt: skip


def test_moments_match_direct_formulas():
    r = RNG.standard_t(4, size=(3, 78, 5)) * 0.001
    r[0, :10, 0] = np.nan  # missing buckets are skipped
    m = X.moments(r)
    x = r[1, :, 2]
    rv = (x**2).sum()
    n = x.size
    assert m["rv"][1, 2] == pytest.approx(rv)
    assert m["rskew"][1, 2] == pytest.approx(np.sqrt(n) * (x**3).sum() / rv**1.5)
    assert m["rkurt"][1, 2] == pytest.approx(n * (x**4).sum() / rv**2)
    assert m["rsneg"][1, 2] == pytest.approx((x[x < 0] ** 2).sum() / rv)
    assert m["sjv"][1, 2] == pytest.approx(((x[x > 0] ** 2).sum() - (x[x < 0] ** 2).sum()) / rv)
    assert m["nobs"][0, 0] == 68
    assert np.isfinite(m["rskew"][0, 0])
    # a single big jump among small moves is flagged
    j = np.full((1, 78, 1), 0.0005) * np.where(np.arange(78) % 2, 1, -1)[None, :, None]
    j[0, 40, 0] = 0.05
    mj = X.moments(j)
    assert mj["njump"][0, 0] == 1
    assert mj["jump"][0, 0] > 0.5


def test_lay_puts_values_on_panel_rows_and_columns():
    p = _panel(T=10, N=4)
    df = pl.DataFrame({
        "security_id": ["S2", "S0", "ZZ", "S3"],
        "session_date": [p.dates[3].item(), p.dates[0].item(), p.dates[1].item(),
                         date(1999, 1, 1)],
        "v": [1.5, 2.5, 9.0, 7.0],
    })  # fmt: skip
    a = X._lay(p, df, ["v"], "session_date")["v"]
    assert a[3, 2] == 1.5 and a[0, 0] == 2.5
    assert np.isfinite(a).sum() == 2  # unknown id and a date off the panel are dropped


@pytest.fixture
def windows(monkeypatch):
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))


def test_evaluator_handles_signals_missing_on_whole_rows(windows):
    """A signal that is NaN on all names for part of the window (bars only from a given year)
    holds no positions there and is measured on the remaining rows only."""
    T, N = 400, 120
    r = RNG.normal(0, 0.02, (T, N))
    sig = RNG.normal(0, 1, (T, N))
    r[1:] += 0.004 * sig[:-1]
    p = _panel(T, N, r)
    part = sig.copy()
    lo = p.index(date(2011, 8, 1))
    part[: lo + 60] = np.nan  # no data for the first 60 window sessions
    part[-30:] = np.nan  # nor the last 30
    a = Alpha("t", "T", "-", "test", lambda p_, c_: part, "market")
    c = Ctx(p, fund=_fund(p))
    ev = evaluate.evaluate(a, p, c, "is", halflives=(0,))
    assert np.isfinite(ev.summary["sharpe_gross"]) and ev.summary["sharpe_gross"] > 3
    assert ev.summary["ic_mean"] > 0.1  # the empty rows do not dilute the IC
    w = evaluate.weights(evaluate.prepare(part, c, "market"), c, "market", 0)
    assert np.all(w[: lo + 60] == 0) and np.all(w[-30:] == 0)
