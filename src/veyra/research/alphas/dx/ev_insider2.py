"""EV group, insider ideas beyond the shortlist (docs/daily_ideas/fundamental_alt.md,
section IN: IN2, IN8, IN10).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. All signals start at the Form 4's ``known``
session (15:30 ET rule). Event tables: ``_ev_insider``.
"""

from __future__ import annotations

import numpy as np

from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I


def _over_mcap(p, c, x):
    mc = c.fund("mcap")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, x / mc, 0.0)


# ---------------------------------------------------------------------------- IN2


def _in2(p, c, w):
    v = E.cached(p, "in2_opp_v1", lambda: I.event_panel(p, I.opportunistic_trades(), "sv"))
    return E.bars(p, np.nan_to_num(_over_mcap(p, c, E.box(v, int(w)))))


E.register(
    "IN2", "insider_opportunistic",
    "Opportunistic insiders' net open-market purchases (P - S value; owners who traded in "
    "each of the 3 previous years but never in one common month) over the last w sessions, "
    "over market cap",
    "w", (10, 21, 42), 21, _in2, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN8


def _in8(p, c, h):
    v = E.cached(p, "in8_exhold_v1", lambda: I.event_panel(p, I.exercise_hold_events(),
                                                          "held_value"))  # fmt: skip
    return E.bars(p, np.nan_to_num(_over_mcap(p, c, E.box(v, int(h)))))


E.register(
    "IN8", "insider_exercise_hold",
    "Value of shares from option exercises (more than a year to expiry) still held 30 days "
    "later (no S/F of them), over market cap, summed over events known in the last h "
    "sessions",
    "h", (63, 126, 252), 126, _in8, horizon="3m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN10


def _in10(p, c, w):
    v = E.cached(p, "in10_indirect_v1", lambda: I.event_panel(p, I.indirect_trades(), "sv"))
    return E.bars(p, np.nan_to_num(_over_mcap(p, c, E.box(v, int(w)))))


E.register(
    "IN10", "insider_indirect",
    "Net open-market purchases (P - S value, no plan flag) through indirectly held accounts "
    "(family, trusts, foundations) over the last w sessions, over market cap",
    "w", (21, 63, 126), 63, _in10, horizon="2m",
)  # fmt: skip
