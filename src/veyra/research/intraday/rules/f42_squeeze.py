"""F42: forced covering in a heavily shorted stock runs into the close, spreads to other crowded
shorts, and is given back.

Short interest is published from January 2018; before, the top tenth by the short share of off-exchange
volume over 20 sessions stands in for it, a weak proxy (``_levels.crowded``)."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _levels as L


def _busy(D, x, t, vol):
    """The cells of ``x`` with a volume over ``vol`` times normal by ``t`` (``D.rvol`` of those cells only)."""
    d, j = np.nonzero(x)
    k = slice(0, t // 5)
    v = np.asarray(D.b.volume)[d, k, j].astype(np.float64) * np.asarray(D.b.vwap)[d, k, j]
    q = ratio(
        np.nansum(v, axis=1), np.nansum(np.asarray(D.dv20)[d, k, j], axis=1, dtype=np.float64)
    )
    out = np.zeros(x.shape, bool)
    with np.errstate(invalid="ignore"):
        out[d, j] = q > vol
    return out


def run_up(D, up=0.08, vol=3.0, crowd=True, news=None, retail=False):
    """(d, j, t) of the first 5-minute mark, 10:00-15:00, with a stock up 8% on 3 times the volume."""
    ok = D.top(2000) & ~D.early[:, None]
    c = L.crowded(D, level=0.15)
    ok &= c if crowd else ~c
    seen, out = np.zeros((D.D, D.N), bool), []
    for t in range(30, 331, 5):
        with np.errstate(invalid="ignore"):
            x = ok & ~seen & (D.ret(None, t) > up)
        d, j = np.nonzero(_busy(D, x, t, vol))
        seen[d, j] = True
        out.append(np.stack([d, j, np.full(d.size, t)]))
    d, j, t = np.concatenate(out, axis=1)
    k = L.split_news(D, d, j, t, news)
    if retail and d.size:
        f = np.cumsum(np.asarray(D.flow["rbuy"]) + np.asarray(D.flow["rsell"]), axis=1)[
            d, t // 5 - 1, j
        ]
        v = np.cumsum(np.nan_to_num(np.asarray(D.b.volume)), axis=1)[d, t // 5 - 1, j]
        with np.errstate(invalid="ignore"):
            k &= f > 0.15 * v
    return d[k], j[k], t[k]


def squeeze(D, **kw):
    d, j, t = run_up(D, **kw)
    return D.frame(d, j, t, np.ones(d.size))


def top_out(D, gap=0.03, **kw):
    """The session after such a day, when the stock gapped up another 3%: short from 10:00."""
    d, j, _ = run_up(D, **kw)
    m = np.zeros((D.D + 1, D.N), bool)
    m[d + 1, j] = True
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero(m[: D.D] & (D.opening("r_on", 30) > gap) & D.pre["member"])
    return D.frame(d, j, 30, -np.ones(d.size))


def morning(D, z=2.0, vol=2.5, news=None, t=90, enter=None, side=1, crowd=True):
    """At 11:00: a crowded short up 2 daily volatilities on 2.5 times the volume. ``enter``: decided
    later, for the closing auction."""
    ok = D.top(2000) & ~D.early[:, None]
    c = L.crowded(D, level=0.15)
    with np.errstate(invalid="ignore"):
        x = ok & (c if crowd else ~c) & (D.ret(None, t) > z * D.pre["sigma"]) & (D.rvol(0, t) > vol)
    d, j = np.nonzero(x)
    k = L.split_news(D, d, j, t, news)
    return D.frame(d[k], j[k], enter or t, np.full(k.sum(), side))


def contagion(D, up=0.10, vol=4.0, sector=True, second=False, calm=0.02):
    """When a crowded short is up 10% on 4 times the volume (10:00-14:30): the other crowded shorts of
    its sector up under 2%, to the close. ``second``: those that gained 3% since, sold at the
    close."""
    c = L.crowded(D) & ~D.early[:, None]
    seen, first, out = np.zeros((D.D, D.N), bool), np.zeros((D.D, D.N), np.int64), []
    for t in range(30, 301, 5):
        r = D.ret(None, t)
        with np.errstate(invalid="ignore"):
            hot = c & (r > up)
        hot = _busy(D, hot, t, vol)
        for d in np.flatnonzero(hot.any(axis=1)):
            s = np.unique(D.sector[d, hot[d]])
            with np.errstate(invalid="ignore"):
                x = c[d] & ~seen[d] & ~hot[d] & (r[d] < calm)
            if sector:
                x &= np.isin(D.sector[d], s[s >= 0])
            j = np.flatnonzero(x)
            seen[d, j], first[d, j] = True, t
            if not second:
                out.append(D.frame(np.full(j.size, d), j, t, np.ones(j.size)))
    if not second:
        return L.concat(D, out)
    d, j = np.nonzero(seen)
    p0 = D.px[d, first[d, j] // 5 - 1, j].astype(float)
    with np.errstate(invalid="ignore"):
        k = D.price(370)[d, j] / p0 - 1 > 0.03
    return D.frame(d[k], j[k], 370, -np.ones(k.sum()))


def breadth(D, t=90, z=2.0):
    """The crowded shorts together beat SPY by 2 deviations (of 60 sessions) by 11:00: all of them."""
    c = L.crowded(D) & ~D.early[:, None]
    e = np.where(c, D.ret(None, t) - D.ret(None, t)[:, [D.etf["SPY"]]], np.nan)
    n = np.isfinite(e).sum(axis=1)
    m = ratio(np.nansum(np.clip(e, -0.2, 0.2), axis=1), n)
    s = np.array(
        [m[d] / np.nanstd(m[max(d - 60, 0) : d]) if d >= 20 else np.nan for d in range(D.D)]
    )
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero(c & (s > z)[:, None])
    return D.frame(d, j, t, np.ones(d.size))


NO = Spec(exit="open", days=1)
W2 = Spec(width=2)


def back(n):
    return Spec(entry="moc", exit="close", days=n)


VARIANTS = [
    Variant("FL71", "main: up 8% on volume, to the close", squeeze, Spec()),
    Variant("FL71", "to the next open", squeeze, NO),
    Variant("FL71", "up 6%", partial(squeeze, up=0.06), Spec()),
    Variant("FL71", "up 12%", partial(squeeze, up=0.12), Spec()),
    Variant("FL71", "no news", partial(squeeze, news=False), Spec()),
    Variant("FL71", "with news", partial(squeeze, news=True), Spec()),
    Variant("FL71", "retail over 15% of volume", partial(squeeze, retail=True), Spec()),
    Variant("FL71", "names not crowded (control)", partial(squeeze, crowd=False), Spec()),
    Variant("FL71", "next morning's gap up, short 10:00 to close", top_out, Spec()),
    Variant("FL71", "the same, not crowded (control)", partial(top_out, crowd=False), Spec()),
    Variant("TS62", "main: 11:00, up 2 volatilities, to the close", morning, Spec()),
    Variant("TS62", "up 3 volatilities", partial(morning, z=3.0), Spec()),
    Variant("TS62", "no news", partial(morning, news=False), Spec()),
    Variant("TS62", "with news", partial(morning, news=True), Spec()),
    Variant("TS62", "names not crowded (control)", partial(morning, crowd=False), Spec()),
    Variant("TS62", "sold at that close, 3 sessions", partial(morning, enter=370, side=-1), back(3)),
    Variant("TS62", "sold at that close, not crowded (control)", partial(morning, enter=370, side=-1, crowd=False), back(3)),
    Variant("LL50", "main: other crowded shorts of the sector, to the close", contagion, W2),
    Variant("LL50", "any sector", partial(contagion, sector=False), W2),
    Variant("LL50", "after a 20% squeeze", partial(contagion, up=0.20), W2),
    Variant("LL50", "those that gained 3%, sold at the close, 2 sessions", partial(contagion, second=True), back(2)),
    Variant("LL50", "crowded shorts beat SPY by 11:00, to the close", breadth, W2),
]  # fmt: skip
