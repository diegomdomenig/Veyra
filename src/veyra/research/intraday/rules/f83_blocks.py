"""F83: a block sale leaves a dent that fills, a block purchase a mark that stays; blocks bought across
an industry's leaders reach its small names later.

Blocks (10,000 shares or $200,000, late reports excluded) are known per 5-minute bucket, not one by one:
"printed through the last price" becomes a bucket return of 10 bp the same way."""

import numpy as np

from . import Spec, Variant, extremes, hold, partial, ratio
from . import _flow_more as F
from . import _levels as L


def prints(D, side=-1, share=0.02, through=10.0, venue=None, trade=1, times=range(5, 356, 5), news=False,
           gap=60):  # fmt: skip
    """Net signed block volume of the last bucket over ``share`` of a normal day (``side`` 1 bought, -1 sold),
    with the price moving 10 bp that way, no news: ``trade`` (1: long). ``venue``: at least 80% of it
    on exchange (``lit``) or off (``trf``). An hour between two of a name."""
    adv = ratio(D.pre["adv"], D.pre["pc"])
    b, s, o = (D.flow[f] for f in ("blk_b", "blk_s", "blk_t"))
    last, out = np.full((D.D, D.N), -999), []
    for t in times:
        k = t // 5 - 1
        x = np.asarray(b[:, k], np.float64) - np.asarray(s[:, k], np.float64)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & (side * x > share * adv) & (t - last >= gap) & ~D.early[:, None]
            if ok.any():
                r = D.ret(t - 5, t)
                ok &= side * r * 1e4 > through
            if venue:
                q = ratio(
                    np.asarray(o[:, k], np.float64), np.asarray(b[:, k]) + np.asarray(s[:, k])
                )
                ok &= (q > 0.8) if venue == "trf" else (q < 0.2)
        d, j = np.nonzero(ok)
        w = L.split_news(D, d, j, t, news)
        d, j = d[w], j[w]
        last[d, j] = t
        out.append(D.frame(d, j, t, np.full(d.size, trade)))
    return L.concat(D, out)


def day_net(D, t=370, q=0.05):
    """The day's net signed blocks to 15:30 over a normal day's volume: top 5% bought, bottom 5% sold in the
    closing auction."""
    x = ratio(
        F.window(D, "blk_b", 0, 360) - F.window(D, "blk_s", 0, 360), D.pre["adv"] / D.pre["pc"]
    )
    x = extremes(np.where(D.top(1000), x, np.nan), q)
    d, j = np.nonzero(x)
    return D.frame(d, j, t, x[d, j])


def leaders(D, t=210, venue=None, unsigned=False, q=0.2):
    """At 13:00: per industry with 5 names in ranks 1-300, their net signed block dollars since the open over the
    normal gross ones; the smaller half of the top fifth of industries bought, of the bottom
    fifth sold. ``unsigned``: gross blocks over normal x the sign of the leaders' return."""
    b, s, o = (F.window(D, f, 0, t, 20) for f in ("blk_b", "blk_s", "blk_t"))
    g = b + s
    if venue == "lit":
        cut = np.where(g > 0, 1 - np.minimum(ratio(o, np.where(g > 0, g, 1)), 1), 1)
        b, s, g = b * cut, s * cut, g * cut
    norm = L.RD._past_moments(g, 20)[0][20:] * D.pre["pc"]
    net, g = (b - s)[20:] * D.pre["pc"], g[20:] * D.pre["pc"]
    big, r, sic = D.top(300), D.ret(0, t), D.pre["sic2"]
    out = np.zeros((D.D, D.N))
    for d in range(D.D):
        c = np.flatnonzero(big[d] & (sic[d] >= 0) & np.isfinite(net[d]) & np.isfinite(norm[d]))
        n = int(sic[d].max()) + 1
        k = np.bincount(sic[d, c], minlength=n) >= 5
        if k.sum() < 5:
            continue
        z = ratio(np.bincount(sic[d, c], (g if unsigned else net)[d, c], minlength=n),
                  np.bincount(sic[d, c], norm[d, c], minlength=n))  # fmt: skip
        if unsigned:
            z = z * np.sign(np.bincount(sic[d, c], np.nan_to_num(r[d, c]), minlength=n))
        e = extremes(np.where(k, z, np.nan)[None], q, least=5)[0]
        m = np.flatnonzero(D.pre["member"][d] & (sic[d] >= 0))
        for i in np.flatnonzero(e):
            w = m[sic[d, m] == i]
            w = w[D.pre["rank"][d, w] > np.median(D.pre["rank"][d, w])]
            out[d, w] = e[i]
    d, j = np.nonzero(out)
    return D.frame(d, j, t, out[d, j])


def two(n):
    return Spec(exit="close", days=n, width=2, hedge=None)


buys, near = (
    partial(prints, side=1),
    "bucket return in place of the print's distance to the last price",
)
sale = partial(prints, share=0.005)
VARIANTS = [
    Variant("FL72", "main: sales over 2% of a day, bought, 30 minutes", prints, hold(30, delay=1), near),
    Variant("FL72", "sales, 15 minutes", prints, hold(15, delay=1), near),
    Variant("FL72", "sales, to the close", prints, Spec(delay=1), near),
    Variant("FL72", "sales over 1%", partial(prints, share=0.01), hold(30, delay=1), near),
    Variant("FL72", "sales over 5%", partial(prints, share=0.05), hold(30, delay=1), near),
    Variant("FL72", "sales on exchange", partial(prints, venue="lit"), hold(30, delay=1), near),
    Variant("FL72", "sales off exchange", partial(prints, venue="trf"), hold(30, delay=1), near),
    Variant("FL72", "purchases over 2%, bought, 60 minutes", buys, hold(60, delay=1), near),
    Variant("TS71", "main: sales over 0.5%, bought, 60 minutes", sale, hold(60, width=3), near),
    Variant("TS71", "main: purchases over 0.5%, bought, to the close", partial(sale, side=1), Spec(), near),
    Variant("TS71", "purchases over 0.5%, 3 sessions", partial(sale, side=1), Spec(exit="close", days=3), near),
    Variant("TS71", "day's net blocks, close to next close", day_net, Spec(entry="moc", exit="close", days=1)),
    Variant("TS71", "day's net blocks, close to open", day_net, Spec(entry="moc", exit="open", days=1)),
    Variant("LL111", "main: leaders' blocks, small half, 2 sessions", leaders, two(2)),
    Variant("LL111", "to the close", leaders, Spec(width=2, hedge=None)),
    Variant("LL111", "5 sessions", leaders, two(5)),
    Variant("LL111", "blocks on exchange only", partial(leaders, venue="lit"), two(2)),
    Variant("LL111", "gross blocks x the leaders' return", partial(leaders, unsigned=True), two(2)),
]  # fmt: skip
