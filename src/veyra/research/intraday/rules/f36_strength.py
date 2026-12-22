"""F36: in a market sell-off, stocks that hold up have a buyer and lead afterwards; illiquid names
that merely have not traded catch up (LL64)."""

import numpy as np

from . import MAD, Spec, Variant, extremes, hold, partial, ratio
from . import _levels as L


def triggers(z, times, gap=390):
    """(d, t) of the times at which ``z`` (len(times), D) is true, ``gap`` minutes apart at least."""
    out, last = [], np.full(z.shape[1], -999)
    for i, t in enumerate(times):
        d = np.flatnonzero(z[i] & (t - last >= gap))
        last[d] = t
        out += [(int(a), t) for a in d]
    return sorted(out)


def _spy(D, w, times):
    i = D.etf["SPY"]
    s = np.stack([ratio(D.ret(t - w, t), D.vol(t - w, t))[:, i] for t in times])
    return np.where(D.early, np.nan, s)


def _beta(D, d, j):
    return np.nan_to_num(D.pre["beta"][d, j], nan=1.0)


def dip(D, z=2 * MAD, e=1.5 * MAD, up=False, long_only=False, news=None):
    """SPY falls 2 units in 30 minutes (10:30-14:30, the first of the day); 15 minutes later, if its last
    five were not down: names that beat beta by 1.5 of their own units bought, those behind sold.
    ``up``: the mirror after a rally."""
    times, g = range(60, 301, 5), -1 if up else 1
    s, i, out = _spy(D, 30, times), D.etf["SPY"], []
    with np.errstate(invalid="ignore"):
        hit = triggers(g * s < -z, times)
    for t in sorted({t for _, t in hit}):
        day = np.array([d for d, q in hit if q == t])
        day = day[g * D.ret(t + 10, t + 15)[day, i] >= 0]
        r = ratio(D.resid(D.ret(t - 30, t), "SPY"), D.vol(t - 30, t, resid=True))
        x = np.zeros((D.D, D.N))
        with np.errstate(invalid="ignore"):
            x[day] = np.where(r > e, 1, np.where((r < -e) & (not long_only), -1, 0))[day]
        d, j = np.nonzero(x * D.top(1000))
        k = L.split_news(D, d, j, t + 15, news)
        d, j = d[k], j[k]
        out.append(D.frame(d, j, t + 15, x[d, j], beta=_beta(D, d, j)))
    return L.concat(D, out)


def strong(D, move=1.5, news=False, flow=False, up=False, q=0.05, vol=1.5, t=370):
    """At 15:40 with SPY down 1.5 daily volatilities: names up on the day, in the top 5% by residual
    return since the open, on 1.5 times the volume, without news: bought in the auction.
    ``up``: names down on strong days, sold. ``flow``: the day's signed flow agrees."""
    g, i = -1 if up else 1, D.etf["SPY"]
    r = D.ret(None, t)
    day = g * r[:, i] < -move * D.pre["sigma"][:, i]
    s = ratio(D.resid(D.ret(0, t)), D.vol(0, t, resid=True))
    x = extremes(np.where(D.top(1000) & day[:, None], s, np.nan), q)
    with np.errstate(invalid="ignore"):
        x = np.where((x == g) & (g * r > 0) & (D.rvol(0, t) > vol), g, 0)
        if flow:
            x = np.where(g * D.ofi(0, t)[0] > 0, x, 0)
    d, j = np.nonzero(x)
    k = L.split_news(D, d, j, t, news)
    return D.frame(d[k], j[k], t, x[d[k], j[k]])


def _together(D, times, w=60):
    """(times, D) average correlation of the 5-minute returns of the 100 largest names over the last
    ``w`` minutes, and its 95th percentile over the 60 sessions before (at least 20)."""
    p = D.px.astype(np.float64)
    r = ratio(p[:, 1:], p[:, :-1]) - 1
    n, big = w // 5, D.top(100)
    c = np.full((len(times), D.D), np.nan)
    for d in range(D.D):
        if D.early[d]:
            continue
        y = np.nan_to_num(r[d][:, big[d]])
        for i, t in enumerate(times):
            q = y[t // 5 - 1 - n : t // 5 - 1]
            q = ratio(q - q.mean(axis=0), q.std(axis=0))
            q = q[:, np.isfinite(q).all(axis=0)]
            m = q.shape[1]
            if m > 20:
                c[i, d] = (m * (q.mean(axis=1) ** 2).mean() * m - m) / (m * (m - 1))
    lim = np.array([
        np.nanquantile(c[:, max(d - 60, 0) : d], 0.95) if d >= 20 else np.nan for d in range(D.D)
    ])  # fmt: skip
    return c, lim


def rebound(D, z=3.0, pre=1.5, up=False, long_only=False, news=None):
    """SPY falls 3 deviations in an hour with the largest names moving as one (10:30-15:30, every quarter
    hour, the first of the day): names 1.5 residual deviations up before it that lost some of
    it are bought, losers that gained sold. ``news``: a story on the name since the last close."""
    times, g = range(75, 361, 15), -1 if up else 1
    c, lim = _together(D, times)
    s, out = _spy(D, 60, times), []
    with np.errstate(invalid="ignore"):
        hit = triggers((g * s < -z) & (c > lim), times)
    for d0, t in hit:
        t0 = t - 60
        a = ratio(D.resid(D.ret(None, t0)), D.vol(None, t0, resid=True))[d0]
        b = D.resid(D.ret(t0, t))[d0]
        with np.errstate(invalid="ignore"):
            x = np.where(
                (a > pre) & (b < 0), 1, np.where((a < -pre) & (b > 0) & (not long_only), -1, 0)
            )
        j = np.flatnonzero(x * D.top(1000)[d0])
        d = np.full(j.size, d0)
        k = L.split_news(D, d, j, t, news)
        out.append(D.frame(d[k], j[k], t, x[j[k]], beta=_beta(D, d[k], j[k])))
    return L.concat(D, out)


def beta_gap(D, z=3.5, leg="both", when=0):
    """After SPY moves 3.5 deviations in 30 minutes: ranks 1-300 in the extreme deciles of the gap to beta,
    on twice the volume, faded; ranks 601-2000 in the fifth that moved least for their beta,
    traded with SPY. ``when``: after rises (1) or falls (-1) only. An hour between triggers."""
    times = range(35, 331, 5)
    s, i, out = _spy(D, 30, times), D.etf["SPY"], []
    with np.errstate(invalid="ignore"):
        hit = triggers((np.abs(s) >= z) & ((when == 0) | (np.sign(s) == when)), times, 60)
    for d0, t in hit:
        r = D.ret(t - 30, t)[d0]
        want = np.nan_to_num(D.pre["beta"][d0], nan=1.0) * r[i]
        x = np.zeros(D.N)
        if leg != "lag":
            big = D.top(300)[d0]
            g = extremes(np.where(big, r - want, np.nan)[None], 0.1)[0]
            with np.errstate(invalid="ignore"):
                x = np.where(D.rvol(t - 30, t)[d0] > 2, -g, 0).astype(float)
        if leg != "over":
            small = D.top(2000, 600)[d0] & (D.pre["beta"][d0] > 0.3)
            m = np.where(small, ratio(np.abs(r), np.abs(want)), np.nan)
            with np.errstate(invalid="ignore"):
                x = np.where(m <= np.nanquantile(m, 0.2), np.sign(r[i]), x)
        j = np.flatnonzero(x)
        d = np.full(j.size, d0)
        out.append(D.frame(d, j, t, x[j], beta=_beta(D, d, j)))
    return L.concat(D, out)


def W2(m=None):
    return hold(m, width=2) if m else Spec(width=2)


M2 = Spec(entry="moc", exit="close", days=2)
VARIANTS = [
    Variant("TS59", "main: dip paused, to the close", dip, Spec()),
    Variant("TS59", "60 minutes", dip, hold(60)),
    Variant("TS59", "strong names only", partial(dip, long_only=True), Spec()),
    Variant("TS59", "no news", partial(dip, news=False), Spec()),
    Variant("TS59", "mirror after a rally", partial(dip, up=True), Spec()),
    Variant("LL69", "main: green on a falling day, 2 sessions", strong, M2),
    Variant("LL69", "with news too", partial(strong, news=None), M2),
    Variant("LL69", "1 session", strong, Spec(entry="moc", exit="close", days=1)),
    Variant("LL69", "5 sessions", strong, Spec(entry="moc", exit="close", days=5)),
    Variant("LL69", "signed flow agrees", partial(strong, flow=True), M2),
    Variant("LL69", "mirror: red on a rising day, sold", partial(strong, up=True), M2),
    Variant("LL79", "main: to the next close", rebound, Spec(exit="close", days=1, width=2)),
    Variant("LL79", "same close", rebound, W2()),
    Variant("LL79", "winners only", partial(rebound, long_only=True), Spec(exit="close", days=1, width=2)),
    Variant("LL79", "with news only", partial(rebound, news=True), Spec(exit="close", days=1, width=2)),
    Variant("LL79", "after rises", partial(rebound, up=True), Spec(exit="close", days=1, width=2)),
    Variant("LL64", "main: both legs, 60 minutes", beta_gap, W2(60)),
    Variant("LL64", "large names faded", partial(beta_gap, leg="over"), W2(60)),
    Variant("LL64", "large names faded, after falls", partial(beta_gap, leg="over", when=-1), W2(60)),
    Variant("LL64", "small names that lag, with SPY", partial(beta_gap, leg="lag"), W2(60)),
    Variant("LL64", "small names that lag, to the close", partial(beta_gap, leg="lag"), W2()),
]  # fmt: skip
