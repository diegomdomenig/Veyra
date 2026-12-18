"""PX group, calendar seasonality at daily frequency (docs/daily_ideas/market_relations.md,
section C). Inputs are the panel's daily log total returns.

Look-back cap (decision 12): no score reads a return more than ``LOOKBACK_SESSIONS`` (1,008,
4 years) sessions before its row. The literature's 5- to 20-year seasonality windows run as
4-year versions: a window that skips the last S sessions holds at most 1,009 - S sessions
(``capped``), and the "years k ago" ideas (C3, C7) go back 4 years at most.

- C1 ``weekday_seasonality``: at the close of t, the stock's mean industry-relative return on
  the weekday of session t+1 over the past Y years, skipping the last 20 sessions
  (Keloharju, Linnainmaa & Nyberg 2016, day-of-week version). Grid: Y in {1, 2, 4} (the 4-year
  window ends 20 sessions back, so it holds 989 sessions).
- C2 ``dom_seasonality``: the same on the trading day of the month of t+1 (days 1-10 counted
  from the start of the month, the last 10 from its end, the rest pooled), over the past M
  months, skipping the last 21 sessions. Grid: M in {12, 24, 48} (48: 988 sessions).
- C3 ``seasonal_reversal``: minus the mean return over the "other months" of years 2..K: the
  252-session year that starts at the coming session k years ago, minus its first 21 sessions
  (the window ``seasonality`` uses). Keloharju, Linnainmaa & Nyberg (2021). Grid: K in
  {2, 3, 4}, at least two years (one for K = 2).

Point in time: the weekday and trading-day-of-month of the next session come from the
exchange calendar, known in advance; every return used is from row t-20 or earlier (C1, C2)
or from a year at least one year back (C3).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U
from veyra.research.panel import LOOKBACK_SESSIONS


def capped(window: int, skip: int) -> int:
    """``window`` shortened so that a window ending ``skip`` sessions back reads nothing more
    than ``LOOKBACK_SESSIONS`` sessions back (decision 12)."""
    return min(window, LOOKBACK_SESSIONS + 1 - skip)


def min_years(last_year: int) -> int:
    """Years a "years 2..K ago" mean needs: two, or one when K = 2."""
    return min(2, last_year - 1)


# --------------------------------------------------------------------------- C1

C1_GRID = {"y1": 1, "y2": 2, "y4": 4}  # years of history
C1_SKIP = 20


def weekday_seasonality(p, c, years: int) -> np.ndarray:
    w = capped(252 * years, C1_SKIP)
    wd = U.weekday(p.dates)
    wd_next = U.weekday(U.next_session_dates(p.dates))
    return U.same_category_mean(c.rel_lr, wd, wd_next, w, C1_SKIP, int(0.4 * w / 5))


U.grid("weekday_seasonality", "C1",
       "Mean industry-relative return on the coming session's weekday over the past Y years "
       "(skip 20 sessions; capped at 4 years: Y = 4, the base dx_weekday_seasonality, holds "
       "989 sessions, it held 1,008 before the cap)", weekday_seasonality, C1_GRID, "y4", horizon="1d",
       param="years")  # fmt: skip

# --------------------------------------------------------------------------- C2

C2_GRID = {"m12": 12, "m24": 24, "m48": 48}  # months of history
C2_SKIP = 21


def dom_seasonality(p, c, months: int) -> np.ndarray:
    cat = U.day_of_month_cat(p.dates)
    cat_next = np.empty_like(cat)
    cat_next[:-1] = cat[1:]
    cat_next[-1] = 0  # the session after the panel's last row (a new month in practice)
    w = capped(21 * months, C2_SKIP)
    return U.same_category_mean(c.rel_lr, cat, cat_next, w, C2_SKIP, max(6, months // 2))


U.grid("dom_seasonality", "C2",
       "Mean industry-relative return on the coming session's trading day of the month "
       "(1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions; "
       "capped at 4 years: M = 48, the base dx_dom_seasonality, holds 988 sessions)",
       dom_seasonality, C2_GRID, "m48", horizon="1d", param="months")  # fmt: skip

# --------------------------------------------------------------------------- C3

# last year back used (years 2..K); year k reads back to 252 k - 1 sessions, so K <= 4
C3_GRID = {"k2": 2, "k3": 3, "k4": 4}


def seasonal_reversal(p, c, last_year: int) -> np.ndarray:
    lr = c.lr
    y252 = ops.ts_sum(lr, 252, 200)
    m21 = ops.ts_sum(lr, 21, 17)
    acc = np.zeros(lr.shape)
    n = np.zeros(lr.shape)
    for k in range(2, last_year + 1):
        # the year starting at row t+1-252k ends at row t+252-252k; its first 21 sessions
        # end at row t+21-252k
        other = ops.delay(y252, 252 * (k - 1)) - ops.delay(m21, 252 * k - 21)
        ok = np.isfinite(other)
        acc += np.where(ok, other, 0.0)
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n >= min_years(last_year), -acc / n, np.nan)


U.grid("seasonal_reversal", "C3",
       "Minus the mean other-months return (the coming 252-session year minus its first 21 "
       "sessions) over years 2..K ago (K at most 4, the 4-year cap: the base "
       "dx_seasonal_reversal is K = 4, was 10)", seasonal_reversal, C3_GRID, "k4", horizon="1m",
       param="last year")  # fmt: skip

# --------------------------------------------------------------------------- C4 / C5 timing


def into_weekend_sign(p) -> np.ndarray:
    """(T,) +1 at the close before a Friday session, -1 at the close before a Monday session,
    0 otherwise (the trade is held for that one session)."""
    wd_next = U.weekday(U.next_session_dates(p.dates))
    return np.where(wd_next == 4, 1.0, np.where(wd_next == 0, -1.0, 0.0))


# --------------------------------------------------------------------------- C4

C4_GRID = {"y1": 378, "y3": 756, "y4": 1008}  # sessions (1.5, 3, 4 years; 6 is past the cap)


def mood_beta(p, c, w: int) -> np.ndarray:
    """Friday beta minus Monday beta on the equal-weighted market over w sessions, signed by
    the coming session (long into Fridays, short into Mondays); Hirshleifer, Jiang & Meng
    DiGiovanni (2020)."""
    wd = U.weekday(p.dates)
    mkt = c.mkt
    mp = max(20, int(0.4 * w / 5))
    bf = ops.ts_beta(c.lr, np.where(wd == 4, mkt, np.nan), w, mp)
    bm = ops.ts_beta(c.lr, np.where(wd == 0, mkt, np.nan), w, mp)
    return (bf - bm) * into_weekend_sign(p)[:, None]


U.grid("mood_beta", "C4",
       "Friday minus Monday market beta over W sessions, long into Fridays and short into "
       "Mondays (0 on other sessions)", mood_beta, C4_GRID, "y3", horizon="1d",
       param="W")  # fmt: skip

# --------------------------------------------------------------------------- C5

C5_GRID = {"w10": 10, "w21": 21, "w63": 63}


def speculative_score(p, c, w: int) -> np.ndarray:
    """Mean cross-sectional rank of idiosyncratic volatility (residual of the market over w
    sessions), the mean of the 5 largest daily returns over max(w, 21) sessions and
    unprofitability (minus TTM net income over assets)."""
    lr = c.lr
    b = ops.ts_beta(lr, c.mkt, w, max(5, int(0.7 * w)))
    res = lr - b * c.mkt[:, None]
    iv = ops.ts_std(res, w, max(5, int(0.7 * w)))
    mx = ops.ts_topk_mean(lr, max(w, 21), 5)
    with np.errstate(invalid="ignore", divide="ignore"):
        unprof = -np.asarray(c.fund("net_income_ttm"), float) / np.asarray(c.fund("assets"), float)
    rk = [c.rank(x) for x in (iv, mx, unprof)]
    return np.nanmean(np.stack(rk), axis=0)


def spec_weekday_tilt(p, c, w: int) -> np.ndarray:
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        s = speculative_score(p, c, w)
    return s * into_weekend_sign(p)[:, None]


U.grid("spec_weekday_tilt", "C5",
       "Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into "
       "Fridays, short into Mondays (Birru 2018)", spec_weekday_tilt, C5_GRID, "w21",
       horizon="1d", param="W")  # fmt: skip

# --------------------------------------------------------------------------- C7

C7_GRID = {"k2": 2, "k3": 3, "k4": 4}  # as C3: K <= 4


def industry_seasonality(p, c, last_year: int) -> np.ndarray:
    """Mean return of the stock's 2-digit SIC industry (equal-weighted members) over the coming
    21-session window in years 2..K ago (at least two years; one for K = 2). An industry bet:
    evaluated market-neutral."""
    r21 = ops.ts_sum(c.ind_lr, 21, 17)
    acc = np.zeros(r21.shape)
    n = np.zeros(r21.shape)
    for k in range(2, last_year + 1):
        x = ops.delay(r21, 252 * k - 21)
        ok = np.isfinite(x)
        acc += np.where(ok, x, 0.0)
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n >= min_years(last_year), acc / n, np.nan)


U.grid("factor_seasonality", "C7",
       "Industry seasonality: the SIC2 industry's mean return over the coming 21-session "
       "window in years 2..K ago (market-neutral; K at most 4, the 4-year cap: the base "
       "dx_factor_seasonality is K = 4, was 10)", industry_seasonality, C7_GRID, "k4",
       horizon="1m", neutral="market+style", param="last year")  # fmt: skip

# --------------------------------------------------------------------------- post-hoc diagnostics
# Added AFTER the C1/C2 grids were evaluated (outside the grids and the verdicts): at the
# headline half-life (20 sessions) the smoothed weekday / day-of-month score averages over
# categories and becomes the stock's trailing mean return, a momentum-like signal. These
# subtract that mean (same window and skip), so only the category-specific part is left.

from veyra.research.alphas.base import alpha  # noqa: E402


def _demeaned(p, c, score: np.ndarray, window: int, skip: int) -> np.ndarray:
    return score - ops.delay(ops.ts_mean(c.rel_lr, window, window // 2), skip)


alpha("dx_weekday_seasonality_d_demean", "D", "C1",
      "Post-hoc diagnostic: weekday_seasonality (4 years) minus the stock's mean "
      "industry-relative return over the same window", horizon="1d")(
    lambda p, c: _demeaned(p, c, weekday_seasonality(p, c, 4), capped(252 * 4, C1_SKIP),
                           C1_SKIP))  # fmt: skip
alpha("dx_dom_seasonality_d_demean", "D", "C2",
      "Post-hoc diagnostic: dom_seasonality (48 months) minus the stock's mean "
      "industry-relative return over the same window", horizon="1d")(
    lambda p, c: _demeaned(p, c, dom_seasonality(p, c, 48), capped(21 * 48, C2_SKIP),
                           C2_SKIP))  # fmt: skip
