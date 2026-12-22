"""F206d (round 4, CF15): dividends paid to a manager are spread over what else it holds.

Demand comes from ``r4_holder_cash.build_dividends`` (13F holdings of a quarter whose filings were public;
dividends declared before their ex-date): dollars per name and session, over the name's daily dollar
volume. Known days ahead. Names that pay or go ex that session are left out."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r4_holder_cash as H

from . import Spec, Variant, demean, extremes, partial
from . import _calx as X


@lru_cache(maxsize=1)
def _table(year: int) -> pl.DataFrame:
    return pl.read_parquet(H.OUT / "dividend_cash" / f"{year}.parquet")


def demand(D, what="pay") -> np.ndarray:
    key = f"_cash_{what}"
    if key not in D.__dict__:
        x = _table(D.year)
        pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
        x = x.join(pos, on="security_id")
        d = x["s"].to_numpy() - int(X.where(D)[0])
        k = (d >= 0) & (d < D.D)
        a = np.zeros((D.D, D.N))
        a[d[k], x["j"].to_numpy()[k]] = x[what].to_numpy()[k]
        D.__dict__[key] = a
    return D.__dict__[key]


def book(D, what="pay", by=None, q=0.1, t=None, side=1, top=2000, heavy=None):
    """Tenth of names with the largest demand over volume long, the smallest short, both less the sector's
    mean. ``heavy``: sessions whose total cash is over (True) or under the median of those that pay."""
    v, tot = demand(D, what), demand(D, what).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.log(v / D.pre["adv"])
    r = np.where(D.top(top) & np.isfinite(r) & (D.pre["dps"] == 0), r, np.nan)
    x = extremes(demean(r, D.sector), q).astype(float)
    on = tot > 2e8  # $200m: below that nothing is to be seen
    if heavy is not None:  # fixed dollars: half of the paying sessions of 2012-2017 are above
        on &= (tot > 1.5e9) == heavy
    return X.place(D, side * x * on[:, None], t)


CC = Spec(entry="moc", exit="close", days=1, hedge=None)
OC = Spec(entry="moo", hedge=None)
VARIANTS = [
    Variant("CF15", "main: pay date, close to the next close", book, CC),
    Variant("CF15", "pay date, open to close", partial(book, t=-5), OC),
    Variant("CF15", "funds and index houses only, close to close", partial(book, what="pay_fund"), CC),
    Variant("CF15", "funds and index houses only, open to close", partial(book, what="pay_fund", t=-5), OC),
    Variant("CF15", "over $1.5bn paid, close to close", partial(book, heavy=True), CC),
    Variant("CF15", "over $1.5bn paid, open to close", partial(book, heavy=True, t=-5), OC),
    Variant("CF15", "under $1.5bn, open to close", partial(book, heavy=False, t=-5), OC),
    Variant("CF15", "ex-date, nobody has the cash: close to close (control)", partial(book, what="ex"), CC),
    Variant("CF15", "ex-date: open to close (control)", partial(book, what="ex", t=-5), OC),
]  # fmt: skip
