"""EV group, news and analyst ideas (docs/daily_ideas/fundamental_alt.md, sections NW, AN).

Jev scores are read from the existing cache only (no LLM calls). Every grid is fixed here
before evaluation: one parameter x (rank, z); the base alpha ``dx_<idea>`` is the base value
with rank. Event tables and dating: ``_ev_news``.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_news as N


def ewsum(x: np.ndarray, hl: float) -> np.ndarray:
    """Exponentially decayed sum along rows: s_t = 0.5^(1/hl) s_{t-1} + x_t (NaN as 0)."""
    a = 0.5 ** (1.0 / hl)
    x = np.nan_to_num(x)
    out = np.empty_like(x)
    s = np.zeros(x.shape[1])
    for t in range(x.shape[0]):
        s = a * s + x[t]
        out[t] = s
    return out


def _resid(c):
    from veyra.research.alphas.rx import _event_build as EB

    return EB.resid(c)


def _sig(c):
    def f():
        return ops.delay(ops.ts_std(_resid(c), 63), 1)

    return c.get("dx_ev_resid_sig63", f)


# ---------------------------------------------------------------------------- NW2


def _nw2(p, c, k):
    mm = E.cached(p, "nw2_mat_v1", lambda: N.materiality_panels(p))
    k8 = E.cached(p, "k8_any_v1", lambda: N.k8_panel(p))
    mx, md = mm[0], mm[1]
    r = _resid(c)
    sd = _sig(c)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        big = np.abs(r) > k * sd
    quiet = (mx < 2) & (k8 == 0)
    agree = (md * r) > 0
    s = np.where(big & quiet, -r, np.where(big & agree, r, 0.0))
    return E.bars(p, np.nan_to_num(s))


E.register(
    "NW2", "jev_mat_reversal",
    "On sessions with |market-model residual| > k x its 63-session sigma: minus the residual "
    "when no Jev article of materiality >= 2 and no 8-K is known that session; plus the "
    "residual when material articles' Jev direction agrees with it; else 0",
    "k", (1.0, 1.5, 2.0), 1.5, _nw2, horizon="1w",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW1


def _nw1(p, c, hl):
    x = E.cached(p, "nw1_flow_v1", lambda: N.news_drift_panel(p))
    return E.bars(p, ewsum(x, float(hl)))


E.register(
    "NW1", "jev_news_drift",
    "Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction "
    "confidence >= 0.8; earnings and price-commentary categories dropped), exponentially "
    "decayed with half-life hl sessions",
    "hl", (1, 2, 4), 2, _nw1, horizon="1w",
)  # fmt: skip


# ---------------------------------------------------------------------------- AN1


def _an1(p, c, h):
    def f():
        from veyra.research.alphas.rx import _event_build as EB

        dn = N.analyst_panel(p, -1)
        z = np.abs(ops.delay(_resid(c), 1) / ops.delay(_sig(c), 1))
        ea = np.nan_to_num(EB.ea_any(c))
        near = (ea + np.nan_to_num(ops.delay(ea, 1))) > 0
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            ok = (z < 2) & ~near
        return np.where(ok, -dn, 0.0)

    ev = E.cached(p, f"an1_down_v1_{price_tag(p)}", f)
    return E.bars(p, E.decay(ev, int(h)))


E.register(
    "AN1", "analyst_down_drift",
    "Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when "
    "the previous session's residual was within 2 sigma and no earnings release was known "
    "that session or the one before; linear decay over h sessions",
    "h", (5, 10, 20), 10, _an1, horizon="2w",
)  # fmt: skip
