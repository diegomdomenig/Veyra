"""F204 (round 4; PF45, FT32, NE68, CF25, LK36): a stock that slides 8% during the session is sold by
people who must; one that opens there was repriced. The subset (no news, not opened there) was seen
in TS60's table on 2012-2021. Hedged with the sector ETF at the name's beta to it."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio, sides
from . import _events as E
from . import _levels as L
from . import _more as M
from . import _r4night as N
from .f35_residual_reversion import own


def fell(D, lvl=0.92, above=0.96, price=10.0, top=1000, lo=0, news=False, wait=5, start=15, last=330,
         etf=(-9.0, 9.0), cap=None, up=False):  # fmt: skip
    """The first minute from ``start`` on that trades ``lvl`` of the previous close, in a stock that
    opened above ``above`` of it: bought ``wait`` minutes later. ``etf``: range of the sector ETF's return
    by then; ``cap``: only the first so many of the session; ``up``: the mirror, a rise, sold."""
    pc, o, g = D.pre["ref"], D.at_open["open"], -1 if up else 1
    lvl, above = (2 - lvl, 2 - above) if up else (lvl, above)
    x = np.asarray(D.b.high if up else D.b.low)
    with np.errstate(invalid="ignore"):
        far = np.fmax.reduce(x, axis=1) if up else np.fmin.reduce(x, axis=1)
        near = g * far <= g * lvl * pc
        d, j = np.nonzero(D.top(top, lo) & (pc > price) & (g * o > g * above * pc) & near)
        m = np.asarray((D.m.high if up else D.m.low)[d, j], np.float64)
        hit = g * m <= g * (lvl * pc)[d, j][:, None]
    q = hit.any(axis=1)
    k = hit.argmax(axis=1)
    t = k + 1 + wait
    q &= (k >= start) & (t <= last) & (D.at_open["open_t"][d, j] <= k)
    d, j, t = d[q], j[q], t[q]
    q = L.split_news(D, d, j, t, news)
    s = np.maximum(D.sector[d, j], 0)
    r = ratio(D.px[d, t // 5 - 1, s].astype(np.float64), D.pre["pc"][d, s]) - 1
    with np.errstate(invalid="ignore"):
        q &= (r > etf[0]) & (r <= etf[1])
    d, j, t = d[q], j[q], t[q]
    if cap:
        i = np.lexsort((j, t, d))
        d, j, t = d[i], j[i], t[i]
        q = np.arange(d.size) - np.searchsorted(d, d) < cap
        # those of the minute that fills the cap all count: nobody knows which comes first
        at_cap = np.full(D.D, 999)
        full = np.flatnonzero(np.arange(d.size) - np.searchsorted(d, d) == cap - 1)
        at_cap[d[full]] = t[full]
        q |= t == at_cap[d]
        d, j, t = d[q], j[q], t[q]
    return D.frame(d, j, t, np.full(d.size, g))


def opened(D, lo=0.90, hi=0.92, news=None, top=1000):
    """Bought at 09:35: opened between ``lo`` and ``hi`` of the previous close."""
    r = ratio(D.opening("open", 5), D.pre["ref"])
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (D.pre["pc"] > 10) & (r > lo) & (r <= hi)
    if news is not None:
        ok &= N.news(D, 5) == news
    return sides(D, ok.astype(float), 5)


def gapped(D, lvl=0.92, floor=0.0, news=True, top=2000):
    """At 09:25: the last pre-market price is under ``lvl`` of the previous close, with (without) news
    since then: sold in the opening auction."""
    r = ratio(E.premarket(D), D.pre["pc"])
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (D.pre["pc"] > 5) & (r <= lvl) & (r > floor)
    return sides(D, np.where(ok & (N.news(D, -5) == news), -1.0, 0), -5)


def clock(D, who="retail", times=4.0, calm=1.5, lo=15, hi=330, top=2000, marks=("rbuy", "rsell")):  # fmt: skip
    """A name 8% down now or yesterday, without news of its own: sells of ``who`` in five minutes over
    ``times`` their norm for the time of day (20 sessions; retail: with the other flow balanced), then
    back under ``calm`` within 15 minutes: bought, once a session. ``who`` other than retail: all sells less
    retail's, two ways of signing (see the fault noted in ``_r4book.flow3``) unless ``marks`` names the
    retail fields signed like the rest (``_flow_clean``)."""
    ok = D.top(top) & (D.pre["pc"] > 5) & ~D.early[:, None]
    yest = np.nan_to_num(L.hist(D, "ret", 1)[:-1]) < -0.08
    f = D.flow
    tot = np.zeros((4, D.D, D.N))
    hot, done, out = np.full((D.D, D.N), -999), np.zeros((D.D, D.N), bool), []
    for k in range(hi // 5):
        b, s, rb, rs = (np.asarray(f[n][:, k], np.float64) for n in ("buy", "sell", *marks))
        tot += np.nan_to_num(np.stack([b, s, rb, rs]))
        old = RD._flow_tail(D.year, marks[1], k, k + 1, 20)
        x = rs
        if who != "retail":
            old, x = RD._flow_tail(D.year, "sell", k, k + 1, 20) - old, s - rs
        norm = RD._roll(np.concatenate([old, x]), 20, 10)[20:]
        t, p = 5 * k + 5, D.px[:, k].astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = x / norm
            q = ok & (yest | (p < 0.92 * D.pre["ref"]))
            share = (tot[2] + tot[3]) / (tot[0] + tot[1])
            ob, os = b - rb, s - rs
            if who == "retail":
                h = (share > 0.10) & (np.abs(ob - os) < 0.2 * (ob + os))
            else:
                h = share <= 0.10
            now = q & ~done & (r < calm) & (t - hot <= 15)
            hot = np.where(q & h & (r > times) & (x * p > 20_000), t, hot)
        if t < lo:
            continue
        d, j = np.nonzero(now)
        w = ~E.own_news(D, d, j, t)
        d, j = d[w], j[w]
        done[d, j] = True
        out.append(D.frame(d, j, t, np.ones(d.size)))
    return L.concat(D, out)


def innocent(D, fell=True, day=0, z=1.5):
    """Text peers of the target of a short seller's report (down 5% by 15:40): those down ``z`` daily
    deviations against the market without news (``fell``), or not down (control), bought at the
    close, ``day`` sessions later."""
    e = E.once(M.ev(D, "+short").filter(M.pl.col("t") <= 330))
    d, j = E.cols(e, "d", "j")
    r = D.ret(None, N.T)
    with np.errstate(invalid="ignore"):
        q = r[d, j] < -0.05
    d, j = d[q], j[q]
    a, o, _ = D.linked(d, j, "tnic3", 10)
    s = ratio(D.resid(r, "SPY"), D.pre["sigma"])
    x = np.zeros((D.D, D.N))
    if a.size:
        x[d[a], o] = 1
    with np.errstate(invalid="ignore"):
        x *= (s < -z) if fell else (np.abs(s) < 0.5)
    x *= D.top(2000) & ~N.news(D, N.T)
    if day:
        x = np.vstack([np.zeros((day, D.N)), x[:-day]]) * D.pre["member"]
    return N.put(D, x, N.T)


D5 = Spec(entry="moc", exit="close", days=5)
NO, MIN = Spec(exit="open", days=1), {"minutes": True}


def F(**kw):
    return partial(own, fn=partial(fell, **kw))


VARIANTS = [
    Variant("PF45", "main: down 8% in the session, no news, to the close", F(), Spec(), **MIN),
    Variant("PF45", "with news (control)", F(news=True), Spec(), **MIN),
    Variant("PF45", "next open", F(), NO, **MIN),
    Variant("PF45", "ranks 1-500", F(top=500), Spec(), **MIN),
    Variant("PF45", "ranks 1001-2000", F(top=2000, lo=1000), Spec(), **MIN),
    Variant("PF45", "down 6%", F(lvl=0.94, above=0.97), Spec(), **MIN),
    Variant("PF45", "first 10 of a session", F(cap=10), Spec(), **MIN),
    Variant("PF45", "opened 8-10% down, bought 09:35 (control)", partial(own, fn=opened), Spec()),
    Variant("PF45", "mirror: up 8%, no news, sold", F(up=True), Spec(), **MIN),
    Variant("FT32", "sector ETF down under 3%", F(etf=(-0.03, 9.0)), Spec(), **MIN),
    Variant("FT32", "sector ETF down over 3%", F(etf=(-9.0, -0.03)), Spec(), **MIN),
    Variant("NE68", "news and 8% down before the open, sold in the auction", partial(own, fn=gapped), Spec(entry="moo")),
    Variant("NE68", "the same without news (control)", partial(own, fn=partial(gapped, news=False)), Spec(entry="moo")),
    Variant("CF25", "main: retail sells 4x then calm", partial(own, fn=clock), Spec()),
    Variant("CF25", "other sells 4x then calm (control)", partial(own, fn=partial(clock, who="other")), Spec()),
    Variant("LK36", "main: peers of a report's target, next session's close, 5 sessions", partial(innocent, day=1), D5),
    Variant("LK36", "from the same close", innocent, D5),
    Variant("LK36", "peers that did not fall (control)", partial(innocent, fell=False, day=1), D5),
]  # fmt: skip
