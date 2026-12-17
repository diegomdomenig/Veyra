"""EV2 group, insider ideas (docs/daily_ideas/fundamental_alt.md, section IN): IN7.

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables: ``_ev2_insider``. Signals start at the
Form 4's ``known`` session (15:30 ET rule), i.e. only after the filing is public.
"""

from __future__ import annotations

import numpy as np

from veyra.research.alphas.dx import _ev2_common as C
from veyra.research.alphas.dx import _ev2_insider as X
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I

# ---------------------------------------------------------------------------- IN7


def _in7_events(p) -> np.ndarray:
    return C.cached(
        p, f"in7_redflag_v1_{X.LAST_YEAR}", lambda: I.event_panel(p, X.redflag_events(30), "n")
    )


def _in7(p, c, h):
    return E.bars(p, -E.box(_in7_events(p), int(h)))


C.register(
    "IN7", "insider_plan_redflag",
    "Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 "
    "footnote) whose first observed sale came within 30 days of adoption or amendment (short "
    "cooling-off), from the known session of the first Form 4 citing the plan, summed over "
    "the last h sessions",
    "h", (60, 120, 240), 120, _in7, horizon="4m",
)  # fmt: skip


# ---------------------------------------------------------------------------- section 4
# Interactions from section 4 of the catalogue, applied to the EV group's insider events
# (their builders, re-cached under dx_ev2). Each is its own trial with its own fixed grid.

TOP_OUT, TOP_FULL = 100, 300  # size-rank weight: 0 for ranks 1-100, rising to 1 at 300


def size_rank_weight(mcap: np.ndarray, univ: np.ndarray) -> np.ndarray:
    """(T, N) 0 for the TOP_OUT largest universe names by market cap, rising linearly to 1
    at rank TOP_FULL and beyond; 1 where the cap is unknown or the name is not in the
    universe (the evaluator drops those anyway)."""
    m = np.where(univ & np.isfinite(mcap), mcap, -np.inf)
    order = np.argsort(-m, axis=1, kind="stable")
    rank = np.empty_like(order)
    rows = np.arange(m.shape[0])[:, None]
    rank[rows, order] = np.arange(1, m.shape[1] + 1)[None, :]
    w = np.clip((rank - TOP_OUT) / (TOP_FULL - TOP_OUT), 0.0, 1.0)
    return np.where(np.isfinite(m), w, 1.0)


def _sw(p, c) -> np.ndarray:
    return c.get("dx_ev2_size_w", lambda: size_rank_weight(c.fund("mcap"), c.univ))


def _in1_ev(p) -> np.ndarray:
    return C.cached(p, "in1_buys_v1", lambda: I.event_panel(p, I.buys()))


def _in3_ev(p) -> np.ndarray:
    def f():
        ev = E.with_security(I.silence_events(p), "issuer_cik")
        return I.event_panel(p, ev, "w")

    return C.cached(p, "in3_silence_v1", f)


def _in1_sw(p, c, h):
    return E.bars(p, E.decay(_in1_ev(p) * _sw(p, c), int(h)))


def _in3_sw(p, c, h):
    return E.bars(p, E.box(_in3_ev(p) * _sw(p, c), int(h)))


C.register(
    "IN1x4.1", "insider_buy_drift_sw",
    "IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by "
    "size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue "
    "section 4, interaction 1)",
    "h", (20, 40, 80), 40, _in1_sw, horizon="1m",
)  # fmt: skip

C.register(
    "IN3x4.1", "insider_silence_sw",
    "IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event "
    "weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 "
    "(catalogue section 4, interaction 1)",
    "h", (30, 60, 120), 60, _in3_sw, horizon="2m",
)  # fmt: skip


CAP = 126  # longest hold of a silence event when no release follows


def hold_through(ev: np.ndarray, rel: np.ndarray, k: int, cap: int = CAP) -> np.ndarray:
    """Each event (row t, weight ev[t]) held from t through the ``k``-th session after the
    first release row r > t (rows t..r+k), at most ``cap`` rows; summed over events.
    ``rel`` > 0 marks release rows (known at that session)."""
    T, N = ev.shape
    out = np.zeros((T, N))
    relb = np.nan_to_num(rel) > 0
    for j in range(N):
        tt = np.flatnonzero(np.nan_to_num(ev[:, j]) != 0)
        if tt.size == 0:
            continue
        rr = np.flatnonzero(relb[:, j])
        nxt = np.searchsorted(rr, tt, side="right")
        for t, i in zip(tt, nxt, strict=True):
            end = min(rr[i] + k, t + cap - 1) if i < rr.size else t + cap - 1
            out[t : min(end, T - 1) + 1, j] += ev[t, j]
    return out


def _in3_ea(p, c, k):
    from veyra.research.alphas.rx import _event_build as EB

    def f():
        return hold_through(_in3_ev(p), EB.ea_any(c), int(k))

    return E.bars(p, C.cached(p, f"in3_thru_ea_k{int(k)}_v1", f))


C.register(
    "IN3x4.15", "insider_silence_thru_ea",
    "IN3 silence events held through the name's next earnings release and exited k sessions "
    "after it (at most 126 sessions) instead of a fixed window (catalogue section 4, "
    "interaction 15)",
    "k", (2, 5, 10), 5, _in3_ea, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.19: IN6 x FB8
# Catalogue section 4, interaction 19: bad news is easier to hide behind redacted contracts,
# so insider selling should say more in firms that obtained a confidential-treatment order
# (CT ORDER) in the last 252 sessions. EV's IN6 events (officer/director non-plan sales of
# >= 20% of the direct holding) weighted x2 in such firms, then IN6's construction: minus the
# sum over w sessions, residualised on the 126-session return rank. Same grid as IN6.

REDACT_DAYS = 252


def _in6_redact(p, c, w):
    from veyra.research import ops
    from veyra.research.alphas.dx import _ev_filing as F

    def f():
        ev = I.event_panel(p, I.sell_cluster_events())
        ct = F.form_panel(p, ["CT ORDER"])
        return ev * (1.0 + (E.box(ct, REDACT_DAYS) > 0))

    ev = C.cached(p, "in6_redact_v1", f)
    n = E.bars(p, -E.box(ev, int(w)))
    rk = ops.cs_rank(ops.ts_sum(c.lr, 126), c.univ)
    mask = c.univ & np.isfinite(rk) & np.isfinite(n)
    return ops.cs_neutralize(np.where(mask, n, np.nan), [rk], mask)


C.register(
    "IN6x4.19", "insider_sell_cluster_redact",
    "IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over "
    "w sessions, residualised on the 126-session return rank) with events counted twice in "
    "firms with a CT ORDER in the last 252 sessions (catalogue section 4, interaction 19)",
    "w", (10, 21, 42), 21, _in6_redact, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.14: IN6 x offering
# Catalogue section 4, interaction 14 (extension): non-plan insider selling while the firm is
# raising equity (an offering or shelf registration known in the last 126 sessions) is
# management and the firm selling together. EV's IN6 events counted twice in such firms; IN6's
# construction and grid otherwise.

OFFER_DAYS = 126
OFFER_TYPES = ("offering", "shelf_registration")


def _offer_panel(p) -> np.ndarray:
    import polars as pl

    from veyra import config

    d = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "sec" / "events.parquet")
        .filter(pl.col("event_type").is_in(OFFER_TYPES) & pl.col("security_id").is_not_null())
        .select("security_id", "known", "accn")
        .unique(["security_id", "accn"])
        .collect()
    )
    return E.scatter(p, E.rows(p, d["known"].to_numpy()), E.cols(p, d["security_id"].to_list()))


def _in6_offer(p, c, w):
    from veyra.research import ops

    def f():
        ev = I.event_panel(p, I.sell_cluster_events())
        off = _offer_panel(p)
        return ev * (1.0 + (E.box(off, OFFER_DAYS) > 0))

    ev = C.cached(p, "in6_offer_v1", f)
    n = E.bars(p, -E.box(ev, int(w)))
    rk = ops.cs_rank(ops.ts_sum(c.lr, 126), c.univ)
    mask = c.univ & np.isfinite(rk) & np.isfinite(n)
    return ops.cs_neutralize(np.where(mask, n, np.nan), [rk], mask)


C.register(
    "IN6x4.14", "insider_sell_cluster_offer",
    "IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over "
    "w sessions, residualised on the 126-session return rank) with events counted twice in "
    "firms with an offering or shelf registration in the last 126 sessions (catalogue section "
    "4, interaction 14)",
    "w", (10, 21, 42), 21, _in6_offer, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN6 diagnostic
# Not a new idea: a check on EV's IN6. EV's IN6 residualises a sparse score (0 for most names)
# on the 126-session return rank over the whole cross-section, which turns the zero names into
# a multiple of the return rank, and the rank/z transform then sorts the book by it (P&L
# correlation 0.89 with mom_12_1). This is IN6 without that step: minus the number of cluster
# sales over w sessions, non-event names at 0; momentum is left to the evaluator's default
# style neutralisation. Same events and grid as IN6.


def _in6_plain(p, c, w):
    ev = C.cached(p, "in6_sellclu_v1", lambda: I.event_panel(p, I.sell_cluster_events()))
    return E.bars(p, -E.box(ev, int(w)))


C.register(
    "IN6-diag", "insider_sell_cluster_plain",
    "Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the "
    "direct holding over the last w sessions, without IN6's cross-sectional residualisation "
    "on the 126-session return rank (non-event names stay at 0)",
    "w", (10, 21, 42), 21, _in6_plain, horizon="2m",
)  # fmt: skip
