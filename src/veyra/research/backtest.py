"""Vectorized daily backtest of target weights.

``weights[t]`` are the target portfolio weights (fractions of capital, longs positive) a
strategy decides at the close of session t using data up to and including row t. With
``lag=0`` they are traded at that same close (the project default, which assumes market-on-
close orders computed just before the close); ``lag=1`` trades them at the next close.

Accounting, for each session t:
- ``held[t] = weights[t - lag]``: the book after trading at close t;
- gross P&L over session t+1: ``sum(held[t] * ret[t+1])`` (a missing bar earns 0);
- turnover at close t: ``sum(|held[t] - held[t-1] * (1 + ret[t])|)``, i.e. trades against the
  drifted book; cost = ``cost_bps`` per unit traded, per side, or, with ``spread`` and
  ``impact`` (see ``costs``), ``q * (spread + impact * sqrt(q * aum))`` per name traded q;
- borrow: ``borrow_bps`` a year on the short book, charged per session held.
Net return of session t+1 = P&L - cost at close t - borrow for holding from t to t+1.

Precision (decision 12): weights and returns may be float32 (the panel's default); every
per-session sum (P&L, turnover, cost, exposure) is accumulated in float64, and the daily
series are float64.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

TRADING_DAYS = 252
COST_BPS = 5.0
BORROW_BPS = 50.0  # a year on the short book (general collateral plus a margin)


@dataclass
class Result:
    dates: np.ndarray  # (T,) session whose close ends the return
    net: np.ndarray  # (T,) net return
    gross: np.ndarray  # (T,) return before costs and borrow
    cost: np.ndarray  # (T,) trading cost charged in the return
    borrow: np.ndarray  # (T,) borrow fee charged in the return
    turnover: np.ndarray  # (T,) traded at the previous close, fraction of capital
    long: np.ndarray  # (T,) long exposure held over the session
    short: np.ndarray  # (T,) short exposure (positive number)
    n_long: np.ndarray  # (T,) names held long
    n_short: np.ndarray  # (T,) names held short
    suspect_pnl: np.ndarray  # (T,) part of ``gross`` earned on ``ret_suspect`` bars
    meta: dict = field(default_factory=dict)

    def window(self, start, end=None) -> Result:
        lo = np.searchsorted(self.dates, np.datetime64(start, "D"))
        hi = (
            len(self.dates)
            if end is None
            else np.searchsorted(self.dates, np.datetime64(end, "D"), side="right")
        )
        s = slice(lo, hi)
        return Result(
            self.dates[s], self.net[s], self.gross[s], self.cost[s], self.borrow[s],
            self.turnover[s], self.long[s], self.short[s], self.n_long[s], self.n_short[s],
            self.suspect_pnl[s], dict(self.meta),
        )  # fmt: skip


@dataclass
class Returns:
    """Returns prepared once for many backtests on the same rows (``prepare_returns``)."""

    r: np.ndarray  # (T, N) return, 0 where missing, C order
    gr: np.ndarray  # (T, N) 1 + r


def prepare_returns(ret: np.ndarray) -> Returns:
    """In C order whatever ``ret``'s (the panel is stored column by column, and ``run`` works
    row by row: reading its rows across that layout took most of a run's time)."""
    r = np.ascontiguousarray(np.nan_to_num(ret))
    return Returns(r, 1.0 + r)


def _run_reference(
    weights: np.ndarray,
    ret: np.ndarray,
    dates: np.ndarray,
    cost_bps: float,
    borrow_bps: float,
    lag: int,
    suspect: np.ndarray | None,
    spread: np.ndarray | None,
    impact: np.ndarray | None,
    aum: float,
) -> Result:
    """``run`` written plainly, for weights that are not C-ordered: their temporaries take
    their memory order, which sets the order of the row sums (so the last bits of the
    result); ``run`` reproduces it exactly for C-ordered weights only."""
    if weights.shape != ret.shape:
        raise ValueError(f"weights {weights.shape} and returns {ret.shape} differ")
    T = weights.shape[0]
    w = np.nan_to_num(weights)
    held = np.zeros_like(w)
    if lag:
        held[lag:] = w[:-lag]
    else:
        held[:] = w
    r = np.nan_to_num(ret)

    # P&L over session t (row t) comes from the book held at close t-1.
    prev = np.zeros_like(held)
    prev[1:] = held[:-1]
    pnl = (prev * r).sum(axis=1)
    sus = (prev * r * suspect).sum(axis=1) if suspect is not None else np.zeros(T)

    drifted = prev * (1.0 + r)  # yesterday's book at today's close, before trading
    q = np.abs(held - drifted)  # trades at close t, per name
    traded = q.sum(axis=1)
    if spread is not None:
        unit = spread + (0.0 if impact is None else impact * np.sqrt(q * aum))
        cost_at_close = (q * np.nan_to_num(unit)).sum(axis=1)
    else:
        cost_at_close = traded * cost_bps / 1e4
    short_at_close = np.clip(-held, 0, None).sum(axis=1)
    borrow_at_close = short_at_close * borrow_bps / 1e4 / TRADING_DAYS

    # Charge both in the return of the session that follows the close.
    cost = np.zeros(T)
    borrow = np.zeros(T)
    turnover = np.zeros(T)
    cost[1:] = cost_at_close[:-1]
    borrow[1:] = borrow_at_close[:-1]
    turnover[1:] = traded[:-1]
    net = pnl - cost - borrow
    return Result(
        dates=dates,
        net=net,
        gross=pnl,
        cost=cost,
        borrow=borrow,
        turnover=turnover,
        long=np.clip(prev, 0, None).sum(axis=1),
        short=np.clip(-prev, 0, None).sum(axis=1),
        n_long=(prev > 0).sum(axis=1),
        n_short=(prev < 0).sum(axis=1),
        suspect_pnl=sus,
        meta={
            "cost_bps": "model" if spread is not None else cost_bps,
            "borrow_bps": borrow_bps,
            "lag": lag,
            **({"aum": aum} if spread is not None else {}),
        },
    )


BLOCK = 32  # rows per block in ``run`` (cache-sized; the result does not depend on it)


def _held_rows(w: np.ndarray, lo: int, hi: int) -> np.ndarray:
    """Rows lo..hi-1 of the book ``w``, 0 where missing; nothing is held before row 0 (rows
    below it are 0). Rows without a missing value come back as a view: do not write to it."""
    v = w[max(lo, 0) : max(hi, 0)]
    if not np.isfinite(v).all():
        v = np.nan_to_num(v)
    if lo >= 0:
        return v
    return np.concatenate([np.zeros((min(-lo, hi - lo), w.shape[1]), dtype=w.dtype), v])


def run(
    weights: np.ndarray,
    ret: np.ndarray,
    dates: np.ndarray,
    *,
    cost_bps: float = COST_BPS,
    borrow_bps: float = BORROW_BPS,
    lag: int = 0,
    suspect: np.ndarray | None = None,
    spread: np.ndarray | None = None,
    impact: np.ndarray | None = None,
    aum: float = 100e6,
    returns: Returns | None = None,
) -> Result:
    """Run the accounting above. ``weights`` and ``ret`` are (T, N) on the same rows.
    ``returns`` (``prepare_returns(ret)``) lets many runs on the same rows share the prepared
    returns. Computed in blocks of rows, so its temporaries are small; every per-session sum
    is over one row, so the blocks change nothing."""
    if weights.shape != ret.shape:
        raise ValueError(f"weights {weights.shape} and returns {ret.shape} differ")
    if not weights.flags.c_contiguous:
        return _run_reference(weights, ret, dates, cost_bps, borrow_bps, lag, suspect, spread,
                              impact, aum)  # fmt: skip
    T, N = weights.shape
    if returns is None:
        returns = prepare_returns(ret)
    r, gr = returns.r, returns.gr
    # scratch in the type the products come out in: float32 for float32 weights and returns
    dt = np.result_type(weights.dtype, r.dtype)
    b1, b2 = np.empty((BLOCK, N), dtype=dt), np.empty((BLOCK, N), dtype=dt)
    f8 = np.float64  # every per-session sum in double precision
    pnl, sus, traded, cost_at_close = np.zeros(T), np.zeros(T), np.empty(T), np.empty(T)
    short_at_close, long_at_close = np.empty(T), np.empty(T)
    nl, ns = np.empty(T, dtype=np.intp), np.empty(T, dtype=np.intp)
    for lo in range(0, T, BLOCK):
        hi = min(lo + BLOCK, T)
        sl, x, y = slice(lo, hi), b1[: hi - lo], b2[: hi - lo]
        held = _held_rows(weights, lo - lag, hi - lag)
        # P&L over session t (row t) comes from the book held at close t-1 (none before row 0)
        prev = _held_rows(weights, lo - lag - 1, hi - lag - 1)
        np.multiply(prev, r[sl], out=x)
        pnl[sl] = x.sum(axis=1, dtype=f8)
        if suspect is not None:
            np.multiply(x, suspect[sl], out=y)
            sus[sl] = y.sum(axis=1, dtype=f8)

        # yesterday's book at today's close, before trading, then the trades at close t
        np.multiply(prev, gr[sl], out=y)
        np.subtract(held, y, out=y)
        q = np.abs(y, out=y)
        traded[sl] = q.sum(axis=1, dtype=f8)
        if spread is not None:
            if impact is None:
                np.add(spread[sl], 0.0, out=x)
            else:
                np.multiply(q, aum, out=x)
                np.sqrt(x, out=x)
                np.multiply(impact[sl], x, out=x)
                np.add(spread[sl], x, out=x)
            np.nan_to_num(x, copy=False)
            cost_at_close[sl] = np.multiply(q, x, out=x).sum(axis=1, dtype=f8)
        np.maximum(np.negative(held, out=x), 0, out=x)
        short_at_close[sl] = x.sum(axis=1, dtype=f8)
        long_at_close[sl] = np.maximum(held, 0, out=x).sum(axis=1, dtype=f8)
        nl[sl] = np.count_nonzero(held > 0, axis=1)
        ns[sl] = np.count_nonzero(held < 0, axis=1)
    if spread is None:
        cost_at_close = traded * cost_bps / 1e4
    borrow_at_close = short_at_close * borrow_bps / 1e4 / TRADING_DAYS

    # Charge both in the return of the session that follows the close, and show the exposure
    # held over session t: the book of close t-1 (empty before row 0).
    def after(a: np.ndarray) -> np.ndarray:
        out = np.zeros_like(a)
        out[1:] = a[:-1]
        return out

    cost, borrow = after(cost_at_close), after(borrow_at_close)
    net = pnl - cost - borrow
    return Result(
        dates=dates,
        net=net,
        gross=pnl,
        cost=cost,
        borrow=borrow,
        turnover=after(traded),
        long=after(long_at_close),
        short=after(short_at_close),
        n_long=after(nl),
        n_short=after(ns),
        suspect_pnl=sus,
        meta={
            "cost_bps": "model" if spread is not None else cost_bps,
            "borrow_bps": borrow_bps,
            "lag": lag,
            **({"aum": aum} if spread is not None else {}),
        },
    )


def sharpe(r: np.ndarray) -> float:
    """Annualised Sharpe ratio of daily returns (NaN without dispersion)."""
    sd = r.std(ddof=1)
    return float(r.mean() / sd * np.sqrt(TRADING_DAYS)) if sd > 0 else float("nan")


def max_drawdown(r: np.ndarray) -> float:
    wealth = np.cumprod(1.0 + r)
    peak = np.maximum.accumulate(np.concatenate([[1.0], wealth]))[1:]
    return float((wealth / peak - 1.0).min()) if len(r) else 0.0


def stats(res: Result, market: np.ndarray | None = None) -> dict:
    """Summary statistics of a result (already cut to the period of interest)."""
    r = res.net
    n = len(r)
    ann = TRADING_DAYS
    mean, sd = r.mean() * ann, r.std(ddof=1) * np.sqrt(ann)
    out = {
        "start": str(res.dates[0]) if n else None,
        "end": str(res.dates[-1]) if n else None,
        "ann_return": float(mean),
        "ann_vol": float(sd),
        "sharpe": float(mean / sd) if sd > 0 else float("nan"),
        "cagr": float(np.prod(1 + r) ** (ann / n) - 1) if n else float("nan"),
        "max_drawdown": max_drawdown(r),
        "gross_ann_return": float(res.gross.mean() * ann),
        "cost_ann": float(res.cost.mean() * ann),
        "borrow_ann": float(res.borrow.mean() * ann),
        "turnover_daily": float(res.turnover.mean()),
        "gross_exposure": float((res.long + res.short).mean()),
        "net_exposure": float((res.long - res.short).mean()),
        "names_long": float(res.n_long.mean()),
        "names_short": float(res.n_short.mean()),
        "hit_rate": float((r > 0).mean()),
        "suspect_ann": float(res.suspect_pnl.mean() * ann),
    }
    if market is not None and n > 2:
        c = np.cov(r, market)
        out["beta"] = float(c[0, 1] / c[1, 1])
        out["corr"] = float(c[0, 1] / np.sqrt(c[0, 0] * c[1, 1]))
    return out


def yearly(res: Result) -> dict[int, float]:
    years = res.dates.astype("datetime64[Y]").astype(int) + 1970
    return {int(y): float(np.prod(1 + res.net[years == y]) - 1) for y in np.unique(years)}
