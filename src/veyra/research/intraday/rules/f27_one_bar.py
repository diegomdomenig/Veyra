"""F27: a jump made by few trades is one order in a thin book and comes back; a jump the
industry shares is information and the members that have not moved follow."""

import numpy as np
import polars as pl

from . import MAD, Spec, Variant, hold, partial, ratio


def thin(D, z=4.0, trades=(0.0, 1.5), vol=(0.0, 2.0), side=-1, top=1000, w=5, limit=False):
    """Every 5 minutes 10:00-15:30: the last bucket's residual return (to SPY) beyond ``z``
    median moves, with relative trades and volume in these ranges and no news for an hour."""
    ok = D.top(top)
    out = []
    for t in range(35, 361, 5):
        e = D.resid(D.ret(t - w, t), "SPY")
        s = ratio(e, MAD * D.vol(t - w, t, resid=True))
        n, v = D.rtrades(t - w, t), D.rvol(t - w, t)
        with np.errstate(invalid="ignore"):
            hit = ok & (np.abs(s) > z) & (n >= trades[0]) & (n < trades[1])
            hit &= (v >= vol[0]) & (v < vol[1])
        d, j = np.nonzero(hit)
        no = D.news_count(d, j, t - 60, t) == 0
        d, j = d[no], j[no]
        cols = {"z": s[d, j]}
        if limit:
            cols |= {"limit": D.price(t)[d, j], "expire": np.full(d.size, t + 3)}
        out.append(D.frame(d, j, t, side * np.sign(s[d, j]), **cols))
    return pl.concat(out)


def lone(D, z=6.0, peers=3, heavy=None, follow=False):
    """One-minute returns beyond ``z`` median one-minute moves, 09:45-15:30. Alone in its
    industry within two minutes and without news for an hour: faded. ``follow``: when ``peers`` or
    more members jump the same way, the members that moved under a fifth as much are bought."""
    sic, ok = D.pre["sic2"], D.top(1000)
    vol1 = MAD * np.sqrt(np.asarray(D.rvr, np.float64) / 5)  # (D, 13, N)
    hh = np.arange(15, 360) // 30
    out = []
    for d in range(D.D):
        if D.early[d]:
            continue
        c = np.flatnonzero(ok[d])
        p = np.asarray(D.m.px[d, c], np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = p[:, 15:360] / p[:, 14:359] - 1
            s = r / vol1[d][hh][:, c].T
        up = np.where(np.isfinite(s) & (np.abs(s) > z), np.sign(s), 0).astype(int)
        i, k = np.nonzero(up)
        if not i.size:
            continue
        g = sic[d, c]
        G = int(g.max()) + 2
        cnt = np.zeros((2, G, up.shape[1] + 2), int)
        np.add.at(cnt, ((up[i, k] > 0).astype(int), g[i], k + 1), 1)
        near = cnt[:, :, :-2] + cnt[:, :, 1:-1]  # this minute and the one before
        same = near[(up[i, k] > 0).astype(int), g[i], k]
        t = k + 16  # minute 15 + k is complete
        j = c[i]
        if follow:
            big = (same >= peers) & (g[i] >= 0)
            for q in np.unique(np.stack([g[i][big], k[big], up[i, k][big]]), axis=1).T:
                a, kk, sg = (int(x) for x in q)
                m = np.flatnonzero(g == a)
                win = np.nansum(r[m, max(kk - 1, 0) : kk + 1], axis=1) * sg
                jump = np.nanmean(win[np.abs(up[m, kk]) > 0]) if (up[m, kk] != 0).any() else 0
                lag = m[(win < 0.2 * jump) & np.isfinite(p[m, 15 + kk])]
                if lag.size:
                    out.append(
                        D.frame(np.full(lag.size, d), c[lag], kk + 16, np.full(lag.size, sg))
                    )
            continue
        a = same == 1
        a &= D.news_count(np.full(j.size, d), j, t - 60, t) == 0
        if heavy is not None:
            v = np.asarray(D.m.volume[d, j, k + 15], np.float64) * p[i, k + 15]
            rv = ratio(v, np.asarray(D.dv20[d, (k + 15) // 5, j], np.float64) / 5)
            a &= (rv > 5) == heavy
        out.append(D.frame(np.full(a.sum(), d), j[a], t[a], -up[i, k][a], z=s[i, k][a]))
    if not out:
        return D.frame([], [], 0, [])
    x = pl.concat(out)
    # a member can follow several jumps of its industry in a row: the first in 30 minutes
    if follow:
        x = x.sort("session", "security_id", "t").with_columns((pl.col("t") // 30).alias("_b"))
        x = x.unique(["session", "security_id", "_b"], keep="first", maintain_order=True).drop("_b")
    return x


W1 = {"width": 1}
VARIANTS = [
    Variant("TS44", "main: 4 units, few trades, 20 minutes", thin, hold(20)),
    Variant("TS44", "10 minutes", thin, hold(10)),
    Variant("TS44", "60 minutes", thin, hold(60)),
    Variant("TS44", "5 units", partial(thin, z=5.0), hold(20)),
    Variant("TS44", "limit at the last price, 3 minutes", partial(thin, limit=True), Spec(entry="limit", exit="hold", hold=20)),
    Variant("TS44", "entered a minute later", thin, hold(20, delay=1), "a gain that vanishes was the bid-ask bounce"),
    Variant("TS44", "many trades (contrast): faded too", partial(thin, trades=(4.0, np.inf), vol=(0, np.inf)), hold(20)),
    Variant("TS44", "ranks 1-2000", partial(thin, top=2000), hold(20)),
    Variant("LL83", "main: lone jump 6 units, faded 15 minutes", lone, hold(15, hedge=None, **W1), minutes=True),
    Variant("LL83", "8 units", partial(lone, z=8.0), hold(15, hedge=None, **W1), minutes=True),
    Variant("LL83", "8 units, light volume", partial(lone, z=8.0, heavy=False), hold(15, hedge=None, **W1), minutes=True),
    Variant("LL83", "8 units, heavy volume", partial(lone, z=8.0, heavy=True), hold(15, hedge=None, **W1), minutes=True),
    Variant("LL83", "8 units, 30 minutes", partial(lone, z=8.0), hold(30, hedge=None, **W1), minutes=True),
    Variant("LL83", "co-jump: members that lag, 30 minutes", partial(lone, follow=True), hold(30), minutes=True),
]  # fmt: skip
