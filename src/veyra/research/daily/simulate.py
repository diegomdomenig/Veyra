"""Trade a book on past sessions: whole shares, orders at the decision, fills later, costs and fees.

A day goes like this. The position held is worth what the day makes of it. At the decision it is valued at
the price of that moment; the book says what share of the capital each stock should have; the difference
becomes an order in whole shares, unless it is under ``LEAST`` dollars and does not close the position.
The order gets the fill price of the market (``Market.fill``) or, where there is none, nothing, and is
given up. What the fill gains or loses to the close counts on the same day. Costs count on the day of
the trade, the borrow fee on the day after, for the night it is held.

The capital stays the same: profits are not put back. A stock that is delisted leaves with the return of
``clean.delistings``; one without a bar for ``QUIET`` sessions leaves at its last price.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

from veyra.research import backtest
from veyra.research.daily.market import Market

LEAST = 200.0  # dollars
QUIET = 21  # sessions without a bar
ANN = backtest.TRADING_DAYS


@dataclass
class Order:
    """What the book wants at one decision, per stock of the panel."""

    shares: np.ndarray  # held at the decision
    weight: np.ndarray  # share of the capital, held
    wanted: np.ndarray  # the same, wanted
    change: np.ndarray  # shares to buy (sell: below 0)


@dataclass
class Result:
    """Daily series in shares of the capital; row t is session t."""

    dates: np.ndarray
    gross: np.ndarray
    cost: np.ndarray
    fee: np.ndarray
    traded: np.ndarray
    orders: np.ndarray
    names: np.ndarray
    held: np.ndarray  # gross value at the close
    weights: np.ndarray | None
    last: Order | None  # the decision of the last session

    @property
    def net(self) -> np.ndarray:
        return self.gross - self.cost - self.fee


def order(book: Callable, m: Market, t: int, shares: np.ndarray, value: np.ndarray, capital: float,
          whole: bool, least: float) -> Order:  # fmt: skip
    """The decision of row ``t``: ``shares`` held and the last known price ``value`` of each stock."""
    can = np.isfinite(m.price[t])
    px = np.where(can, m.price[t], value).astype(np.float64)
    weight = np.nan_to_num(shares * px) / capital
    wanted = np.where(can, book(t, weight, can), weight)
    with np.errstate(all="ignore"):
        new = np.where(can, wanted * capital / px, shares)
    new = np.round(new) if whole else new
    change = new - shares
    dollars = np.nan_to_num(np.abs(change) * px)
    send = (dollars >= least) | ((new == 0) & (shares != 0))
    return Order(shares, weight, wanted, np.where(send & can & (dollars > 1e-6), change, 0.0))


def simulate(book: Callable, m: Market, capital: float, *, whole: bool = True,
             least: float = LEAST, double: float = 1.0, keep: bool = False,
             fee: float | None = None) -> Result:  # fmt: skip
    """``book(t, held, can)`` traded on all rows of ``m``. ``double``: times the costs; ``fee``: this
    fee a year on every short in place of ``m.fee``; ``keep``: also the weights after each close."""
    T, N = m.close.shape
    n, last, quiet = np.zeros(N), np.full(N, np.nan), np.zeros(N, int)
    out = {k: np.zeros(T) for k in ("gross", "cost", "fee", "traded", "orders", "names", "held")}
    weights, o = np.zeros((T, N), np.float32) if keep else None, None
    due = 0.0
    for t in range(T):
        bar = np.isfinite(m.close[t])
        gain = np.nan_to_num(n * last) * m.r[t]
        n = n * m.split[t]
        quiet = np.where(bar, 0, quiet + 1)
        n[m.gone[t] | (quiet >= QUIET)] = 0
        before = last  # (the price an order is valued at where there is none today)
        last = np.where(bar, m.close[t], last)
        o = order(book, m, t, n, before, capital, whole, least)
        filled = (o.change != 0) & np.isfinite(m.fill[t])
        d = np.where(filled, o.change, 0)
        f = np.where(filled, m.fill[t], 0).astype(np.float64)
        usd = np.abs(d) * f
        gain += np.where(filled, d * (np.nan_to_num(last) - f), 0)
        cost = usd * (m.spread[t] + m.impact[t] * np.sqrt(usd)) * double
        n = n + d
        v = np.nan_to_num(n * last)
        rate = m.fee[t] if fee is None else fee
        for k, x in (("gross", gain.sum()), ("cost", cost[filled].sum()), ("fee", due),
                     ("traded", usd.sum()), ("held", np.abs(v).sum())):  # fmt: skip
            out[k][t] = x / capital
        out["orders"][t], out["names"][t] = filled.sum(), (n != 0).sum()
        due = (np.maximum(-v, 0) * rate).sum() / ANN
        if keep:
            weights[t] = v / capital
    return Result(m.dates, **out, weights=weights, last=o)


# --------------------------------------------------------------------------- what came out

PERIODS = {
    "all": (2012, 2023),
    "2012-17": (2012, 2017),
    "2018-23": (2018, 2023),
    "2020-23": (2020, 2023),
}


def sharpe(x: np.ndarray) -> float:
    return float(x.mean() / x.std() * np.sqrt(ANN)) if len(x) and x.std() > 0 else float("nan")


def summary(r: Result, periods: dict[str, tuple[int, int]] = PERIODS) -> dict:
    """Sharpe before and after costs by period, returns by year and the habits of a book."""
    year = r.dates.astype("datetime64[Y]").astype(int) + 1970
    first, last = next(iter(periods.values()))
    w = (year >= first) & (year <= last)
    net, line = r.net, np.cumsum(r.net[w])
    at_work = lambda x: float(x[w].mean())  # noqa: E731
    out = {
        "sharpe": {
            k: (sharpe(r.gross[q]), sharpe(net[q]))
            for k, (a, z) in periods.items()
            if (q := (year >= a) & (year <= z)).any()
        },
        "gross": at_work(r.gross) * ANN,
        "net": at_work(net) * ANN,
        "cost": at_work(r.cost) * ANN,
        "fee": at_work(r.fee) * ANN,
        "vol": float(net[w].std() * np.sqrt(ANN)),
        "turnover": at_work(r.traded),
        "orders": at_work(r.orders),
        "names": at_work(r.names),
        "held": at_work(r.held),
        "worst fall": float((np.maximum.accumulate(line) - line).max())
        if w.any()
        else float("nan"),
        "years": {
            int(y): (float(r.gross[q].sum()), float(net[q].sum()))
            for y in np.unique(year[w])
            if (q := year == y).any()
        },
    }
    return out
