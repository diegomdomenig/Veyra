"""F69: a customer's shock reaches its suppliers late."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E


def suppliers(
    D, t=15, z=3.0, share=0.25, kind="supplier", cross=False, results=False, least=0.0, top=2000
):
    """Companies with news (``results``: with results) and a residual move since the previous close
    beyond ``z`` daily volatilities at ``t``: their suppliers without news that have moved less than
    ``share`` of revenue share x the move, the customer's way. ``cross``: another two-digit industry."""
    r = D.resid(D.ret(None, t))
    with np.errstate(invalid="ignore", divide="ignore"):
        d, j = np.nonzero(np.abs(r / D.pre["sigma"]) >= z)
    has = E.mask(D, E.releases(D))[d, j]
    if not results:
        has |= D.news_count(d, j, None, t) > 0
    d, j = d[has], j[has]
    a, o, w = D.linked(d, j, kind, 20)
    if not a.size:
        return D.frame([], [], 0, [])
    want = np.minimum(w, 1.0) * r[d[a], j[a]]
    sd = np.sign(want)
    with np.errstate(invalid="ignore"):
        k = (r[d[a], o] * sd < share * np.abs(want)) & (w >= least) & E.member(D, d[a], o, top)
    k &= D.news_count(d[a], o, None, t) == 0
    if cross:
        k &= D.pre["sic2"][d[a], o] != D.pre["sic2"][d[a], j[a]]
    return D.frame(d[a][k], o[k], t, sd[k], want=want[k] * 1e4, weight=np.abs(want[k])).unique(
        ["session", "security_id"], keep="first", maintain_order=True)  # fmt: skip


def P(**kw):
    return sector(partial(suppliers, **kw))


def to(n, **kw):
    return Spec(exit="close", days=n, **kw)


VARIANTS = [
    Variant("LL29", "main: 09:45, 3 sessions", P(), to(3)),
    Variant("LL29", "09:45, same close", P(), Spec()),
    Variant("LL29", "09:45, next close", P(), to(1)),
    Variant("LL29", "09:45, 10 sessions", P(), to(10)),
    Variant("LL29", "12:00, 3 sessions", P(t=150), to(3)),
    Variant("LL29", "at the close, 3 sessions", P(t=370), to(3, entry="moc")),
    Variant("LL29", "other industry, 3 sessions", P(cross=True), to(3)),
    Variant("LL29", "customer's results only, 3 sessions", P(results=True), to(3)),
    Variant("LL29", "over 20% of revenue, 3 sessions", P(least=0.2), to(3)),
    Variant("LL29", "z2, at the close, 3 sessions", P(t=370, z=2.0), to(3, entry="moc")),
]
