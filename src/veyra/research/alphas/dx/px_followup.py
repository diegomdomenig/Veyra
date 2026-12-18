"""PX group, second round (registered 2026-12-14 ~01:00, after the first round's results).

Two kinds, kept apart in ``reports/daily_ideas/px_price.md``:

- **Post-hoc follow-ups** of first-round results. They were designed after seeing the first
  round, so their in-sample numbers are optimistic by construction and need the
  pseudo-holdout before anyone relies on them:
  - ``slot_momentum_open`` (M1): the first round's diagnostics found the 09:30-10:00 slot the
    strongest single slot; score = t(open) + t(mid) - t(15:30 -> close), same t-statistics
    and grid as ``slot_momentum``.
  - ``vwap_twap_rev`` (M11): ``vwap_twap_accum`` was negative in all six cells (IC t -4 to
    -5); this is its sign flip, same grid.
- **Not built in round one** (pre-registered here, before any result):
  - ``prospect_value`` (P8, second half): minus the Tversky-Kahneman prospect value of the
    stock's last K monthly (21-session) market-adjusted log returns (Barberis, Mukherjee &
    Wang 2016; alpha 0.88, lambda 2.25, gamma 0.61, delta 0.69), recomputed every 21
    sessions and carried forward. Grid: K in {30, 40, 47} months, base 47 (was {30, 60, 120},
    base 60: with the 20-row forward fill, K above 47 reads past the 4-year look-back cap of
    decision 12).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U
from veyra.research.alphas.dx import px_intraday as PI

# --------------------------------------------------------------------------- M1 follow-up


def slot_momentum_open(p, c, length: int) -> np.ndarray:
    s = PI.slot_returns(p, c)
    late = s["late30"] + s["auct"]
    return PI._tstat(s["open"], length) + PI._tstat(s["mid"], length) - PI._tstat(late, length)


U.grid("slot_momentum_open", "M1",
       "POST-HOC: t(09:30-10:00) + t(10:00-15:30) - t(15:30->close) slot returns over L-21 "
       "sessions, skipping 21", slot_momentum_open, PI.M1_GRID, "l252", horizon="1-3m",
       param="L")  # fmt: skip

# --------------------------------------------------------------------------- M11 follow-up


def vwap_twap_rev(p, c, w: int) -> np.ndarray:
    return -PI.vwap_twap_accum(p, c, w)


U.grid("vwap_twap_rev", "M11",
       "POST-HOC: minus the mean (VWAP - TWAP) / (high - low) to 15:30 over W sessions",
       vwap_twap_rev, PI.M11_GRID, "w10", horizon="1-2w", param="W")  # fmt: skip

# --------------------------------------------------------------------------- P8 prospect value

# Capped at 47 months: with the 20-row forward fill, K above that reads past the 4-year cap
# (decision 12). Was {k30, k60, k120}, base k60.
P8B_GRID = {"k30": 30, "k40": 40, "k47": 47}
TK_ALPHA, TK_LAMBDA, TK_GAIN, TK_LOSS = 0.88, 2.25, 0.61, 0.69
EVERY = 21


def _pw(pr: np.ndarray, g: float) -> np.ndarray:
    return pr**g / (pr**g + (1 - pr) ** g) ** (1 / g)


def tk_value(x: np.ndarray) -> float:
    """Prospect-theory value of equally likely outcomes x (1-D, finite)."""
    x = np.sort(x)
    n = len(x)
    m = int((x < 0).sum())
    k = np.arange(n)
    pi = np.empty(n)
    lo = k < m
    pi[lo] = _pw((k[lo] + 1) / n, TK_LOSS) - _pw(k[lo] / n, TK_LOSS)
    r = n - k[~lo]
    pi[~lo] = _pw(r / n, TK_GAIN) - _pw((r - 1) / n, TK_GAIN)
    v = np.where(x >= 0, np.abs(x) ** TK_ALPHA, -TK_LAMBDA * np.abs(x) ** TK_ALPHA)
    return float((pi * v).sum())


def prospect_value(p, c, months: int) -> np.ndarray:
    lr = c.lr
    mlr = np.log1p(c.mkt)
    r21 = ops.ts_sum(lr, 21, 17) - ops.ts_sum(mlr[:, None], 21, 17)
    out = np.full((p.T, p.N), np.nan)
    start = max(c.start_row - EVERY, 21 * months // 2)
    for t in range(start, p.T, EVERY):
        idx = t - 21 * np.arange(months)
        idx = idx[idx >= 0]
        X = r21[idx]  # (K, N)
        ok = np.isfinite(X)
        cnt = ok.sum(axis=0)
        live = p.member[t : t + EVERY].any(axis=0)
        for j in np.flatnonzero((cnt >= months // 2) & live):
            out[t, j] = -tk_value(X[ok[:, j], j])
    return ops.ffill(out, EVERY - 1)


U.grid("prospect_value", "P8",
       "Minus the prospect-theory value of the last K monthly market-adjusted returns (K at "
       "most 47 months, the 4-year cap; the base dx_prospect_value is K = 47, was 60)",
       prospect_value, P8B_GRID, "k47", horizon="1-12m", param="K months")  # fmt: skip

# --------------------------------------------------------------------------- conditioners
# Section 4 of the catalogue, pre-registered here before any result. The evaluator scales
# every session's book to gross 1, so only cross-sectional gates can be tested (K4, K19);
# time-series scalings (K1, K2, K10) cannot.

K4_GRID = {"n21": 21, "n63": 63, "n126": 126}


def footprint_rev(p, c, w: int) -> np.ndarray:
    """K4: minus today's industry-relative log return times the basket footprint: today's
    intraday R^2 of the stock's 5-minute returns on its sector ETF (to 15:30) over its mean of
    the previous w sessions (clipped to [0, 5]). High footprint = flow, revert it."""
    sxy, sxx = PI._bar(p, c, "sxy"), PI._bar(p, c, "sxx")
    rv = PI._ix_bs(p, c, "rv_e")
    r2 = np.clip(PI._ratio(sxy * sxy, sxx * rv), 0, 1)
    norm = ops.delay(ops.ts_mean(r2, w, int(0.7 * w)), 1)
    g = np.clip(PI._ratio(r2, norm), 0, 5)
    return -c.rel_lr * g


U.grid("footprint_rev", "K4",
       "Conditioner K4: minus today's industry-relative return x today's intraday R^2 with "
       "the sector ETF over its W-session norm", footprint_rev, K4_GRID, "n63", horizon="1-5d",
       param="norm window")  # fmt: skip

K19_GRID = {"w32": 32, "w63": 63, "w126": 126}


def ac_gated_rev(p, c, w: int) -> np.ndarray:
    """K19: minus today's industry-relative log return times max(0, -AC1), the negative part
    of the first-order autocorrelation of the stock's industry-relative returns over the
    previous w sessions (reverse only names whose residuals have been reverting)."""
    x = c.rel_lr
    ac = ops.delay(ops.ts_corr(x, ops.delay(x, 1), w, int(0.7 * w)), 1)
    return -x * np.maximum(-ac, 0.0)


U.grid("ac_gated_rev", "K19",
       "Conditioner K19: minus today's industry-relative return x the negative part of its "
       "W-session first-order autocorrelation", ac_gated_rev, K19_GRID, "w63", horizon="1-5d",
       param="W")  # fmt: skip

# --------------------------------------------------------------------------- M3 overnight leg
# Not built in round one; pre-registered here before any result.

M3B_GRID = {"w126": 126, "w252": 252, "w504": 504}


def overnight_beta(p, c, w: int) -> np.ndarray:
    """M3, overnight leg: beta of the stock's overnight log return (previous close -> open) on
    the equal-weighted members' mean overnight return over w sessions (Hendershott, Livdan &
    Rosch 2020: beta is priced overnight). The ordinary beta is neutralised by the evaluator."""

    def mkt_on():
        prev = np.zeros_like(p.member)
        prev[1:] = p.member[:-1]
        x = np.where(prev & np.isfinite(c.lr_on), c.lr_on, np.nan)
        with np.errstate(invalid="ignore"):
            import warnings

            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                return np.nanmean(x, axis=1)

    m = c.get("px_mkt_on", mkt_on)
    return ops.ts_beta(c.lr_on, m, w, int(0.7 * w))


U.grid("overnight_beta", "M3",
       "Beta of overnight returns on the market's overnight return over W sessions",
       overnight_beta, M3B_GRID, "w252", horizon="1-3m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- K5
# Pre-registered (round two) before any result.

K5_GRID = {"w63": 63, "w126": 126, "w252": 252}


def onvar_gated_rev(p, c, w: int) -> np.ndarray:
    """K5 (cheap proxy): minus today's industry-relative log return, scaled down where the
    stock's variance arrives overnight (news-driven names): x (1 - cross-sectional rank of the
    overnight variance share over the previous w sessions, in [0, 1])."""
    from veyra.research.alphas.dx import px_vol as VO

    share = ops.delay(VO.overnight_var_share(p, c, w), 1)
    g = 0.5 - c.rank(share)  # rank in [-0.5, 0.5] -> weight in [0, 1]
    return -c.rel_lr * g


U.grid("onvar_gated_rev", "K5",
       "Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight "
       "variance share over W sessions)", onvar_gated_rev, K5_GRID, "w126", horizon="1-5d",
       param="W")  # fmt: skip
