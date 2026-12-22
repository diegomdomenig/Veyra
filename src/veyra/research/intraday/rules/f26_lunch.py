"""F26: midday moves on thin volume come back."""

import numpy as np

from . import MAD, Spec, Variant, at, hold, partial, ratio, sector
from . import _levels as L
from ._macro import fomc, only
from .f25_rout import IDX, SECT


def fade(D, times=range(135, 241, 15), w=30, z=2.5, vol=(0.0, 1.5), news=120, to="sector", side=-1,
         limit=False, counter=False, etf=False):  # fmt: skip
    """At each of ``times``: the last ``w`` minutes' residual return beyond ``z`` volatilities on
    relative volume in ``vol``, without news for ``news`` minutes (None: since the previous
    close); the first a name has. ``limit``: at the last price for 3 minutes. ``counter``: against
    the morning's direction."""
    seen, out = np.zeros((D.D, D.N), bool), []
    for t in times:
        r = D.ret(t - w, t)
        s = ratio(r, D.vol(t - w, t)) if etf else ratio(D.resid(r, to), D.vol(t - w, t, resid=True))
        v = D.rvol(t - w, t)
        with np.errstate(invalid="ignore"):
            x = (np.abs(s) > z) & (v >= vol[0]) & (v < vol[1]) & ~seen & ~D.early[:, None]
            x &= only(D, IDX + SECT) if etf else D.top(1000)
            if counter:
                x &= np.sign(D.ret(0, t - w)) == -np.sign(r)
        if etf:
            f = fomc(D)
            x &= ~((f > t - w) & (f <= t))[:, None]
        d, j = np.nonzero(x)
        if not etf:
            q = L.quiet(D, d, j, t, news)
            d, j = d[q], j[q]
        seen[d, j] = True
        c = {"z": s[d, j]}
        if limit:
            c |= {"limit": D.price(t)[d, j], "expire": np.full(d.size, t + 3)}
        out.append(D.frame(d, j, t, side * np.sign(s[d, j]), **c))
    return L.concat(D, out)


def P(**kw):
    return sector(partial(fade, limit=True, **kw))


LIM = hold(45, entry="limit")
stock = partial(fade, times=(240,), w=90, z=2 * MAD, vol=(0.0, 1.0), news=None, to="SPY")
index = partial(fade, times=(240,), w=90, z=1.5 * MAD, vol=(0.0, 1.1), etf=True)
VARIANTS = [
    Variant("FL85", "main: 2.5 sigma, limit at the last price, 45 minutes", P(), LIM),
    Variant("FL85", "at the market", sector(fade), hold(45)),
    Variant("FL85", "at the market, to the close", sector(fade), Spec()),
    Variant("FL85", "2 sigma, limit", P(z=2.0), LIM),
    Variant("FL85", "3 sigma, limit", P(z=3.0), LIM),
    Variant("FL85", "10:30-11:30 (control)", P(times=range(60, 121, 15)), LIM),
    Variant("FL85", "14:30-15:15 (control)", P(times=range(300, 346, 15)), LIM),
    Variant("FL85", "volume over 3x, faded (control)", sector(partial(fade, vol=(3.0, np.inf))), hold(45)),
    Variant("TS58", "main: 12:00-13:30 under normal volume, to 15:00", stock, at(330)),
    Variant("TS58", "to the close", stock, Spec()),
    Variant("TS58", "3 units", partial(stock, z=3 * MAD), at(330)),
    Variant("TS58", "volume over 2x, faded (control)", partial(stock, vol=(2.0, np.inf)), at(330)),
    Variant("TS8", "main: ETFs, 12:00-13:30, to 15:00", index, at(330, hedge=None)),
    Variant("TS8", "to the close", index, Spec(hedge=None)),
    Variant("TS8", "1 unit", partial(index, z=MAD), at(330, hedge=None)),
    Variant("TS8", "against the morning", partial(index, counter=True), at(330, hedge=None)),
    Variant("TS8", "volume over 1.1x, faded (control)", partial(index, vol=(1.1, np.inf)), at(330, hedge=None)),
]  # fmt: skip
