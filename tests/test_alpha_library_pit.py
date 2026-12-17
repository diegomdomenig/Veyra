"""The daily alphas computed from the panel and point-in-time fundamentals alone (families A,
C, D, E, G and H, the top-level modules of ``veyra.research.alphas``) never look ahead: on a
synthetic panel, changing every input after row t0 leaves every score up to row t0 unchanged,
for each t0 of ``leak.future_t0s`` (on and around 21-session refit boundaries, from row 0 and
from the start row). They also keep to the 4-year look-back cap (decision 12).

They decide at the close, so the 15:30 same-day rule of round 2 does not apply to them
(``exec1530`` recomputes them on a 15:30 panel). The other rounds: ``test_alpha_registry_leak``.
"""

from __future__ import annotations

import numpy as np
import pytest

from veyra.research import fund, leak
from veyra.research.alphas import REGISTRY, Ctx
from veyra.research.panel import Panel

T, N, T0 = 800, 60, 770  # T0: also a late t0 (seasonality scores from 3 years on)
START = 700  # rows the PCA alphas compute (they are slow); the t0 are after it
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
        dates=leak.sessions("2011-01-03", T),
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


@pytest.fixture(scope="module")
def data():
    return _inputs(seed=1)


@pytest.fixture(scope="module")
def long():
    return leak.synthetic(T=1300, N=80, seed=1)


# known look-back cap failures: {name: why}
OVER_CAP = {
    # TODO: decision 12 caps look-backs at 4 years; this reads years 2-10 (user to decide:
    # a 2-4 year version, or an exemption)
    "seasonality": "same calendar window in years 2-10 ago: up to 10 years back",
}
SLOW = {n for n in NAMES if n.startswith("pca_s")}  # 3-4 s each on the long panel


def test_there_are_top_level_alphas():
    assert len(NAMES) > 40
    assert set(OVER_CAP) <= set(NAMES)


@pytest.mark.parametrize("name", NAMES)
def test_alpha_does_not_look_ahead(data, name):
    p, fd = data
    with np.errstate(all="ignore"):
        t0s = leak.assert_no_future_rows(REGISTRY[name], p, None, fd, start_row=START,
                                         t0=[*leak.future_t0s(T, START), T0])  # fmt: skip
    assert any(t % 21 == 0 for t in t0s) and len(t0s) >= 5


@pytest.mark.parametrize(
    "name",
    [pytest.param(n, marks=(
        ([pytest.mark.xfail(reason=OVER_CAP[n], strict=True, raises=AssertionError)]
         if n in OVER_CAP else []) + ([pytest.mark.slow] if n in SLOW else [])))
     for n in NAMES],
)  # fmt: skip
def test_alpha_keeps_to_the_lookback_cap(long, name):
    p, snap, fd = long
    with np.errstate(all="ignore"):
        leak.assert_lookback_cap(REGISTRY[name], p, snap, fd, cuts=[100])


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
