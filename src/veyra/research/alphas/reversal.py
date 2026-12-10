"""Family A: short-horizon reversal (docs/research_ideas.md section A)."""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha


@alpha("rev_1d", "A", "A", "Minus today's return (baseline daily reversal)", horizon="1d")
def rev_1d(p, c):
    return -c.lr


@alpha("rev_5d", "A", "A9", "Minus the 5-session return", horizon="1w")
def rev_5d(p, c):
    return -ops.ts_sum(c.lr, 5, 4)


@alpha("rev_21d", "A", "A", "Minus the 21-session return (classic 1-month reversal)", horizon="1m")
def rev_21d(p, c):
    return -ops.ts_sum(c.lr, 21, 17)


@alpha("rev_id_5d", "A", "A1", "Minus the 5-session intraday (open-to-close) return", horizon="1w")
def rev_id_5d(p, c):
    return -ops.ts_sum(c.lr_id, 5, 4)


@alpha("rev_on_5d", "A", "A1", "Minus the 5-session overnight return (expected weak)", horizon="1w")
def rev_on_5d(p, c):
    return -ops.ts_sum(c.lr_on, 5, 4)


@alpha("rev_vwap_5d", "A", "A1", "Minus the 5-session VWAP-to-VWAP return", horizon="1w")
def rev_vwap_5d(p, c):
    return -ops.ts_sum(c.lr_vwap, 5, 4)


@alpha("rev_id_21d", "A", "A1", "Minus the 21-session intraday return", horizon="1m")
def rev_id_21d(p, c):
    return -ops.ts_sum(c.lr_id, 21, 17)


@alpha(
    "rev_resid_5d", "A", "A5",
    "Minus the 5-session industry-relative return over its 63-session volatility",
    horizon="1w",
)  # fmt: skip
def rev_resid_5d(p, c):
    s = ops.ts_std(c.rel_lr, 63)
    return -ops.ts_sum(c.rel_lr, 5, 4) / s


@alpha(
    "rev_ind_hedged_21d", "A", "A2",
    "Within-industry 1-month reversal plus 1-month industry momentum (lambda = 1)",
    neutral="market+style", horizon="1m",
)  # fmt: skip
def rev_ind_hedged_21d(p, c):
    rel = ops.ts_sum(c.rel_lr, 21, 17)
    ind = ops.ts_sum(c.ind_lr, 21, 17)
    return c.rank(-rel) + c.rank(ind)


@alpha(
    "strev_turnover", "A", "A3,C14",
    "1-month return, reversed for low and continued for high abnormal turnover",
    horizon="1m",
)  # fmt: skip
def strev_turnover(p, c):
    r = ops.ts_sum(c.lr, 21, 17)
    with np.errstate(divide="ignore", invalid="ignore"):
        abn = np.log(c.dv_mean(21) / c.dv_mean(252))
    pct = c.rank(abn) + 0.5  # 0 = lowest abnormal turnover, 1 = highest
    return -c.rank(r) * (1 - 2 * pct)


@alpha(
    "rev_volume_5d", "A", "G8",
    "Industry-relative 5-session reversal, stronger on high abnormal volume",
    horizon="1w",
)  # fmt: skip
def rev_volume_5d(p, c):
    with np.errstate(divide="ignore", invalid="ignore"):
        abn = np.log(c.dv_mean(5) / c.dv_mean(252))
    return -c.rank(ops.ts_sum(c.rel_lr, 5, 4)) * (1 + c.rank(abn))


@alpha(
    "tug_21d", "A", "A6",
    "Share of the last 21 sessions with an overnight gain and intraday loss, minus the reverse",
    horizon="1m",
)  # fmt: skip
def tug_21d(p, c):
    on, id_ = p.r_on, p.r_id
    fin = np.isfinite(on) & np.isfinite(id_)
    pos_neg = np.where(fin, (on > 0) & (id_ < 0), np.nan)
    neg_pos = np.where(fin, (on < 0) & (id_ > 0), np.nan)
    return ops.ts_mean(pos_neg - neg_pos, 21, 15)


@alpha("rev_close_vwap", "A", "A8", "Minus log(close / VWAP) today", horizon="1d")
def rev_close_vwap(p, c):
    with np.errstate(divide="ignore", invalid="ignore"):
        return -np.log(p.close.astype(np.float64) / p.vwap)
