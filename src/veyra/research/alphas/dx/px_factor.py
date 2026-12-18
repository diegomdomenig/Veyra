"""PX group, factor dynamics (docs/daily_ideas/market_relations.md, section X).

Factor returns are the risk model's (``veyra.research.risk``): daily within-industry
cross-sectional regressions of returns on the previous close's style exposures. The
evaluator's copy starts 300 sessions before 2012; these ideas need longer formation windows,
so the same regression is run here from 2009 (``_factor_returns``, cached in the Ctx), with
exactly the risk model's inputs. Only the styles the evaluator does *not* neutralise enter
(``STYLES``: everything but beta, volatility and size).

- X1 ``latent_factor_mom``: score = sum_k t-stat(factor k's return over the last L sessions) x
  exposure_ik (Ehsani & Linnainmaa 2022, Arnott, Kalesnik & Linnainmaa 2023). Grid: L in
  {63, 126, 252} (was {126, 252, 504}: the factor returns already read about 756 sessions
  back, so L is at most 252 under the 4-year look-back cap of decision 12).
- X2 ``factor_daily_continuation``: score = sum_k exposure_ik x factor k's return over the last
  L sessions minus the stock's specific return (return minus industry mean minus that factor
  part) over the same sessions: the factor part continues, the rest reverts. Grid: L in
  {1, 2, 4}.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U

STYLES = ("resvol", "nlsize", "liquidity", "mom", "rev", "ltrev", "liqtrend", "divyld",
          "btop", "eyield", "leverage", "growth")  # fmt: skip
FIRST = np.datetime64("2009-01-02")


def _exposures(c) -> list[np.ndarray]:
    from veyra.research import risk

    return [np.asarray(risk.exposure(c, s), dtype=np.float64) for s in STYLES]


def _factor_returns(p, c) -> np.ndarray:
    """(T, len(STYLES)) style returns on session t per unit exposure at t-1 (NaN before 2009)."""

    def f():
        from veyra.research import risk

        X = [ops.delay(x, 1) for x in _exposures(c)]
        univ_prev = np.zeros_like(c.univ)
        univ_prev[1:] = c.univ[:-1]
        m = univ_prev & np.isfinite(p.ret) & ~p.suspect
        for x in X:
            m &= np.isfinite(x)
        y = np.clip(p.ret, -0.5, 0.5)
        sic_prev = np.full_like(c.sic, -1)
        sic_prev[1:] = c.sic[:-1]
        first = max(int(np.searchsorted(p.dates, FIRST)), 1)
        coef, _ = risk._xs_regress(y, X, m, sic_prev, first)
        return coef

    return c.get("px_factor_returns", f)


# --------------------------------------------------------------------------- X1

# The factor returns already read about 756 sessions back, so L is capped at 252 (decision 12).
# Was {l126, l252, l504}.
X1_GRID = {"l63": 63, "l126": 126, "l252": 252}


def latent_factor_mom(p, c, w: int) -> np.ndarray:
    F = _factor_returns(p, c)
    mp = int(0.8 * w)
    out = np.zeros((p.T, p.N))
    for k, x in enumerate(_exposures(c)):
        f = F[:, k : k + 1]
        m = ops.ts_mean(f, w, mp)[:, 0]
        sd = ops.ts_std(f, w, mp)[:, 0]
        with np.errstate(invalid="ignore", divide="ignore"):
            t = np.where(sd > 0, m / sd * np.sqrt(w), np.nan)
        out += np.nan_to_num(x) * t[:, None]
    ok = np.isfinite(ops.ts_mean(F[:, :1], w, mp)[:, 0])
    out[~ok] = np.nan
    return out


U.grid("latent_factor_mom", "X1",
       "Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the "
       "style's return over L sessions", latent_factor_mom, X1_GRID, "l252", horizon="1m",
       param="L")  # fmt: skip

# --------------------------------------------------------------------------- X2

X2_GRID = {"l1": 1, "l2": 2, "l4": 4}


def factor_daily_continuation(p, c, w: int) -> np.ndarray:
    F = _factor_returns(p, c)
    X = _exposures(c)
    lr = c.lr
    fac = np.zeros((p.T, p.N))
    for k, x in enumerate(X):
        # session s's factor return is earned by the exposure of s-1
        fac += np.nan_to_num(ops.delay(x, 1)) * np.nan_to_num(F[:, k])[:, None]
    spec = lr - c.ind_lr - fac
    fs = ops.ts_sum(fac, w, w)
    ss = ops.ts_sum(spec, w, w)
    out = fs - ss
    out[~np.isfinite(F[:, 0])] = np.nan
    return out


U.grid("factor_daily_continuation", "X2",
       "Style-factor part of the last L sessions' return (continues) minus the stock-specific "
       "part (reverts)", factor_daily_continuation, X2_GRID, "l2", horizon="1-3d",
       param="L")  # fmt: skip
