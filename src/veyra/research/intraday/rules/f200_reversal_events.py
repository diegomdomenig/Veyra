"""F200 (round 4; PF26, PF33, PF46, PF7, PF5): single moves that should come back: very large ones without
news, heavy breakouts, large names that overshot their sector, clusters of jumps, industry baskets."""

import numpy as np
import polars as pl

from . import MAD, Spec, Variant, extremes, hold, partial, ratio, sector_rel
from . import _levels as L
from . import _r4score as S
from .f34_shock import shocks
from .f35_residual_reversion import own


def five_sigma(D, w=60, z=5.0, peers="flat", lo=20.0, hi=1e9, top=1000, only=0, light=False, wait=5):
    """10:30-14:30: the last ``w`` minutes' residual beyond ``z`` deviations, no news to the entry, price in
    [lo, hi), the text peers' own average residual under one deviation that way (``moved``: over it):
    against it after ``wait`` minutes, once a session. ``light``: volume under 3x."""
    x = shocks(D, w, 5.0)
    if not x.height:
        return D.frame([], [], 0, [])
    q = (pl.col("rank_") < top) & (pl.col("n_day") == 0) & (pl.col("t") <= 300) & (pl.col("z").abs() >= z)
    if light:
        q &= pl.col("rvol") < 3
    x = x.filter(q)
    d, j, t, s = (x[c].to_numpy() for c in ("d", "j", "t", "z"))
    p = D.pre["pc"][d, j]
    k = (p >= lo) & (p < hi)
    if peers:
        a, o, wt = D.linked(d, j, "tnic3", 10)
        b0, b1 = np.maximum((t[a] - w) // 5 - 1, 0), t[a] // 5 - 1
        sec, bs = np.maximum(D.sector[d[a], o], 0), np.nan_to_num(D.pre["beta_sec"][d[a], o], nan=1.0)
        r = ratio(D.px[d[a], b1, o].astype(float), D.px[d[a], b0, o]) - 1
        r -= bs * (ratio(D.px[d[a], b1, sec].astype(float), D.px[d[a], b0, sec]) - 1)
        u = r / np.sqrt(w / 5 * np.asarray(D.rvr[d[a], np.minimum(t[a] // 30, 12), o], np.float64))
        ok = np.isfinite(u)
        n = np.bincount(a[ok], minlength=d.size)
        m = ratio(np.bincount(a[ok], np.clip(u[ok], -5, 5), minlength=d.size), n) * np.sign(s)
        with np.errstate(invalid="ignore"):
            k &= (n >= 3) & ((m < 1) if peers == "flat" else (m >= 1))
    if only:
        k &= np.sign(s) == -only
    k &= D.news_count(d, j, t, t + wait) == 0
    x = pl.DataFrame({"d": d[k], "j": j[k], "t": t[k], "s": s[k]}).sort("d", "j", "t")
    x = x.unique(["d", "j"], keep="first", maintain_order=True)
    return D.frame(x["d"].to_numpy(), x["j"].to_numpy(), x["t"].to_numpy() + wait, -np.sign(x["s"].to_numpy()))


def breakout(D, z=3.0, vol=3.0, new=True, where="cheap", days=10, wait=5):
    """10:00-15:00: a 5-minute bar over ``z`` units on ``vol`` times its volume that makes a new high or low of
    ``days`` sessions and of today (``new``), or stays inside them, no news: against it ``wait`` minutes
    later, once a session."""
    ok = {"cheap": S.cheap(D), "top": S.cheap(D, 300), "low": S.cheap(D, 1000, 5.0, 20.0)}[where]
    ok = ok & ~D.early[:, None]
    H, W = L.past(D, "high", days, "max"), L.past(D, "low", days, "min")
    done, out = np.zeros((D.D, D.N), bool), []
    for b in L.walk(D, 6, 65):
        s = ratio(D.resid(D.ret(b.t - 5, b.t)), D.vol(b.t - 5, b.t, resid=True))
        with np.errstate(invalid="ignore"):
            up = b.h > np.fmax(H, b.hi0)
            dn = b.l < np.fmin(W, b.lo0)
            hit = ok & ~done & (np.abs(s) > z * MAD) & (b.rv > vol)
            hit &= np.where(s > 0, up, dn) if new else ~np.where(s > 0, b.h > H, b.l < W)
        d, j = np.nonzero(hit)
        q = L.quiet(D, d, j, b.t + wait)
        d, j = d[q], j[q]
        done[d, j] = True
        out.append(D.frame(d, j, b.t + wait, -np.sign(s[d, j])))
    return L.concat(D, out)


def overshoot(D, z=3.5, over=1.5, vol=(2.0, np.inf), top=300, falls=False, rest=60):
    """10:00-15:00: a sector ETF moves ``z`` units within 30 minutes, SPY under 2; members in ranks 1-300
    that went ``over`` units further than their beta that way on volume in ``vol``, no news: back."""
    free, out, spy = np.zeros((D.D, D.N)), [], D.etf["SPY"]
    for t in range(35, 331, 5):
        r = D.ret(t - 30, t)
        s = ratio(r, D.vol(t - 30, t)) / MAD
        e = ratio(D.resid(r), D.vol(t - 30, t, resid=True)) / MAD
        v = D.rvol(t - 30, t)
        for c in np.unique(D.sector[D.sector >= 0]):
            with np.errstate(invalid="ignore"):
                on = (np.abs(s[:, c]) > z) & (np.abs(s[:, spy]) < 2) & (free[:, c] <= t)
            if falls:
                on &= s[:, c] < 0
            if c == spy or not on.any():
                continue
            free[on, c] = t + rest
            g = np.sign(s[:, [c]])
            with np.errstate(invalid="ignore"):
                k = D.top(top) & (D.sector == c) & on[:, None] & (g * e > over) & (v >= vol[0]) & (v < vol[1])
            d, j = np.nonzero(k)
            q = L.quiet(D, d, j, t)
            d, j = d[q], j[q]
            out.append(D.frame(d, j, t, -g[d, 0]))
    return L.concat(D, out)


def cluster(D, z=5.0, least=8, most=10**6, wide=5):
    """10:00-15:00: residual 5-minute moves over ``z`` units without news, when ``least`` to ``most`` names jump one
    way in one bucket from ``wide`` or more industries and SPY stays under 1.5 units: against them,
    5 minutes later, once a session."""
    ok, spy, out = D.top(1000) & ~D.early[:, None], D.etf["SPY"], []
    done = np.zeros((D.D, D.N), bool)
    for t in range(35, 331, 5):
        r = D.ret(t - 5, t)
        s = ratio(D.resid(r), D.vol(t - 5, t, resid=True)) / MAD
        m = np.abs(ratio(r, D.vol(t - 5, t))[:, spy]) / MAD
        for g in (1, -1):
            with np.errstate(invalid="ignore"):
                big = ok & (g * s > z) & (m < 1.5)[:, None]
            n = big.sum(axis=1)
            for d in np.flatnonzero((n >= least) & (n <= most)):
                j = np.flatnonzero(big[d])
                if np.unique(D.pre["sic2"][d, j]).size < wide:
                    continue
                j = j[~done[d, j]]
                dd = np.full(j.size, d)
                j = j[L.quiet(D, dd, j, t + 5)]
                done[d, j] = True
                out.append(D.frame(np.full(j.size, d), j, t + 5, np.full(j.size, -g)))
    return L.concat(D, out)


def baskets(D, share=0.6, times=(60, 120, 180, 240, 300), low=False):
    """At each half hour's end: industries (10 names or more) in which over ``share`` of the members bought (sold)
    more than one deviation above their norm in the last 30 minutes while the sector ETF moved under
    half a unit. The quarter of members that rose most is sold and the least bought (the reverse
    after selling). ``low``: industries where under a quarter did (control)."""
    out, ok = [], D.top(1000) & ~D.early[:, None]
    sic = D.pre["sic2"]
    for t in times:
        z = np.where(ok, D.ofi_z(t - 30, t)[1], np.nan)
        r = D.ret(t - 30, t)
        e = sector_rel(D, r, ok)
        m = np.take_along_axis(np.abs(ratio(r, D.vol(t - 30, t))) / MAD, np.maximum(D.sector, 0), axis=1)
        for d in np.flatnonzero(~D.early):
            for g in np.unique(sic[d, ok[d]]):
                j = np.flatnonzero(ok[d] & (sic[d] == g) & np.isfinite(z[d]) & np.isfinite(e[d]))
                if g < 0 or j.size < 10 or not np.nanmedian(m[d, j]) < 0.5:
                    continue
                up, dn = (z[d, j] > 1).mean(), (z[d, j] < -1).mean()
                if low:
                    if max(up, dn) >= 0.25:
                        continue
                    a = 1 if up >= dn else -1
                elif max(up, dn) > share:
                    a = 1 if up > dn else -1
                else:
                    continue
                x = extremes((a * e[d, j])[None], 0.25, 10)[0]
                k = x != 0
                k &= L.quiet(D, np.full(j.size, d), j, t)
                out.append(D.frame(np.full(k.sum(), d), j[k], t, -a * x[k]))
    return L.concat(D, out)


def V(fn, **kw):
    return partial(own, fn=partial(fn, **kw))


C = Spec()
VARIANTS = [
    Variant("PF26", "main: 5 deviations in an hour, price over $20, peers flat, to the close", V(five_sigma), C),
    Variant("PF26", "peers moved too (control)", V(five_sigma, peers="moved"), C),
    Variant("PF26", "price under $20 (control)", V(five_sigma, lo=5.0, hi=20.0), C),
    Variant("PF26", "ranks 1-500", V(five_sigma, top=500), C),
    Variant("PF26", "falls bought only", V(five_sigma, only=1), C),
    Variant("PF26", "in 30 minutes on under 3x volume, any peers", V(five_sigma, w=30, light=True, peers=None), C),
    Variant("PF33", "main: heavy breakout of ten sessions, cheap list, to the close", V(breakout), C),
    Variant("PF33", "inside the ten-session range (control)", V(breakout, new=False), C),
    Variant("PF33", "60 minutes", V(breakout), hold(60)),
    Variant("PF33", "ranks 1-300", V(breakout, where="top"), C),
    Variant("PF33", "under $20 (control)", V(breakout, where="low"), C),
    Variant("PF46", "main: overshot the sector's jump on 2x volume, to the close", V(overshoot), C),
    Variant("PF46", "on volume under 1.5x (control)", V(overshoot, vol=(0.0, 1.5)), C),
    Variant("PF46", "falls only", V(overshoot, falls=True), C),
    Variant("PF7", "main: 8 or more jumps at once, to the close", V(cluster), C),
    Variant("PF7", "one or two at once (control)", V(cluster, least=1, most=2, wide=1), C),
    Variant("PF7", "15 or more", V(cluster, least=15), C),
    Variant("PF5", "main: industry baskets, to the close", V(baskets), C),
    Variant("PF5", "under a quarter bought or sold (control)", V(baskets, low=True), C),
]  # fmt: skip
