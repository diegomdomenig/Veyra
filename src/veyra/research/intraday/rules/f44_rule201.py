"""F44: a stock falls 10% below its previous close and short sales are restricted: it bounces."""

import numpy as np

from . import Spec, Variant, hold, partial


def trigger(D, lvl=0.90, floor=None, news=None, wait=1, first=5, crowded=False, gapped=False):
    """The first minute after 09:35 whose low is at or below ``lvl`` of the previous close, in a
    stock that opened above it. ``floor``: only if the low stays above this share until then and
    the 10% level is never reached that minute (the placebo). ``gapped``: stocks that opened below,
    bought at 09:35."""
    ok = D.top(2000)
    o, pc = D.at_open["open"], D.pre["ref"]
    if gapped:
        d, j = np.nonzero(ok & (D.opening("open", 5) <= lvl * pc))
        t = np.full(d.size, 5)
    else:
        # only names whose 5-minute lows reach the level are read by the minute
        with np.errstate(invalid="ignore"):
            near = np.nanmin(np.asarray(D.b.low), axis=1) <= lvl * pc
            d, j = np.nonzero(ok & (o > lvl * pc) & near)
        low = np.asarray(D.m.low[d, j], np.float64)
        with np.errstate(invalid="ignore"):
            hit = low <= (lvl * pc)[d, j][:, None]
        hit[:, :first] &= False
        q = hit.any(axis=1) & ~(low[:, :first] <= (lvl * pc)[d, j][:, None]).any(axis=1)
        k = hit.argmax(axis=1)
        if floor is not None:  # the restriction is not on yet when we decide
            run = np.fmin.accumulate(low, axis=1)[np.arange(d.size), np.minimum(k + wait, 389)]
            q &= run > (floor * pc)[d, j]
        d, j, t = d[q], j[q], k[q] + 1 + wait
        q = D.at_open["open_t"][d, j] <= t - wait  # it had opened, above the level
        d, j, t = d[q], j[q], t[q]
    if news is not None:
        has = D.news_count(d, j, None, t) > 0
        d, j, t = d[has == news], j[has == news], t[has == news]
    if crowded:
        q = D.pre["borrow"][d, j] > 0.01
        d, j, t = d[q], j[q], t[q]
    q = t < 380
    return D.frame(d[q], j[q], t[q], np.ones(q.sum()))


ND = Spec(exit="close", days=1)
M = {"minutes": True}
VARIANTS = [
    Variant("TS60", "main: no news, to the close", partial(trigger, news=False), Spec(), **M),
    Variant("TS60", "news, to the close", partial(trigger, news=True), Spec(), **M),
    Variant("TS60", "all, to the close", trigger, Spec(), **M),
    Variant("TS60", "no news, 60 minutes", partial(trigger, news=False), hold(60), **M),
    Variant("TS60", "no news, next close", partial(trigger, news=False), ND, **M),
    Variant("TS60", "news, next close", partial(trigger, news=True), ND, **M),
    Variant("TS60", "opened below the level, to the close", partial(trigger, gapped=True), Spec(), **M),
    Variant("TS60", "crowded shorts, to the close", partial(trigger, crowded=True), Spec(), **M),
    Variant("TS60", "placebo: down 8% but not 10%, to the close", partial(trigger, lvl=0.92, floor=0.90), Spec(), **M),
    Variant("TS60", "placebo without news, to the close", partial(trigger, lvl=0.92, floor=0.90, news=False), Spec(), **M),
]  # fmt: skip
