"""F45: a stock reopens after a trading pause at a stretched price and comes back, unless there is news.

No halt flags exist (the tape's reopening prints are too few to be a complete list): a pause is 5 or more minutes
without a trade, after a fast move, in a name that normally makes 50 trades or more per 5 minutes and that
traded in each of the 5 minutes before. A halt of exactly 5 minutes that starts and ends within a
minute leaves only 4 empty ones (``gap`` 4). From April 2013, when limit-up limit-down began. Minute
prices are averages: the reopening print itself is not seen."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio, sector

START = np.datetime64("2013-04-08")


def pauses(D, move=0.04, gap=5, usual=50):
    """Columns d, j, i0 (last minute before), i1 (first minute after), p0, p1 (their prices), pre (return of the
    5 minutes to i0), n (which pause of the session)."""
    key = f"_pauses_{usual}"
    if key not in D.__dict__:
        ok = D.top(2000) & ~D.early[:, None] & (D.dates >= START)[:, None]
        with np.errstate(invalid="ignore", divide="ignore"):
            rng = np.asarray(D.b.high) / np.asarray(D.b.low) - 1
            step = np.abs(D.px[:, 1:] / D.px[:, :-1] - 1)
        # only names that moved fast somewhere are read by the minute
        fast = (np.nan_to_num(rng) > 0.015).any(axis=1) | (np.nan_to_num(step) > 0.015).any(axis=1)
        d, j = np.nonzero(ok & fast & (np.nanmedian(np.asarray(D.tr20), axis=1) >= usual))
        out = []
        for a in range(0, d.size, 20_000):
            dd, jj = d[a : a + 20_000], j[a : a + 20_000]
            p, on = np.asarray(D.m.px[dd, jj], np.float64), np.asarray(D.m.volume[dd, jj]) > 0
            i = np.arange(390)
            last = np.maximum.accumulate(np.where(on, i, -1), axis=1)
            r, k = np.nonzero(on[:, 1:] & (i[1:] - last[:, :-1] > 4) & (last[:, :-1] >= 5))
            k = k + 1
            i0 = last[r, k - 1]
            full = np.cumsum(on, axis=1)
            q = full[r, i0] - full[r, i0 - 5] == 5
            r, k, i0 = r[q], k[q], i0[q]
            pre = p[r, i0] / p[r, i0 - 5] - 1
            out.append(np.stack([dd[r], jj[r], i0, k, p[r, i0], p[r, k], pre]))
        D.__dict__[key] = np.concatenate(out, axis=1) if out else np.zeros((7, 0))
    x = D.__dict__[key]
    x = x[:, (np.abs(x[6]) > move) & (x[3] - x[2] > gap)]
    d, j, i0, i1 = (x[q].astype(np.int64) for q in range(4))
    cell, n = d * D.N + j, np.zeros(d.size, np.int64)
    for q in range(1, d.size):  # rows are in order of name-day and time
        n[q] = n[q - 1] + 1 if cell[q] == cell[q - 1] else 0
    return d, j, i0, i1, x[4], x[5], x[6], n


def reopen(
    D, move=0.04, news=False, further=0.02, side=-1, wait=1, first=0, to=0, second=None, gap=5
):
    """``wait`` minutes after trading resumes: against the move from before the pause to the reopening, when it went a
    ``further`` 2% the same way (None: whatever it did, against the fast move). ``news``: with, or without,
    an item from an hour before the pause to now. ``to``: pauses after rises (1) or falls (-1)."""
    d, j, i0, i1, p0, p1, pre, n = pauses(D, move, gap)
    t = i1 + wait
    has = D.news_count(d, j, i0 - 60, t) > 0
    s = np.sign(pre)
    k = (i0 >= first) & (t < 370)
    if news is not None:
        k &= has == news
    if further is not None:
        k &= s * (p1 / p0 - 1) > further
    if to:
        k &= s == to
    if second is not None:
        k &= (n > 0) == second
    return D.frame(d[k], j[k], t[k], side * s[k])


def jump(D, least=0.03, news=False, side=-1, gap=5):
    """Two minutes after the first print: against a reopening jump of 3% or more, whatever came before."""
    d, j, i0, i1, p0, p1, _, _ = pauses(D, 0.0, gap)
    g, t = p1 / p0 - 1, i1 + 2
    k = (np.abs(g) >= least) & (t < 370) & ((D.news_count(d, j, i0 - 60, t) > 0) == news)
    return D.frame(d[k], j[k], t[k], side * np.sign(g[k]))


def fair(D, z=2.0, news=False, side=-1, limit=False, gap=5):
    """Two minutes after: the average price of the reopening against the price before the pause moved by the
    mean of beta x the sector ETF and beta x the closest text peers over the pause; an overshoot of 2
    deviations (30 minutes) in the direction of the pre-pause move is faded. ``limit``: at the last price, for 3 minutes."""
    d, j, i0, i1, p0, _, pre, _ = pauses(D, 0.05, gap)
    k = (D.pre["rank"][d, j] < 1000) & (i1 < 360) & (D.sector[d, j] >= 0)
    d, j, i0, i1, p0, pre = (x[k] for x in (d, j, i0, i1, p0, pre))
    if not d.size:
        return D.frame([], [], 0, [])
    r = np.arange(d.size)
    p, v = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    a = np.where(np.isfinite(p), v, 0)
    q = np.nan_to_num(p) * a
    p1 = (q[r, i1] + q[r, i1 + 1]) / (a[r, i1] + a[r, i1 + 1])

    def over(dd, jj, a0, a1):  # a name's move from minute a0 to a1, last prices carried
        k0, k1 = np.maximum(a0 // 5 - 1, 0), a1 // 5 - 1  # complete buckets on both ends
        return D.px[dd, k1, jj].astype(float) / D.px[dd, k0, jj].astype(float) - 1

    t = i1 + 2
    e = D.pre["beta_sec"][d, j] * over(d, D.sector[d, j], i0, t)
    src, o, _ = D.linked(d, j, "tnic3", 5)
    if src.size:
        m = (
            D.pre["beta"][d[src], j[src]]
            / D.pre["beta"][d[src], o]
            * over(d[src], o, i0[src], t[src])
        )
        g = np.isfinite(m) & (np.abs(m) < 0.5)
        n = np.bincount(src[g], minlength=d.size)
        peer = ratio(np.bincount(src[g], m[g], minlength=d.size), n)
        e = np.where(n > 0, (np.nan_to_num(e) + peer) / 2, e)
    s = np.sign(pre)
    vol = np.sqrt(6 * np.asarray(D.rvr, np.float64)[d, np.minimum(i1 // 30, 12), j])
    k = s * (p1 / (p0 * (1 + np.nan_to_num(e))) - 1) / vol > z
    if news is not None:
        k &= (D.news_count(d, j, i0 - 60, t) > 0) == news
    c = (
        {
            "limit": np.where(np.isfinite(p[r, i1 + 1]), p[r, i1 + 1], p[r, i1])[k],
            "expire": t[k] + 3,
        }
        if limit
        else {}
    )
    return D.frame(d[k], j[k], t[k], side * s[k], **c)


def V(thesis, name, fn, spec, note=""):
    return Variant(thesis, name, fn, spec, note, minutes=True)


M1 = {"width": 1}
any5 = partial(reopen, move=0.05, further=None)
VARIANTS = [
    V("FL68", "main: no news, 2% further, faded 30 minutes", reopen, hold(30)),
    V("FL68", "10 minutes", reopen, hold(10)),
    V("FL68", "60 minutes", reopen, hold(60)),
    V("FL68", "with news, followed 60 minutes", partial(reopen, news=True, side=1), hold(60)),
    V("FL68", "not in the first 15 minutes", partial(reopen, first=15), hold(30)),
    V("FL68", "a second pause", partial(reopen, second=True), hold(30)),
    V("FL68", "4 empty minutes, no news", partial(reopen, gap=4), hold(30)),
    V("FL68", "4 empty minutes, with news, followed 60 minutes", partial(reopen, news=True, side=1, gap=4), hold(60)),
    V("TS61", "main: 5% before, no news, faded 30 minutes", any5, hold(30, **M1)),
    V("TS61", "with news, followed 30 minutes", partial(any5, news=True, side=1), hold(30, **M1)),
    V("TS61", "5 minutes later", partial(any5, wait=6), hold(30, **M1)),
    V("TS61", "after rises", partial(any5, to=1), hold(30, **M1)),
    V("TS61", "after falls", partial(any5, to=-1), hold(30, **M1)),
    V("TS61", "to the close", any5, Spec(width=1)),
    V("TS61", "4 empty minutes, no news", partial(any5, gap=4), hold(30, **M1)),
    V("TS61", "4 empty minutes, with news, followed", partial(any5, news=True, side=1, gap=4), hold(30, **M1)),
    V("EV28", "main: news halt, jump of 3% faded 30 minutes", sector(partial(jump, news=True)), hold(30)),
    V("EV28", "no news, jump of 3% faded 30 minutes", sector(jump), hold(30)),
    V("EV28", "news halt, 10 minutes", sector(partial(jump, news=True)), hold(10)),
    V("EV28", "news halt, to the close", sector(partial(jump, news=True)), Spec()),
    V("EV28", "news halt, jump of 10%", sector(partial(jump, news=True, least=0.10)), hold(30)),
    V("EV28", "4 empty minutes, news", sector(partial(jump, news=True, gap=4)), hold(30)),
    V("LL115", "main: overshoot of peers' value, no news, 20 minutes", sector(fair), hold(20, width=2)),
    V("LL115", "limit at the last price", sector(partial(fair, limit=True)), hold(20, width=2, entry="limit")),
    V("LL115", "60 minutes", sector(fair), hold(60, width=2)),
    V("LL115", "with news, followed", sector(partial(fair, news=True, side=1)), hold(20, width=2)),
    V("LL115", "4 empty minutes, no news", sector(partial(fair, gap=4)), hold(20, width=2)),
]  # fmt: skip
