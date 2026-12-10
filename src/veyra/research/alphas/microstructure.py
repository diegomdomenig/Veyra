"""Families G and H: volatility, liquidity, volume, trades and low risk
(docs/research_ideas.md sections G and H)."""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha


def _log_ratio(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(a / b)
    return np.where(np.isfinite(r), r, np.nan)


@alpha("ivol", "G", "G1", "Minus the 21-session volatility of industry-relative returns",
       horizon="1m")  # fmt: skip
def ivol(p, c):
    return -ops.ts_std(c.rel_lr, 21, 17)


@alpha("max5", "G", "G3", "Minus the mean of the 5 best days in 21, over 63-session vol",
       horizon="1m")  # fmt: skip
def max5(p, c):
    return -ops.ts_topk_mean(c.lr, 21, 5) / c.vol63


@alpha("bab", "H", "H1,G2", "Minus the 252-session market beta", horizon="1m")
def bab(p, c):
    return -c.beta


@alpha("abn_volume", "G", "G6", "Abnormal dollar volume: 5-session over 252-session mean",
       horizon="1-4w")  # fmt: skip
def abn_volume(p, c):
    return _log_ratio(c.dv_mean(5), c.dv_mean(252))


@alpha(
    "abn_trades", "G", "G11",
    "Minus abnormal trade count, 5-session over 252-session mean (retail attention)",
    horizon="1-4w",
)  # fmt: skip
def abn_trades(p, c):
    return -_log_ratio(ops.ts_mean(p.trades, 5, 4), ops.ts_mean(p.trades, 252, 200))


@alpha(
    "trade_size", "G", "G11",
    "Change in dollars per trade, 5-session over 252-session (falling = retail inflow)",
    horizon="1-4w",
)  # fmt: skip
def trade_size(p, c):
    with np.errstate(divide="ignore", invalid="ignore"):
        dpt = np.where(p.trades > 0, p.dv / p.trades, np.nan)
    return _log_ratio(ops.ts_mean(dpt, 5, 4), ops.ts_mean(dpt, 252, 200))


@alpha("clv_5d", "G", "G15", "Minus the 5-session mean close location in the day's range",
       horizon="1-3d")  # fmt: skip
def clv_5d(p, c):
    h, lo, cl = (getattr(p, k).astype(np.float64) for k in ("high", "low", "close"))
    rng = h - lo
    with np.errstate(divide="ignore", invalid="ignore"):
        clv = np.where(rng > 0, ((cl - lo) - (h - cl)) / rng, np.nan)
    return -ops.ts_mean(clv, 5, 4)


@alpha("amihud_chg", "G", "G9", "Change in Amihud illiquidity, 21 over 252 sessions",
       horizon="1m")  # fmt: skip
def amihud_chg(p, c):
    with np.errstate(divide="ignore", invalid="ignore"):
        il = np.where(p.dv > 0, np.abs(p.ret) / p.dv, np.nan)
    return _log_ratio(ops.ts_mean(il, 21, 17), ops.ts_mean(il, 252, 200))
