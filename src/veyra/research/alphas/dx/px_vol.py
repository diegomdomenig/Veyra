"""PX group, volatility, tails and co-moments (docs/daily_ideas/market_relations.md, section V).
V1 is in ``px_price``. Market = the panel's equal-weighted member return (``Ctx.mkt``).

- V2 ``downside_tail_beta``: mean cross-sectional rank of (downside beta - beta) and minus
  coskewness with the market, daily returns over W sessions (Ang, Chen & Xing 2006; Harvey &
  Siddique 2000). The tail-index beta of Kelly & Jiang is not built. Grid: W in
  {126, 252, 504}.
- V3 ``vol_of_vol``: minus the standard deviation of log daily realised variance (5-minute
  bars to 15:30, ix bar statistics, 2011 to the panel's last year) over W sessions. Grid: W
  in {32, 63, 126}.
- V6 ``bac_smax``: minus the correlation of 3-session overlapping returns with the market's
  over W sessions; the evaluator neutralises volatility (Asness, Frazzini, Gormsen & Pedersen
  2020). Grid: W in {315, 630, 1000}, base 1000. The paper's 5-year window (and the old
  1260 and 2520 cells) does not fit the 4-year look-back cap (decision 12): the 3-session
  returns reach two sessions before the window (W + 1 sessions back), so W is at most 1,007.
- V7 ``overnight_var_share``: sum of squared overnight log returns over the sum of squared
  overnight and intraday ones, W sessions. Grid: W in {63, 126, 252}.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U

# --------------------------------------------------------------------------- V2

V2_GRID = {"w126": 126, "w252": 252, "w504": 504}


def downside_tail_beta(p, c, w: int) -> np.ndarray:
    lr, m = c.lr, c.mkt
    mp = int(0.7 * w)
    beta = ops.ts_beta(lr, m, w, mp)
    bdown = ops.ts_beta(lr, np.where(m < 0, m, np.nan), w, int(0.3 * w))
    M = np.broadcast_to(m[:, None], lr.shape)
    ok = np.isfinite(lr)
    a = np.where(ok, lr, np.nan)
    b = np.where(ok, M, np.nan)
    ea, eb = ops.ts_mean(a, w, mp), ops.ts_mean(b, w, mp)
    eab, ebb = ops.ts_mean(a * b, w, mp), ops.ts_mean(b * b, w, mp)
    eabb = ops.ts_mean(a * b * b, w, mp)
    with np.errstate(invalid="ignore", divide="ignore"):
        cos = eabb - 2 * eb * eab - ea * ebb + 2 * ea * eb * eb
        va = ops.ts_std(a, w, mp) ** 2
        vb = ebb - eb * eb
        cosk = cos / (np.sqrt(va) * vb)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(np.stack([c.rank(bdown - beta), c.rank(-cosk)]), axis=0)


U.grid("downside_tail_beta", "V2",
       "Mean rank of (downside beta - beta) and minus coskewness, daily returns over W "
       "sessions", downside_tail_beta, V2_GRID, "w252", horizon="3-12m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- V3

V3_GRID = {"w32": 32, "w63": 63, "w126": 126}


def vol_of_vol(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.dx.px_intraday import _ix_bs, _log

    lrv = _log(_ix_bs(p, c, "rv_e"))
    return -ops.ts_std(lrv, w, int(0.7 * w))


U.grid("vol_of_vol", "V3",
       "Minus the standard deviation of log daily realised variance (5-minute, to 15:30) over "
       "W sessions", vol_of_vol, V3_GRID, "w63", horizon="1m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- V6

V6_GRID = {"w315": 315, "w630": 630, "w1000": 1000}  # reads W + 1 sessions back: <= 1,008


def bac_smax(p, c, w: int) -> np.ndarray:
    r3 = ops.ts_sum(c.lr, 3, 3)
    m3 = ops.ts_sum(c.mkt[:, None], 3, 3)[:, 0]
    return -ops.ts_corr(r3, np.broadcast_to(m3[:, None], r3.shape), w, w // 2)


U.grid("bac_smax", "V6",
       "Minus the correlation of 3-session returns with the market's over W sessions "
       "(betting against correlation; W at most 1,000, the 4-year cap: the base dx_bac_smax "
       "is W = 1,000, was 1,260)", bac_smax, V6_GRID, "w1000", horizon="1-3m",
       param="W")  # fmt: skip

# --------------------------------------------------------------------------- V7

V7_GRID = {"w63": 63, "w126": 126, "w252": 252}


def overnight_var_share(p, c, w: int) -> np.ndarray:
    mp = int(0.7 * w)
    on = ops.ts_sum(c.lr_on**2, w, mp)
    idr = ops.ts_sum(c.lr_id**2, w, mp)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(on + idr > 0, on / (on + idr), np.nan)


U.grid("overnight_var_share", "V7",
       "Share of squared overnight log returns in the total over W sessions", overnight_var_share,
       V7_GRID, "w126", horizon="3-12m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- V4

V4_GRID = {"h126": 126, "h252": 252, "h378": 378}  # h504 left no room under the cap
V4_EVERY = 21
V4_MIN_NAMES = 100  # names in a monthly regression


def v4_depth(h: int) -> int:
    """Sessions back from a refit row t to the oldest row its regression reads: the
    predictors at t - h (skewness and volatility over h sessions, the 252-session return; the
    styles read 63) and the target over the h sessions to t."""
    return max(2 * h, h + 252) - 1


def v4_span(h: int) -> int:
    """Refits averaged at row t: those on rows t - span .. t, so that no input is more than
    ``LOOKBACK_SESSIONS`` (1,008) sessions before t (decision 12)."""
    from veyra.research.panel import LOOKBACK_SESSIONS

    return LOOKBACK_SESSIONS - v4_depth(h)


def _rolling_skew(x: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    mp = int(0.7 * w)
    m1, m2, m3 = (ops.ts_mean(x**k, w, mp) for k in (1, 2, 3))
    var = m2 - m1 * m1
    with np.errstate(invalid="ignore", divide="ignore"):
        sk = (m3 - 3 * m1 * m2 + 2 * m1**3) / np.where(var > 0, var, np.nan) ** 1.5
    return sk, np.sqrt(np.clip(var, 0, None))


def exp_idio_skew(p, c, h: int) -> np.ndarray:
    """Minus expected idiosyncratic skewness (Boyer, Mitton & Vorkink 2010), walk-forward:
    every 21 sessions, regress each stock's realised skewness of industry-relative daily
    returns over the last h sessions on predictors measured h sessions earlier (that
    skewness, the volatility over h, 12-month return, size and liquidity styles; each a
    cross-sectional z-score), within the universe; the mean of the coefficients of the refits
    on rows t - ``v4_span(h)`` .. t (all inputs within 4 years of t, decision 12; it was an
    expanding mean) applied to today's predictors is the forecast."""
    from veyra.research import risk

    sk, vol = _rolling_skew(c.rel_lr, h)
    mom = ops.ts_sum(c.lr, 252, 200)
    raw = [sk, vol, mom, risk.exposure(c, "size"), risk.exposure(c, "liquidity")]
    Z = [ops.cs_zscore(np.asarray(x, dtype=np.float64), c.univ, clip=3.0) for x in raw]
    y = ops.cs_zscore(sk, c.univ, clip=3.0)
    k = len(Z)
    first = max(2 * h, int(np.argmax(np.isfinite(sk).any(axis=1))) + h)
    coefs, rows = [], []
    for t in range(first, p.T, V4_EVERY):
        s = t - h
        X = np.column_stack([np.ones(p.N)] + [z[s] for z in Z])
        ok = c.univ[t] & c.univ[s] & np.isfinite(y[t]) & np.isfinite(X).all(axis=1)
        if ok.sum() < V4_MIN_NAMES:
            continue
        b, *_ = np.linalg.lstsq(X[ok], y[t, ok], rcond=None)
        coefs.append(b)
        rows.append(t)
    B = np.full((p.T, k + 1), np.nan)
    if rows:
        R = np.array(rows)
        C = np.vstack([np.zeros(k + 1), np.cumsum(np.array(coefs), axis=0)])
        t = np.arange(p.T)
        hi = np.searchsorted(R, t, side="right")  # refits on rows <= t
        lo = np.searchsorted(R, t - v4_span(h), side="left")  # ... and >= t - span
        n = hi - lo
        live = n > 0
        B[live] = (C[hi[live]] - C[lo[live]]) / n[live, None]
    fc = B[:, :1] + sum(B[:, j + 1 : j + 2] * Z[j] for j in range(k))
    return -fc


U.grid("exp_idio_skew", "V4",
       "Minus walk-forward expected idiosyncratic skewness (skewness over H sessions predicted "
       "from predictors H sessions earlier)", exp_idio_skew, V4_GRID, "h252", horizon="1-12m",
       param="H")  # fmt: skip
