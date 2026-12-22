"""F219 (round 4: CF24, CF40): index changes read from headlines, and the yearly share update at the Russell date.

Headlines give the company, the side and the index, and miss many changes (r4_index). ``on="trade"`` rules use the
session of the largest closing auction within 12 sessions as the date of the change: the index provider announced
it, but we find it on the tape afterwards. The rules from the next open don't use it, and ``after`` rules use it
only once that auction has printed. Direction as in the thesis; its parent is FL40 of round 3 (S&P 500 deletions,
last afternoon). Deletions of names that hardly move any more (takeovers) are left out."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.sec import ciks as CK
from veyra.sec import fundamentals as FU

from .. import r4_index as RI
from . import Spec, Variant, partial, sector
from . import _calx as X
from .f161_share_updates import _counts, moc


@lru_cache(maxsize=1)
def table() -> pl.DataFrame:
    et = pl.col("published").dt.convert_time_zone("America/New_York").dt.replace_time_zone(None)
    return pl.read_parquet(RI.OUT).with_columns(et=et)


def changes(D, side, on="next", index=("400", "600"), t=210, move=False, sign=None):
    """``side`` +1 joined, -1 left an index of ``index``, traded that way (``sign``: this way instead).
    ``on``: ``next`` open after the headline (published by 09:20), ``trade`` at ``t`` of the change's session,
    ``after`` at the open after it. ``move``: names that only changed the index of the family."""
    pos, e = X.ids(D), table()
    e = e.filter(pl.col("side") == side, pl.col("move") == move, pl.col("index").is_in(list(index)), pl.col("security_id").is_in(list(pos)))
    d = np.searchsorted(X.sessions().astype("M8[us]") + np.timedelta64(9 * 60 + 20, "m"), e["et"].to_numpy().astype("M8[us]")) - int(X.where(D)[0])
    j = np.array([pos[s] for s in e["security_id"]], np.int64)
    ok = (d >= 0) & (d < D.D)
    if on != "next":
        w = e["trade"].to_numpy().astype("M8[D]")
        k = np.searchsorted(D.dates, w)
        ok = ~np.isnat(w) & (k < D.D)
        ok[ok] &= D.dates[k[ok]] == w[ok]
        # a change can be sold on its own day only when the headline came before that day's open
        ok &= d <= k
        d = k + (on == "after")
        ok &= d < D.D
    d, j = d[ok], j[ok]
    calm = np.array([np.nanstd(X.daily(D, a, 10)[:, b]) for a, b in zip(d, j, strict=True)], float)
    live = ~(calm < 0.005)
    d, j = d[live], j[live]
    return D.frame(d, j, t if on == "trade" else -5, np.full(d.size, sign or side))


def yearly(D, e: int) -> np.ndarray:
    """(N,) change of the share count over the year before the Russell close at session number ``e``, both counts
    as public 30 sessions before the close."""
    key = f"_yearly_{e}"
    if key not in D.__dict__:
        f = X.flagged("russell")
        k = int(np.searchsorted(f, e))
        s = X.sessions()[[f[k - 1] - 30, e - 30]]
        v, _ = FU.asof(_counts(), "shares_out", s, CK.for_ids([str(q) for q in D.ids]), stale=FU.SHARES_STALE_DAYS)
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__[key] = v[1] / v[0] - 1
    return D.__dict__[key]


def june(D, ahead=5, side=1, lo=0.01, hi=0.3, ranks=(0, 2000), q=0.1):
    """``ahead`` sessions before the Russell close: names whose count grew most over the year bought, that
    shrank most sold (a tenth each)."""
    u, i = X.until(D, "russell"), X.where(D)

    def pick(d):
        c = yearly(D, int(i[d] + u[d]))
        with np.errstate(invalid="ignore"):
            ok = D.top(ranks[1])[d] & ~D.top(ranks[0])[d] if ranks[0] else D.top(ranks[1])[d]
            ok = ok & (np.abs(c) >= lo) & (np.abs(c) <= hi)
        return side * X.ends(np.where(ok, c, np.nan), q)

    return X.place(D, X.by_day(D, u == ahead, pick))


def moo(n):
    return Spec(entry="moo", exit="close", days=n - 1, early=True)


P = sector
DAY, H3 = Spec(), Spec(exit="close", days=3)
T = "date of the change found on the tape"
VARIANTS = [
    Variant("CF24", "main: left the 400 or 600, 13:00 of the last session, 3 sessions", P(partial(changes, side=-1, on="trade")), H3, T),
    Variant("CF24", "left, 13:00 to that close", P(partial(changes, side=-1, on="trade")), DAY, T),
    Variant("CF24", "joined, 13:00 to that close", P(partial(changes, side=1, on="trade")), DAY, T),
    Variant("CF24", "joined, 3 sessions", P(partial(changes, side=1, on="trade")), H3, T),
    Variant("CF24", "S&P 500, left, 13:00 to that close (parent)", P(partial(changes, side=-1, on="trade", index=("500",))), DAY, T),
    Variant("CF24", "left, next open, 3 sessions (no date needed)", P(partial(changes, side=-1)), moo(3)),
    Variant("CF24", "joined, next open, 3 sessions (no date needed)", P(partial(changes, side=1)), moo(3)),
    Variant("CF24", "joined, next open to close", P(partial(changes, side=1)), moo(1)),
    Variant("CF24", "left, bought the open after the change, 5 sessions", P(partial(changes, side=-1, on="after", sign=1)), moo(5)),
    Variant("CF24", "joined, sold the open after the change, 5 sessions", P(partial(changes, side=1, on="after", sign=-1)), moo(5)),
    Variant("CF24", "joined, moves inside the family (control)", P(partial(changes, side=1, move=True, index=("400", "500", "600"))), moo(3)),
    Variant("CF40", "main: 5 sessions to the Russell close", june, moc(5)),
    Variant("CF40", "ranks 1001-2000", partial(june, ranks=(1000, 2000)), moc(5)),
    Variant("CF40", "ranks 1-1000", partial(june, ranks=(0, 1000)), moc(5)),
    Variant("CF40", "the close before to the Russell close", partial(june, ahead=1), moc(1)),
    Variant("CF40", "reversal, 5 sessions after", partial(june, ahead=0, side=-1), moc(5)),
    Variant("CF40", "last week of May, same names (control)", partial(june, ahead=25), moc(5)),
]  # fmt: skip
