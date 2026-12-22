"""F161: index providers update share counts at the quarterly rebalance: net repurchasers are sold at
that close, issuers bought. The change is that of the cover-page count public five sessions before
the rebalance against the one public five sessions before the last."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.sec import ciks as CK
from veyra.sec import fundamentals as FU

from . import Spec, Variant, partial
from . import _calx as X


@lru_cache(maxsize=1)
def _counts() -> pl.DataFrame:
    return pl.read_parquet(FU.FUND_PATH).filter(
        (pl.col("item") == "shares_out") & (pl.col("avail").dt.year() < 2024))  # fmt: skip


def change(D, e: int, lead: int, flag: str) -> np.ndarray:
    """(N,) change of the share count between the last two rebalances' decision sessions, for the
    rebalance at session number ``e``."""
    f = X.flagged(flag)
    k = int(np.searchsorted(f, e))
    step = 1 if flag == "quad" else 3
    key = f"_shares_{e}_{lead}"
    if key not in D.__dict__:
        s = X.sessions()[[f[k - step] - lead, e - lead]]
        v, _ = FU.asof(_counts(), "shares_out", s, CK.for_ids([str(q) for q in D.ids]),
                       stale=FU.SHARES_STALE_DAYS)  # fmt: skip
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__[key] = v[1] / v[0] - 1
    return D.__dict__[key]


def book(D, ahead=5, side=1, t=None, lo=0.005, flag="quad", june=False, passive=False, q=0.1):
    """``ahead`` sessions before the rebalance: the tenth of names whose count grew most long, that
    shrank most short, among changes of ``lo`` to 5%."""
    u, i = X.until(D, flag), X.where(D)
    days = u == ahead
    if june:
        days &= X.month(D) == 6
    if flag == "opex":  # the control: expiries without a rebalance
        days &= ~np.isin(i + u, X.flagged("quad"))

    def pick(d):
        c = change(D, int(i[d] + u[d]), 5, flag)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000)[d] & (np.abs(c) >= lo) & (np.abs(c) <= 0.05)
            if passive:
                h = np.where(ok, X.held(D, d, "index"), np.nan)
                ok &= h > np.nanmedian(h)
        return side * X.ends(np.where(ok, c, np.nan), q)

    return X.place(D, X.by_day(D, days, pick), t)


def moc(n):
    return Spec(entry="moc", exit="close", days=n, early=True, hedge=None)


day = partial(book, ahead=0, t=270)
back = partial(book, ahead=0, side=-1)
VARIANTS = [
    Variant("FL45", "main: 5 sessions to the rebalance close", book, moc(5)),
    Variant("FL45", "the day, 14:00 to close", day, Spec(hedge=None)),
    Variant("FL45", "reversal: from that close, 3 sessions", back, moc(3)),
    Variant("FL45", "changes over 2%", partial(book, lo=0.02), moc(5)),
    Variant("FL45", "large holdings of index managers", partial(book, passive=True), moc(5)),
    Variant("FL45", "June", partial(book, june=True), moc(5)),
    Variant("FL45", "other expiries (control)", partial(book, flag="opex"), moc(5)),
    Variant("FL45", "other expiries, reversal (control)", partial(back, flag="opex"), moc(3)),
]  # fmt: skip
