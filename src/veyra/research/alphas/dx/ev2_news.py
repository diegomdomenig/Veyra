"""EV2 group, reversal and news conditioning (docs/daily_ideas/fundamental_alt.md, section 4,
interaction 11: "reversal x pending event").

The library's best gross reversal, ``rx_sim_txt_rev1_vs`` (minus the vol-scaled own-minus-
text-peer residual of the day), is left untouched except that names with a *pending* event
are taken out of the book (NaN) for the session, because "no news" is wrong there: the news
is private or imminent. Pending at t, all known at t:

- an earnings release expected within the next w sessions (the name released in the same
  window a year earlier and not in the last 40 sessions: ``rx/_event_build.expected``);
- a deal in progress: a merger communication, merger proxy, third-party tender offer,
  tender response or going-private filing known in the last 126 sessions;
- a filtered insider purchase (EV's IN1 events) known in the last 3 sessions.

The grid is over w; neutralisation and transform as the base alpha (industry+style, rank /
z). Compare the cells with the base alpha's own numbers (reported next to them).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.dx import _ev2_common as C
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I

BASE = "rx_sim_txt_rev1_vs"
EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"
DEAL_TYPES = (
    "merger_communication",
    "merger_proxy",
    "tender_offer_third_party",
    "tender_offer_response",
    "going_private",
)
DEAL_DAYS, INSIDER_DAYS = 126, 3


def deal_panel(p) -> np.ndarray:
    """(T, N) count of deal filings known at each session (originals and amendments)."""
    d = (
        pl.scan_parquet(EVENTS)
        .filter(pl.col("event_type").is_in(DEAL_TYPES) & pl.col("security_id").is_not_null())
        .select("security_id", "known", "accn")
        .unique(["security_id", "accn"])
        .collect()
    )
    return E.scatter(p, E.rows(p, d["known"].to_numpy()), E.cols(p, d["security_id"].to_list()))


def pending_mask(expected: np.ndarray, deals: np.ndarray, buys: np.ndarray) -> np.ndarray:
    """(T, N) True where a release is expected, a deal filing was known in the last
    DEAL_DAYS sessions or an insider purchase in the last INSIDER_DAYS."""
    return (
        (np.nan_to_num(expected) > 0)
        | (E.box(deals, DEAL_DAYS) > 0)
        | (E.box(buys, INSIDER_DAYS) > 0)
    )


def _mask(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.rx import _event_build as EB

    def f():
        exp = EB.expected(EB.ea_any(c), ahead=w)
        deals = C.cached(p, "deal_filings_v1", lambda: deal_panel(p))
        buys = C.cached(p, "in1_buys_v1", lambda: I.event_panel(p, I.buys()))
        return pending_mask(exp, deals, buys).astype(np.float64)

    return C.cached(p, f"pending_mask_w{w}_v1", f) > 0.5


def _rev_pending(p, c, w):
    from veyra.research.alphas import get

    x = np.array(get(BASE).fn(p, c), dtype=np.float64, copy=True)
    x[_mask(p, c, int(w))] = np.nan
    return x


C.register(
    "NWx4.11", "rev_pending_mask",
    f"{BASE} (peer-spread reversal) with names that have a pending event taken out of the "
    "book: an earnings release expected within w sessions, a merger/tender/going-private "
    "filing in the last 126 sessions, or a filtered insider purchase in the last 3 "
    "(catalogue section 4, interaction 11)",
    "w", (3, 5, 10), 5, _rev_pending, horizon="1d",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.2: NW1 short side
# Catalogue section 4, interaction 2: news signals as short-only against the symmetric version.
# EV's NW1 flow (its builder, re-cached under dx_ev2) with only the negative side kept; names
# without negative flow sit at 0. Same grid as NW1 (hl 1/2/4).


def _nw1_short(p, c, hl):
    from veyra.research.alphas.dx import _ev_news as N
    from veyra.research.alphas.dx.ev_news import ewsum

    x = C.cached(p, "nw1_flow_v1", lambda: N.news_drift_panel(p))
    return E.bars(p, np.minimum(ewsum(x, float(hl)), 0.0))


C.register(
    "NW1x4.2", "jev_news_drift_short",
    "Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow "
    "being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, "
    "earnings and price-commentary categories dropped) (catalogue section 4, interaction 2)",
    "hl", (1, 2, 4), 2, _nw1_short, horizon="1w",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.10: reversal x news
# Catalogue section 4, interaction 10: condition the library's best peer-spread reversal on the
# firm's own news, not on article presence: names with a Jev article of materiality >= m or an
# 8-K known that session are taken out of the book (the move may be information), so the alpha
# fades only no-news moves. Materiality is Jev's 0-3 scale; grid over m.


def news_mask(max_mat: np.ndarray, k8: np.ndarray, m: float) -> np.ndarray:
    """(T, N) True where an article of materiality >= ``m`` (``max_mat``: -1 when none) or an
    8-K is known that session."""
    return (np.nan_to_num(max_mat, nan=-1.0) >= m) | (np.nan_to_num(k8) > 0)


def _rev_nonews(p, c, m):
    from veyra.research.alphas import get
    from veyra.research.alphas.dx import _ev_news as N

    mm = C.cached(p, "nw2_mat_v1", lambda: N.materiality_panels(p))
    k8 = C.cached(p, "k8_any_v1", lambda: N.k8_panel(p))
    x = np.array(get(BASE).fn(p, c), dtype=np.float64, copy=True)
    x[news_mask(mm[0], k8, float(m))] = np.nan
    return x


C.register(
    "NWx4.10", "rev_material_mask",
    f"{BASE} (peer-spread reversal) with names that have a Jev article of materiality >= m or "
    "an 8-K known that session taken out of the book (fade only no-news moves; catalogue "
    "section 4, interaction 10)",
    "m", (1, 2, 3), 2, _rev_nonews, horizon="1d",
)  # fmt: skip


# The same news mask on two more of the library's 1-day peer-spread reversals, to see whether
# the effect generalises (same grid; each its own trial).


def _masked(base: str):
    def build(p, c, m):
        from veyra.research.alphas import get
        from veyra.research.alphas.dx import _ev_news as N

        mm = C.cached(p, "nw2_mat_v1", lambda: N.materiality_panels(p))
        k8 = C.cached(p, "k8_any_v1", lambda: N.k8_panel(p))
        x = np.array(get(base).fn(p, c), dtype=np.float64, copy=True)
        x[news_mask(mm[0], k8, float(m))] = np.nan
        return x

    return build


C.register(
    "NWx4.10b", "rev_material_mask_fund",
    "rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of "
    "materiality >= m or an 8-K known that session taken out of the book (catalogue section "
    "4, interaction 10)",
    "m", (1, 2, 3), 2, _masked("rx_fund_rev1_style"), horizon="1d",
)  # fmt: skip

C.register(
    "NWx4.10c", "rev_material_mask_newsgraph",
    "rx_news_rev1_nonews (news co-mention peer-spread reversal on sessions without an article "
    "naming the stock) with names that have a Jev article of materiality >= m or an 8-K known "
    "that session also taken out (catalogue section 4, interaction 10)",
    "m", (1, 2, 3), 2, _masked("rx_news_rev1_nonews"), horizon="1d",
)  # fmt: skip
