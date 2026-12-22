"""F70: a strong event at one company is information for the names linked to it."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E


def push(D, kind="tnic3", k=5, z=3.0, wait=10, own=1.0, top=2000):
    """First stories and 8-Ks other than results whose company moved beyond ``z`` by ``wait`` minutes
    later (overnight ones: at 09:40 since the previous close): its ``k`` closest names in the graph
    ``kind`` without an event of their own that moved less than ``own`` over the same stretch."""
    e = D.events("story", "8-K").filter(
        pl.when(pl.col("kind") == "8-K").then(~pl.col("flag")).otherwise(
            pl.col("flag") & (pl.col("tag") != "earnings")))  # fmt: skip
    a = E.session(e, wait).select("d", "j", "t0", "t1")
    b = e.filter(pl.col("t") <= -5).select("d", "j", t0=pl.lit(-1), t1=pl.lit(10))
    x = pl.concat([a, b], how="vertical_relaxed").sort("d", "t1").unique(
        ["d", "j"], keep="first", maintain_order=True)  # fmt: skip
    d, j, t0, t1 = E.cols(x, "d", "j", "t0", "t1")
    _, s, _ = E.move(D, d, j, t0, t1)
    with np.errstate(invalid="ignore"):
        q = np.abs(s) >= z
    d, j, t0, t1, s = (v[q] for v in (d, j, t0, t1, s))
    r, o, _ = D.linked(d, j, kind, k)
    if not r.size:
        return D.frame([], [], 0, [])
    _, u, _ = E.move(D, d[r], o, t0[r], t1[r])
    with np.errstate(invalid="ignore"):
        ok = (np.abs(u) < own) & E.member(D, d[r], o, top)
    ok &= D.news_count(d[r], o, None, t1[r]) == 0
    ok &= ~E.mask(D, E.releases(D))[d[r], o]
    return D.frame(d[r][ok], o[ok], t1[r][ok], np.sign(s[r][ok]), z=s[r][ok]).unique(
        ["session", "security_id"], keep="first", maintain_order=True)  # fmt: skip


NC = Spec(exit="close", days=1)
KINDS = {"tnic3": "text peers", "corr": "correlated names", "news_bz": "named together in the news",
         "own13f": "same owners", "supplier": "suppliers", "customer": "customers"}  # fmt: skip
P = {k: sector(partial(push, kind=k)) for k in KINDS}
VARIANTS = [
    *[Variant("EV150", f"{'main: ' if k == 'tnic3' else ''}{n}, close", P[k], Spec()) for k, n in KINDS.items()],
    *[Variant("EV150", f"{n}, next close", P[k], NC) for k, n in KINDS.items()],
    Variant("EV150", "text peers, 60 minutes", P["tnic3"], hold(60)),
    Variant("EV150", "closest text peer only, close", sector(partial(push, k=1)), Spec()),
]  # fmt: skip
