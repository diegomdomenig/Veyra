"""Every alpha of the intraday strategy, and those tracked beside it (``beside``), traded on its own (``python -m veyra.research.intraday.alone``), for its page on the dashboard.

In the book an alpha gives way when the capital is used up, and its size carries a weight that moves each quarter. Both blur what the
alpha itself does. Here every trade gets the size it has before that: $25,000, less in stocks that move more than 2% a day (down to
$5,000), and no more than the engine could fill. There is no cap on the capital, no weight per alpha, no half units for the two exits of EV110, and LL21
keeps the stocks that LL25 trades too.

It runs in open mode on ``data/ho_book``, like ``strategy``, prices nothing and looks at nothing new: these are the trades of
``strategy.load``, whose results per alpha on 2024-2026 were read on 2026-12-23. It writes next to the strategy's files (``ROOT``):

- ``alone_daily.parquet``: profit in dollars by session and alpha, gross and net, long and short;
- ``alone_trades.parquet``: one row a trade.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import beside, r3
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r6_holdout as H
from veyra.research.intraday import strategy as ST
from veyra.research.intraday.strategy import ROOT

NAMES = (*ST.NAMES, *beside.NAMES)
C = pl.col


def load() -> pl.DataFrame:
    x = pl.concat([ST.load().drop("i"), beside.load()], how="diagonal_relaxed")
    return x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")


def sized(x: pl.DataFrame) -> pl.DataFrame:
    """``usd`` for every trade, by its stock's volatility known the day before."""
    s = x["sigma"].fill_null(strategy="mean").to_numpy()
    want = B.UNIT * x["weight"].to_numpy() * np.clip(0.02 / s, 0.2, 1.0)
    return x.with_columns(usd=pl.Series(np.minimum(want, x["frac"].to_numpy() * B.UNIT)))


def daily(z: pl.DataFrame, m: pl.DataFrame) -> pl.DataFrame:
    """Every session from 2012 to the end of the data by alpha, zero where nothing was held. Costs on the entry's session, as in the book."""
    long = C("side") > 0
    p = m.join(z.select("i", "trade", "side", "usd"), on="i").with_columns(g=C("g") * C("usd")).group_by("date", "trade").agg(
        gross=C("g").sum(), gross_long=C("g").filter(long).sum(), gross_short=C("g").filter(~long).sum())  # fmt: skip
    cost = C("cost") * C("usd")
    q = z.group_by(C("session").alias("date"), "trade").agg(
        cost=cost.sum(), cost_long=cost.filter(long).sum(), usd=C("usd").sum(), n=pl.len(), n_long=long.sum())  # fmt: skip
    cal = r3.calendar().filter(C("date").dt.year() >= 2012).select("date")
    d = cal.join(pl.DataFrame({"trade": list(NAMES)}), how="cross")
    d = d.join(p, on=["date", "trade"], how="left").join(q, on=["date", "trade"], how="left").sort("trade", "date")
    return d.with_columns(pl.exclude("date", "trade").fill_null(0)).with_columns(net=C("gross") - C("cost"))


def build() -> None:
    H._open()
    x = load()
    own = C("trade").is_in(beside.NAMES)  # apart: a volatility that is not known takes the mean of its group, and the strategy's stays as it was
    z = pl.concat([sized(x.filter(~own)), sized(x.filter(own))]).sort("i")
    d = daily(z, B.marks(x))
    want = z.group_by("trade").agg(g=(C("gross") * C("usd")).sum(), n=pl.len())
    got = d.group_by("trade").agg(g2=C("gross").sum(), n2=C("n").sum()).join(want, on="trade")
    if got.height != len(NAMES) or not np.allclose(got["g"], got["g2"]) or not (got["n"] == got["n2"]).all():
        raise ValueError(f"the sessions don't add up to the trades: {got}")
    trades = z.select("trade", "session", "x_session", "security_id", "side", "t", "x_t", "hedge", "usd", "gross", "cost",
                      w=C("weight") * C("frac"))  # fmt: skip
    write_parquet_atomic(d, ROOT / "alone_daily.parquet")
    write_parquet_atomic(trades, ROOT / "alone_trades.parquet")
    print(f"{z.height} trades of {len(NAMES)} alphas, {d['date'].min()} to {d['date'].max()}")


if __name__ == "__main__":
    build()
