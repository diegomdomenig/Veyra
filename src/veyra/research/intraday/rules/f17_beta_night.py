"""F17: high-beta stocks earn at night and lose by day."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector_rel, sides
from ._macro import only, release_day, vix_rank

HIGH, LOW = ("IWM", "XBI", "SMH"), ("XLU", "XLP")


def book(D, side=1, t=370, neutral=False, skip=False, vix=None, by="beta", w=0.2):
    """Top against bottom fifth of beta within sector. ``neutral``: each name hedged by its beta."""
    ok = D.top(1000)
    x = extremes(sector_rel(D, np.where(ok, D.pre[by], np.nan), ok), w) * side
    if skip:  # no night before an 08:30 release
        nxt = np.append(release_day(D)[1:], False)
        x = np.where(nxt[:, None], 0, x)
    if vix is not None:
        x = np.where(((vix_rank(D) > 0.5) == vix)[:, None], x, 0)
    return sides(D, x, t, **({"beta": np.nan_to_num(D.pre["beta"], nan=1.0)} if neutral else {}))


def etf(D, side=1, t=370):
    x = np.where(only(D, HIGH), side / 3, np.where(only(D, LOW), -side / 2, 0))
    return sides(
        D, np.broadcast_to(x, (D.D, D.N)), t, weight=np.abs(np.broadcast_to(x, (D.D, D.N)))
    )


def night(**kw):
    return Spec(entry="moc", exit="open", days=1, **kw)


day = Spec(entry="moo", hedge=None)
VARIANTS = [
    Variant("LL72", "main: night, dollar neutral", book, night(hedge=None)),
    Variant("LL72", "night, beta neutral", partial(book, neutral=True), night()),
    Variant("LL72", "day reversed, dollar neutral", partial(book, side=-1, t=-5), day),
    Variant("LL72", "ETFs, night", etf, night(hedge=None)),
    Variant("LL72", "ETFs, day reversed", partial(etf, side=-1, t=-5), day),
    Variant("FL25", "main: day reversed, beta neutral", partial(book, side=-1, t=-5, neutral=True), Spec(entry="moo")),
    Variant("FL25", "night, no release next morning", partial(book, skip=True), night(hedge=None)),
    Variant("FL25", "idiosyncratic night: volatility, beta neutral", partial(book, by="sigma", neutral=True), night()),
    Variant("FL25", "volatility, day reversed, beta neutral", partial(book, by="sigma", side=-1, t=-5, neutral=True), Spec(entry="moo")),
    Variant("TS94", "main: night, VIX above its median", partial(book, vix=True), night(hedge=None)),
    Variant("TS94", "night, VIX below its median", partial(book, vix=False), night(hedge=None)),
]  # fmt: skip
