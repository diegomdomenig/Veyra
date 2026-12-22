"""F202 (round 4; PF37, CF35, FT39, FT21): the small daytime effects in one score, one order in the opening
auction, out in the closing auction. Equal weights and signs from the stories; the parts were seen in
the round-3 table on 2012-2021. ``CLUSTERS`` is version 2a of features.md, section 5.3, from eleven
clusters that exist as signals, not from all 323 theses."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector, sides
from . import _r4book as B
from . import _r4night as N


def book(D, parts=B.DAY, top=1500, q=0.05, shuffle=False, night=False, how="sum"):
    """``night``: held from the close before to the open instead, in the parts known then (control)."""
    s = B.equal(D, parts, top) if how != "sum" else B.add([B.day(D, k, top) for k in parts])
    if shuffle:
        s = B.shuffled(D, s)
    if how == "sign":  # one cluster: every name in which it speaks up
        with np.errstate(invalid="ignore"):
            x = np.where(np.abs(s) > 1 / 3, np.sign(s), 0)
    else:
        x = extremes(s, q)
    return N.put(D, x, N.T, True) if night else sides(D, x, -5)


def shorted(D, raw=False, news=None, lo=0, night=False):
    """Yesterday's short share of off-exchange volume beyond its norm and beyond what retail buying explains:
    the top 5% sold, the bottom 5% bought."""
    ok = D.top(2000, lo)
    if news is not None:
        ok &= N.news(D, -5) == news
    x = -extremes(np.where(ok, B.short_beyond_retail(D, raw), np.nan), 0.05)
    return N.put(D, x, N.T, True) if night else sides(D, x, -5)


S = sector
OC, NEXT = Spec(entry="moo"), Spec(entry="moo", exit="close", days=1)
NOON = Spec(entry="moo", exit="minute", at=150)
two = partial(book, parts=B.CLUSTERS, how="2a")
noise = tuple(k for k in B.CLUSTERS if k not in ("gap", "habit"))
VARIANTS = [
    Variant("PF37", "main: four parts, 5% tails, open to close", S(book), OC),
    *[Variant("PF37", f"part alone: {k}", S(partial(book, parts=(k,))), OC) for k in B.DAY if k != "dividend"],
    Variant("PF37", "shuffled within sectors (control)", S(partial(book, shuffle=True)), OC),
    Variant("PF37", "habit and risk held close to open (control)", partial(book, parts=("habit", "risk"), night=True), N.NO),
    Variant("PF37", "without gaps", S(partial(book, parts=("habit", "risk", "dividend"))), OC),
    Variant("PF37", "ranks 1-500", S(partial(book, top=500)), OC),
    Variant("PF37", "out at 12:00", S(book), NOON),
    Variant("FT39", "version 2a: eleven clusters, equal weights", S(two), OC),
    Variant("FT39", "2a shuffled within sectors (control)", S(partial(two, shuffle=True)), OC),
    Variant("FT39", "2a, 2% tails", S(partial(two, q=0.02)), OC),
    Variant("FT39", "2a, events only", S(partial(two, parts=noise)), OC),
    Variant("FT39", "2a, cluster alone: results", S(partial(two, parts=("results",), how="sign")), OC),
    Variant("FT39", "2a, cluster alone: company", S(partial(two, parts=("company",), how="sign")), OC),
    Variant("FT39", "2a, cluster alone: links", S(partial(two, parts=("links",), how="sign")), OC),
    Variant("FT21", "main: shorting beyond retail buying, open to the next close", S(shorted), NEXT),
    Variant("FT21", "the raw short share (control)", S(partial(shorted, raw=True)), NEXT),
    Variant("FT21", "without news", S(partial(shorted, news=False)), NEXT),
    Variant("FT21", "ranks 501-2000", S(partial(shorted, lo=500)), NEXT),
    Variant("FT21", "close to open", partial(shorted, night=True), N.NO),
]  # fmt: skip
