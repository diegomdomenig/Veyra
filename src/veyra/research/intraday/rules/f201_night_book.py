"""F201 (round 4; PF36, CF34, LK66, PF49): every small overnight effect in one score, one order in the closing
auction, out in the opening auction. Equal weights; most parts and their signs were seen in the round-3 table
on 2012-2021. Hedged with SPY at the stock's overnight beta."""

import numpy as np

from . import Variant, extremes, partial
from . import _r4book as B
from . import _r4night as N
from ._r4night import NC, NO, T


def score(D, parts=B.NIGHT, top=1500):
    return B.add([B.night(D, k, top) for k in parts])


def grouped(D, top=1500):
    """The mean of the parts within each group, then the groups added."""
    out = []
    for g in B.GROUPS:
        x = np.stack([B.night(D, k, top) for k in g])
        n = np.isfinite(x).sum(axis=0)
        out.append(np.where(n > 0, np.nansum(x, axis=0) / np.maximum(n, 1), np.nan))
    return B.add(out)


def book(D, parts=B.NIGHT, top=1500, q=0.05, how="sum", shuffle=False):
    s = grouped(D, top) if how == "groups" else score(D, parts, top)
    if shuffle:
        s = B.shuffled(D, s)
    return N.put(D, extremes(s, q), T, True)


REST = tuple(k for k in B.NIGHT if k != "news")
VARIANTS = [
    Variant("PF36", "main: seven parts, 5% tails, close to open", book, NO),
    *[Variant("PF36", f"part alone: {k}", partial(book, parts=(k,)), NO) for k in B.NIGHT if k != "crowd"],
    Variant("PF36", "shuffled within sectors (control)", partial(book, shuffle=True), NO),
    Variant("PF36", "2% tails", partial(book, q=0.02), NO),
    Variant("PF36", "ranks 1-500", partial(book, top=500), NO),
    Variant("PF36", "without the news part", partial(book, parts=REST), NO),
    Variant("PF36", "with the no-news follow of F203", partial(book, parts=(*B.NIGHT, "big")), NO),
    Variant("PF36", "to the next close", book, NC),
    Variant("CF34", "groups count the same", partial(book, how="groups"), NO),
]  # fmt: skip
