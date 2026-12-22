"""F200 (round 4; PF23, LK65, PF29, PF32): one reversal score, one trade a day. At 13:00 the five measures
of "far from its peers without news" are averaged, the extremes are traded back to the closing
auction in names with a narrow spread. Hedged with the sector ETF at the name's beta to it."""

import numpy as np

from . import Spec, Variant, extremes, partial, sides
from . import _r4night as N
from . import _r4score as S
from .f35_residual_reversion import own


def book(D, t=210, parts=S.PARTS, least=3, q=0.05, z=None, where="cheap", news=False, side=-1, only=0):
    """The top and bottom ``q`` of the score in ``where`` (cheap list, ``low``: ranks 1-600 under $20,
    ``rest``: ranks 601-1000), without news: against it. ``z``: every name beyond so many deviations
    of the score instead. ``only``: one side of the trade."""
    s = S.score(D, t, parts, least)
    ok = {"cheap": S.cheap(D), "low": S.cheap(D, lo=5.0, hi=20.0),
          "rest": D.top(1000, 600), "all": D.top(1000)}[where]  # fmt: skip
    s = np.where(ok & (N.news(D, t) == news) & ~D.early[:, None], s, np.nan)
    if z is None:
        x = extremes(s, q)
    else:
        with np.errstate(invalid="ignore"):
            s = s / np.nanstd(s, axis=1, keepdims=True)
            x = np.where(np.abs(s) > z, np.sign(s), 0)
    x = side * x
    if only:
        x = np.where(x == only, x, 0)
    return sides(D, x, t)


def agree(D, t=210, need=3, z=1.0):
    """At least ``need`` of four gaps (text peers, correlated peers, the closest partner, the sector)
    beyond ``z`` deviations on one side: the 15 largest averages a side, against them."""
    p = np.stack([S.part(D, k, t) for k in ("text", "corr", "partner", "sector")])
    with np.errstate(invalid="ignore"):
        up, dn = (p > z).sum(axis=0), (p < -z).sum(axis=0)
    m = np.nan_to_num(p).mean(axis=0)
    x = np.zeros(m.shape)
    ok = D.top(1000) & ~N.news(D, t) & ~D.early[:, None]
    for sg, n in ((1, up), (-1, dn)):
        v = np.where(ok & (n >= need), sg * m, -np.inf)
        o = np.argsort(-v, axis=1, kind="stable")[:, :15]
        k = np.take_along_axis(v, o, axis=1) > 0
        y = np.zeros(m.shape, bool)
        np.put_along_axis(y, o, k, axis=1)
        x[y] = -sg
    return sides(D, x, t)


def two_clocks(D, t=210, same=True, z=1.5):
    """Ranks 1-600: the ten-session s-score beyond ``z`` and today's move from the sector beyond ``z``
    deviations, on the same side (or opposite sides, the control): against today's move."""
    a, b = S.part(D, "slow", t), S.part(D, "sector", t)
    with np.errstate(invalid="ignore"):
        ok = D.top(600) & (np.abs(a) > z) & (np.abs(b) > z) & ((a * b > 0) == same)
    ok &= ~N.news(D, t) & ~D.early[:, None]
    return sides(D, np.where(ok, -np.sign(b), 0), t)


def V(fn=book, **kw):
    return partial(own, fn=partial(fn, **kw))


MOC, NO, NC = Spec(), Spec(exit="open", days=1), Spec(exit="close", days=1)
VARIANTS = [
    Variant("PF23", "main: five parts, 13:00, cheap list, to the close", V(), MOC),
    *[Variant("PF23", f"part alone: {k}", V(parts=(k,), least=1), MOC) for k in S.PARTS],
    Variant("PF23", "14:00", V(t=270), MOC),
    Variant("PF23", "14:30", V(t=300), MOC),
    Variant("PF23", "beyond 2.5 deviations", V(z=2.5), MOC),
    Variant("PF23", "ranks 1-600 under $20 (control)", V(where="low"), MOC),
    Variant("PF23", "ranks 601-1000", V(where="rest"), MOC),
    Variant("PF23", "with news, faded (control)", V(news=True), MOC),
    Variant("PF23", "next open", V(), NO),
    Variant("PF23", "next close", V(), NC),
    Variant("PF29", "buys only", V(only=1), MOC),
    Variant("LK65", "three of four gaps agree, 15 a side, ranks 1-1000", V(agree), MOC),
    Variant("LK65", "all four agree", V(agree, need=4), MOC),
    Variant("PF32", "ten sessions and today on one side", V(two_clocks), MOC),
    Variant("PF32", "the two disagree (control)", V(two_clocks, same=False), MOC),
]  # fmt: skip
