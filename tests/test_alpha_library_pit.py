"""The daily alphas computed from the panel and point-in-time fundamentals alone (families A,
C, D, E, G and H, the top-level modules of ``veyra.research.alphas``) never look ahead: on a
synthetic panel, changing every input after row t0 leaves every score up to row t0 unchanged.
"""

from __future__ import annotations

import numpy as np
import pytest

from veyra.research import fund
from veyra.research.alphas import REGISTRY, Ctx
from veyra.research.panel import Panel

T, N, T0 = 800, 60, 770
TOP_LEVEL = {
    f"veyra.research.alphas.{m}"
    for m in ("momentum", "reversal", "microstructure", "events", "fundamental", "statarb")
}
NAMES = sorted(n for n, a in REGISTRY.items() if a.fn.__module__ in TOP_LEVEL)


def _inputs(seed: int) -> tuple[Panel, dict[str, np.ndarray]]:
    rng = np.random.default_rng(seed)
    ret = rng.normal(0, 0.02, (T, N))
    r_on = rng.normal(0, 0.008, (T, N))
    r_id = (1 + ret) / (1 + r_on) - 1
    logp = np.cumsum(np.log1p(ret), 0)
    close = 50 * np.exp(logp)
    hi = close * np.exp(np.abs(rng.normal(0, 0.01, (T, N))))
    lo = close * np.exp(-np.abs(rng.normal(0, 0.01, (T, N))))
    member = np.ones((T, N), bool)
    f32 = np.float32
    p = Panel(
        dates=np.arange(np.datetime64("2011-01-03"), np.datetime64("2011-01-03") + np.timedelta64(T, "D")),
        ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=rng.lognormal(18, 0.5, (T, N)), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=np.tile((np.arange(N) % 5 + 20).astype(np.int16), (T, 1)),
        cik=[None] * N, formation=np.zeros(T, bool), open=(close / (1 + r_id)).astype(f32),
        high=hi.astype(f32), low=lo.astype(f32), close=close.astype(f32),
        vwap=(close * np.exp(rng.normal(0, 0.003, (T, N)))).astype(f32),
        volume=rng.lognormal(13, 0.5, (T, N)).astype(f32),
        trades=rng.lognormal(8, 0.5, (T, N)).astype(f32), split=np.ones((T, N), f32),
        div=np.where(rng.random((T, N)) < 0.016, 0.2, 0.0).astype(f32), r_on=r_on, r_id=r_id,
        r_vwap=rng.normal(0, 0.02, (T, N)),
    )  # fmt: skip
    # fundamentals: a new value each quarter (63 sessions), positive and of either sign
    q = np.arange(T) // 63
    fd = {}
    for item in fund.ITEMS:
        v = rng.lognormal(20, 1.0, (q.max() + 1, N))
        if item in ("net_income_ttm", "op_income_ttm", "eps_sue", "revenue_sue", "eps_q"):
            v = v * rng.choice([-1.0, 1.0], v.shape)
        fd[item] = v[q]
    fd["mcap"] = p.dv * 50.0
    return p, fd


def _future_changed(p: Panel, fd: dict[str, np.ndarray]) -> tuple[Panel, dict[str, np.ndarray]]:
    q, qf = _inputs(seed=99)
    kw = {}
    for k, v in vars(p).items():
        if isinstance(v, np.ndarray) and v.ndim >= 1 and v.shape[0] == T and k != "dates":
            w = v.copy()
            w[T0:] = getattr(q, k)[T0:]
            kw[k] = w
    f2 = {k: np.concatenate([v[:T0], qf[k][T0:]]) for k, v in fd.items()}
    return Panel(**{**vars(p), **kw}), f2


@pytest.fixture(scope="module")
def runs():
    p, fd = _inputs(seed=1)
    p2, fd2 = _future_changed(p, fd)
    s = T0 - 10  # rows the PCA alphas compute (they are slow)
    return (p, Ctx(p, s, fund=fd)), (p2, Ctx(p2, s, fund=fd2))


def test_there_are_top_level_alphas():
    assert len(NAMES) > 40


@pytest.mark.parametrize("name", NAMES)
def test_alpha_does_not_look_ahead(runs, name):
    (p, c), (p2, c2) = runs
    fn = REGISTRY[name].fn
    with np.errstate(all="ignore"):
        a, b = np.asarray(fn(p, c), float), np.asarray(fn(p2, c2), float)
    assert a.shape == (T, N)
    assert np.isfinite(a[T0 - 20 : T0]).any(), "no scores before t0: the test checks nothing"
    np.testing.assert_allclose(b[:T0], a[:T0], rtol=1e-9, atol=1e-12, equal_nan=True)


def test_ea_return_holds_this_announcements_return_only():
    p, fd = _inputs(seed=3)
    ann = np.full((T, N), np.nan)
    ann[100:] = 1.0
    ann[300:] = 2.0  # a second announcement, known from row 300
    fd = {**fd, "earnings_ann": ann}
    p.ret[301, 0] = np.nan  # no bar on the session after it: its return is unknown
    x = REGISTRY["ea_return"].fn(p, Ctx(p, fund=fd))
    ex = p.ret - Ctx(p, fund=fd).mkt[:, None]
    np.testing.assert_allclose(x[101:163, 1], ex[101, 1] + ex[100, 1])
    assert np.isnan(x[:101]).all() and np.isnan(x[163:301]).all()
    np.testing.assert_allclose(x[301:363, 1], ex[301, 1] + ex[300, 1])
    assert np.isnan(x[301:363, 0]).all()  # not the first announcement's return
