"""F85: a burst of signed intermarket sweeps marks a trader who is in a hurry."""

import numpy as np

from . import MAD, Spec, Variant, hold, partial, ratio
from . import _flow_more as F
from . import _levels as L


def sweeps(
    D, share=2.0, q=0.99, news=None, side=1, late=False, times=range(45, 331, 15), start=None
):
    """Every quarter hour, the first time of a name: net signed sweeps of the last 15 minutes over that window's normal
    volume, beyond the 99th percentile of 60 sessions, with sweeps ``share`` times their usual
    part of volume: with them. ``late``: only after a move of 3 units since the open the same way.
    ``start``: from this minute on instead of 15 minutes."""
    seen, out, w = np.zeros((D.D, D.N), bool), [], 60
    for t in times:
        a = t - 15 if start is None else start
        b, s, v = (
            F.window(D, "iso_b", a, t, w),
            F.window(D, "iso_s", a, t, w),
            F.bars(D, "volume", a, t, w),
        )
        x = b - s  # shares: the window's normal volume is a constant to the comparison with itself
        norm = L.RD._past_moments(v, w)[0]
        x = ratio(x, norm)
        x[:w] = ratio((b - s)[:w], np.nanmean(v[:w], axis=0))
        m = ratio(b + s, v)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & ~seen & ~D.early[:, None]
            if share:
                ok &= m[w:] > share * L.RD._past_moments(m, w)[0][w:]
            if late:
                r = ratio(D.ret(0, t), MAD * D.vol(0, t))
                ok &= r * np.sign(x[w:]) > 3
            ok &= np.abs(x[w:]) > F.past_quantile(np.abs(x), w, q, ok)
        d, j = np.nonzero(ok)
        k = L.split_news(D, d, j, t, news)
        d, j = d[k], j[k]
        seen[d, j] = True
        out.append(D.frame(d, j, t, side * np.sign(x[w:][d, j])))
    return L.concat(D, out)


def whole_day(D, side=1):
    """The day's net sweeps to 15:30, beyond their 99th percentile: decided at 15:40 for the close."""
    x = sweeps(D, share=0, times=(360,), start=0, side=side)
    return x.with_columns(t=L.pl.lit(370, L.pl.Int32))


VARIANTS = [
    Variant("TS70", "main: 99th percentile, sweep share 2x, 60 minutes", sweeps, hold(60)),
    Variant("TS70", "sweep share 1.5x", partial(sweeps, share=1.5), hold(60)),
    Variant("TS70", "any sweep share", partial(sweeps, share=0), hold(60)),
    Variant("TS70", "15 minutes", partial(sweeps, share=1.5), hold(15)),
    Variant("TS70", "to the close", partial(sweeps, share=1.5), Spec()),
    Variant("TS70", "no news", partial(sweeps, share=1.5, news=False), hold(60)),
    Variant("TS70", "with news", partial(sweeps, share=1.5, news=True), hold(60)),
    Variant(
        "TS70", "after a long move, faded", partial(sweeps, share=1.5, late=True, side=-1), hold(60)
    ),
    Variant("TS70", "whole day, close to open", whole_day, Spec(entry="moc", exit="open", days=1)),
    Variant(
        "TS70", "whole day, close to next close", whole_day, Spec(entry="moc", exit="close", days=1)
    ),
]
