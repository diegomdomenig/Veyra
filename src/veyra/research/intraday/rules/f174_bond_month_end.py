"""F174: bond indices get longer at the end of the month, and their funds buy long bonds that afternoon."""

import numpy as np

from . import Spec, Variant, at, partial
from . import _calx as X
from ._macro import only


def extend(D, names=("TLT",), last=1, t=210, side=1, months=None, other=False):
    """Long at 13:00 on the ``last`` sessions of the month (``other``: on all the others)."""
    on = X.left(D) < last
    if other:
        on = ~on
    if months:
        on = on & np.isin(X.month(D), months)
    return X.place(D, np.where(on[:, None] & only(D, names), side, 0), t)


A, C = at(330, hedge=None), Spec(hedge=None)
VARIANTS = [
    Variant("FL55", "main: TLT, last session, 13:00 to 15:00", extend, A),
    Variant("FL55", "to 16:00", extend, C),
    Variant("FL55", "last 2 sessions", partial(extend, last=2), A),
    Variant("FL55", "refunding months", partial(extend, months=(2, 5, 8, 11)), A),
    Variant("FL55", "other months", partial(extend, months=(1, 3, 4, 6, 7, 9, 10, 12)), A),
    Variant("FL55", "reversal: from that close, 2 sessions", partial(extend, side=-1, t=370), Spec(entry="moc", exit="close", days=2, hedge=None)),
    Variant("FL55", "LQD and HYG", partial(extend, names=("LQD", "HYG")), A),
    Variant("FL55", "TLT, all other sessions (control)", partial(extend, other=True), A),
]  # fmt: skip
