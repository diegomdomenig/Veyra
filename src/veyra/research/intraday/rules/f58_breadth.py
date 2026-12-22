"""F58: a cap-weighted index can rise on a few names while most fall: the index moves towards them."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio, sides, to_sector
from . import _cross as X


def breadth(D, top=1000, lo=0, how="count"):
    """(D, 78) share of the tier's names above their open (``volume``: weighted by dollars traded),
    or above the session's average price (``vwap``)."""
    key = f"_breadth_{top}_{lo}_{how}"
    if key not in D.__dict__:
        ok = D.top(top, lo)
        c = np.flatnonzero(ok.any(axis=0))
        ok = ok[:, None, c]
        p = D.px[:, :, c]
        v = np.nan_to_num(np.asarray(D.b.volume[:, :, c]))
        q = np.nan_to_num(np.asarray(D.b.vwap[:, :, c]))
        if how == "vwap":
            ref = ratio(np.cumsum(v * q, axis=1), np.cumsum(np.where(q > 0, v, 0), axis=1))
        else:
            o = np.where(D.at_open["open_t"][:, c] <= 5, D.at_open["open"][:, c], np.nan)
            ref = np.where(np.isfinite(o), o, np.asarray(D.b.open[:, 0, c]))[:, None]
        w = np.cumsum(v * q, axis=1) if how == "volume" else np.ones(p.shape, np.float32)
        with np.errstate(invalid="ignore"):
            use = ok & np.isfinite(p) & np.isfinite(ref)
            D.__dict__[key] = ratio((w * (use & (p > ref))).sum(axis=2), (w * use).sum(axis=2))
    return D.__dict__[key]


def against(D, times=(90, 210, 300), z=2.0, name="SPY", hedge=None, change=False, w=60, **kw):
    """Breadth less what the index's own return implies (60 sessions, same time of day), beyond ``z``:
    the index the way breadth points. ``change``: both over the last hour instead of since the open."""
    b, c, out = breadth(D, **kw), D.etf[name], []
    for t in times:
        k = t // 5 - 1
        y = b[:, k] - (b[:, k - 12] if change else 0.5)
        x = D.ret(t - 60 if change else 0, t)[:, c]
        A = np.stack([np.ones(D.D), x], axis=1)[:, None]
        f, sd = X.roll_fit(y[:, None], A, w)
        s = ratio(y - (f * A[:, 0]).sum(axis=1), sd)
        with np.errstate(invalid="ignore"):
            out.append(X.signal(D, name, np.where(np.abs(s) >= z, s, 0), t, hedge))
    return X.join(D, out)


def extreme(D, times=range(90, 301, 30), drop=0.10, side=None, name="SPY", ew=False):
    """SPY within 0.1 daily volatilities of its session high while the share of names above their
    average price has fallen by ``drop`` since its last high at least 30 minutes ago: short; the
    mirror at lows. ``side``: only highs (-1) or lows (1). ``ew``: the average name's last hour less
    SPY's beyond 2 instead, followed."""
    c, out = D.etf[name], []
    if ew:
        for t in times:
            r = np.where(D.top(1000), np.clip(D.ret(t - 60, t), -0.1, 0.1), np.nan)
            s = X.zpast(np.nanmean(r, axis=1) - D.ret(t - 60, t)[:, c])
            with np.errstate(invalid="ignore"):
                out.append(X.signal(D, name, np.where(np.abs(s) >= 2, s, 0), t))
        return X.join(D, out)
    b = breadth(D, how="vwap")
    hi, lo = (
        np.nan_to_num(np.asarray(x[:, :, c], np.float64), nan=np.nan) for x in (D.b.high, D.b.low)
    )
    sd = D.pre["sigma"][:, c]
    for sg, x in ((-1, hi), (1, -lo)):  # at lows: the same rule upside down
        if side is not None and sg != side:
            continue
        top = np.fmax.accumulate(x, axis=1)
        new = np.zeros(x.shape, bool)
        new[:, 0] = True
        with np.errstate(invalid="ignore"):
            new[:, 1:] = x[:, 1:] > top[:, :-1]
        last = np.maximum.accumulate(np.where(new, np.arange(x.shape[1]), 0), axis=1)
        for t in times:
            k = t // 5 - 1
            p = D.price(t)[:, c] * (1 if sg < 0 else -1)
            then = b[np.arange(D.D), last[:, k - 6]]
            with np.errstate(invalid="ignore"):
                near = top[:, k] - p <= 0.1 * sd * np.abs(p)
                div = (then - b[:, k] if sg < 0 else b[:, k] - then) > drop
            out.append(X.signal(D, name, np.where(near & div, sg, 0), t))
    return X.join(D, out)


def narrow(D, t=150, z=2.0, news=False, trade="members", side=1):
    """At ``t``: a sector ETF's return since the close less the average of its members under the median
    market value, beyond ``z`` of its own past. ``news``: whether one of the three heaviest members has
    any; the small members towards the ETF, against it (``trade`` ``etf``: the ETF towards them, against SPY)."""
    r, cap = D.ret(None, t), np.where(D.top(2000), D.pre["mcap"], np.nan)
    x = np.zeros((D.D, D.N))
    for c in np.unique(D.sector[D.sector >= 0]):
        m = np.where(D.sector == c, cap, np.nan)
        ok = np.isfinite(m).sum(axis=1) >= 20
        with np.errstate(all="ignore"):
            small = m < np.nanmedian(np.where(ok[:, None], m, 0), axis=1)[:, None]
        s = r[:, c] - np.nanmean(np.where(small, np.clip(r, -0.2, 0.2), np.nan), axis=1)
        s = X.zpast(s)
        top = np.argsort(-np.nan_to_num(m), axis=1, kind="stable")[:, :3]
        d = np.repeat(np.arange(D.D), 3)
        has = (D.news_count(d, top.ravel(), None, t) > 0).reshape(-1, 3).any(axis=1)
        with np.errstate(invalid="ignore"):
            on = ok & (np.abs(s) >= z)
        if news is not None:
            on &= has == news
        if trade == "etf":
            x[on, c] = -np.sign(s[on])
        else:
            x[small & on[:, None]] = np.broadcast_to(np.sign(s)[:, None], x.shape)[
                small & on[:, None]
            ]
    f = sides(D, x * side, t)
    if trade == "etf" or not f.height:
        return f
    return to_sector(D, f)


own = Spec(hedge=None)
S90 = hold(90, hedge=None)
VARIANTS = [
    Variant("LL80", "main: 11:00, 13:00, 14:30, SPY to the close", against, own),
    Variant("LL80", "change over the last hour", partial(against, change=True), own),
    Variant("LL80", "IWM against SPY, ranks 1001-2000", partial(against, name="IWM", hedge="SPY", top=2000, lo=1000), Spec()),
    Variant("LL80", "IWM alone, ranks 1001-2000", partial(against, name="IWM", top=2000, lo=1000), own),
    Variant("LL80", "weighted by dollars traded", partial(against, how="volume"), own),
    Variant("TS21", "main: new extreme without breadth, 90 minutes", extreme, S90),
    Variant("TS21", "to the close", extreme, own),
    Variant("TS21", "at highs only (short)", partial(extreme, side=-1), S90),
    Variant("TS21", "at lows only (long)", partial(extreme, side=1), S90),
    Variant("TS21", "average name against SPY, last hour, 90 minutes", partial(extreme, ew=True), S90),
    Variant("LL82", "main: 12:00, no news on the heavyweights, small members follow", narrow, Spec()),
    Variant("LL82", "with news on them (should not follow)", partial(narrow, news=True), Spec()),
    Variant("LL82", "no news, ETF towards the members", partial(narrow, trade="etf"), Spec()),
    Variant("LL82", "14:30, no news", partial(narrow, t=300), Spec()),
]  # fmt: skip
