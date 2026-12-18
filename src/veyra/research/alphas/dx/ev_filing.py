"""EV group, filing-behaviour ideas (docs/daily_ideas/fundamental_alt.md, section FB).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables and dating: ``_ev_filing``.
"""

from __future__ import annotations

from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_filing as F

# ---------------------------------------------------------------------------- FB1


def _fb1(p, c, h):
    v = E.cached(p, "fb1_lag_v1", lambda: F.lag_panel(p))
    return E.bars(p, E.hold(v, int(h)))


E.register(
    "FB1", "filing_lag_chg",
    "Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the "
    "firm's previous lags of the same form (up to 8, known within 1,270 days: 10-Q up to 8, "
    "10-K 3, at least 3), in units of their std (floor 2 days), from "
    "acceptance, held h sessions (a newer filing replaces it)",
    "h", (32, 63, 126), 63, _fb1, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- FB4


def _fb4(p, c, w):
    v = E.cached(p, "fb4_revisions_v2", lambda: F.revision_panel(p))
    return E.bars(p, E.box(v, int(w)))


E.register(
    "FB4", "stealth_restatement",
    "Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest "
    "revision per item and filing over assets; downward revisions counted 1.25x, upward "
    "-0.25x), summed over filings known in the last w sessions (negative = revised)",
    "w", (126, 252, 504), 252, _fb4, horizon="6m",
)  # fmt: skip
