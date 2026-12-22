"""F77: retail buying spreads from the name in the headlines to the names mentioned with it, and fades the next day.

Themes are news co-mentions among names with a high retail share; Benzinga's thematic labels are not used."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, extremes, partial, ratio, sides


def retail_share(D, w=20):
    """(D, N) retail prints over all signed volume in the previous ``w`` sessions."""
    if "_rshare" not in D.__dict__:
        s = {}
        for f in ("rbuy", "rsell", "buy", "sell"):
            now = np.nansum(np.asarray(D.flow[f]), axis=1, dtype=np.float64)
            x = np.concatenate([np.nan_to_num(RD._flow_tail(D.year, f, 0, 78, w)), now])
            s[f] = RD._roll(x, w, w // 2)[w:]
        D.__dict__["_rshare"] = ratio(s["rbuy"] + s["rsell"], s["buy"] + s["sell"])
    return D.__dict__["_rshare"]


def oib(D, t=360):
    """(D, N) retail buys less sells over their sum, from the open to ``t``."""
    b, s = (
        np.nansum(np.asarray(D.flow[f][:, : t // 5]), axis=1, dtype=np.float64)
        for f in ("rbuy", "rsell")
    )
    return ratio(b - s, b + s)


def followers(D, jump=0.08, vol=5.0, share=0.25, side=1, confirm=False, times=range(30, 271, 10)):
    """(d, name, t) names in the top fifth by retail share mentioned with a leader of the same kind that is up by
    ``jump`` since the open on ``vol`` times its volume, and up less than ``share`` of that themselves. ``side`` -1: leaders
    that fell, and names that have not. ``confirm``: with more retail buying than selling so far."""
    r = np.where(D.top(2000), retail_share(D), np.nan)
    heavy = extremes(r, 0.2) == 1
    led, done, out = np.zeros((D.D, D.N), bool), np.zeros((D.D, D.N), bool), []
    for t in times:
        m = side * D.ret(0, t)
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero(heavy & (m >= jump) & (D.rvol(0, t) >= vol) & ~led)
        led[d, j] = True
        a, o, _ = D.linked(d, j, "news_bz", 10)
        if not a.size:
            continue
        with np.errstate(invalid="ignore"):
            ok = (
                heavy[d[a], o]
                & (m[d[a], o] < share * m[d[a], j[a]])
                & ~led[d[a], o]
                & ~done[d[a], o]
            )
            if confirm:
                ok &= side * oib(D, t)[d[a], o] > 0
        u = (
            np.unique(np.stack([d[a][ok], o[ok]], axis=1), axis=0)
            if ok.any()
            else np.zeros((0, 2), np.int64)
        )
        done[u[:, 0], u[:, 1]] = True
        out.append(np.column_stack([u, np.full(len(u), t)]))
    return np.concatenate(out).astype(np.int64) if out else np.zeros((0, 3), np.int64)


def follow(D, side=1, **kw):
    x = followers(D, side=side, **kw)
    return D.frame(x[:, 0], x[:, 1], x[:, 2], np.full(len(x), side))


def tired(D, least=0.04, t=370):
    """At 15:40: the followers that have gained ``least`` since their leader's signal, sold short."""
    x = followers(D)
    p = np.array([D.px[d, u // 5 - 1, j] for d, j, u in x], float)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = D.price(t)[x[:, 0], x[:, 1]] / p - 1 >= least
    return D.frame(x[k, 0], x[k, 1], t, np.full(k.sum(), -1))


def peers_buy(D, kind="news_bz", plain=False, lo=0, own=False, t=370):
    """At 15:40: names by the average retail imbalance (to 15:30) of their ten closest names in ``kind``, less what
    their own imbalance and day's return explain (``plain``: as it is): top against bottom tenth. ``own``: by their
    own imbalance (control)."""
    ok, me = D.top(2000), oib(D)
    d, j = np.nonzero(ok)
    a, o, _ = D.linked(d, j, kind, 10)
    v = me[d[a], o]
    k = np.isfinite(v)
    n = np.bincount(a[k], minlength=d.size)
    y = np.full(ok.shape, np.nan)
    y[d, j] = np.where(n >= 3, ratio(np.bincount(a[k], v[k], minlength=d.size), n), np.nan)
    if own:
        y = np.where(ok, me, np.nan)
    elif not plain:
        x = np.stack([np.ones(ok.shape), me, D.ret(None, t)], axis=2)
        use = np.isfinite(y) & np.isfinite(x).all(axis=2)
        for i in range(D.D):
            if use[i].sum() > 50:
                A, q = np.clip(x[i, use[i]], -1, 1), y[i, use[i]]
                y[i, use[i]] = q - A @ np.linalg.lstsq(A, q, rcond=None)[0]
        y = np.where(use, y, np.nan)
    return sides(D, extremes(np.where(D.top(2000, lo), y, np.nan)), t)


def M(n, **kw):
    return Spec(entry="moc", exit="close", days=n, hedge=None, **kw)


VARIANTS = [
    Variant("LL45", "main: followers bought, to the close", follow, Spec()),
    Variant("LL45", "60 minutes", follow, Spec(exit="hold", hold=60)),
    Variant(
        "LL45",
        "more retail buying than selling in the follower",
        partial(follow, confirm=True),
        Spec(),
    ),
    Variant("LL45", "leaders that fell, followers sold", partial(follow, side=-1), Spec()),
    Variant(
        "LL45",
        "second leg: followers up 4%, short, next close",
        tired,
        Spec(entry="moc", exit="close", days=1),
    ),
    Variant("LL108", "main: peers' retail buying, own removed, 2 sessions", peers_buy, M(2)),
    Variant(
        "LL108", "to the next open", peers_buy, Spec(entry="moc", exit="open", days=1, hedge=None)
    ),
    Variant("LL108", "5 sessions", peers_buy, M(5)),
    Variant("LL108", "own part kept, 2 sessions", partial(peers_buy, plain=True), M(2)),
    Variant("LL108", "correlated names, 2 sessions", partial(peers_buy, kind="corr"), M(2)),
    Variant("LL108", "ranks 301-2000, 2 sessions", partial(peers_buy, lo=300), M(2)),
    Variant("LL108", "own retail buying, 2 sessions (control)", partial(peers_buy, own=True), M(2)),
]
