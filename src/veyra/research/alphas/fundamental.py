"""Family D: fundamentals and accounting (docs/research_ideas.md section D).

Inputs come from ``ctx.fund`` (``veyra.research.fund``): each value is the latest one whose
10-K or 10-Q was filed before the session, taken as first reported; earnings, revenue and
their surprises from the 8-K earnings release (item 2.02) where there is one. Flows are
trailing twelve months. "A year earlier" is the value known 252 sessions earlier, which is the
same fiscal period a year back for a company that files on time.

Coverage starts as XBRL does (2009-2011), so these alphas have little history before 2012.
Missing inputs give NaN scores: the evaluator ranks only the names that have a score.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha
from veyra.research.panel import share_splits

YEAR = 252
EVENT_WINDOW = 63  # sessions an earnings surprise is traded after its 10-Q or 10-K


def _div(num: np.ndarray, den: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, num / den, np.nan)


def _log_ratio(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where((a > 0) & (b > 0), np.log(a / b), np.nan)


def _rank_mean(xs: list[np.ndarray], mask: np.ndarray, min_count: int = 2) -> np.ndarray:
    """Mean of cross-sectional ranks of the inputs a name has (at least ``min_count``)."""
    r = np.stack([ops.cs_rank(x, mask) for x in xs])
    n = np.isfinite(r).sum(axis=0)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.where(n >= min_count, np.nanmean(r, axis=0), np.nan)


def _age(x: np.ndarray) -> np.ndarray:
    """Sessions since x last changed to a new finite value (NaN before any)."""
    prev = ops.delay(x, 1)
    new = np.isfinite(x) & ~(np.isfinite(prev) & (x == prev))
    idx = np.where(new, np.arange(x.shape[0])[:, None], -1)
    last = np.maximum.accumulate(idx, axis=0)
    age = np.arange(x.shape[0])[:, None] - last
    return np.where((last >= 0) & np.isfinite(x), age, np.nan).astype(np.float64)


def _ev(c) -> np.ndarray:
    """Enterprise value: market cap plus long-term debt minus cash (missing debt or cash 0)."""
    return c.fund("mcap") + np.nan_to_num(c.fund("lt_debt")) - np.nan_to_num(c.fund("cash"))


@alpha(
    "value_composite", "D", "D1",
    "Rank-average of book/price, TTM earnings/price, TTM operating cash flow/price, TTM "
    "sales/price and TTM operating income/EV (at least two of them)",
    horizon="6-12m",
)  # fmt: skip
def value_composite(p, c):
    mc = c.fund("mcap")
    xs = [
        _div(c.fund("equity"), mc),
        _div(c.fund("net_income_ttm"), mc),
        _div(c.fund("cfo_ttm"), mc),
        _div(c.fund("revenue_ttm"), mc),
        _div(c.fund("op_income_ttm"), _ev(c)),
    ]
    return _rank_mean(xs, c.univ)


@alpha(
    "ebit_ev", "D", "D1",
    "TTM operating income over enterprise value (market cap + long-term debt - cash)",
    horizon="6-12m",
)  # fmt: skip
def ebit_ev(p, c):
    return _div(c.fund("op_income_ttm"), _ev(c))


@alpha(
    "gross_prof", "D", "D3",
    "Gross profitability: TTM revenue minus cost of revenue over assets a year earlier",
    horizon="6-12m",
)  # fmt: skip
def gross_prof(p, c):
    return _div(c.fund("gross_profit_ttm"), ops.delay(c.fund("assets"), YEAR))


@alpha(
    "cash_prof", "D", "D4",
    "Cash-based operating profitability: TTM operating cash flow plus R&D over assets a "
    "year earlier",
    horizon="6-12m",
)  # fmt: skip
def cash_prof(p, c):
    cfo = c.fund("cfo_ttm") + np.nan_to_num(c.fund("rnd_ttm"))
    return _div(cfo, ops.delay(c.fund("assets"), YEAR))


@alpha(
    "accruals", "D", "D6",
    "Low accruals: minus (TTM net income - TTM operating cash flow) over mean assets",
    horizon="6-12m",
)  # fmt: skip
def accruals(p, c):
    a = c.fund("assets")
    return -_div(c.fund("net_income_ttm") - c.fund("cfo_ttm"), 0.5 * (a + ops.delay(a, YEAR)))


@alpha(
    "asset_growth", "D", "D7",
    "Low investment: minus the log growth of total assets over a year",
    horizon="12m",
)  # fmt: skip
def asset_growth(p, c):
    a = c.fund("assets")
    return -_log_ratio(a, ops.delay(a, YEAR))


@alpha(
    "net_issuance", "D", "D8",
    "Net share issuance: minus the log change in shares outstanding over a year (market "
    "cap growth not explained by the price change and splits)",
    horizon="6-12m",
)  # fmt: skip
def net_issuance(p, c):
    mc, close = c.fund("mcap"), p.close.astype(np.float64)
    # the splits a share count follows: the price fall of a spin-off is in the cap as in the price
    logsplit = np.cumsum(np.log(share_splits(p)), axis=0)
    dshares = (
        _log_ratio(mc, ops.delay(mc, YEAR))
        - _log_ratio(close, ops.delay(close, YEAR))
        - (logsplit - ops.delay(logsplit, YEAR))
    )
    return -dshares


def _event(c, item: str) -> np.ndarray:
    x = c.fund(item)
    return np.where(_age(x) < EVENT_WINDOW, x, np.nan)


@alpha(
    "sue", "D", "D12",
    "Standardised unexpected EPS (seasonal random walk over 8 quarters), for "
    f"{EVENT_WINDOW} sessions after the 10-Q/10-K that reported it",
    horizon="1-3m",
)  # fmt: skip
def sue(p, c):
    return _event(c, "eps_sue")


@alpha(
    "sue_rev", "D", "D12",
    "Standardised unexpected revenue (seasonal random walk over 8 quarters), for "
    f"{EVENT_WINDOW} sessions after the filing",
    horizon="1-3m",
)  # fmt: skip
def sue_rev(p, c):
    return _event(c, "revenue_sue")


@alpha(
    "roe", "D", "D13",
    "Return on equity: TTM net income over book equity (positive equity only)",
    horizon="3-12m",
)  # fmt: skip
def roe(p, c):
    return _div(c.fund("net_income_ttm"), c.fund("equity"))


@alpha(
    "droa", "D", "D18",
    "Fundamental momentum: change of TTM return on assets from a year earlier",
    horizon="3-6m",
)  # fmt: skip
def droa(p, c):
    roa = _div(c.fund("net_income_ttm"), c.fund("assets"))
    return roa - ops.delay(roa, YEAR)


@alpha(
    "ea_return", "D", "D12",
    "Earnings announcement return: market-relative return of the announcement session and "
    f"the next (8-K item 2.02), held for {EVENT_WINDOW} sessions after",
    horizon="1-3m",
)  # fmt: skip
def ea_return(p, c):
    age = _age(c.fund("earnings_ann"))  # 0 on the first session the announcement is known
    ex = p.ret - c.mkt[:, None]
    car = np.where(age == 1, ex + ops.delay(ex, 1), np.nan)
    # hold the return of this announcement (row t - age + 1), not the last finite one: a
    # missing bar on that row must not bring back the previous quarter's return
    ok = (age >= 1) & (age < EVENT_WINDOW)
    row = np.arange(age.shape[0])[:, None] - np.where(ok, age, 1).astype(np.int64) + 1
    return np.where(ok, np.take_along_axis(car, row, axis=0), np.nan)
