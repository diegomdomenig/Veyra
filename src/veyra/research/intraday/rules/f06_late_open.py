"""F6: an opening auction that prints late was unbalanced; its gap overshoots."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio


def late(D, wait=2, z=1.0, news=False, side=-1, top=1000, heavy=0.0, by="gap"):
    """The minute after an auction later than ``wait`` minutes: against its gap less beta x SPY's move
    since the close. ``by="jump"``: against the auction's jump from the last trade elsewhere."""
    ot = D.at_open["open_t"]
    d, j = np.nonzero(D.top(top) & (ot > wait) & (ot <= 60) & D.at_open["open_ok"])
    t = ot[d, j].astype(np.int64)
    px = D.m.px
    spy = np.full(d.size, D.etf["SPY"])
    m = np.array(
        [np.asarray(px[a, b, max(c - 3, 0) : c])[-1] for a, b, c in zip(d, spy, t, strict=True)]
    )
    r_m = m / D.pre["pc"][d, spy] - 1
    g = D.at_open["r_on"][d, j] - np.nan_to_num(D.pre["beta"][d, j], nan=1.0) * r_m
    if by == "jump":
        before = np.full(d.size, np.nan)
        for i, (a, b, c) in enumerate(zip(d, j, t, strict=True)):
            q = np.asarray(px[a, b, : max(c - 1, 0)])
            q = q[np.isfinite(q)]
            if q.size:
                before[i] = q[-1]
        g = D.at_open["open"][d, j] / before - 1
    s = ratio(g, D.pre["sig_on"][d, j] * (1 if by == "gap" else 0.5))
    ok = (np.abs(s) > z) & ((D.news_count(d, j, None, t) > 0) == news)
    if heavy:
        ok &= ratio(D.at_open["open_vol"][d, j], D.pre["open_vol20"][d, j]) > heavy
    d, j, t, s = d[ok], j[ok], t[ok], s[ok]
    return D.frame(d, j, t, side * np.sign(s), z=s)


def V(thesis, name, fn, spec):
    return Variant(thesis, name, fn, spec, minutes=True)


VARIANTS = [
    V("FL30", "main: 2 minutes late, 1 unit, 30 minutes", late, hold(30)),
    V("FL30", "1 minute late", partial(late, wait=1), hold(30)),
    V("FL30", "5 minutes late", partial(late, wait=5), hold(30)),
    V("FL30", "10 minutes", late, hold(10)),
    V("FL30", "60 minutes", late, hold(60)),
    V("FL30", "with news, followed", partial(late, news=True, side=1), hold(30)),
    V("FL30", "auction over 3x", partial(late, heavy=3.0), hold(30)),
    V("TS34", "main: all 2000, 1.5 units", partial(late, z=1.5, top=2000), hold(30)),
    V("TS34", "to the close", partial(late, z=1.5, top=2000), Spec()),
    V("TS34", "against the auction's jump", partial(late, by="jump", top=2000), hold(30)),
]
