"""F182: on the first day after a forward split retail buyers push up the open. Our split table has no
announcement date: the execution date is assumed known the session before (in reality it is announced
weeks ahead)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.clean import prices

from . import Spec, Variant, partial, sector
from . import _calx as X

ASSUME = "execution date assumed known the session before"


@lru_cache(maxsize=1)
def _splits() -> pl.DataFrame:
    """security, date, ``side`` (+1 a whole number of new shares, two or more, for one; -1 the reverse).
    Other factors are spin-offs and stock dividends."""
    f = pl.col("split_factor")
    x = (
        prices.scan_research()
        .filter(pl.col("date").dt.year().is_between(2011, 2023), (f >= 1.99) | (f <= 0.51))
        .select("security_id", "date", f=pl.when(f > 1).then(f).otherwise(1 / f), side=pl.when(f > 1).then(1).otherwise(-1))
        .collect()
    )  # fmt: skip
    return x.filter((pl.col("f") - pl.col("f").round()).abs() < 0.002 * pl.col("f"))


def first_day(D, kind=1, side=-1, t=-5, gap=False, top=2000):
    """``kind`` 1 forward, -1 reverse splits. ``gap``: at 09:35, opened above its sector."""
    e, pos = _splits().filter(pl.col("side") == kind), X.ids(D)
    e = e.filter(pl.col("security_id").is_in(list(pos)), pl.col("date").dt.year() == D.year)
    q = e["date"].to_numpy().astype(D.dates.dtype)
    d = np.searchsorted(D.dates, q)
    j = np.array([pos[s] for s in e["security_id"]], np.int64)
    ok = d < D.D
    ok[ok] = D.dates[d[ok]] == q[ok]
    x = np.zeros((D.D, D.N))
    x[d[ok], j[ok]] = side
    if gap:
        with np.errstate(invalid="ignore"):
            x = np.where(D.resid(D.opening("r_on", t)) > 0, x, 0)
    return X.place(D, np.where(D.top(top), x, 0), t)


P = sector
OC = Spec(entry="moo", early=True)
VARIANTS = [
    Variant("FL37", "main: forward splits short, open to close", P(first_day), OC, ASSUME),
    Variant("FL37", "09:35 if opened above its sector", P(partial(first_day, t=5, gap=True)), Spec(), ASSUME),
    Variant("FL37", "from that close, 5 sessions", P(partial(first_day, t=None)), Spec(entry="moc", exit="close", days=5, early=True), ASSUME),
    Variant("FL37", "ranks 1-500", P(partial(first_day, top=500)), OC, ASSUME),
    Variant("FL37", "reverse splits long, open to close", P(partial(first_day, kind=-1, side=1)), OC, ASSUME),
]  # fmt: skip
