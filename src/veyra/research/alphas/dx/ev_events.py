"""EV group, corporate events and governance (docs/daily_ideas/fundamental_alt.md, section EV:
EV1, EV4, EV5).

- EV1 uses ``events.parquet`` (8-K items and late-filing / amended-report events) at their
  ``known`` session (15:30 ET rule).
- EV4 and EV5 use the point-in-time fundamentals (``ctx.fund``) and the extended items
  (``veyra.sec.fundamentals_ext.panel_arrays``: goodwill, intangibles), each value usable
  from the day after its 10-Q/10-K.

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E

EVENTS_PATH = config.DATA_DIR / "clean" / "sec" / "events.parquet"

# EV1 severity weights (fixed before evaluation)
SEVERITY = {
    "8k_4.02": 3.0,  # non-reliance on previous financial statements
    "8k_4.01": 1.0,  # change of auditor
    "8k_3.01": 2.0,  # delisting / listing-rule deficiency notice
    "8k_2.04": 2.0,  # triggering events that accelerate obligations
    "8k_2.06": 1.0,  # material impairments
    "late_filing": 2.0,  # NT 10-K / NT 10-Q
    "periodic_amendment": 0.5,  # 10-K/A, 10-Q/A (mostly harmless Part III additions)
}


def _ev1_panels(p) -> np.ndarray:
    """Stack (len(SEVERITY), T, N): count of each event type known at t (originals; an
    amended report counts under its own type)."""
    df = (
        pl.scan_parquet(EVENTS_PATH)
        .filter(pl.col("event_type").is_in(list(SEVERITY)))
        .filter(~pl.col("amendment") | (pl.col("event_type") == "periodic_amendment"))
        .select("security_id", "known", "accn", "event_type")
        .unique(["security_id", "accn", "event_type"])
        .collect()
    )
    out = []
    for k in SEVERITY:
        d = df.filter(pl.col("event_type") == k)
        out.append(E.scatter(p, E.rows(p, d["known"].to_numpy()),
                             E.cols(p, d["security_id"].to_list()), 1.0))  # fmt: skip
    return np.stack(out)


def _ewsum(x, hl):
    a = 0.5 ** (1.0 / hl)
    out = np.empty_like(x)
    s = np.zeros(x.shape[1])
    for t in range(x.shape[0]):
        s = a * s + x[t]
        out[t] = s
    return out


def _ev1(p, c, w):
    ev = E.cached(p, "ev1_types_v1", lambda: _ev1_panels(p))
    sev = np.zeros(ev.shape[1:])
    distinct = np.zeros(ev.shape[1:])
    for i, k in enumerate(SEVERITY):
        sev += SEVERITY[k] * ev[i]
        distinct += E.box(ev[i], int(w)) > 0
    s = _ewsum(sev, int(w) / 2) * (E.box(sev, int(w)) > 0)
    return E.bars(p, np.where(distinct >= 2, -s, 0.0))


E.register(
    "EV1", "gov_distress_score",
    "Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings "
    "(non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, "
    "impairment 1, amended report 0.5), active when at least two distinct types fired in the "
    "last w sessions",
    "w", (126, 252, 504), 252, _ev1, horizon="3m",
)  # fmt: skip


# ---------------------------------------------------------------------------- ext items


def _ext(p, item: str) -> np.ndarray:
    def f():
        from veyra.sec import fundamentals_ext

        return fundamentals_ext.panel_arrays(p, [item])[item]

    return E.cached(p, f"ext_{item}_v1", f)


def _pct(c, x):
    """Cross-sectional percentile in [0, 1] over the universe."""
    return ops.cs_rank(x, c.univ) + 0.5


# ---------------------------------------------------------------------------- EV5


def _ev5(p, c, top):
    gw = np.nan_to_num(_ext(p, "goodwill"))
    at = c.fund("assets")
    with np.errstate(invalid="ignore", divide="ignore"):
        gwa = np.where(at > 0, gw / at, np.nan)
        roa = np.where(at > 0, c.fund("op_income_ttm") / at, np.nan)
        btp = np.where(c.fund("mcap") > 0, c.fund("equity") / c.fund("mcap"), np.nan)
    cheap = _pct(c, btp) >= 1 - top / 100
    s = -_pct(c, gwa) * _pct(c, -roa)
    return E.bars(p, np.where(np.isfinite(s), np.where(cheap, s, 0.0), np.nan))


E.register(
    "EV5", "goodwill_impairment_risk",
    "Impairments waiting to happen: minus pct(goodwill / assets) x pct(-operating ROA) among "
    "names in the top `top`% of book-to-price (0 elsewhere)",
    "top", (50, 33, 17), 33, _ev5, horizon="6m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EV4


def _ev4(p, c, lag):
    gi = np.nan_to_num(_ext(p, "goodwill")) + np.nan_to_num(_ext(p, "intangibles"))
    at = c.fund("assets")
    lag = int(lag)
    d = gi - ops.delay(gi, lag)
    at0 = ops.delay(at, lag)
    with np.errstate(invalid="ignore", divide="ignore"):
        g = np.where(at0 > 0, d / at0, np.nan)
    return E.bars(p, -np.clip(g, -1, 1))


E.register(
    "EV4", "acq_vs_organic_growth",
    "Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total "
    "assets `lag` sessions ago (the acquisition leg of the asset-growth split)",
    "lag", (126, 252, 504), 252, _ev4, horizon="6m",
)  # fmt: skip
