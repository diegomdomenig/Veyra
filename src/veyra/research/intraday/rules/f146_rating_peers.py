"""F146: a rating change on one company is often about its industry; its peers follow."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _ratings as A


def shared(D):
    """broker -> (sessions, names) of its items in the last two years."""
    p = A.past(D, 2).filter(pl.col("broker") != "")
    return {
        b: (g["session"].to_numpy(), g["j"].to_numpy())
        for (b,), g in p.group_by("broker", maintain_order=True)
    }


def spill(
    D,
    k=10,
    react=1.5,
    own=0.5,
    first=15,
    wait=15,
    only=0,
    same=False,
    leader=False,
    moved=False,
    wave=False,
    top=1000,
):
    """Rating changes whose name has moved over ``react`` daily volatilities their way at ``first`` (published before the
    open) or ``wait`` minutes after publication: its ``k`` closest text peers within ``own`` volatilities of no move
    (``leader``: only calls on one of the three largest of a four-digit industry, and peers that have made under a third of its
    move), without an item of their own, the same way. ``same``: peers the broker has written on in the last 2 years.
    ``moved``: peers beyond ``own`` that way (control). ``wave``: two brokers or more on the industry that week."""
    e = D.events("rating").with_columns(
        t1=pl.when(pl.col("t") <= -5).then(first).otherwise(-(-(pl.col("t") + wait) // 5) * 5))  # fmt: skip
    e = e.filter((pl.col("t1") <= 330) & ((pl.col("t") <= -5) | (pl.col("t") > 0))).sort(
        "d", "t1", "j", "ref"
    )
    if only:
        e = e.filter(pl.col("side") == only)
    if wave:
        a = D.events("rating").sort("d", "t")
        s2 = D.pre["sic2"][a["d"].to_numpy(), a["j"].to_numpy()]
        seen = pl.DataFrame(
            {"d": a["d"], "t": a["t"], "g": s2, "s": a["side"], "b": a["tag"]}
        ).filter(pl.col("g") >= 0)
        g = {}
        for d, t, q, s, b in seen.iter_rows():
            g.setdefault((q, s), []).append((d, t, b))
    d, j, t1, s, b, t = (e[c].to_numpy() for c in ("d", "j", "t1", "side", "tag", "t"))
    r, u, _ = E.move(D, d, j, -1, t1, unit="day")
    with np.errstate(invalid="ignore"):
        q = (u * s >= react) & E.member(D, d, j, top)
    if leader:
        cap, sic = np.where(D.pre["member"], np.nan_to_num(D.pre["mcap"]), 0), D.pre["sic"]
        q &= np.array(
            [
                (cap[a][sic[a] == sic[a, c]] > cap[a, c]).sum() < 3
                for a, c in zip(d, j, strict=True)
            ],
            bool,
        )
    if wave:
        sic2 = D.pre["sic2"]
        q &= np.array([len({x for a0, a1, x in g.get((sic2[a, c], y), ()) if a - 5 <= a0 <= a and (a0 < a or a1 <= z)}) >= 2
                       for a, c, y, z in zip(d, j, s, t, strict=True)], bool)  # fmt: skip
    d, j, t1, s, b, u = (v[q] for v in (d, j, t1, s, b, u))
    a, o, _ = D.linked(d, j, "tnic3", k)
    if not a.size:
        return D.frame([], [], 0, [])
    _, v, _ = E.move(D, d[a], o, -1, t1[a], unit="day")
    with np.errstate(invalid="ignore"):
        if leader:
            ok = v * s[a] < np.abs(u[a]) / 3
        else:
            ok = (v * s[a] >= own) if moved else (np.abs(v) <= own)
    ok &= E.member(D, d[a], o, top) & ~E.own_news(D, d[a], o, t1[a], ("rating", "release"))
    if same:
        who = shared(D)
        w = np.zeros(a.size, bool)
        for i in np.flatnonzero(ok):
            z = who.get(b[a[i]])
            if z is not None:
                day = D.dates[d[a[i]]]
                w[i] = (
                    (z[1] == o[i]) & (z[0] < day) & (z[0] >= day - np.timedelta64(730, "D"))
                ).any()
        ok &= w
    a, o = a[ok], o[ok]
    x = D.frame(d[a], o, t1[a], s[a]).sort("session", "t", "security_id", maintain_order=True)
    return x.unique(["session", "security_id"], keep="first", maintain_order=True)


def P(**kw):
    return sector(partial(spill, **kw))


def C(n):
    return Spec(exit="close", days=n)


BELL = {"leader": True, "k": 5, "react": 2.0, "first": 5, "wait": 10}
VARIANTS = [
    Variant("LL33", "main: 10 text peers, close", P(), C(0)),
    Variant("LL33", "2 sessions", P(), C(2)),
    Variant("LL33", "peers the same broker covers, close", P(same=True), C(0)),
    Variant("LL33", "peers the same broker covers, 2 sessions", P(same=True), C(2)),
    Variant("LL33", "downgrades, close", P(only=-1), C(0)),
    Variant("LL33", "several brokers on the industry this week, close", P(wave=True), C(0)),
    Variant("LL33", "peers that already moved, close (control)", P(moved=True), C(0)),
    Variant("EV130", "main: calls on industry leaders, 5 peers, close", P(**BELL), C(0)),
    Variant("EV130", "90 minutes", P(**BELL), hold(90)),
    Variant("EV130", "next close", P(**BELL), C(1)),
    Variant("EV130", "downgrades, close", P(**BELL, only=-1), C(0)),
    Variant("EV130", "peers the same broker covers, 3 sessions", P(**BELL, same=True), C(3)),
]
