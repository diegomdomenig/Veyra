"""Name- and size-dependent trading costs from daily bars.

Cost of trading q (a fraction of capital, q >= 0) of stock i at close t:

    q * (half_spread[t, i] + impact[t, i] * sqrt(q * aum))

- ``half_spread``: a provisional parametric model, ``HS_REF * (sigma / 2%) * (ADV$ / $100M)
  ** -0.4``: about 4 bps for a typical liquid name, 2 bps for a $1B-a-day stock with 1.5%
  volatility, 10-15 bps at the bottom of the top-1000. To be calibrated against NBBO quotes
  (Massive quotes are in our plan). The Abdi-Ranaldo estimator from daily high/low/close
  (``half_spread_ar``) came out around 38 bps for the median top-1000 name in 2015, several
  times too wide, because Massive's daily high and low include extended-hours prints.
- ``impact``: square-root law, ``k * sigma_daily / sqrt(ADV$)``, so the impact of trading Q
  dollars is ``k * sigma * sqrt(Q / ADV$)``. ``K_IMPACT`` = 0.5 is a middle-of-the-road
  calibration (Frazzini-Israel-Moskowitz report a median impact of about 6 bps on real
  institutional trades; this gives a few bps for typical top-1000 trades at $100M).

"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.panel import Panel

SPREAD_WINDOW = 21
VOL_WINDOW = 63
ADV_WINDOW = 21
HS_REF = 4e-4  # half-spread at 2% daily volatility and $100M a day
HS_ELASTICITY = -0.4
MIN_HALF_SPREAD = 1e-4  # 1 bp
MAX_HALF_SPREAD = 50e-4  # 50 bps
K_IMPACT = 0.5
AUM = 100e6


def half_spread(p: Panel) -> np.ndarray:
    """Provisional half-spread model (fraction of price), from data up to each session."""
    sigma = ops.ts_std(p.ret, VOL_WINDOW)
    adv = ops.ts_mean(p.dv, ADV_WINDOW)
    with np.errstate(invalid="ignore", divide="ignore"):
        hs = HS_REF * (sigma / 0.02) * (adv / 1e8) ** HS_ELASTICITY
    return np.clip(hs, MIN_HALF_SPREAD, MAX_HALF_SPREAD)


def half_spread_ar(p: Panel, window: int = SPREAD_WINDOW) -> np.ndarray:
    """Half the Abdi-Ranaldo spread estimate, as a fraction of price (diagnostic only)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        hi, lo, c = (
            np.log(np.where(getattr(p, k) > 0, getattr(p, k), np.nan).astype(np.float64))
            for k in ("high", "low", "close")
        )
    eta = (hi + lo) / 2
    # Pair (t-1, t): 4 (c_{t-1} - eta_{t-1}) (c_{t-1} - eta_t). Prices are as traded, so a
    # split taking effect at t moves eta_t to a new basis: undo it with the split factor.
    c_prev = ops.delay(c)
    eta_prev = ops.delay(eta)
    eta_t_rebased = eta + np.log(np.where(p.split > 0, p.split, 1.0))
    s2 = 4 * (c_prev - eta_prev) * (c_prev - eta_t_rebased)
    s2 = np.where(np.isfinite(s2), np.maximum(s2, 0.0), np.nan)
    s = np.sqrt(ops.ts_mean(s2, window))
    return np.clip(s / 2, MIN_HALF_SPREAD, MAX_HALF_SPREAD)


def impact_coef(p: Panel, k: float = K_IMPACT) -> np.ndarray:
    """``k * sigma_daily / sqrt(ADV$)`` per name (NaN where unknown)."""
    sigma = ops.ts_std(p.ret, VOL_WINDOW)
    adv = ops.ts_mean(p.dv, ADV_WINDOW)
    with np.errstate(invalid="ignore", divide="ignore"):
        return k * sigma / np.sqrt(adv)


def model(p: Panel, k: float = K_IMPACT) -> dict[str, np.ndarray]:
    """Arrays for ``backtest.run(spread=..., impact=...)``; unknown names get the median."""
    hs = half_spread(p)
    im = impact_coef(p, k)
    for a in (hs, im):
        med = np.nanmedian(np.where(p.member, a, np.nan), axis=1, keepdims=True)
        med = np.where(np.isfinite(med), med, np.nanmedian(a))
        np.copyto(a, np.broadcast_to(med, a.shape), where=~np.isfinite(a))
    return {"spread": hs, "impact": im}
