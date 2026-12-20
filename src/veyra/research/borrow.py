"""A rough short-side model for strategy books (owner, 2026-12-19: an estimate, not the focus).

- **Threshold list.** A name on a Reg SHO threshold list (``veyra.finra.threshold``) known at
  the decision of session t may not be shorted anew or shorted more that session: its weight
  is floored at min(its drifted previous weight, 0) (``no_new_shorts``; the optimiser applies
  the same floor inside its solve, ``combine.Inputs.no_short``). The list dated D is
  generated after the close of D and ``known`` from the next session, which is when it binds.
- **Borrow fee**, a year on the short value: ``GC_RATE`` normally, ``HTB_RATE`` for a name
  whose latest FINRA short interest known at t is at least ``HTB_SIR`` of the shares
  outstanding or ``HTB_DTC`` days of its average daily volume. Short interest is dated by
  publication (``known``: the session after FINRA publishes, about eight sessions after the
  settlement date), never by settlement (``alphas.dx.fl_short.short_interest``). FINRA's
  free short interest for exchange-listed stocks starts with settlement 2017-12-29, so before
  2018 every name pays ``GC_RATE``.
- **Charged** like ``backtest.run``'s flat borrow (``charge``): on the short book held from
  the close of t to the close of t+1, in the return of t+1, at the rate known at t.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.research import backtest, ops, ph
from veyra.research.alphas import Ctx
from veyra.research.panel import Panel

GC_RATE = 0.005  # a year: general collateral plus a margin (backtest.BORROW_BPS)
HTB_RATE = 0.04  # a year: names with crowded shorts
HTB_SIR = 0.15  # short interest over shares outstanding
HTB_DTC = 10.0  # short interest over average daily volume, in days
ADV_WINDOW = 21


def on_sessions(df: pl.DataFrame, dates: np.ndarray, ids: list[str], col: str) -> np.ndarray:
    """(T, N) bool: True at the first session on or after each row's ``col`` date, in its
    ``security_id``'s column. Rows after the last session or of other securities are
    dropped."""
    out = np.zeros((len(dates), len(ids)), dtype=bool)
    pos = {s: j for j, s in enumerate(ids)}
    df = df.filter(pl.col("security_id").is_in(list(pos)))
    if df.is_empty():
        return out
    d = df[col].cast(pl.Date).to_numpy().astype("datetime64[D]")
    r = np.searchsorted(dates.astype("datetime64[D]"), d, side="left")
    c = np.array([pos[s] for s in df["security_id"].to_list()], dtype=np.int64)
    ok = r < len(dates)
    out[r[ok], c[ok]] = True
    return out


def listed(p: Panel) -> np.ndarray:
    """(T, N) bool: on a Reg SHO threshold list (any market) known at session t."""
    from veyra.finra import threshold

    last = p.dates[-1].astype("datetime64[D]").item()
    df = (pl.scan_parquet(threshold.CLEAN).select("security_id", "known")
          .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
          .collect())  # fmt: skip
    return on_sessions(ph.guard(df, "threshold list"), p.dates, p.ids, "known")


def rate_from(si: np.ndarray, shares: np.ndarray, adv: np.ndarray) -> np.ndarray:
    """(T, N) borrow rate a year from short interest (shares), shares outstanding and average
    daily share volume, all as known at t; ``GC_RATE`` where any is unknown."""
    with np.errstate(invalid="ignore", divide="ignore"):
        htb = (si / shares >= HTB_SIR) | (si / adv >= HTB_DTC)
    return np.where(htb, HTB_RATE, GC_RATE).astype(np.float32)


def rates(p: Panel, ctx: Ctx) -> np.ndarray:
    """(T, N) borrow rate a year known at session t (see the module docstring). Shares
    outstanding: point-in-time market cap over the close, and volume: the ``ADV_WINDOW``
    mean, both through t-1."""
    from veyra.research.alphas.dx.fl_short import short_interest

    close = np.asarray(p.close, dtype=np.float64)
    vol = p.volume if p.volume is not None else p.dv / p.close
    with np.errstate(invalid="ignore", divide="ignore"):
        shares = ops.delay(np.where(close > 0, ctx.fund("mcap") / close, np.nan), 1)
    adv = ops.delay(ops.ts_mean(np.asarray(vol, dtype=np.float64), ADV_WINDOW, ADV_WINDOW // 2), 1)
    return rate_from(short_interest(p, ctx), shares, adv)


def no_new_shorts(W: np.ndarray, ret: np.ndarray, restricted: np.ndarray) -> np.ndarray:
    """Target weights ``W`` (rows traded at each close; NaN as 0) with every restricted
    name's weight floored at min(its drifted previous weight, 0): a short is held or cut,
    never opened or added to. ``ret`` and ``restricted`` are on W's rows."""
    out = np.nan_to_num(W)
    for t in np.nonzero(restricted.any(axis=1))[0]:
        m = restricted[t]
        prev = out[t - 1, m] * (1.0 + np.nan_to_num(ret[t, m])) if t else np.zeros(m.sum())
        out[t, m] = np.maximum(out[t, m], np.minimum(prev, 0.0))
    return out


def charge(W: np.ndarray, rate: np.ndarray) -> np.ndarray:
    """(T,) borrow fee in each session's return: the short book held at the previous close
    times its names' rates a year, per session (``backtest.TRADING_DAYS``)."""
    short = np.clip(-np.nan_to_num(W), 0, None)
    at_close = (short * np.nan_to_num(rate, nan=GC_RATE)).sum(axis=1, dtype=np.float64)
    out = np.zeros(W.shape[0])
    out[1:] = at_close[:-1] / backtest.TRADING_DAYS
    return out
