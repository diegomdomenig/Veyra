"""Name- and size-dependent trading costs from daily bars.

Cost of trading q (a fraction of capital, q >= 0) of stock i at close t:

    q * (half_spread[t, i] + impact[t, i] * sqrt(q * aum))

- ``half_spread``: a provisional parametric model, ``HS_REF * (sigma / 2%) * (ADV$ / $100M)
  ** -0.4``: about 4 bps for a typical liquid name, 2 bps for a $1B-a-day stock with 1.5%
  volatility, 10-15 bps at the bottom of the top-1000. To be calibrated against NBBO quotes
  (Massive quotes are in our plan). The Abdi-Ranaldo estimator from daily high/low/close
  (tried and removed) came out around 38 bps for the median top-1000 name in 2015, several
  times too wide, because Massive's daily high and low include extended-hours prints.
- ``impact``: square-root law, ``k * sigma_daily / sqrt(ADV$)``, so the impact of trading Q
  dollars is ``k * sigma * sqrt(Q / ADV$)``. ``K_IMPACT`` = 0.5 is a middle-of-the-road
  calibration (Frazzini-Israel-Moskowitz report a median impact of about 6 bps on real
  institutional trades; this gives a few bps for typical top-1000 trades at $100M).

"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.panel import Panel

VOL_WINDOW = 63
ADV_WINDOW = 21
HS_REF = 4e-4  # half-spread at 2% daily volatility and $100M a day
HS_ELASTICITY = -0.4
MIN_HALF_SPREAD = 1e-4  # 1 bp
MAX_HALF_SPREAD = 50e-4  # 50 bps
K_IMPACT = 0.5
AUM = 100e6


def _inputs(p: Panel) -> tuple[np.ndarray, np.ndarray]:
    """(daily volatility, mean dollar volume) as of the previous close: the cost of a trade
    at session t is estimated when it is decided, at 15:30 of t, before t's close."""
    sigma = ops.delay(ops.ts_std(p.ret, VOL_WINDOW), 1)
    adv = ops.delay(ops.ts_mean(p.dv, ADV_WINDOW), 1)
    return sigma, adv


def half_spread(p: Panel) -> np.ndarray:
    """Provisional half-spread model (fraction of price), from data up to the previous
    session."""
    sigma, adv = _inputs(p)
    with np.errstate(invalid="ignore", divide="ignore"):
        hs = HS_REF * (sigma / 0.02) * (adv / 1e8) ** HS_ELASTICITY
    return np.clip(hs, MIN_HALF_SPREAD, MAX_HALF_SPREAD)


def impact_coef(p: Panel, k: float = K_IMPACT) -> np.ndarray:
    """``k * sigma_daily / sqrt(ADV$)`` per name (NaN where unknown), from data up to the
    previous session."""
    sigma, adv = _inputs(p)
    with np.errstate(invalid="ignore", divide="ignore"):
        return k * sigma / np.sqrt(adv)


def model(p: Panel, k: float = K_IMPACT) -> dict[str, np.ndarray]:
    """Arrays for ``backtest.run(spread=..., impact=...)``; unknown names get the session's
    median over members, or the last session's that had one, or before any, the reference
    name's value (2% volatility, $100M a day)."""
    hs = half_spread(p)
    im = impact_coef(p, k)
    ref = {id(hs): HS_REF, id(im): k * 0.02 / np.sqrt(1e8)}
    for a in (hs, im):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)  # sessions with no member known
            med = np.nanmedian(np.where(p.member, a, np.nan), axis=1, keepdims=True)
        med = np.nan_to_num(ops.ffill(med), nan=ref[id(a)])  # never a later session's
        np.copyto(a, np.broadcast_to(med, a.shape), where=~np.isfinite(a))
    return {"spread": hs, "impact": im}
