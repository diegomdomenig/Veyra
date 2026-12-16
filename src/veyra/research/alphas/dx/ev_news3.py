"""EV group, event-news ideas (docs/daily_ideas/fundamental_alt.md, section NW: NW6, NW7,
NW8). Benzinga channel lists and cached Jev answers only (no text is read, no LLM calls).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. A session's abnormal return is the market-model
residual (``rx._event_build.resid``); an event needs its article known that session (15:30
rule), so the residual of the same session is known at the close where the event enters.
"""

from __future__ import annotations

import numpy as np

from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_news as N
from veyra.research.alphas.dx.ev_news import _resid


def _first(x: np.ndarray, gap: int) -> np.ndarray:
    """1 where x > 0 and there was none in the previous ``gap`` sessions."""
    e = (np.nan_to_num(x) > 0).astype(np.float64)
    prev = np.zeros_like(e)
    prev[1:] = E.box(e, gap)[:-1]
    return (e > 0) & (prev == 0)


# ---------------------------------------------------------------------------- NW6


def _nw6(p, c, h):
    def f():
        rum = E.cached(p, "nw6_rumors_v1", lambda: N.channel_panel(p, "rumors"))
        deal = E.cached(p, "deal_filings_v1", lambda: N.deal_filings_panel(p))
        r = np.nan_to_num(_resid(c))
        return np.where((rum > 0) & (r > 0.03) & (deal == 0), -1.0, 0.0)

    ev = E.cached(p, f"nw6_ev_v1_{price_tag(p)}", f)
    return E.bars(p, E.decay(ev, int(h)))


E.register(
    "NW6", "rumor_fade",
    "Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a "
    "market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known "
    "that session; linear decay over h sessions",
    "h", (5, 10, 20), 10, _nw6, horizon="2w",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW7


def _nw7(p, c, h):
    def f():
        ss = E.cached(p, "nw7_short_v1", lambda: N.channel_panel(p, "short sellers"))
        r = np.nan_to_num(_resid(c))
        return np.where(_first(ss, 126) & (r < -0.03), -1.0, 0.0)

    ev = E.cached(p, f"nw7_ev_v1_{price_tag(p)}", f)
    return E.bars(p, E.decay(ev, int(h)))


E.register(
    "NW7", "short_report_drift",
    "Public short theses: -1 after the first Benzinga 'short sellers' article on a name in "
    "126 sessions when the session's market-model residual is below -3%; linear decay over "
    "h sessions",
    "h", (20, 40, 80), 40, _nw7, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW8


def _nw8(p, c, h):
    def f():
        lg = E.cached(p, "nw8_legal_v1", lambda: N.legal_panel(p))
        r = np.nan_to_num(_resid(c))
        return np.where((lg > 0) & (r < -0.02), -1.0, 0.0)

    ev = E.cached(p, f"nw8_ev_v1_{price_tag(p)}", f)
    return E.bars(p, E.decay(ev, int(h)))


E.register(
    "NW8", "legal_shock_drift",
    "Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down "
    "and a market-model residual below -2%; linear decay over h sessions",
    "h", (20, 40, 80), 40, _nw8, horizon="1m",
)  # fmt: skip
