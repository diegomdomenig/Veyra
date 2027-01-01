"""Alphas that are tracked in paper beside the strategy: on the list of the dashboard, in no book and with no orders
(``python -m veyra.research.intraday.beside ex|cf|ho|seed`` prices the trades of 2012-2021, 2022-2023 or 2024-2026).

**NE65** (the owner's word of 2027-01-01). At 09:25 every broker action on a stock since the last close counts with what the same broker's
actions of that kind were followed by in 2012-2017 (``rules/f212_brokers``, main rule): up, down, or a price target moved by 10% or more.
Where the sum is over 10 bp either way the stock is traded from the opening to the closing auction. Left out are the trades that only confirm what was known:
the newest analyst item has the sign of the trade, and so had the average of the stock's analyst items of the 20 sessions before
("confirm" of ``sentiment_test.turns``). Hedged with the sector ETF in the ratio of the stock's beta to it, else with SPY, as in the looks at
2022-2023 and 2024-2026 (``docs/alpha_research/sentiment/check_2024_2026.md``). Nothing is chosen here.

``alone`` takes the trades from here. ``live_trading/veyra_live/track_calls.py`` decides the same from Massive's news every evening.

``seed`` (open mode) leaves what the evening needs of the years before ``BEGIN``: the analyst items with their price targets, and the
prices of their sessions.
"""

from __future__ import annotations

import gc
import logging
import shutil
import sys
from datetime import date, timedelta

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research import ph
from veyra.research.intraday import r3, r5_run
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import sentiment as X
from veyra.research.intraday import sentiment_test as Q

NAMES = ("NE65",)
SPECS = {"NE65": r3.Spec(entry="moo")}
ROOT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "beside"
WINDOWS = ("ex", "cf", "ho")
BEGIN = date(2026, 10, 12)  # the evening's job has read the articles from here on itself, and the prices
TARGETS = timedelta(days=800)  # a broker's target counts for 730 days
KEY = ["security_id", "session"]
C = pl.col


def unconfirmed(x: pl.DataFrame, e: pl.DataFrame) -> pl.DataFrame:
    """The trades ``x`` without those that the analyst items only confirm. ``e``: ``sentiment.signals`` of the analyst items at the open."""
    same = e.select(*KEY, side=Q.turns(e)["confirm"].cast(pl.Int8)).filter(C("side") != 0)
    return x.join(same, on=[*KEY, "side"], how="anti")


def hedged(x: pl.DataFrame, sectors: pl.DataFrame) -> pl.DataFrame:
    """Engine rows for ``x`` (security, session, side). ``sectors``: sector ETF and both betas by security and session."""
    x = x.join(sectors, on=KEY, how="left").with_columns(t=pl.lit(X.LAST_OPEN, pl.Int32))
    return Q.frame(x, C("side"))


def decisions(window: str) -> pl.DataFrame:
    from veyra.research.intraday.rules import f212_brokers

    (v,) = [v for v in f212_brokers.VARIANTS if v.name == "main: score over 10 bp, open to next close"]
    parts = []
    for y in ph.years(window):
        D = RD.load(y)
        parts.append(v.fn(D).select(*KEY, C("side").cast(pl.Int8)))
        del D
        gc.collect()
    day = r3.calendar().select("s", session="date")
    sectors = X.sectors(ph.years(window)).join(day, on="s").drop("s")
    return hedged(unconfirmed(pl.concat(parts), Q.decisions(window, "open", kinds=("rating",))), sectors)


def price(window: str) -> None:
    if (window == "ho") != config.HOLDOUT_OPEN:
        raise PermissionError("2024-2026 in open mode on its own data root, the years before without it")
    if bad := r5_run.uncommitted():
        raise PermissionError(f"commit these first: {bad}")
    r = r3.run(decisions(window), SPECS["NE65"], window, "NE65 without confirming calls", allow_cf=window != "ex")
    write_parquet_atomic(r.trades.select(B.KEEP), ROOT / f"NE65__{window}.parquet")
    print(window, r.trades.height, "trades; dropped", r.drops)


def seed() -> None:
    if not config.HOLDOUT_OPEN:
        raise PermissionError("in open mode on its own data root")
    from veyra.research.intraday.rules import _brokers, _ratings

    ny = C("ts").dt.convert_time_zone("America/New_York").dt.date()
    x = _ratings.told().filter(ny.is_between(BEGIN - TARGETS, BEGIN, closed="left"))
    px = _ratings.prices((BEGIN - TARGETS).year).filter(C("session").is_between(BEGIN - TARGETS, BEGIN, closed="left"))
    write_parquet_atomic(x, ROOT / "NE65_items.parquet")
    write_parquet_atomic(px.filter(C("security_id").is_in(x["security_id"].unique().to_list())), ROOT / "NE65_prices.parquet")
    shutil.copy2(_brokers.WEIGHTS, ROOT / "NE65_weights.parquet")
    print(x.height, "analyst items to", x["ts"].max())


def load() -> pl.DataFrame:
    """Every priced trade with ``trade``, as ``strategy.load``."""
    return pl.concat([pl.read_parquet(ROOT / f"{k.replace(' ', '_')}__{w}.parquet").with_columns(trade=pl.lit(k))
                      for k in NAMES for w in WINDOWS], how="vertical_relaxed")  # fmt: skip


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    seed() if sys.argv[1] == "seed" else price(sys.argv[1])
