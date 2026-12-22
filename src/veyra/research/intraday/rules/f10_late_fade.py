"""F10: the move from 15:00 to 15:40 is price pressure: faded with a closing-auction order."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio, sector_rel, sides

T = 370


def fade(D, start=330, news=False, vol=(0.0, np.inf), q=0.05, lo=0, hi=1000):
    ok = D.top(hi, lo)
    s = ratio(sector_rel(D, D.ret(start, T)), D.vol(start, T, resid=True))
    if news is not None:
        d, j = np.nonzero(ok)
        has = np.zeros(ok.shape, bool)
        has[d, j] = D.news_count(d, j, 270, T) > 0
        ok = ok & (has == news)
    v = D.rvol(330, T)
    x = extremes(np.where(ok & (v >= vol[0]) & (v < vol[1]), s, np.nan), q)
    return sides(D, -x, T, z=s)


O = Spec(entry="moc", exit="open", days=1)  # noqa: E741
VARIANTS = [
    Variant("FL11", "main: from 15:00, no news, next open", fade, O),
    Variant("FL11", "next 10:00", fade, Spec(entry="moc", exit="minute", at=30, days=1)),
    Variant("FL11", "next close", fade, Spec(entry="moc", exit="close", days=1)),
    Variant("FL11", "from 14:00", partial(fade, start=270), O),
    Variant("FL11", "from 15:30", partial(fade, start=360), O),
    Variant("FL11", "news names (control)", partial(fade, news=True), O),
    Variant("FL11", "heavy volume", partial(fade, vol=(1.5, np.inf)), O),
    Variant("FL11", "light volume", partial(fade, vol=(0, 1.0)), O),
    Variant("FL11", "ranks 1001-2000", partial(fade, lo=1000, hi=2000), O),
]
