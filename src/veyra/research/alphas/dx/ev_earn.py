"""EV group, earnings ideas (docs/daily_ideas/fundamental_alt.md, section EA; EA4 merges
market_relations.md C6).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables and dating: ``_ev_earn``.
"""

from __future__ import annotations

from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_earn as R

# ---------------------------------------------------------------------------- EA13

EA13_HOLD = 126  # a release's value is held until the next one (or 126 sessions)


def _ea13(p, c, q):
    v = E.cached(p, f"ea13_gap_q{q}_v2", lambda: R.nongaap_panel(p, int(q), EA13_HOLD))
    return E.bars(p, -E.hold(v, EA13_HOLD))


E.register(
    "EA13", "nongaap_gap",
    "Minus the street-minus-GAAP EPS gap (Benzinga actual vs SEC quarterly EPS, over the "
    "close before the release), mean of the last q releases (those within 4 years, 1,008 "
    "sessions, of the score), known at the later of the release and the 10-Q/10-K; held to "
    "the next release (max 126 sessions)",
    "q", (2, 4, 8), 4, _ea13, horizon="3m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA4 / C6


def _ea4(p, c, w):
    return E.bars(p, E.cached(p, f"ea4_season_w{w}_v1", lambda: R.seasonality_events(p, int(w))))


E.register(
    "EA4", "ea_seasonality",
    "Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net "
    "income among the 16 fiscal quarters before it known by then (at least 10; the 4-year "
    "cap, was the last 20 known), minus 0.5, from w sessions before the expected "
    "announcement (last year's same-quarter release + 364 days) to 2 after",
    "w", (5, 10, 20), 10, _ea4, horizon="2w",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA1


def _ea1(p, c, h):
    s = E.cached(p, "ea1_surprise_v1", lambda: R.surprise_panel(p))
    return E.bars(p, E.decay(s, int(h)))


E.register(
    "EA1", "ea_cons_surprise",
    "Consensus EPS surprise (Benzinga actual - estimate, release share basis) over the close "
    "before the release, from the release's known session, linear decay over h sessions",
    "h", (20, 40, 80), 40, _ea1, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA15


def _ea15(p, c, h):
    v = E.cached(p, "ea15_cfo_v2", lambda: R.cfo_surprise_panel(p))
    return E.bars(p, E.hold(v, int(h)))


E.register(
    "EA15", "cfo_surprise_10q",
    "Seasonally differenced quarterly operating cash flow over assets, standardised by its "
    "previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions",
    "h", (20, 40, 80), 40, _ea15, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA11


def _ea11(p, c, h):
    s = E.cached(p, f"ea11_split_v1_{price_tag(p)}", lambda: R.reaction_split_panel(p, c))
    return E.bars(p, E.decay(s, int(h)))


E.register(
    "EA11", "ea_reaction_split",
    "Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the "
    "reaction session's open-to-close return, over 63-session volatility, from the close of "
    "the reaction session, linear decay over h sessions",
    "h", (5, 10, 20), 10, _ea11, horizon="2w",
)  # fmt: skip
