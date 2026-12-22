"""F59: ETFs with overlapping holdings part for a while when a flow hits one of them."""

import numpy as np

from . import Spec, Variant, hold, partial
from . import _cross as X

# the less liquid one first
PAIRS = (("KBE", "KRE"), ("KBE", "XLF"), ("KRE", "XLF"), ("IBB", "XBI"), ("XOP", "XLE"), ("OIH", "XLE"),
         ("SMH", "XLK"), ("XLK", "QQQ"), ("XHB", "ITB"), ("DIA", "SPY"), ("LQD", "HYG"))  # fmt: skip


def fade(D, pairs=PAIRS, z=3.0, h=6, mover=None, half=True, rest=60, lo=30, hi=345):
    """The first of a pair against slope x the second over ``h`` buckets, beyond ``z``: back
    together, out when half has closed or at the close. ``mover``: only when the ``liquid`` one or
    the ``thin`` one had the larger move for its size."""
    out = []
    for y, x in pairs:
        f = X.fit(D, y, (x,), h=h)
        if f is None:
            continue
        with np.errstate(invalid="ignore"):
            on = np.abs(f.s) >= z
            if mover:
                on &= (np.abs(f.z[:, :, 1]) > np.abs(f.z[:, :, 0])) == (mover == "liquid")
        d, k = np.nonzero(X.spaced(on, rest, lo, hi))
        c = {"exit_t": X.halved(f, d, k)} if half else {}
        out.append(X.etf(D, y, d, 5 * (k + 1), -np.sign(f.e[d, k]), hedge=X.tag(d.size, x),
                         beta=f.b[d, 0], **c))  # fmt: skip
    return X.join(D, out)


def since_close(D, times=(90, 180, 270), z=2.5):
    """The same from the spread since the previous close, against its last 60 sessions at that time."""
    out = []
    for y, x in PAIRS:
        f = X.fit(D, y, (x,))
        if f is None:
            continue
        for t in times:
            r = D.ret(None, t)
            s = X.zpast(r[:, D.etf[y]] - f.b[:, 0] * r[:, D.etf[x]])
            with np.errstate(invalid="ignore"):
                out.append(
                    X.signal(D, y, np.where(np.abs(s) >= z, -s, 0), t, x, np.nan_to_num(f.b[:, 0]))
                )
    return X.join(D, out)


OUT = Spec(exit="minute", at=390)
VARIANTS = [
    Variant("LL66", "main: 30-minute spread beyond 3, half back or the close", fade, OUT),
    Variant(
        "LL66", "the liquid one moved, the thin one follows", partial(fade, mover="liquid"), OUT
    ),
    Variant("LL66", "the thin one moved, comes back", partial(fade, mover="thin"), OUT),
    Variant("LL66", "30 minutes", partial(fade, half=False), hold(30)),
    Variant("LL66", "to the next close", partial(fade, half=False), Spec(exit="close", days=1)),
    Variant("LL66", "beyond 4.5", partial(fade, z=4.5), OUT),
    Variant("LL66", "spread since the close, beyond 2.5, close", since_close, Spec()),
]
