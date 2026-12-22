"""F164: the yearly Nasdaq-100 changes, predicted from market value among our Nasdaq-listed members
outside finance (no foreign listings, so ranks are only near the index's own). The trade is at the
close of December's third Friday; the entry is 10 sessions before, in the first days of December."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.intraday import trades as TR
from veyra.research.intraday import calendar as CAL
from veyra.research.intraday import r3_ref as R

from . import Spec, Variant, partial
from . import _calx as X


@lru_cache(maxsize=32)
def ranks(year: int) -> pl.DataFrame:
    """Market-value rank (1: largest) of the eligible names at the end of November."""
    s = X.sessions()
    i = int(np.searchsorted(s, np.datetime64(f"{year}-12-01")))
    day, before = s[i].astype(object), s[i - 1].astype(object)
    q = (
        TR.scan([year]).filter((pl.col("session_date") == before)
                               & (pl.col("listing_exchange") == CAL.NASDAQ))
        .select("security_id").unique().collect()
    )  # fmt: skip
    x = (
        pl.scan_parquet(R.days_path(year))
        .filter((pl.col("date") == day) & pl.col("member") & ~pl.col("sic2").is_between(60, 69))
        .select("security_id", "mcap", "adv").drop_nulls().collect()
    )  # fmt: skip
    x = x.join(q, on="security_id", how="semi").sort("mcap", "adv", descending=True)
    x = x.unique("mcap", keep="first", maintain_order=True).with_row_index("rank", 1)
    return x.select("security_id", pl.col("rank").cast(pl.Int64))


def predicted(D, ahead=10, side=1, t=None, only=0, add=75, drop=125):
    """Names ranked ``add`` or better that were outside 100 a year before long; names past ``drop`` that
    were inside short."""
    f = X.flagged("quad")
    i = X.where(D)
    e = [
        k
        for k in f
        if X.sessions()[k].astype(object).year == D.year
        and X.sessions()[k].astype(object).month == 12
    ]
    days = i + ahead == e[0]
    if not days.any():
        return X.place(D, np.zeros((D.D, D.N)), t)
    x = ranks(D.year).join(ranks(D.year - 1), on="security_id", how="left", suffix="_old")
    old = pl.col("rank_old").fill_null(9999)
    x = x.with_columns(
        side=pl.when((pl.col("rank") <= add) & (old > 100)).then(1)
        .when((pl.col("rank") > drop) & (old <= 100)).then(-1).otherwise(0)
    ).filter(pl.col("side") != 0)  # fmt: skip
    if only:
        x = x.filter(pl.col("side") == only)
    pos = X.ids(D)
    x = x.filter(pl.col("security_id").is_in(list(pos)))
    y = np.zeros((D.D, D.N))
    y[np.ix_(days, [pos[k] for k in x["security_id"]])] = side * x["side"].to_numpy()
    return X.place(D, y, t)


def moc(n):
    return Spec(entry="moc", exit="close", days=n, early=True, hedge="QQQ")


NOTE = "predicted, no list of changes to check against"
VARIANTS = [
    Variant("FL48", "main: 10 sessions to the change", predicted, moc(10), NOTE),
    Variant("FL48", "additions", partial(predicted, only=1), moc(10), NOTE),
    Variant("FL48", "deletions", partial(predicted, only=-1), moc(10), NOTE),
    Variant("FL48", "after the announcement, 5 sessions", partial(predicted, ahead=4, t=-5), Spec(entry="moo", exit="close", days=4, hedge="QQQ"), NOTE),
    Variant("FL48", "every crossing of rank 100", partial(predicted, add=100, drop=100), moc(10), NOTE),
    Variant("FL48", "the day, 14:00 to close", partial(predicted, ahead=0, t=270), Spec(hedge="QQQ"), NOTE),
    Variant("FL48", "reversal from that close, 5 sessions", partial(predicted, ahead=0, side=-1), moc(5), NOTE),
]  # fmt: skip
