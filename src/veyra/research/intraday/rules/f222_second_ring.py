"""F222 (LK17): a strong event reaches the company's peers the same day; the peers' own peers, which nobody
links to the source, move a day later."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _r4f as R  # noqa: F401 - adds its events to each year

T = 370


def ring(D, z=3.0, src=2000, least=3, control=False, first=False):
    """At 15:40: sources are names with an event of their own since the previous close and a residual move beyond
    ``z``. First ring: their 10 closest text peers that moved over one normal size the same way. Second:
    names among the 10 closest of at least ``least`` of those, not among the source's 50 closest, without an
    event. ``first``: the first ring itself; ``control``: names of the source's industry in no ring."""
    s = E.once(D.events("story", "8-K", "release", "rating").filter(pl.col("t") <= T - 30))
    d, j = E.cols(s, "d", "j")
    m = E.move(D, d, j, -1, T)[1]
    with np.errstate(invalid="ignore"):
        k = (np.abs(m) >= z) & E.member(D, d, j, src)
    d, j, m = d[k], j[k], m[k]
    r, o, _ = D.linked(d, j, "tnic3", 10)
    if not r.size:
        return D.frame([], [], 0, [])
    u = E.move(D, d[r], o, -1, T)[1]
    with np.errstate(invalid="ignore"):
        k = u * np.sign(m[r]) >= 1
    r, o = r[k], o[k]
    r50, o50, _ = D.linked(d, j, "tnic3", 50)
    near = pl.DataFrame({"r": np.r_[r50, np.arange(d.size)], "o": np.r_[o50, j]}).unique()
    q, p, _ = D.linked(d[r], o, "tnic3", 10)
    x = pl.DataFrame({"r": r[q], "o": p, "via": o[q]}).unique()
    x = x.group_by("r", "o").len().filter(pl.col("len") >= least).join(near, on=["r", "o"], how="anti")
    if first:
        x = pl.DataFrame({"r": r, "o": o})
    elif control:
        hit = np.unique(x["r"].to_numpy())
        sic = D.pre["sic2"]
        rows = [(i, c) for i in hit for c in np.flatnonzero(D.top(2000)[d[i]] & (sic[d[i]] == sic[d[i], j[i]]))]
        y = pl.DataFrame(rows, schema=["r", "o"], orient="row")
        x = y.join(near, on=["r", "o"], how="anti").join(x, on=["r", "o"], how="anti")
    if not x.height:
        return D.frame([], [], 0, [])
    x = x.with_columns(d=pl.Series(d)[x["r"].cast(pl.Int64)], s=pl.Series(np.sign(m))[x["r"].cast(pl.Int64)])
    x = x.group_by("d", "o").agg(pl.col("s").sum()).filter(pl.col("s") != 0).sort("d", "o")
    dd, oo, ss = E.cols(x, "d", "o", "s")
    k = E.member(D, dd, oo) & (D.news_count(dd, oo, None, T) == 0)
    return D.frame(dd[k], oo[k], T, np.sign(ss[k]))


def S(**kw):
    return sector(partial(ring, **kw))


NC, NO = Spec(entry="moc", exit="close", days=1), Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("LK17", "main: second ring, next close", S(), NC),
    Variant("LK17", "same industry, no ring (control), next close", S(control=True), NC),
    Variant("LK17", "second ring, next open", S(), NO),
    Variant("LK17", "second ring, 3 sessions", S(), Spec(entry="moc", exit="close", days=3)),
    Variant("LK17", "sources of ranks 1-300, next close", S(src=300), NC),
    Variant("LK17", "first ring (for comparison), next close", S(first=True), NC),
]
