"""EV group, insider ideas (docs/daily_ideas/fundamental_alt.md, section IN).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables: ``_ev_insider``. All signals start
at the Form 4's ``known`` session (15:30 ET rule), i.e. only after the filing is public.
"""

from __future__ import annotations

import numpy as np

from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I

# ---------------------------------------------------------------------------- IN1


def _in1_events(p) -> np.ndarray:
    return E.cached(p, "in1_buys_v1", lambda: I.event_panel(p, I.buys()))


def _in1(p, c, h):
    return E.bars(p, E.decay(_in1_events(p), int(h)))


E.register(
    "IN1", "insider_buy_drift",
    "Filtered open-market insider purchases (>= $250k, $100k for CEO/CFO; no plan flag; no "
    "pure 10% holders), +1 from the Form 4's known session, linear decay over h sessions, "
    "summed over events",
    "h", (20, 40, 80), 40, _in1, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN3


def _in3_events(p) -> np.ndarray:
    def f():
        ev = I.silence_events(p)
        ev = E.with_security(ev, "issuer_cik")
        return I.event_panel(p, ev, "w")

    return E.cached(p, "in3_silence_v1", f)


def _in3(p, c, h):
    return E.bars(p, E.box(_in3_events(p), int(h)))


E.register(
    "IN3", "insider_silence",
    "Routine sellers (same calendar month in each of the 3 previous years) who have not sold "
    "by the 5th session of the next month, minus silent routine buyers, over the routine "
    "insiders due; summed over the last h sessions",
    "h", (30, 60, 120), 60, _in3, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN5


def _in5_events(p, c) -> np.ndarray:
    def f():
        from veyra.research.alphas.rx import _event_build as EB

        ea = EB.ea_any(c)
        ar = c.lr - np.log1p(c.mkt)[:, None]
        return I.trait_panel(p, ea, ar)

    return E.cached(p, "in5_trait_v1", f)


def _in5(p, c, w):
    return E.bars(p, E.box(_in5_events(p, c), int(w)))


E.register(
    "IN5", "insider_trait",
    "Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings "
    "skill (mean signed 2-session abnormal announcement return after their trades in the 21 "
    "sessions before announcements, trades of the last 966 sessions, shrunk by 3); summed "
    "over trades known in the last w sessions",
    "w", (10, 21, 42), 21, _in5, horizon="1m",
)  # fmt: skip
