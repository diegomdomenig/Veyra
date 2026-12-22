"""F72: a takeover bid for one company raises the odds, and the price, of its closest peers.

A target is a name with a deal story or an 8-K item 1.01 that has jumped. Industries with repeated deals and shared
activists (two of the thesis's variants) are not built."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E


def bids(D, jump, wait=5, first=15, top=2000):
    """(d, j, t) names up by ``jump`` (residual, since the previous close) ``wait`` minutes after a deal
    item, or at ``first`` for one from before the open; once a session."""
    e = D.events("story", "8-K").filter(
        ((pl.col("kind") == "story") & (pl.col("tag") == "m&a"))
        | ((pl.col("kind") == "8-K") & pl.col("tag").str.contains("1.01", literal=True)))  # fmt: skip
    t = (
        pl.when(pl.col("t") + wait <= first)
        .then(first)
        .otherwise(-(-(pl.col("t") + wait) // 5) * 5)
    )
    e = (
        e.with_columns(t1=t)
        .filter(pl.col("t1") <= 330)
        .unique(["d", "j", "t1"])
        .sort("d", "t1", "j")
    )
    d, j, t1 = E.cols(e, "d", "j", "t1")
    r, _, _ = E.move(D, d, j, -1, t1, unit="day")
    with np.errstate(invalid="ignore"):
        k = (r >= jump) & E.member(D, d, j, top)
    e = (
        e.filter(pl.Series(k))
        .with_columns(r=pl.Series(r[k]))
        .unique(["d", "j"], keep="first", maintain_order=True)
    )
    return E.cols(e, "d", "j", "t1", "r")


def rivals(D, jump=0.15, k=10, small=1 / 3, large=3.0, own=0.02, moved=False, first=15):
    """The target's ``k`` closest text peers of ``small`` to ``large`` times its size that are not themselves targets
    and up by less than ``own`` (``moved``: more, the control): bought."""
    d, j, t, _ = bids(D, jump, first=first)
    a, o, _ = D.linked(d, j, "tnic3", k)
    if not a.size:
        return D.frame([], [], 0, [])
    cap = D.pre["mcap"]
    r, _, _ = E.move(D, d[a], o, -1, t[a], unit="day")
    hit = np.full((D.D, D.N), 9999)
    hit[d, j] = t
    with np.errstate(invalid="ignore", divide="ignore"):
        q = cap[d[a], o] / cap[d[a], j[a]]
        ok = (
            (q >= small)
            & (q <= large)
            & ((r >= own) if moved else (r < own))
            & (hit[d[a], o] > t[a])
        )
    ok &= E.member(D, d[a], o)
    x = D.frame(d[a][ok], o[ok], t[a][ok], np.ones(ok.sum(), np.int8)).sort(
        "session", "t", "security_id"
    )
    return x.unique(["session", "security_id"], keep="first", maintain_order=True)


def P(**kw):
    return sector(partial(rivals, **kw))


EV = {"jump": 0.10, "k": 5, "small": 0.0, "large": 1.5, "own": 0.01, "first": 5}


def C(n):
    return Spec(exit="close", days=n)


VARIANTS = [
    Variant("LL35", "main: 15% jump, 10 peers of similar size, 5 sessions", P(), C(5)),
    Variant("LL35", "same close", P(), C(0)),
    Variant("LL35", "2 sessions", P(), C(2)),
    Variant("LL35", "10 sessions", P(), C(10)),
    Variant("LL35", "peers that already moved, 5 sessions (control)", P(moved=True), C(5)),
    Variant("EV37", "main: 10% jump, 5 closest smaller peers, close", P(**EV), C(0)),
    Variant("EV37", "60 minutes", P(**EV), hold(60)),
    Variant("EV37", "next close", P(**EV), C(1)),
    Variant("EV37", "smaller than the target, next close", P(**{**EV, "large": 1.0}), C(1)),
    Variant("EV37", "30% jump, next close", P(**{**EV, "jump": 0.30}), C(1)),
]
