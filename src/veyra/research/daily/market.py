"""What the book trades against: prices, costs and what can be borrowed, for two ways to trade.

- ``executable``: decided at 15:30, filled at the average price of 15:50 to 16:00 (12:30 and 12:50 to
  13:00 on an early close), for the whole effective half spread of those minutes and the impact of the
  order on the dollars that trade in them. A stock that does not trade then is not filled.
- ``auction``: decided at 15:45, filled in the closing auction (at the official close where there is no
  valid print), for half of that half spread, which stands for what an auction slips, and the impact on
  the dollars of the auction. This is how the scores were found in the lab.

Costs are the lab's (``lab.trading``, ``costs``): the half spread goes by volatility and dollar volume,
measured on 144 days; the impact by the square root of the order over the mean dollars of the last 21
sessions, known the day before. ``double`` multiplies both.

Our minute data has holes: ``_price_now`` and ``market`` say what stands in for them.

**Borrowing.** ``hard``: on a Reg SHO threshold list, short interest of 15% of the shares or of 10
days of volume, or a price under $5, all as known at the decision. FINRA's short interest begins in 2018:
before, only the list and the price speak. ``fee`` a year on the value short: see ``FEES``, an estimate
of an auditor and not a measurement; nobody sells the history.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, replace

import numpy as np
import polars as pl

from veyra.qa import nyse_calendar
from veyra.research import backtest, borrow, costs, opening, ops
from veyra.research.daily import scores

WAYS = ("executable", "auction")
CONTEXT = {"executable": scores.Close1530, "auction": scores.Close1545}
LAST_MINUTES = 0.35  # half spread from 15:55 to 16:00 over that of the day (``lab.trading``)
CAPITAL = {"P0": 1e5, "P5": 1e5, "P6": 1e6}

INTEREST = 0.15  # short interest over the shares outstanding
COVER = 10.0  # short interest over mean daily volume, days
CHEAP = 5.0  # dollars
# a year, on the value short. From 2018 on, and before, when nothing is known of short interest
FEES = {"very": 0.15, "hard": 0.05, "small": 0.02, "other": 0.005}
FEES_BEFORE = {"hard": 0.08, "small": 0.03, "other": 0.0075}
KNOWN_FROM = np.datetime64("2018-01-01")


@dataclass
class Market:
    """(T, N) arrays on the rows of the book, all in dollars per share or shares of the value traded."""

    dates: np.ndarray
    ids: list[str]
    r: np.ndarray  # close to close, with dividends and delistings, 0 unknown
    split: np.ndarray  # shares of today for one of yesterday
    close: np.ndarray  # NaN without a bar
    gone: np.ndarray  # a delisting return was booked: nothing is left of the position
    price: np.ndarray  # at the decision, NaN without a trade before it
    fill: np.ndarray  # what an order gets, NaN: not filled
    spread: np.ndarray
    impact: np.ndarray
    s2: np.ndarray  # daily variance of the last 63 sessions through the day before
    hard: np.ndarray
    fee: np.ndarray


def until(m: Market, t: int) -> Market:
    """The market through row ``t``."""
    cut = {f.name: getattr(m, f.name)[: t + 1] for f in fields(m) if f.name != "ids"}
    return replace(m, **cut)


def _five_minutes(p, first: int, lo: int, hi: int) -> list[pl.LazyFrame]:
    """The trades by five minutes, a frame a year: the periods from the ``lo``-th to the ``hi``-th before
    the close (1: the last one), from 42 sessions before row ``first`` on."""
    from veyra.intraday import trade_buckets
    from veyra.lab import trading

    files = trading._files(p, trade_buckets)
    if not files:
        raise FileNotFoundError("no trades by five minutes: the executable book needs them")
    days = p.dates.astype("datetime64[D]")
    early = [d for d in days.astype(object) if nyse_calendar.is_early_close(d)]
    open_min = 9 * 60 + 30
    ends = [(m - open_min) // 5 for m in (nyse_calendar.CLOSE_MIN, nyse_calendar.EARLY_CLOSE_MIN)]
    short = pl.col("session_date").is_in(pl.Series(early, dtype=pl.Date).implode())
    last = pl.when(short).then(ends[1]).otherwise(ends[0]) - pl.col("bucket")
    since = days[max(first - 2 * 21, 0)].item()  # (the mean dollars before the first row)
    return [
        pl.scan_parquet(f)
        .filter(opening._mine(p) & (pl.col("session_date") >= since))
        .filter(last.is_between(lo, hi) & pl.col("vwap").is_not_null() & (pl.col("volume") > 0))
        for f in files
        if int(f.parent.name) >= since.year
    ]


def _last_minutes(p, first: int) -> tuple[np.ndarray, np.ndarray]:
    """Average price and dollars of the last ten minutes of each session, as (T, N) on all rows."""
    dollars = (pl.col("vwap") * pl.col("volume")).cast(pl.Float64)
    got = [
        lf.group_by("security_id", "session_date")
        .agg(dollars=dollars.sum(), shares=pl.col("volume").cast(pl.Float64).sum())
        .collect()
        for lf in _five_minutes(p, first, 1, 2)
    ]
    g = opening._grid(p, pl.concat(got), ["dollars", "shares"])
    with np.errstate(all="ignore"):
        return g["dollars"] / g["shares"], g["dollars"]


def _price_now(ctx, first: int) -> tuple[np.ndarray, np.ndarray]:
    """(T, N) the last price before the decision, and where none was found. The snapshot lacks 2% of the
    universe (mostly small stocks, for months or years): there the mean price of the last five minutes
    with a trade, of the half hour before. Some stocks lack those too; they get the close of the day
    before, which is enough to size an order."""
    p, late = ctx.p, 3 if ctx.on_time else 6  # periods from the decision to the close
    x = np.array(ctx.snap("last_1545" if ctx.on_time else "last_1530"), np.float32)
    t, i = np.nonzero(~(x[first:] > 0) & np.isfinite(p.close[first:]))
    want = pl.DataFrame(
        {"security_id": np.array(p.ids, object)[i], "session_date": p.dates[first + t]},
        schema={"security_id": pl.String, "session_date": pl.Date},
    )
    got = [
        lf.join(want.lazy(), on=["security_id", "session_date"], how="semi")
        .group_by("security_id", "session_date")
        .agg(price=pl.col("vwap").sort_by("bucket").last().cast(pl.Float64))
        .collect()
        for lf in _five_minutes(p, first, late + 1, late + 6)
    ]
    y = opening._grid(p, pl.concat(got), ["price"])["price"]
    x = np.where(x > 0, x, np.where(y > 0, y, np.nan)).astype(np.float32)
    none = ~np.isfinite(x)
    with np.errstate(all="ignore"):
        before = ops.delay(p.close, 1) / np.where(p.split > 0, p.split, 1)
    return np.where(none, before, x).astype(np.float32), none


def _auction_price(p) -> np.ndarray:
    from veyra.intraday import trades
    from veyra.lab import trading

    a, z = (d.year for d in opening._span(p))
    lf = trades.scan(range(a, z + 1)).filter(opening._mine(p))
    df = lf.select("security_id", "session_date", **trading.CLOSING).collect()
    g = opening._grid(p, df, ("price", "shares"))
    with np.errstate(all="ignore"):
        good = (g["price"] > 0) & (g["shares"] >= 100)
        good &= (g["price"] >= p.low * 0.999) & (g["price"] <= p.high * 1.001)
        return np.where(np.isfinite(p.close), np.where(good, g["price"], p.close), np.nan)


def borrowing(ctx, rows: slice) -> tuple[np.ndarray, np.ndarray]:
    """(hard to borrow, fee a year) on ``rows``, known at the decision."""
    from veyra.research.alphas.dx._fl_data import short_interest

    p = ctx.p
    at = lambda x: np.ascontiguousarray(np.asarray(x)[rows])  # noqa: E731
    with np.errstate(all="ignore"):
        cap = np.asarray(ctx._fund_of("mcap", False), np.float32)
        shares = ops.delay(np.where(p.close > 0, cap / p.close, np.nan).astype(np.float32), 1)
        volume = ops.delay(ops.ts_mean(np.asarray(p.volume, np.float32), 21, 10), 1)
        short = np.asarray(short_interest(p, ctx), np.float32)
        of_shares, cover = at(short / shares), at(short / volume)
        del short, shares, volume
        cap, price, vol = (
            at(ops.delay(cap, 1)),
            at(ops.delay(p.close, 1)),
            at(ops.delay(ctx.vol63, 1)),
        )
        listed = at(borrow.listed(p))
        hard = listed | (of_shares >= INTEREST) | (cover >= COVER) | (price < CHEAP)
        very = listed | (of_shares >= 0.25) | ((of_shares >= INTEREST) & (cap < 2e9))
        bars = np.cumsum(np.isfinite(p.close), axis=0, dtype=np.int32)
        young = at((bars < 252) & (bars[5] == 0))
        small = (cap < 3e8) | young | ((vol > 0.05) & (cap < 2e9))
        # (one array, the strongest reason last)
        fee = np.full(hard.shape, FEES["other"], np.float32)
        for which, rate in ((cap < 1e9, "small"), (hard, "hard"), (very, "very")):
            fee[which] = FEES[rate]
    old = (p.dates[rows] < KNOWN_FROM)[:, None]
    for which, rate in ((old, "other"), (old & small, "small"), (old & hard, "hard")):
        fee[np.broadcast_to(which, fee.shape)] = FEES_BEFORE[rate]
    return hard, fee


def market(ctx, first: int, way: str) -> Market:
    """The arrays of one way to trade on the rows from ``first`` on."""
    from veyra.lab import trading

    p, rows = ctx.p, slice(first, None)
    at = lambda x, dt=np.float32: np.ascontiguousarray(np.asarray(x)[rows], dtype=dt)  # noqa: E731
    day = costs.half_spread(p)
    with np.errstate(all="ignore"):
        if way == "executable":
            fill, dollars = _last_minutes(p, first)
            part = LAST_MINUTES
        elif way == "auction":
            fill, dollars = _auction_price(p), trading._closing_dollars(p)
            part = LAST_MINUTES / 2
        else:
            raise ValueError(f"unknown way {way!r}; known: {WAYS}")
        price, none = _price_now(ctx, first)
        # (no trade of the whole afternoon, but a daily bar: a hole in our data, filled at the close)
        fill = at(np.where(fill > 0, fill, np.where(none, p.close, np.nan)))
        price = at(price)
        spread = at(trading._filled(p, day)) * np.float32(part)
        impact = at(trading._filled(p, trading.impact(p, dollars)))
        del day, dollars
        s2 = at(ops.delay(ctx.vol63, 1)) ** 2
        ret = at(p.ret)
        close, split = at(p.close), at(p.split)
    hard, fee = borrowing(ctx, rows)
    m = Market(
        dates=p.dates[rows],
        ids=list(p.ids),
        r=np.ascontiguousarray(backtest.prepare_returns(ret).r, dtype=np.float32),
        split=np.where(split > 0, split, 1).astype(np.float32),
        close=close,
        gone=~np.isfinite(close) & np.isfinite(ret),
        price=price,
        fill=fill,
        spread=spread,
        impact=impact,
        s2=np.clip(np.where(np.isfinite(s2), s2, 0.02**2), 1e-5, 0.01).astype(np.float32),
        hard=hard,
        fee=fee,
    )
    if odd := {
        f.name for f in fields(m) if len(getattr(m, f.name)) != len(close) and f.name != "ids"
    }:
        raise AssertionError(f"not on the rows of the book: {odd}")
    return m
