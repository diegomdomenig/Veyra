"""F11: limit-on-close orders away from the 15:40 price fill only when the auction dislocates."""

import numpy as np

from . import MAD, Spec, Variant, partial

T = 370


def loc(D, k=2.0, w=30, unit=1.0, top=2000, quiet=None, event=False):
    """A buy ``k`` volatilities of a normal last ``w`` minutes (times ``unit``) below the 15:40
    price and a sell above it. ``quiet``: no news since this minute. ``event``: only expiries,
    month ends and index days."""
    p = D.price(T)
    v = k * unit * D.vol(390 - w, 390)
    ok = D.top(top) & np.isfinite(p) & (v > 0)
    if event:
        c = D.cal
        ok &= (c["opex"] | c["month_end"] | c["russell"] | c["msci"]).to_numpy()[:, None]
    d, j = np.nonzero(ok)
    if quiet is not None:
        no = D.news_count(d, j, quiet, T) == 0
        d, j = d[no], j[no]
    sd = np.repeat([1, -1], d.size)
    d, j = np.tile(d, 2), np.tile(j, 2)
    return D.frame(d, j, T, sd, limit=p[d, j] * (1 - sd * v[d, j]))


O = Spec(entry="loc", exit="open", days=1)  # noqa: E741
M10 = Spec(entry="loc", exit="minute", at=30, days=1)
C = Spec(entry="loc", exit="close", days=1)
ts = partial(loc, k=2.5, w=20, unit=MAD, top=1000, quiet=330)
VARIANTS = [
    Variant("FL12", "main: 2 sigma, next open", loc, O),
    Variant("FL12", "next 10:00", loc, M10),
    Variant("FL12", "next close", loc, C),
    Variant("FL12", "3 sigma", partial(loc, k=3.0), O),
    Variant("FL12", "no news since noon", partial(loc, quiet=150), O),
    Variant("FL12", "event days, no news", partial(loc, quiet=150, event=True), O),
    Variant("TS88", "main: 2.5 units, no news, next open", ts, O),
    Variant("TS88", "next 10:00", ts, M10),
    Variant("TS88", "3.5 units", partial(loc, k=3.5, w=20, unit=MAD, top=1000, quiet=330), O),
    Variant("TS88", "event days", partial(loc, k=2.5, w=20, unit=MAD, top=1000, quiet=330, event=True), O),
]  # fmt: skip
