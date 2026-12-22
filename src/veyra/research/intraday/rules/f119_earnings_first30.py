"""F119: on a results day the first half hour sets the direction for the day."""

import numpy as np

from . import Spec, Variant, at, partial, sector
from . import _events as E


def go(D, w=30, z=1.0, flow=True, base="open", against=False, when="pre", top=1000, lo=0):
    """Names that reported before the open: the residual move of the first ``w`` minutes (``base``
    ``close``: with the gap) beyond ``z``, where the signed flow agrees (``flow``). ``against``:
    only where it runs against the gap."""
    d, j = E.cols(E.releases(D, when), "d", "j")
    _, s, _ = E.move(D, d, j, 0 if base == "open" else -1, w)
    k = (np.abs(s) >= z) & E.member(D, d, j, top, lo)
    if flow:
        k &= np.sign(D.ofi(0, w)[0][d, j]) == np.sign(s)
    if against:
        k &= D.opening("r_on", w)[d, j] * s < 0
    return D.frame(d[k], j[k], w, np.sign(s[k]), z=s[k])


main = sector(go)
VARIANTS = [
    Variant("EV54", "main: first 30 minutes with the flow, close", main, Spec()),
    Variant("EV54", "exit 12:00", main, at(150)),
    Variant("EV54", "exit 15:30", main, at(360)),
    Variant("EV54", "without the flow condition", sector(partial(go, flow=False)), Spec()),
    Variant("EV54", "gap and first 30 minutes", sector(partial(go, base="close")), Spec()),
    Variant("EV54", "against the gap", sector(partial(go, against=True)), Spec()),
    Variant("EV54", "first 60 minutes", sector(partial(go, w=60)), Spec()),
    Variant("EV54", "reported the evening before", sector(partial(go, when="post")), Spec()),
    Variant("EV54", "ranks 1001-2000", sector(partial(go, top=2000, lo=1000)), Spec()),
]
