"""EV group, more filing and event ideas (docs/daily_ideas/fundamental_alt.md: FB2, FB3,
FB5, FB8, EV10).

Filings come from ``filings.parquet`` (by the issuer's CIK history) or ``events.parquet``,
each at its ``known`` session (15:30 ET acceptance rule). Every grid is fixed here before
evaluation: one parameter x (rank, z); the base alpha ``dx_<idea>`` is the base value with
rank.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_filing as F
from veyra.research.alphas.dx import _ev_news as N

EVENTS_PATH = config.DATA_DIR / "clean" / "sec" / "events.parquet"


def _events(p, types: list[str], originals: bool = True) -> np.ndarray:
    lf = pl.scan_parquet(EVENTS_PATH).filter(pl.col("event_type").is_in(types))
    if originals:
        lf = lf.filter(~pl.col("amendment"))
    d = lf.select("security_id", "known", "accn").unique(["security_id", "accn"]).collect()
    return E.scatter(p, E.rows(p, d["known"].to_numpy()), E.cols(p, d["security_id"].to_list()),
                     1.0)  # fmt: skip


def _ea(c):
    from veyra.research.alphas.rx import _event_build as EB

    return EB.ea_any(c)


# ---------------------------------------------------------------------------- FB2


def _fb2_events(p, c) -> np.ndarray:
    """At row k+1 of each 10-K known at row k at least 3 sessions after the latest earnings
    release: the market-adjusted log return over rows k and k+1."""
    tenk = F.form_panel(p, ["10-K"]) > 0
    ea = np.nan_to_num(_ea(c)) > 0
    T, N_ = tenk.shape
    last = np.full(N_, -(10**6))
    ar = np.nan_to_num(c.lr - np.log1p(c.mkt)[:, None])
    out = np.zeros((T, N_))
    for t in range(T - 1):
        last = np.where(ea[t], t, last)
        hit = tenk[t] & (t - last >= 3)
        if hit.any():
            out[t + 1, hit] = ar[t, hit] + ar[t + 1, hit]
    return out


def _fb2(p, c, h):
    ev = E.cached(p, f"fb2_tenk_v1_{price_tag(p)}", lambda: _fb2_events(p, c))
    v = np.where(ev != 0, ev, np.nan)
    return E.bars(p, E.hold(v, int(h)))


E.register(
    "FB2", "tenk_filing_drift",
    "The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known "
    "session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions",
    "h", (30, 60, 120), 60, _fb2, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- FB3


def _fb3(p, c, w):
    k8 = E.cached(p, "k8_any_v1", lambda: N.k8_panel(p))
    return E.bars(p, -E.box(k8, int(w)))


E.register(
    "FB3", "eightk_intensity",
    "Minus the number of 8-K filings in the last w sessions (size and industry are removed "
    "by the default neutralisation)",
    "w", (126, 252, 504), 252, _fb3, horizon="6m",
)  # fmt: skip


# ---------------------------------------------------------------------------- FB5


def _fb5(p, c, h):
    ev = E.cached(p, "fb5_402_v1", lambda: _events(p, ["8k_4.02"]))
    return E.bars(p, -E.box(ev, int(h)))


E.register(
    "FB5", "restatement_shadow",
    "Minus the number of item-4.02 non-reliance 8-Ks known in the last h sessions",
    "h", (60, 120, 240), 120, _fb5, horizon="4m",
)  # fmt: skip


# ---------------------------------------------------------------------------- FB8


def _fb8(p, c, w):
    ev = E.cached(p, "fb8_ct_v1", lambda: F.form_panel(p, ["CT ORDER"]))
    return E.bars(p, -E.box(ev, int(w)))


E.register(
    "FB8", "redaction_ct_order",
    "Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions "
    "(the short-interest interaction is left out: short interest starts in 2017-12)",
    "w", (126, 252, 504), 252, _fb8, horizon="6m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EV10


def _ev10(p, c, h):
    ev = E.cached(p, "ev10_s4_v1", lambda: _events(p, ["merger_registration"]))
    return E.bars(p, -E.box(ev, int(h)))


E.register(
    "EV10", "acquirer_stock_deal",
    "Minus the number of original merger registrations (S-4) mapped to the name in the last h "
    "sessions (deal size and the debt-exchange S-4s are not separated)",
    "h", (126, 252, 504), 252, _ev10, horizon="6m",
)  # fmt: skip
