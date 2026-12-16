"""EV group, earnings ideas beyond the shortlist (docs/daily_ideas/fundamental_alt.md,
section EA: EA2, EA3, EA5, EA7, EA8, EA17).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables and dating: ``_ev_earn``.
Announcement sessions for EA7/EA8 are the union of 8-K item 2.02 and Benzinga release
sessions (``rx._event_build.ea_any``, 15:30 rule).
"""

from __future__ import annotations

from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_earn as R


def _ea(c):
    from veyra.research.alphas.rx import _event_build as EB

    return EB.ea_any(c)


# ---------------------------------------------------------------------------- EA3


def _ea3(p, c, h):
    s = E.cached(p, f"ea3_resid_v1_{price_tag(p)}", lambda: R.resid_reaction_panel(p, c))
    return E.bars(p, E.decay(s, int(h)))


E.register(
    "EA3", "ea_resid_reaction",
    "Residual earnings reaction: 2-session industry-relative return over the release session "
    "and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on "
    "past releases), from the close of the second session, linear decay over h sessions",
    "h", (20, 40, 80), 40, _ea3, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA2


def _ea2(p, c, h):
    s = E.cached(p, "ea2_concord_v1", lambda: R.concord_panel(p))
    return E.bars(p, E.decay(s, int(h)))


E.register(
    "EA2", "ea_rev_eps_concord",
    "EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS "
    "beat with revenue miss, +0.25 the reverse; linear decay over h sessions",
    "h", (20, 40, 80), 40, _ea2, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA5


def _ea5(p, c, h):
    v = E.cached(p, f"ea5_accel_v1_{price_tag(p)}", lambda: R.accel_panel(p, c.fund("mcap")))
    return E.bars(p, E.hold(v, int(h)))


E.register(
    "EA5", "fund_accel",
    "Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the "
    "quarter's net income becomes available, held h sessions",
    "h", (20, 40, 80), 40, _ea5, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA17


def _ea17(p, c, h):
    v = E.cached(p, "ea17_gm_v1", lambda: R.gm_surprise_panel(p))
    return E.bars(p, E.hold(v, int(h)))


E.register(
    "EA17", "gm_surprise",
    "Gross-margin surprise: seasonal difference of quarterly gross margin over the std of "
    "the previous 8 such differences, from availability, held h sessions",
    "h", (20, 40, 80), 40, _ea17, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA7


def _ea7(p, c, k):
    return E.bars(
        p, E.cached(p, f"ea7_overdue_k{k}_v1", lambda: R.overdue_panel(p, _ea(c), int(k)))
    )


E.register(
    "EA7", "ea_overdue",
    "Overdue release: -1 from the k-th session after the expected date (last year's release "
    "+ 364 days) until the name releases (at most 30 sessions)",
    "k", (2, 4, 8), 4, _ea7, horizon="2w",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA8


def _ea8(p, c, w):
    return E.bars(
        p, E.cached(p, f"ea8_premium_w{w}_v2", lambda: R.premium_panel(p, _ea(c), int(w)))
    )


E.register(
    "EA8", "ea_premium_pred",
    "Announcement premium on predicted dates: +1 from w sessions before the expected date "
    "(last year's release + 364 days) through the session after it, until the session after "
    "the actual release",
    "w", (2, 5, 10), 5, _ea8, horizon="1w",
)  # fmt: skip
