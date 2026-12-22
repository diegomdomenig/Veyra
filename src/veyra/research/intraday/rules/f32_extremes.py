"""F32: yesterday's high and low, the 52-week high and the pre-market range: a quiet first touch
stalls, a break on volume runs, a break that falls back is a trap.

The extended-hours buckets hold last prices, not highs: the pre-market range (TS35) is that of its
5-minute closes. TS35 reads minute averages as minute closes."""

import numpy as np

from . import MAD, Spec, Variant, at, hold, partial, ratio
from . import _levels as L
from .f31_round import reach

YEAR = 252


def lvl(D, what, side):
    """(D, N) the level above (``side`` 1) or below."""
    n = {"day": 1, "20": 20, "60": 60, "year": YEAR}[what]
    return L.past(D, "high", n, "max") if side > 0 else L.past(D, "low", n, "min")


def touch(D, what="year", sides=(1,), first=30):
    """The first touch of the level after 10:00, without news and on under twice the volume: a limit
    there against it (at that minute's extreme when it went through, so that the order rests), for 30
    minutes."""
    out = []
    for s in sides:
        d, j, x = reach(D, lvl(D, what, s), s, D.top(1000), 0.0005)
        m = np.asarray((D.m.high if s > 0 else D.m.low)[d, j], np.float64)
        with np.errstate(invalid="ignore"):
            hit = s * (m - x[:, None] * (1 - s * 0.0005)) >= -1e-6 * x[:, None]
        t = hit.argmax(axis=1) + 1
        q = hit.any(axis=1) & (t > first) & (t <= 330)
        d, j, x, t = d[q], j[q], x[q], t[q]
        x = s * np.maximum(s * x, s * m[q][np.arange(d.size), t - 1])
        with np.errstate(invalid="ignore"):
            q = L.quiet(D, d, j, t) & (L.rvol_at(D, d, j, t, 15) < 2)
        d, j, x, t = d[q], j[q], x[q], t[q]
        out.append(
            D.frame(d, j, t, np.full(d.size, -s), limit=x, expire=t + 30, stop=x * (1 + s * 0.005))
        )
    return L.concat(D, out)


def breaks(D, what="day", sides=(1, -1), by=0.0, vol=2.0, t0=15, t1=330, stop=None, narrow=False,
           near=None, stale=0, top=1000, placebo=False):  # fmt: skip
    """The first 5-minute close beyond the level by ``by``, in a stock that opened inside; taken when that
    bucket trades over ``vol`` times normal. ``stop``: this share of the average range back inside.
    ``narrow``: yesterday's range the smallest of 7. ``near``: opened within this of the level.
    ``stale``: no new extreme in the last so many sessions. ``placebo``: levels as far from the open."""
    lv = {s: lvl(D, what, s) for s in sides}
    o = D.at_open["open"]
    if placebo:
        lv = {s: 2 * o - lvl(D, what, -s) for s in sides}
    ok = D.top(top) & ~D.early[:, None]
    if narrow:
        g = ratio(L.hist(D, "high", 7) - L.hist(D, "low", 7), L.hist(D, "ref", 7))[:-1]
        ok &= np.array([g[d + 6] <= np.fmin.reduce(g[d : d + 7], axis=0) for d in range(D.D)])
    A = L.atr(D) * D.pre["ref"]
    seen, out = {s: np.zeros((D.D, D.N), bool) for s in sides}, []
    fresh = {}
    if stale:
        for s in sides:  # the extreme is older than ``stale`` sessions
            r = L.past(D, "high", stale, "max") if s > 0 else L.past(D, "low", stale, "min")
            with np.errstate(invalid="ignore"):
                fresh[s] = s * (lv[s] - r) > 1e-6 * r
    for b in L.walk(D, 0, t1 // 5 - 1):
        opened = D.at_open["open_t"] <= b.t
        for s, x in lv.items():
            with np.errstate(invalid="ignore"):
                hit = ~seen[s] & (s * (b.c - x * (1 + s * by)) > 0)
                go = hit & ok & opened & (b.rv > vol) & (s * (x - o) > 0) & (b.t > t0)
                if near:
                    go &= s * (x / o - 1) < near
            if stale:
                go &= fresh[s]
            seen[s] |= hit
            d, j = np.nonzero(go)
            c = {} if stop is None else {"stop": (x - s * stop * A)[d, j]}
            out.append(D.frame(d, j, b.t, np.full(d.size, s), **c))
    return L.concat(D, out)


def at_close(D, **kw):
    """The day's breaks to 15:40, entered in the closing auction."""
    x = breaks(D, t1=370, **kw)
    return x.with_columns(t=L.pl.lit(370, L.pl.Int32))


def rejected(D, near=0.002):
    """A 52-week high not made for 20 sessions: the first 5-minute high within 0.2% of it with the close
    still below: short."""
    x = lvl(D, "year", 1)
    r = L.past(D, "high", 20, "max")
    seen, out = np.zeros((D.D, D.N), bool), []
    for b in L.walk(D, 0, 65):
        with np.errstate(invalid="ignore"):
            hit = ~seen & (b.h >= x * (1 - near))
            go = hit & D.top(2000) & (b.c < x) & (b.h <= x) & (x > r * (1 + 1e-6)) & (b.t > 5)
        seen |= hit
        d, j = np.nonzero(go)
        out.append(D.frame(d, j, b.t, np.full(d.size, -1)))
    return L.concat(D, out)


def premarket(D, sides=(1, -1), news=None, gap=False, fail=False):
    """Names whose pre-market trades over 1% of a normal day: 09:35-11:00, the first minute beyond the
    pre-market range, opened inside, on twice the normal volume: with it, stop at the VWAP. ``fail``:
    came within 0.1% of it and then a minute below the opening price: against it."""
    c, v = np.asarray(D.m.ext_close[:, :, :66]), np.asarray(D.m.ext_volume[:, :, :66])
    big = np.isfinite(c) & (v >= 500)
    dv = np.nansum(np.where(np.isfinite(c), c * v, 0), axis=2)
    ok = D.top(2000) & (dv > 0.01 * D.pre["adv"]) & ~D.early[:, None]
    o, out = D.at_open["open"], []
    for s in sides:
        f = np.fmax if s > 0 else np.fmin
        x = f.reduce(np.where(big, c, np.nan), axis=2).astype(np.float64)
        d, j, x = reach(D, x, s, ok & (big.sum(axis=2) >= 5), 0.001 if fail else 0.0)
        p, w = (
            np.asarray(D.m.px[d, j, :91], np.float64),
            np.asarray(D.m.volume[d, j, :91], np.float64),
        )
        n = np.repeat(np.asarray(D.dv20[d, :19, j], np.float64), 5, axis=1)[:, :91] / 5
        o1, r = o[d, j], np.arange(d.size)
        with np.errstate(invalid="ignore"):
            if fail:
                h = np.asarray((D.m.high if s > 0 else D.m.low)[d, j, :91], np.float64)
                close = np.maximum.accumulate(s * (h - x[:, None] * (1 - s * 0.001)) >= 0, axis=1)
                hit = close & (s * (p - o1[:, None]) < 0)
                gone = np.maximum.accumulate(s * (p - x[:, None]) > 0, axis=1)
                hit &= ~gone
            else:
                hit = s * (p - x[:, None]) > 0
            k = hit.argmax(axis=1)
            q = hit.any(axis=1) & (k >= 5) & (D.at_open["open_t"][d, j] <= k)
            if not fail:
                q &= (w * p)[r, k] > 2 * n[r, k]
            if gap:
                q &= s * (o1 / D.pre["pc"][d, j] - 1) > 0
        v0 = np.where(np.isfinite(p), w, 0)
        vw = ratio(np.cumsum(v0 * np.nan_to_num(p), axis=1), np.cumsum(v0, axis=1))[r, k]
        q &= L.split_news(D, d, j, k + 1, news)
        c0 = {} if fail else {"stop": np.where(s * (p[r, k] - vw) > 0, vw, np.nan)[q]}
        out.append(D.frame(d[q], j[q], k[q] + 1, np.full(q.sum(), -s if fail else s), **c0))
    return L.concat(D, out)


def spring(D, side=1, vol=2.0, yday=False, target=False):
    """A session low at least 90 minutes old, the price since within 1.5 units of it; it breaks by 0.1 to
    0.5 average ranges on twice the volume and a 5-minute close within 10 minutes is back above it:
    bought, stop at the flush. ``side`` -1: the mirror at the high."""
    s = side
    A = L.atr(D) * D.pre["ref"]
    lows, highs, rvs, B, was = [], [], [], {}, {}
    low = np.full((D.D, D.N), np.nan)  # through bucket ``upto`` - 1
    upto = 0
    ok, seen, out = D.top(1000) & ~D.early[:, None], np.zeros((D.D, D.N), bool), []
    y = lvl(D, "day", -s)
    for b in L.walk(D, 0, 71):
        lows.append(b.l if s > 0 else -b.h)  # mirrored prices: always a low
        highs.append(b.h if s > 0 else -b.l)
        rvs.append(b.rv)
        B = {q: x for q, x in B.items() if q == b.k - 1} | {
            b.k: b
        }  # the rest would fill the memory
        if b.k < 20:
            continue
        for f in () if yday else (b.k - 1, b.k):  # the low 90 minutes before, the range since
            if f in was:
                continue
            for q in range(upto, f - 18):
                low = np.fmin(low, lows[q])
            upto = f - 18
            since, top = lows[f - 18], highs[f - 18]
            for q in range(f - 17, f):
                since, top = np.fmin(since, lows[q]), np.fmax(top, highs[q])
            with np.errstate(invalid="ignore"):
                u = 1.5 * MAD * D.vol(5 * (f - 18), 5 * f) * np.abs(low)
                was = {f - 1: was.get(f - 1), f: (low, (since >= low) & (top - low < u))}
        lows[b.k - 20] = highs[b.k - 20] = None
        for lag in (0, 1):  # the bucket of the flush: this one or the one before
            f = b.k - lag
            if yday:
                lv = s * y
                with np.errstate(invalid="ignore"):
                    calm = (B[f].lo0 if s > 0 else -B[f].hi0) > lv
            else:
                lv, calm = was[f]
            with np.errstate(invalid="ignore"):
                deep = lv - np.fmin(lows[f], lows[b.k])
                x = ok & ~seen & calm & (lows[f] < lv) & (deep > 0.1 * A) & (deep < 0.5 * A)
                x &= (s * b.c > lv) & (rvs[f] > vol)
                if lag:
                    x &= s * B[f].c <= lv
            d, j = np.nonzero(x)
            seen[d, j] = True
            c = {"stop": (s * np.fmin(lows[f], lows[b.k]))[d, j]}
            if target:
                w = b.vwap[d, j]
                c["target"] = np.where(s * (w - b.c[d, j]) > 0, w, np.nan)
            out.append(D.frame(d, j, b.t, np.full(d.size, s), **c))
    return L.concat(D, out)


def trap(D, what="day", sides=(1, -1), trend=False, vol=1.2, target=True):
    """The price passes the level by under 0.3 average ranges on under 1.2 times the volume, and within
    15 minutes a minute is back inside: against the break, stop at the day's extreme, target the VWAP.
    ``what`` ``hour``: the first hour's range. ``trend``: only against the last 20 sessions' trend."""
    A, out = L.atr(D) * D.pre["ref"], []
    o = D.at_open["open"]
    for s in sides:
        if what == "hour":
            z = D.b.high if s > 0 else D.b.low
            x = (np.fmax if s > 0 else np.fmin).reduce(z[:, :12], axis=1).astype(np.float64)
            m = (np.fmax if s > 0 else np.fmin).reduce(z[:, 12:], axis=1)
            with np.errstate(invalid="ignore"):
                d, j = np.nonzero(D.top(1000) & (s * (m - x) > 0))
            x, first = x[d, j], 60
        else:
            d, j, x = reach(D, lvl(D, what, s), s, D.top(1000))
            first = 1
        hi = np.asarray((D.m.high if s > 0 else D.m.low)[d, j], np.float64)
        p, v = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
        i, r = np.arange(390), np.arange(d.size)
        with np.errstate(invalid="ignore"):
            hit = (s * (hi - x[:, None]) > 1e-6 * x[:, None]) & (i >= first)
            a = hit.argmax(axis=1)
            back = (s * (p - x[:, None]) < 0) & (i > a[:, None]) & (i <= a[:, None] + 15)
        b = back.argmax(axis=1)
        t = np.maximum(b + 1, 5 * (a // 5 + 1))
        q = hit.any(axis=1) & back.any(axis=1) & (t <= 330) & (t > 5)
        e = np.where(i < t[:, None], s * hi, np.nan)
        top = s * np.fmax.reduce(e, axis=1, initial=np.nan)
        rv = ratio(np.asarray(D.b.volume)[d, a // 5, j] * p[r, a], np.asarray(D.dv20)[d, a // 5, j])
        with np.errstate(invalid="ignore"):
            q &= (s * (top - x) < 0.3 * A[d, j]) & (rv < vol) & (s * (x - o[d, j]) > 0)
            q &= D.at_open["open_t"][d, j] <= t
            if trend:
                r20 = np.array(
                    [
                        np.prod(1 + np.nan_to_num(L.hist(D, "ret", 20)[k : k + 20]), axis=0)
                        for k in range(D.D)
                    ]
                )
                q &= s * (r20[d, j] - 1) < 0
        use = np.where((i < t[:, None]) & np.isfinite(p), v, 0)
        vw = ratio((use * np.nan_to_num(p)).sum(axis=1), use.sum(axis=1))
        c = {"stop": top[q]}
        if target:
            # only one still ahead of the last price
            k = np.where((i < t[:, None]) & np.isfinite(p), i, 0).max(axis=1)
            with np.errstate(invalid="ignore"):
                c["target"] = np.where(s * (p[r, k] - vw) > 0, vw, np.nan)[q]
        out.append(D.frame(d[q], j[q], t[q], np.full(q.sum(), -s), **c))
    return L.concat(D, out)


def V(thesis, name, fn, spec, minutes=False, note=""):
    return Variant(thesis, name, fn, spec, note, minutes=minutes)


year = partial(breaks, what="year", sides=(1,), by=0.003, vol=3.0)
high = partial(breaks, what="year", sides=(1,), vol=1.5, near=0.03, stale=20, top=2000)
LIM = hold(30, entry="limit")
VARIANTS = [
    V("FL81", "main: 52-week high, quiet touch faded, 30 minutes", touch, LIM, True),
    V("FL81", "yesterday's high, quiet touch faded", partial(touch, what="day"), LIM, True),
    V("FL81", "yesterday's low, quiet touch bought", partial(touch, what="day", sides=(-1,)), LIM, True),
    V("FL81", "52-week high broken on volume, to close", year, Spec()),
    V("FL81", "52-week high broken, next open", year, Spec(exit="open", days=1)),
    V("FL81", "yesterday's high broken on 3x, to close", partial(year, what="day"), Spec()),
    V("FL81", "yesterday's low broken on 3x, to close", partial(year, what="day", sides=(-1,)), Spec()),
    V("TS49", "main: yesterday's range broken, to close", partial(breaks, stop=0.25), Spec()),
    V("TS49", "no stop", breaks, Spec()),
    V("TS49", "before 11:00", partial(breaks, t1=90), Spec()),
    V("TS49", "after yesterday's narrow range", partial(breaks, narrow=True), Spec()),
    V("TS49", "next open", breaks, Spec(exit="open", days=1)),
    V("TS49", "3 sessions", breaks, Spec(exit="close", days=3)),
    V("TS49", "placebo levels", partial(breaks, placebo=True), Spec()),
    V("TS51", "main: 52-week high broken, 5 sessions", high, Spec(exit="close", days=5)),
    V("TS51", "same close", high, Spec()),
    V("TS51", "entered at that close, 5 sessions", partial(at_close, what="year", sides=(1,), vol=1.5, near=0.03, stale=20, top=2000),
      Spec(entry="moc", exit="close", days=5)),
    V("TS51", "60-day high, 5 sessions", partial(high, what="60"), Spec(exit="close", days=5)),
    V("TS51", "first touch rejected, short 60 minutes", rejected, hold(60)),
    V("TS35", "main: pre-market range broken, to 12:00", premarket, at(150), True),
    V("TS35", "to the close", premarket, Spec(), True),
    V("TS35", "with news", partial(premarket, news=True), at(150), True),
    V("TS35", "no news", partial(premarket, news=False), at(150), True),
    V("TS35", "in the gap's direction", partial(premarket, gap=True), at(150), True),
    V("TS35", "failed at it, against, to the close", partial(premarket, fail=True), Spec(), True),
    V("TS53", "main: flushed low bought back, 2 hours", spring, hold(120)),
    V("TS53", "to the close", spring, Spec()),
    V("TS53", "mirror at the high", partial(spring, side=-1), hold(120)),
    V("TS53", "yesterday's low", partial(spring, yday=True), hold(120)),
    V("TS53", "any volume", partial(spring, vol=0.0), hold(120)),
    V("TS53", "target the VWAP", partial(spring, target=True), hold(120)),
    V("TS50", "main: failed break of yesterday's range, 2 hours", trap, hold(120), True),
    V("TS50", "to the close, no target", partial(trap, target=False), Spec(), True),
    V("TS50", "2 hours, no target", partial(trap, target=False), hold(120), True),
    V("TS50", "20-day extremes", partial(trap, what="20"), hold(120), True),
    V("TS50", "against the 20-day trend", partial(trap, trend=True), hold(120), True),
    V("TS50", "first hour's range", partial(trap, what="hour"), hold(120), True),
]  # fmt: skip
