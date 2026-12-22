"""F160: the Russell reconstitution: predicted movers between the 1000 and the 2000, and the closing
dislocations of its day. The movers are a proxy: rank by market value among our members (no REITs)
on the rank day, cut at 900 with a band of 750 to 1,080, against last year's rank. The time from the
rank day to the change varies (3 to 7 weeks): the main rule is a chain of one-session trades."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_ref as R

from . import Spec, Variant, partial, ratio
from . import _calx as X
from .f11_loc import loc

BREAK, BAND = 900, (750, 1080)


@lru_cache(maxsize=1)
def dates() -> pl.DataFrame:
    """Session numbers per year: ``r`` (rank day), ``p`` (preliminary lists), ``e`` (effective)."""
    e = pl.read_parquet(X.SEC / "events_russell.parquet").filter(
        pl.col("effective").dt.year().is_between(2011, 2023), pl.col("recon").str.ends_with("06"))  # fmt: skip
    s = X.sessions()
    n = {c: np.searchsorted(s, e[v].to_numpy().astype(s.dtype), side="right") - 1
         for c, v in (("r", "rank_day"), ("p", "preliminary"), ("e", "effective"))}  # fmt: skip
    return pl.DataFrame({"year": e["effective"].dt.year(), **n})


@lru_cache(maxsize=1)
def movers() -> pl.DataFrame:
    """Per year: security, ``side`` (+1 from the 1000 to the 2000: index funds buy), ``far`` (well past
    the band), ``need`` (market value over dollar volume)."""
    out, prev = [], None
    for y, r in dates().select("year", "r").iter_rows():
        x = (
            pl.scan_parquet(R.days_path(y))
            .filter((pl.col("date") == pl.lit(X.sessions()[r + 1].astype(object))) & pl.col("member"))
            .select("security_id", "mcap", "adv").drop_nulls().collect()
            .sort("mcap", "adv", descending=True).unique("mcap", keep="first", maintain_order=True)
            .with_row_index("rank", 1)
        )  # fmt: skip
        if prev is None:
            x = x.with_columns(big=pl.col("rank") <= BREAK)
        else:
            x = x.join(prev, on="security_id", how="left")
            x = x.with_columns(
                big=pl.when("was").then(pl.col("rank") <= BAND[1])
                .when(~pl.col("was")).then(pl.col("rank") <= BAND[0])
                .otherwise(pl.col("rank") <= BREAK))  # fmt: skip
            m = x.filter(pl.col("was").is_not_null() & (pl.col("was") != pl.col("big")))
            out.append(m.select(
                "security_id", year=pl.lit(y), side=pl.when("was").then(1).otherwise(-1),
                far=(pl.col("rank") > 1200) | (pl.col("rank") < 650), need=pl.col("mcap") / pl.col("adv")))  # fmt: skip
        prev = x.select("security_id", was="big")
    return pl.concat(out)


def migrants(D, start="r", stop=0, on=None, back=None, side=1, t=None, far=False, only=0):
    """Movers long (down) and short (up), each session from the one after ``start`` to ``stop``
    sessions before the change; or only on it (``on``) or ``back`` sessions before it. Weighted by
    market value over dollar volume."""
    row = dates().filter(pl.col("year") == D.year)
    m, pos = movers().filter(pl.col("year") == D.year), X.ids(D)
    m = m.filter(pl.col("security_id").is_in(list(pos)))
    if far:
        m = m.filter("far")
    if only:
        m = m.filter(pl.col("side") == only)
    i, a, e = X.where(D), row[start][0], row["e"][0]
    days = i == e if on else i == e - back if back else (i > a) & (i < e - stop)
    x, w = np.zeros((D.D, D.N)), np.ones((D.D, D.N))
    j = [pos[s] for s in m["security_id"]]
    x[np.ix_(days, j)] = side * m["side"].to_numpy()
    w[:, j] = np.clip(m["need"] / max(m["need"].median() or 1.0, 1e-9), 0.25, 4)
    return X.place(D, x, t, weight=w)


def that_day(D, x):
    r = D.dates[D.cal["russell"].to_numpy()].astype(object)
    return x.filter(pl.col("session").is_in(list(r)))


def dislocated(D, top=2000, edge=False):
    """Limit-on-close orders 3 volatilities away on the day of the change."""
    x = that_day(D, loc(D, k=3.0, top=top))
    if edge:
        c, pos = X.caprank(D), X.ids(D)
        d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
        r = c[d, [pos[s] for s in x["security_id"]]]
        x = x.filter(pl.Series((r > 700) & (r < 1200)))
    return x


def last_minute(D):
    """At 15:59 against the move since 15:50, over 3 of its normal ones."""
    out = []
    for d in np.flatnonzero(D.cal["russell"].to_numpy()):
        p = np.asarray(D.m.px[d], np.float64)
        r = ratio(p[:, 388], D.price(380)[d]) - 1
        with np.errstate(invalid="ignore"):
            j = np.flatnonzero((np.abs(r) > 3 * D.vol(380, 390)[d]) & D.top(2000)[d])
        out.append(D.frame(np.full(j.size, d), j, 389, -np.sign(r[j])))
    return pl.concat(out) if out else D.frame([], [], 389, [])


def monday(D):
    """At the next open, the tenth of names whose close was furthest from its last 30 minutes, back."""
    v, p = np.asarray(D.b.volume[:, 72:], np.float64), np.asarray(D.b.vwap[:, 72:], np.float64)
    w = ratio(np.nansum(v * p, axis=1), np.nansum(np.where(np.isfinite(p), v, 0), axis=1))
    g = np.where(D.top(2000), ratio(D.after["close"], w) - 1, np.nan)
    x = np.zeros((D.D, D.N))
    for d in np.flatnonzero(D.cal["russell"].to_numpy()):
        if d + 1 < D.D:
            x[d + 1] = -X.ends(g[d])
    return X.place(D, x, -5)


I = "IWM"  # noqa: E741
OO = Spec(entry="moo", exit="open", days=1, early=True, hedge=I)
LO = Spec(entry="loc", exit="open", days=1)
CH = "per session held"
VARIANTS = [
    Variant("FL42", "main: after the rank day to the change", partial(migrants, t=-5), OO, CH),
    Variant("FL42", "after the preliminary lists", partial(migrants, start="p", t=-5), OO, CH),
    Variant("FL42", "out 2 sessions early", partial(migrants, stop=2, t=-5), OO, CH),
    Variant("FL42", "far from the band", partial(migrants, far=True, t=-5), OO, CH),
    Variant("FL42", "down to the 2000 only", partial(migrants, only=1, t=-5), OO, CH),
    Variant("FL42", "last 10 sessions, close to close", partial(migrants, back=10), Spec(entry="moc", exit="close", days=10, hedge=I)),
    Variant("FL42", "day of the change, 14:00 to close", partial(migrants, on=True, t=270), Spec(hedge=I)),
    Variant("FL42", "reversal: from that close, 5 sessions", partial(migrants, on=True, side=-1), Spec(entry="moc", exit="close", days=5, hedge=I)),
    Variant("FL43", "main: limit on close, 3 sigma, Monday's open", dislocated, LO),
    Variant("FL43", "limit on close, Monday's close", dislocated, Spec(entry="loc", exit="close", days=1)),
    Variant("FL43", "limit on close, 3 sessions", dislocated, Spec(entry="loc", exit="close", days=3)),
    Variant("FL43", "limit on close, near the 1000/2000 line", partial(dislocated, edge=True), LO),
    Variant("FL43", "limit on close, ranks 1-1000", partial(dislocated, top=1000), LO),
    Variant("FL43", "15:59 against the move since 15:50, Monday's open", last_minute, Spec(width=1, exit="open", days=1), minutes=True),
    Variant("FL43", "Monday's open against the close, to the close", monday, Spec(entry="moo")),
]  # fmt: skip
