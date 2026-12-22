"""F165: index funds must buy their part of new shares: at the completion of a stock-financed deal, and
in the weekly update after a large offering.

Completion: the acquirer's 8-K item 2.01, after a merger agreement of the last 18 months that pays in
stock at least in part (``merger_terms``). Offerings: the prospectus table has no size, so a large one
is an offering whose session traded three times its normal volume. The update is taken at the close of
the second Friday after the pricing week."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E


@lru_cache(maxsize=1)
def _deals() -> pl.DataFrame:
    return (
        pl.read_parquet(X.SEC / "merger_terms.parquet")
        .filter(pl.col("security_id").is_not_null(), pl.col("accepted").dt.year() < 2024,
                pl.col("filer_role").is_in(["acquirer", "merger_of_equals"]))
        .select("security_id", signed=pl.col("accepted").dt.date(),
                stock=pl.col("consideration").is_in(["stock", "mixed"]))
        .unique()
    )  # fmt: skip


def completed(D, t=270, stock=True, members=False, side=1):
    """Acquirers whose completion filing was public by ``t`` (-5: by the open)."""
    e = D.events("8-K").filter(
        pl.col("tag").str.contains("2.01", literal=True) & (pl.col("t") <= t)
    )
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    m = _deals().filter(pl.col("stock") == stock).join(pos, on="security_id")
    day = pl.DataFrame({"d": np.arange(D.D), "date": D.dates})
    e = E.once(e).join(day, on="d").join(m, on="j")
    e = e.filter((pl.col("date") - pl.col("signed")).dt.total_days().is_between(10, 550))
    d, j = E.cols(E.once(e), "d", "j")
    k = E.member(D, d, j)
    if members:
        k &= X.sp500(D)[d, j]
    return D.frame(d[k], j[k], t, np.full(k.sum(), side))


def offered(D, on=-9, t=-5, side=1, least=3.0, members=False):
    """``on`` sessions from the second Friday after the week of a large offering."""
    e = E.once(D.events("offering").filter(pl.col("t") <= 370))
    d, j = E.cols(e, "d", "j")
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (D.rvol(0, 390)[d, j] >= least)
    if members:
        k &= X.sp500(D)[d, j]
    d, j = d[k], j[k]
    f, i = X.flagged("fri"), X.where(D)
    week = np.searchsorted(f, i[d])
    ok = week + 2 < f.size
    r = np.where(ok, f[np.minimum(week + 2, f.size - 1)], 0) + on - i[0]
    ok &= (r > d) & (r < D.D)
    x = np.zeros((D.D, D.N))
    x[r[ok], j[ok]] = side
    return X.place(D, x, t)


P = sector
VARIANTS = [
    Variant("FL49", "main: stock deal completed, 14:00 to close", P(completed), Spec()),
    Variant("FL49", "completed by the open, open to close", P(partial(completed, t=-5)), Spec(entry="moo")),
    Variant("FL49", "completed, close to the next close", P(partial(completed, t=370)), Spec(entry="moc", exit="close", days=1)),
    Variant("FL49", "completed, reversal, 3 sessions", P(partial(completed, t=370, side=-1)), Spec(entry="moc", exit="close", days=3)),
    Variant("FL49", "S&P 500 members, 14:00 to close", P(partial(completed, members=True)), Spec()),
    Variant("FL49", "cash deals (control)", P(partial(completed, stock=False)), Spec()),
    Variant("FL49", "main: large offering, Monday to the second Friday", P(offered), Spec(entry="moo", exit="close", days=9, early=True), "size from volume"),
    Variant("FL49", "large offering, the second Friday, 14:00 to close", P(partial(offered, on=0, t=270)), Spec(), "size from volume"),
    Variant("FL49", "large offering, reversal, 5 sessions", P(partial(offered, on=0, t=None, side=-1)), Spec(entry="moc", exit="close", days=5, early=True), "size from volume"),
    Variant("FL49", "every offering, Monday to the second Friday", P(partial(offered, least=0.0)), Spec(entry="moo", exit="close", days=9, early=True)),
]  # fmt: skip
