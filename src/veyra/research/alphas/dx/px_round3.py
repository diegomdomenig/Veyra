"""PX group, third round: catalogue section 4 conditioners K18 and K16 (registered 2026-12-14
~02:30, before any result; directions as stated in ``docs/daily_ideas/market_relations.md``).

- ``intraday_delay`` (K18's measure, standalone): Hou & Moskowitz (2005) price delay measured
  on 5-minute bars against SPY. Over W sessions, B0 = sum r_k m_k / sum m_k^2 and
  BL = sum r_k (m_(k-1) + m_(k-2)) / sum m_k^2 (buckets to 15:30); delay = BL / (|B0| + |BL|).
  Stated direction: long delayed stocks (their premium for slow adjustment). Grid W in
  {63, 126, 252}. Diagnostic ``dx_intraday_delay_d_etf``: the same against the sector ETF.
- ``delay_gated_catchup`` (K18 as a gate): today's catch-up gap to the sector ETF, trailing
  beta x the ETF's return to 15:30 minus the stock's own return to 15:30 (both 5-minute
  buckets 1-71), times (0.5 + rank of the SPY delay over the previous W sessions), in
  [0, 1]. Stated direction: the gap closes, and more so in slow names. Grid W as above.
  Diagnostic ``dx_delay_gated_catchup_d_plain``: the ungated gap (trailing beta over 63).
- ``auction_horizon_rev`` (K16): reversal whose clock follows the passive share. Score =
  -((1 - a) z(r1) + a z(r5)), r1 and r5 the stock's industry-relative log return today and
  over the last 5 sessions, z cross-sectional z-scores, a = 0.5 + rank of the mean closing
  auction share of volume over the W sessions before today, in [0, 1]. Stated direction:
  names with heavy closing-auction (index) flow revert on the 5-day clock, others on the 1-day
  clock. Grid W in {21, 63, 126}. Diagnostic ``dx_auction_horizon_rev_d_plain``: a = 0.5.

Every intraday input is NaN after ``panel.DEV_END``.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha
from veyra.research.alphas.dx import _px_util as U
from veyra.research.alphas.dx import px_intraday as PI

K18_GRID = {"w63": 63, "w126": 126, "w252": 252}
K16_GRID = {"w21": 21, "w63": 63, "w126": 126}


def _delay_stat(p, c, name: str) -> np.ndarray:
    from veyra.research.alphas.dx import _px_delay as PD

    return PD.stat(p, c, name)


def delay_measure(s0: np.ndarray, s1: np.ndarray, s2: np.ndarray, mm: np.ndarray, w: int,
                  ) -> np.ndarray:  # fmt: skip
    """BL / (|B0| + |BL|) from daily lead-lag sums over a trailing w-session window."""
    mp = int(0.7 * w)
    den = ops.ts_sum(mm, w, mp)
    b0 = PI._ratio(ops.ts_sum(s0, w, mp), den)
    bl = PI._ratio(ops.ts_sum(s1, w, mp) + ops.ts_sum(s2, w, mp), den)
    tot = np.abs(b0) + np.abs(bl)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(tot > 0, bl / tot, np.nan)


def intraday_delay(p, c, w: int, ref: str = "spy") -> np.ndarray:
    k = ("d0", "d1", "d2", "dmm") if ref == "spy" else ("e0", "e1", "e2", "eee")
    return delay_measure(*(_delay_stat(p, c, s) for s in k), w)


U.grid("intraday_delay", "K18",
       "Price delay of 5-minute returns to SPY (lag-1 and lag-2 response share) over W "
       "sessions; long delayed stocks (Hou & Moskowitz 2005)", intraday_delay, K18_GRID,
       "w126", horizon="1-3m", param="W")  # fmt: skip

alpha("dx_intraday_delay_d_etf", "D", "K18",
      "Diagnostic: intraday_delay against the stock's sector ETF (W=126)",
      horizon="1-3m")(lambda p, c: intraday_delay(p, c, 126, "etf"))  # fmt: skip


def catchup_gap(p, c, w: int = 63) -> np.ndarray:
    """Trailing beta on the sector ETF (5-minute, w sessions before today) x the ETF's return
    to 15:30 minus the stock's return to 15:30 (buckets 1-71)."""
    sxy, sxx = PI._bar(p, c, "sxy"), PI._bar(p, c, "sxx")
    re, ri = PI._bar(p, c, "re"), PI._bar(p, c, "ri")
    mp = int(0.7 * w)
    b_tr = ops.delay(PI._ratio(ops.ts_sum(sxy, w, mp), ops.ts_sum(sxx, w, mp)), 1)
    return b_tr * re - ri


def delay_gated_catchup(p, c, w: int) -> np.ndarray:
    g = 0.5 + c.rank(ops.delay(intraday_delay(p, c, w), 1))
    return catchup_gap(p, c) * g


U.grid("delay_gated_catchup", "K18",
       "Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price "
       "delay over the previous W sessions)", delay_gated_catchup, K18_GRID, "w126",
       horizon="1-5d", param="W")  # fmt: skip

alpha("dx_delay_gated_catchup_d_plain", "D", "K18",
      "Diagnostic: the ungated catch-up gap to the sector ETF (trailing beta over 63)",
      horizon="1-5d")(lambda p, c: catchup_gap(p, c))  # fmt: skip


def _auction_share(p, c) -> np.ndarray:
    return PI._ix_tr(p, c, "close_auction_share")


def horizon_rev(p, c, a: np.ndarray) -> np.ndarray:
    r1 = c.rel_lr
    r5 = ops.ts_sum(r1, 5, 4)
    z1, z5 = ops.cs_zscore(r1, c.univ), ops.cs_zscore(r5, c.univ)
    return PI._is_only(p, -((1.0 - a) * z1 + a * z5))


def auction_horizon_rev(p, c, w: int) -> np.ndarray:
    share = ops.delay(ops.ts_mean(_auction_share(p, c), w, int(0.7 * w)), 1)
    return horizon_rev(p, c, 0.5 + c.rank(share))


U.grid("auction_horizon_rev", "K16",
       "Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction "
       "share and a 5-day clock for high (share averaged over the W sessions before today)",
       auction_horizon_rev, K16_GRID, "w63", horizon="1-5d", param="W")  # fmt: skip

alpha("dx_auction_horizon_rev_d_plain", "D", "K16",
      "Diagnostic: equal mix of the 1-day and 5-day industry-relative reversals (a = 0.5)",
      horizon="1-5d")(lambda p, c: horizon_rev(p, c, np.full(c.rel_lr.shape, 0.5)))  # fmt: skip
