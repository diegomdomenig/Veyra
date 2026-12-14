"""Daily ideas, group FN: capital allocation and financing (docs/daily_ideas/fundamental_alt.md
CA themes). Grids are fixed in ``GRID`` before evaluation (see ``fn_fund``).

Events come from ``data/clean/sec/events.parquet`` (``veyra.sec.events``): ``known`` is the
first session a 15:30 decision can use the filing (EDGAR acceptance before 15:30, else the
next session).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _fn_data as D

EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"
SHELF_FORMS = ("S-3", "S-3ASR", "F-3", "F-3ASR")  # original shelf registrations
SHELF_LIFE = 756  # sessions a shelf stays usable (three years)
EQUITY_OFFER_FORMS = ("424B5", "424B4")  # prospectus supplements of a takedown / offering
OFFER_COOL = 60  # sessions after an offering when the need is taken as met

GRID: dict[str, dict] = {
    # CA9: cash runway threshold, quarters of trailing burn
    "runway_offering_risk": {"param": "r", "values": (3, 5, 10), "base": 5},
}


def _events(p, c, types: tuple[str, ...], forms: tuple[str, ...] | None = None) -> np.ndarray:
    key = f"dx_fn_ev_{'_'.join(types)}_{'_'.join(forms or ())}"

    def f():
        e = pl.scan_parquet(EVENTS).filter(pl.col("event_type").is_in(types))
        if forms:
            e = e.filter(pl.col("form").is_in(forms))
        e = e.select("security_id", "known").drop_nulls().collect()
        return D.event_counts(p, e["security_id"].to_list(), e["known"].to_numpy())

    return c.get(key, f)


def _st_inv(p) -> np.ndarray:
    def f():
        w = D.wide(["st_investments"]).rename(
            {"st_investments": "x", "st_investments__av": "avail"}
        )
        return D.lay(p, w)[0]

    return D.cached(p, "st_investments", f)


def _runway(p, c) -> np.ndarray:
    """Quarters of cash: (cash + short-term investments) / (minus TTM free cash flow / 4);
    +inf where free cash flow is not negative, NaN where cash or CFO is unknown."""

    def f():
        liquid = c.fund("cash") + np.nan_to_num(_st_inv(p))
        fcf = c.fund("cfo_ttm") - np.nan_to_num(c.fund("capex_ttm"))
        burn_q = -fcf / 4.0
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.where(burn_q > 0, np.maximum(liquid, 0.0) / burn_q, np.inf)
        return np.where(np.isfinite(liquid) & np.isfinite(fcf), r, np.nan)

    return c.get("dx_fn_runway", f)


def runway_offering_risk(p, c, r: float) -> np.ndarray:
    rw = _runway(p, c)
    shelf = D.since_last(_events(p, c, ("shelf_registration",), SHELF_FORMS)) < SHELF_LIFE
    recent_offer = D.since_last(_events(p, c, ("offering",), EQUITY_OFFER_FORMS)) < OFFER_COOL
    run = ops.cs_rank(ops.ts_sum(c.lr, 63), c.univ) + 0.5  # 0..1, higher after a run-up
    active = (rw < r) & shelf & ~recent_offer
    score = -(1.0 / np.maximum(rw, 0.25)) * (1.0 + np.nan_to_num(run))
    return np.where(c.univ, np.where(active, score, 0.0), np.nan)


D.register(
    GRID, "CA9", "runway_offering_risk",
    "Offering risk: minus 1 / cash runway (quarters of trailing free-cash burn covered by cash "
    "and short-term investments) x (1 + rank of the 63-session return), for names with runway "
    "under r quarters and a shelf (S-3/F-3) filed in the last three years; 0 for 60 sessions "
    "after a 424B4/424B5 offering and for everyone else",
    "1-3m", runway_offering_risk,
)  # fmt: skip


# --------------------------------------------------------------------------- CA3, CA7, CA10

GRID.update(
    {
        # CA3: sessions an issuer tender offer is held (long)
        "issuer_tender_asr": {"param": "h", "values": (60, 120, 240), "base": 120},
        # CA7: sessions over which financing events are summed (short)
        "fin_event_score": {"param": "w", "values": (63, 126, 252), "base": 126},
        # CA10: sessions a resale (selling-holder) offering is held (short)
        "secondary_holder_sale": {"param": "h", "values": (30, 60, 120), "base": 60},
    }
)

# CA7 weights: equity takedowns and unregistered equity sales 1, resale offerings 1,
# new direct debt obligations 0.5 (sizes are not on the events table)
FIN_EVENTS = ((("offering",), EQUITY_OFFER_FORMS, 1.0), (("resale_offering",), None, 1.0),
              (("8k_3.02",), None, 1.0), (("8k_2.03",), None, 0.5))  # fmt: skip


def issuer_tender_asr(p, c, h: int) -> np.ndarray:
    ev = _events(p, c, ("tender_offer_issuer",), ("SC TO-I",))
    return np.where(c.univ, ops.ts_sum(ev, h, min_periods=1), np.nan)


def fin_event_score(p, c, w: int) -> np.ndarray:
    x = sum(wt * _events(p, c, t, f) for t, f, wt in FIN_EVENTS)
    return np.where(c.univ, -ops.ts_sum(x, w, min_periods=1), np.nan)


def secondary_holder_sale(p, c, h: int) -> np.ndarray:
    ev = _events(p, c, ("resale_offering",))
    return np.where(c.univ, -ops.ts_sum(ev, h, min_periods=1), np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("CA3", "issuer_tender_asr",
     "Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; "
     "no size on the events table)", "1-6m", issuer_tender_asr),
    ("CA7", "fin_event_score",
     "Financing events: minus the weighted count over the last w sessions of 424B4/424B5 "
     "takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 "
     "new debt obligations (0.5)", "1-6m", fin_event_score),
    ("CA10", "secondary_holder_sale",
     "Selling-holder offerings: minus the number of 424B7 resale prospectuses in the last h "
     "sessions (the remaining-stake condition is not applied)", "1-3m", secondary_holder_sale),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)
