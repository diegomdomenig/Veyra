"""F73: a drug's trial result or approval decision is news for companies working on the same thing.

EV155 with text similarity as the link. LL36 (same mechanism against competing mechanism) needs an AI reading of
the filings and is not tested; nor is EV155's drug-specific sign."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _cross as X
from . import _events as E

DRUGS = ((2833, 2836), 8731)


def through(D, move=0.15, k=10, own=1.0, sign=0, tags=("fda",), side=1, moved=False):
    """Drug makers with an item of the kinds ``tags`` that have moved over ``move`` 15 minutes later (09:45 for one from
    before the open): their ``k`` closest text peers among drug makers, without news and under ``own`` daily volatilities
    themselves, the source's way, against XBI. ``sign``: only rises or falls."""
    bio = X.sic_in(D, *DRUGS)
    e = D.events("story").filter(pl.col("tag").is_in(list(tags)))
    e = e.with_columns(t1=pl.max_horizontal(-(-(pl.col("t") + 15) // 5) * 5, 15)).filter(
        pl.col("t1") <= 330
    )
    e = e.unique(["d", "j", "t1"]).sort("d", "t1", "j")
    d, j, t = E.cols(e, "d", "j", "t1")
    r, _, _ = E.move(D, d, j, -1, t, unit="day")
    with np.errstate(invalid="ignore"):
        q = (np.abs(r) >= move) & bio[d, j] & E.member(D, d, j)
    if sign:
        q &= np.sign(r) == sign
    e = (
        e.filter(pl.Series(q))
        .with_columns(r=pl.Series(r[q]))
        .unique(["d", "j"], keep="first", maintain_order=True)
    )
    d, j, t, r = E.cols(e, "d", "j", "t1", "r")
    a, o, _ = D.linked(d, j, "tnic3", k)
    if not a.size:
        return D.frame([], [], 0, [])
    _, s, _ = E.move(D, d[a], o, -1, t[a], unit="day")
    with np.errstate(invalid="ignore"):
        ok = (np.abs(s) >= own if moved else np.abs(s) < own) & bio[d[a], o] & E.member(D, d[a], o)
    ok &= D.news_count(d[a], o, None, t[a]) == 0
    a, o = a[ok], o[ok]
    x = D.frame(d[a], o, t[a], side * np.sign(r[a]), hedge=X.tag(a.size, "XBI")).sort(
        "session", "t", "security_id"
    )
    return x.unique(["session", "security_id"], keep="first", maintain_order=True)


def C(n):
    return Spec(exit="close", days=n)


VARIANTS = [
    Variant("EV155", "main: 10 text peers, next close", through, C(1)),
    Variant("EV155", "same close", through, C(0)),
    Variant("EV155", "3 sessions", through, C(3)),
    Variant("EV155", "3 closest peers, next close", partial(through, k=3), C(1)),
    Variant("EV155", "after good outcomes, next close", partial(through, sign=1), C(1)),
    Variant("EV155", "after bad outcomes, next close", partial(through, sign=-1), C(1)),
    Variant("EV155", "any story of a drug maker, next close", partial(through, tags=("fda", "other", "guidance")), C(1)),
    Variant("EV155", "peers that already moved, next close (control)", partial(through, moved=True), C(1)),
]  # fmt: skip
