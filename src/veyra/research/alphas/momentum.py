"""Family C: momentum, trend and seasonality (docs/research_ideas.md section C).

"12-1" windows run from 252 to 21 sessions ago (231 sessions, skipping the last month)."""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha


def _skip_sum(x: np.ndarray, length: int = 231, skip: int = 21) -> np.ndarray:
    return ops.delay(ops.ts_sum(x, length, int(length * 0.8)), skip)


@alpha("mom_12_1", "C", "C1", "12-1 month return over 252-session volatility", horizon="1-3m")
def mom_12_1(p, c):
    return _skip_sum(c.lr) / ops.ts_std(c.lr, 252, 200)


@alpha(
    "mom_resid", "C", "C2",
    "12-1 month industry-relative return over its volatility (residual momentum)",
    horizon="1-3m",
)  # fmt: skip
def mom_resid(p, c):
    return _skip_sum(c.rel_lr) / ops.ts_std(c.rel_lr, 252, 200)


@alpha(
    "mom_ind_12_1", "C", "C3", "Industry 12-1 month return (equal-weighted members)",
    neutral="market+style", horizon="1-6m",
)  # fmt: skip
def mom_ind_12_1(p, c):
    return c.group_mean(_skip_sum(c.lr))


@alpha(
    "mom_ind_1m", "C", "C3", "Industry 1-month return (industries continue at 1 month)",
    neutral="market+style", horizon="1m",
)  # fmt: skip
def mom_ind_1m(p, c):
    return ops.ts_sum(c.ind_lr, 21, 17)


# years back of ``seasonality_4y``: year k reads back to 252 k - 1 sessions, so k <= 4 (the
# 4-year cap of decision 12). It was ``seasonality``, years 2-10.
SEASON_YEARS = range(2, 5)


@alpha(
    "seasonality_4y", "C", "C9",
    "Mean return of the coming 21 sessions in years 2-4 ago (same calendar window; at least "
    "two of the three years). Renamed from `seasonality` (years two to ten) for the 4-year "
    "cap of decision 12",
    horizon="1m",
)  # fmt: skip
def seasonality(p, c):
    r21 = ops.ts_sum(c.lr, 21, 17)
    acc = np.zeros(r21.shape)
    n = np.zeros(r21.shape)
    for k in SEASON_YEARS:
        lag = 252 * k - 21  # row t+21-252k ends the window that started at t+1-252k
        x = ops.delay(r21, lag)
        ok = np.isfinite(x)
        acc += np.where(ok, x, 0)
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n >= 2, acc / n, np.nan)


@alpha("mom_on_12m", "C", "C16", "12-1 month sum of overnight returns", horizon="1-12m")
def mom_on_12m(p, c):
    return _skip_sum(c.lr_on)


@alpha("mom_id_12m", "C", "C16", "12-1 month sum of intraday returns", horizon="1-12m")
def mom_id_12m(p, c):
    return _skip_sum(c.lr_id)


@alpha(
    "tug_12m", "C", "C16,G12",
    "12-1 month overnight minus intraday return (overnight/intraday tug of war)",
    horizon="1-12m",
)  # fmt: skip
def tug_12m(p, c):
    return _skip_sum(c.lr_on) - _skip_sum(c.lr_id)


@alpha("hi52", "C", "C6", "Log distance below the 252-session high", horizon="6-12m")
def hi52(p, c):
    return p.logp - ops.ts_max(p.logp, 252, 200)


@alpha(
    "frog", "C", "C8",
    "12-1 momentum, favouring paths of many small moves (frog in the pan)",
    horizon="3-12m",
)  # fmt: skip
def frog(p, c):
    m = _skip_sum(c.lr)
    fin = np.isfinite(c.lr)
    pos = _skip_sum(np.where(fin, c.lr > 0, np.nan))
    neg = _skip_sum(np.where(fin, c.lr < 0, np.nan))
    info_disc = np.sign(m) * (neg - pos) / 231
    return c.rank(m) - c.rank(info_disc)
