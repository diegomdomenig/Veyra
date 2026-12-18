"""EV group, more insider ideas (docs/daily_ideas/fundamental_alt.md, section IN: IN4, IN6,
IN9, IN13).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. All signals start at the Form 4's ``known``
session (15:30 ET rule). Event tables: ``_ev_insider``.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I

# ---------------------------------------------------------------------------- IN6


def _in6(p, c, w):
    ev = E.cached(p, "in6_sellclu_v1", lambda: I.event_panel(p, I.sell_cluster_events()))
    n = E.bars(p, -E.box(ev, int(w)))
    rk = ops.cs_rank(ops.ts_sum(c.lr, 126), c.univ)
    mask = c.univ & np.isfinite(rk) & np.isfinite(n)
    return ops.cs_neutralize(np.where(mask, n, np.nan), [rk], mask)


E.register(
    "IN6", "insider_sell_cluster",
    "Minus the number of officer/director non-plan sales of at least 20% of the direct holding "
    "over the last w sessions, residualised each session on the rank of the 126-session return",
    "w", (10, 21, 42), 21, _in6, horizon="2m",
)  # fmt: skip


def _in6b(p, c, w):
    ev = E.cached(p, "in6_sellclu_v1", lambda: I.event_panel(p, I.sell_cluster_events()))
    n = E.bars(p, -E.box(ev, int(w)))
    rk = ops.cs_rank(ops.ts_sum(c.lr, 126), c.univ)
    return E.resid_events(n, rk, c.univ)


# IN6b: IN6 rebuilt after its evaluation showed the construction flaw (residualising the
# sparse count over the whole universe made the book a dense bet on the 126-session return
# rank). Same idea, same grid; the momentum part is removed on the event names only.
E.register(
    "IN6b", "insider_sell_cluster_ev",
    "IN6 with the 126-session-return part removed on the names with sales only (others 0): "
    "minus the number of officer/director non-plan sales of at least 20% of the direct "
    "holding over the last w sessions",
    "w", (10, 21, 42), 21, _in6b, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN9


def _in9(p, c, h):
    ev = E.cached(p, "in9_gift_v1", lambda: I.event_panel(p, I.gift_events(p)))
    return E.bars(p, -E.box(ev, int(h)))


E.register(
    "IN9", "insider_gift_timing",
    "Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the "
    "holding) filed in the last h sessions",
    "h", (30, 60, 120), 60, _in9, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN4


def _in4(p, c, w):
    ev = E.cached(p, "in4_horizon_v1", lambda: I.horizon_panel(p))
    return E.bars(p, E.box(ev, int(w)))


E.register(
    "IN4", "insider_horizon",
    "Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the "
    "owner's horizon (|net| / gross of their past trade values for the issuer over the last "
    "966 sessions, >= 3 past filings), summed over the last w sessions",
    "w", (10, 21, 42), 21, _in4, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN13


def _in13(p, c, w):
    from veyra.research.alphas.dx.ev_events import _ext

    bb = np.nan_to_num(_ext(p, "buyback_ttm"))
    mc = c.fund("mcap")
    with np.errstate(invalid="ignore", divide="ignore"):
        bbm = np.where(mc > 0, bb / mc, np.nan)
    opp = E.cached(p, "in2_opp_v1", lambda: I.event_panel(p, I.opportunistic_trades(), "sv"))
    net = np.sign(E.box(opp, int(w)))
    s = (ops.cs_rank(bbm, c.univ) + 0.5) * net
    return E.bars(p, np.where(np.isfinite(bbm), s, np.nan))


E.register(
    "IN13", "buyback_with_insider_selling",
    "Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic "
    "insiders' net open-market trades over the last w sessions: long where the firm buys and "
    "insiders buy, short where the firm buys and insiders sell",
    "w", (63, 126, 252), 126, _in13, horizon="3m",
)  # fmt: skip
