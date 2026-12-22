"""F222: some stocks take the day to price what others price in minutes, and it lasts (FT15); an event
without the volume it usually brings was not noticed (FT35); filings accepted in a crowd are read
the next day (FT14)."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from . import _r4f as R

ANY = ("story", "8-K", "release", "rating")


def first_event(D):
    """The first company event of a name in the session window."""
    e = D.events(*ANY)
    return E.once(e.filter((pl.col("kind") != "story") | pl.col("flag")))


def follow(D, who="slow", when="any", z=1.0, top=2000, lo=0, cut=1 / 3):
    """An hour after a session's first event of a name (10:30 for overnight ones), a residual move beyond ``z``
    of its normal size is followed in the third of names (of the same liquidity group) that left most
    of its past event moves to later hours. ``who``: ``slow``, ``fast``, ``all``, ``illiquid`` (ranks 1334-2000)."""
    e = first_event(D)
    d, j, t = E.cols(e, "d", "j", "t")
    night = t <= -5
    k = night | ((t >= 5) & (t <= 300))
    if when != "any":
        k &= night == (when == "night")
    d, j, t, night = d[k], j[k], t[k], night[k]
    t0 = np.where(night, -1, (np.maximum(t, 1) - 1) // 5 * 5)
    at = np.where(night, 60, -(-(t + 60) // 5) * 5)
    s = E.move(D, d, j, t0, at)[1]
    if who in ("slow", "fast"):
        g = R.thirds(D, R.speed(D), (cut, 1 - cut))[d, j] == (1 if who == "slow" else -1)
    else:
        g = np.isfinite(R.speed(D)[d, j]) if who == "all" else D.pre["rank"][d, j] >= 1333
    with np.errstate(invalid="ignore"):
        k = g & (np.abs(s) >= z) & E.member(D, d, j, top, lo)
    return D.frame(d[k], j[k], at[k], np.sign(s[k]), z=s[k])


SIGNED = {"rating": 0, "insider": 1, "13D": 1, "offering": -1, "+buyback": 1, "+div": 0, "+mgmt": -1}
HARD = ("insider", "13D", "offering", "+buyback", "+div")


@lru_cache(maxsize=1)
def _cuts():
    """The thirds of first-half-hour volume by kind of event and size of company, by year of use: from all
    earlier years since 2012."""
    x = R.table("digest").drop_nulls("rv").with_columns(big=pl.col("rank") // 667, y=pl.col("session").dt.year())
    out = {}
    for y in range(2013, 2022):
        q = x.filter(pl.col("y") < y).group_by("kind", "big").agg(
            lo=pl.col("rv").quantile(1 / 3), hi=pl.col("rv").quantile(2 / 3), n=pl.len())  # fmt: skip
        out |= {(y, k, int(b)): (a, c) for k, b, a, c, n in q.iter_rows() if n >= 100}
    return out


def unnoticed(D, kinds=tuple(SIGNED), low=True, when="any", top=2000, lo=0, calm=0.5):
    """Half an hour after an event with a plain sign (10:00 for overnight ones): volume in the lowest third for
    that kind of event and company size, move under ``calm`` of its normal size: with the sign. ``low``
    False: the highest third."""
    e = D.events(*kinds)
    e = e.filter(((pl.col("kind") != "+mgmt") | pl.col("flag")) & ((pl.col("kind") != "+buyback") | (pl.col("tag") == "new"))
                 & ((pl.col("kind") != "+div") | (pl.col("tag") != "same")))  # fmt: skip
    e = E.once(e)
    d, j, t, side = E.cols(e, "d", "j", "t", "side")
    kind = e["kind"].to_list()
    side = np.array([SIGNED[a] or b for a, b in zip(kind, side, strict=True)], float)
    night = t <= -5
    k = (night | ((t >= 5) & (t <= 330))) & (side != 0) & E.member(D, d, j, top, lo)
    if when != "any":
        k &= night == (when == "night")
    i = np.flatnonzero(k)
    d, j, t, side, night = d[i], j[i], t[i], side[i], night[i]
    big = D.pre["rank"][d, j] // 667
    c = _cuts()
    q = np.array([c.get((D.year, kind[a], int(b)), (np.nan, np.nan)) for a, b in zip(i, big, strict=True)]).reshape(-1, 2)
    t0 = np.where(night, -1, (np.maximum(t, 1) - 1) // 5 * 5)
    at = np.where(night, 30, -(-(t + 30) // 5) * 5)
    if not d.size:
        return D.frame([], [], 0, [])
    _, s, _ = E.move(D, d, j, t0, at)
    v = E.move(D, d, j, np.maximum(t0, 0), at)[2]
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) < calm) & ((v <= q[:, 0]) if low else (v >= q[:, 1]))
    return D.frame(d[k], j[k], at[k], side[k], rv=v[k])


def crowd(x, y):
    return ~pl.col("flag") & pl.col("x").is_between(x, y)


def C(a, b, **kw):
    """8-Ks without results filed overnight, by the crowd at their acceptance, with the gap seen at 09:25."""
    return M.A("~8k", q=crowd(a, b), **{"go": "move", "when": "night", "z": 0.5, **kw})


NEXT, MOO, MN = M.NEXT, M.MOO, Spec(entry="moo", exit="close", days=1)
main = sector(follow)
low = sector(unnoticed)
VARIANTS = [
    Variant("FT15", "main: slowest third, after an hour, close", main, Spec()),
    Variant("FT15", "fastest third (control), close", sector(partial(follow, who="fast")), Spec()),
    Variant("FT15", "ranks 1334-2000 whatever the speed (control), close", sector(partial(follow, who="illiquid")), Spec()),
    Variant("FT15", "every name, close", sector(partial(follow, who="all")), Spec()),
    Variant("FT15", "slowest third, next close", main, NEXT),
    Variant("FT15", "fastest third (control), next close", sector(partial(follow, who="fast")), NEXT),
    Variant("FT15", "overnight events only, close", sector(partial(follow, when="night")), Spec()),
    Variant("FT15", "slowest tenth, close", sector(partial(follow, cut=0.1)), Spec()),
    Variant("FT15", "slowest third, move over 2 sizes, close", sector(partial(follow, z=2.0)), Spec()),
    Variant("FT15", "slowest third, ranks 1-1000, close", sector(partial(follow, top=1000)), Spec()),
    Variant("FT35", "main: little volume, next close", low, NEXT),
    Variant("FT35", "much volume (control), next close", sector(partial(unnoticed, low=False)), NEXT),
    Variant("FT35", "little volume, close", low, Spec()),
    Variant("FT35", "hard events only, next close", sector(partial(unnoticed, kinds=HARD)), NEXT),
    Variant("FT35", "overnight, at 10:00, next close", sector(partial(unnoticed, when="night")), NEXT),
    Variant("FT35", "ranks 1001-2000, next close", sector(partial(unnoticed, lo=1000)), NEXT),
    Variant("FT14", "main: crowded fifth, with the gap, open to close", C(0.8, 1.01), MOO),
    Variant("FT14", "quiet fifth (control), open to close", C(-0.01, 0.2), MOO),
    Variant("FT14", "crowded fifth, next close", C(0.8, 1.01), MN),
    Variant("FT14", "quiet fifth (control), next close", C(-0.01, 0.2), MN),
    Variant("FT14", "crowded fifth, ranks 1001-2000", C(0.8, 1.01, lo=1000), MOO),
]  # fmt: skip
