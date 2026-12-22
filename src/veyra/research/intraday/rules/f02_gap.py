"""F2: an opening gap without a reason fades; one with news, or a crowded auction, goes on."""

import numpy as np

from . import MAD, Spec, Variant, partial, sector
from . import _events as E

T = 5  # 09:35


def gap(D, z, unit="sig_on", to="SPY", news=False, vol=(0.0, np.inf), side=-1, top=1000, half=False,
        only=0, t=T, plain=False, strict=True):  # fmt: skip
    """Trade the residual gap (over ``unit``) beyond ``z``: ``side`` -1 fades, +1 follows. ``news``:
    True / False = with / without an item since the previous close, None = either. ``vol``:
    range of the opening auction's shares over their 20-session median. ``only``: gaps up (+1) or
    down (-1). ``half``: a target where half of the gap is retraced. ``plain``: not on expiry,
    index-review and Russell days, whose auctions are large anyway. ``strict``: any article is news,
    lists of movers too; else only an event of the name's own."""
    g = D.resid(D.opening("r_on", t), to)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = g / D.pre[unit]
        v = D.opening("open_vol", t) / D.pre["open_vol20"]
        ok = (np.abs(s) > z) & (v >= vol[0]) & (v < vol[1])
    ok &= D.pre["member"] & D.opening("open_ok", t) & (D.pre["rank"] < top) & (D.pre["rank"] >= 0)
    if plain:
        c = D.cal
        ok &= ~(c["opex"] | c["russell"] | c["msci"]).to_numpy()[:, None]
    if only:
        ok &= np.sign(g) == only
    d, j = np.nonzero(ok)
    if news is not None:
        has = D.news_count(d, j, None, t) > 0 if strict else E.own_news(D, d, j, t)
        d, j = d[has == news], j[has == news]
    sd = side * np.sign(g[d, j])
    cols = {"z": s[d, j], "open_ratio": v[d, j]}
    if half:
        tg = D.opening("open", t)[d, j] * (1 - g[d, j] / 2)
        keep = sd * (tg - D.price(t)[d, j]) > 0  # not already there
        d, j, sd = d[keep], j[keep], sd[keep]
        cols = {k: np.asarray(x)[keep] for k, x in cols.items()} | {"target": tg[keep]}
    return D.frame(d, j, t, sd, **cols)


def listed_only(D):
    """LL58's trades that only the strict definition of news leaves out."""
    kw = {"z": 2.5, "unit": "sigma", "to": "sector", "vol": HIGH}
    a, b = gap(D, strict=False, **kw), gap(D, **kw)
    return a.join(b, on=["session", "security_id"], how="anti")


def gap_auction(D, z, news, side, top=1000):
    """The same decided at 09:25 from the last pre-market price, entered in the opening auction."""
    x = D.m.ext_close[:, :, :65]  # buckets that end by 09:25
    last = np.full(x.shape[:2], np.nan)
    for k in range(48, 65):  # from 08:00
        a = np.asarray(x[:, :, k])
        last = np.where(np.isfinite(a), a, last)
    with np.errstate(invalid="ignore", divide="ignore"):
        g = D.resid(last / D.pre["pc"] - 1, "sector")
        s = g / D.pre["sig_on"]
        ok = (np.abs(s) > z) & D.pre["member"] & (D.pre["rank"] < top) & (D.pre["rank"] >= 0)
    d, j = np.nonzero(ok)
    has = D.news_count(d, j, None, -5) > 0
    d, j = d[has == news], j[has == news]
    return D.frame(d, j, -5, side * np.sign(g[d, j]), z=s[d, j])


def at(m):
    return Spec(exit="minute", at=m)


LOW, HIGH = (0.0, 1.5), (1.5, np.inf)
fade = partial(gap, z=2 * MAD, vol=LOW)
half = partial(gap, z=2 * MAD, vol=LOW, half=True)
sect = sector(partial(gap, z=2.5, unit="sigma", to="sector", vol=HIGH))
loose = sector(partial(gap, z=2.5, unit="sigma", to="sector", vol=HIGH, strict=False))
listed = sector(listed_only)
ev = sector(partial(gap, z=2.0, to="sector"))
evn = sector(partial(gap, z=2.0, to="sector", news=True, side=1))
pre0 = sector(partial(gap_auction, z=2.0, news=False, side=-1))
pre1 = sector(partial(gap_auction, z=2.0, news=True, side=1))
big = partial(gap, z=MAD, news=None, vol=(4.0, np.inf), side=1, plain=True)

VARIANTS = [
    Variant("TS26", "main: 2 units, low auction, 11:00 or half the gap", half, at(90)),
    Variant("TS26", "exit 10:00", fade, at(30)),
    Variant("TS26", "exit 12:00", fade, at(150)),
    Variant("TS26", "exit close", fade, Spec()),
    Variant("TS26", "1.5 units", partial(gap, z=1.5 * MAD, vol=LOW), at(90)),
    Variant("TS26", "3 units", partial(gap, z=3 * MAD, vol=LOW), at(90)),
    Variant("TS26", "gaps up only", partial(gap, z=2 * MAD, vol=LOW, only=1), at(90)),
    Variant("TS26", "sector residual", partial(gap, z=2 * MAD, vol=LOW, to="sector"), at(90)),
    Variant("TS26", "11:00, no target", fade, at(90)),
    Variant("TS26", "all 2000", partial(gap, z=2 * MAD, vol=LOW, top=2000), at(90)),
    Variant("TS26", "news control", partial(gap, z=2 * MAD, vol=LOW, news=True), at(90),
            "the same fade on names with news: should be weaker"),
    Variant("LL58", "main: daily z2.5 heavy auction, 10:30", sect, at(60)),
    Variant("LL58", "exit 10:00", sect, at(30)),
    Variant("LL58", "exit 12:00", sect, at(150)),
    Variant("LL58", "exit close", sect, Spec()),
    Variant("LL58", "gaps up only", sector(partial(gap, z=2.5, unit="sigma", to="sector", vol=HIGH, only=1)),
            at(60)),
    Variant("LL58", "no news of its own (lists allowed), 10:30", loose, at(60)),
    Variant("LL58", "no news of its own (lists allowed), close", loose, Spec()),
    Variant("LL58", "listed as a mover, no news of its own, 10:30", listed, at(60)),
    Variant("LL58", "news of its own (control), 10:30",
            sector(partial(gap, z=2.5, unit="sigma", to="sector", vol=HIGH, news=True, strict=False)), at(60)),
    Variant("LL58", "any auction size, 10:30", sector(partial(gap, z=2.5, unit="sigma", to="sector")), at(60)),
    Variant("LL58", "all 2000, 10:30", sector(partial(gap, z=2.5, unit="sigma", to="sector", vol=HIGH, top=2000)),
            at(60)),
    Variant("EV13", "no news: fade to close", ev, Spec()),
    Variant("EV13", "no news: fade to 10:30", ev, at(60)),
    Variant("EV13", "news: follow to close", evn, Spec()),
    Variant("EV13", "news: follow to 10:30", evn, at(60)),
    Variant("EV13", "auction entry, no news: fade to 10:30", pre0,
            Spec(entry="moo", exit="minute", at=60)),
    Variant("EV13", "auction entry, no news: fade to close", pre0,
            Spec(entry="moo")),
    Variant("EV13", "auction entry, news: follow to close", pre1,
            Spec(entry="moo")),
    Variant("TS28", "auction over 4x: follow to 10:30", big,
            at(60)),
    Variant("TS28", "auction over 4x: follow to close", big,
            Spec()),
]  # fmt: skip
