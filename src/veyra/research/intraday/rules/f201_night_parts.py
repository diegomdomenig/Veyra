"""F201 (round 4; NE59, LK54, FT37, FT25, PF40, PF12, PF16, PF49): single overnight ideas, close to open."""

import numpy as np

from . import Spec, Variant, demean, extremes, partial, ratio, sector, sides
from . import _events as E
from . import _flow_more as F
from . import _r4book as B
from . import _r4night as N
from ._r4night import NO, T
from .f54_rotation import industries


def reason(D, real=True, z=1.5, after=None, top=2000, lo=0, twice=False):
    """The day's residual beyond ``z`` deviations with an event of the name's own (``real``), or named only in
    lists and round-ups: with it. ``after``: the first event of the session window after this minute;
    ``twice``: two events or more."""
    s = ratio(demean(np.where(D.top(2000), D.ret(None, T), np.nan), D.pre["sic2"]), D.pre["sigma"])
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & (np.abs(s) > z) & N.news(D, T) & ~D.early[:, None]
    d, j = np.nonzero(ok)
    k = E.own_news(D, d, j, T) == real
    if after is not None:
        k &= ~E.own_news(D, d, j, after)
    if twice:
        e = D.events("story", "8-K", "release", "rating", "offering", "13D").filter(E.pl.col("t") <= T)
        n = np.zeros((D.D, D.N))
        np.add.at(n, E.cols(e, "d", "j"), 1)
        k &= n[d, j] >= 2
    x = np.zeros((D.D, D.N))
    x[d[k], j[k]] = np.sign(s[d[k], j[k]])
    return N.put(D, x, T, True)


def peers_nights(D, leg="night", w=20, both=False, rand=False):
    """Text peers' mean overnight return of the last ``w`` sessions, less what the name's own explains: top
    tenth against the bottom tenth, at night, or reversed by day. ``rand``: random names as peers."""
    ok = D.top(1500)
    own = np.where(D.top(2000), D.trailing("r_on", w), np.nan)
    own = own - np.nanmean(own, axis=1, keepdims=True)
    src = B.shuffled(D, own) if rand else own
    m = N.group_mean(D, src, ok=ok)
    k = ok & np.isfinite(m) & np.isfinite(own)
    a, b = np.where(k, m, np.nan), np.where(k, own, np.nan)
    a, b = (q - np.nanmean(q, axis=1, keepdims=True) for q in (a, b))
    e = a - ratio(np.nansum(a * b, axis=1, keepdims=True), np.nansum(b * b, axis=1, keepdims=True)) * b
    x = extremes(e, 0.1).astype(float)
    if both:
        x = x * (np.sign(b) == x)
    return N.put(D, x, T, True) if leg == "night" else sides(D, -x, -5)


def laggards(D, **kw):
    """LL12's laggards chosen at 15:40, with overnight betas."""
    x = industries(D, t=T, **kw)
    if not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    return x.with_columns(E.pl.Series("beta", N.beta_on(D)[d, j]))


def wide(D, side="wide", fall=False, top=2000, lo=0):
    """The spread estimate of 14:30-15:30 in the session's top 5% against its own 60 sessions, no news and the
    day's move under one deviation: bought. ``normal``: as volatile over that hour, spread as usual."""
    x = B.spread_est(D, 300, 360, 60)
    s = F.zscore(x, 60)
    rng = ratio(np.nanmax(D.b.high[:, 60:72], axis=1), np.nanmin(D.b.low[:, 60:72], axis=1)) - 1
    v = ratio(rng, D.vol(300, 360))
    r = ratio(D.resid(D.ret(None, T), "SPY"), D.pre["sigma"])
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & (np.abs(r) < 1) & ~N.news(D, T) & ~D.early[:, None] & np.isfinite(s)
        if fall:
            ok &= r < 0
        if side == "wide":
            k = extremes(np.where(ok, s, np.nan), 0.05) > 0
        else:
            k = (extremes(np.where(ok, v, np.nan), 0.1) > 0) & (np.abs(s) < 0.5)
    return N.put(D, k.astype(float), T, True)


def sinking(D, crowd=True, top=2000, z=0.67):
    """Down ``z`` daily deviations since the open and in the most crowded tenth by three measures (or in the
    lower half, the control), not under Rule 201: sold."""
    c = B.crowding(D)
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (ratio(D.ret(0, T), D.pre["sigma"]) < -z) & ~D.early[:, None]
        ok &= (c > 0.9) if crowd else (c < 0.5)
    return N.put(D, np.where(ok, -1.0, 0), T, True)


def unfinished(D, days=3, retail=False, light=True):
    """Flow of one side on each of the last ``days`` sessions, the price moved with it by less than one
    deviation of those sessions (``light``): with the flow from the open to the close."""
    x = B.flow3(D, days, retail)
    if light:
        d, j = np.nonzero(x)
        m = np.nansum(D.history(d, j, days, "z"), axis=1) / np.sqrt(days) * x[d, j]
        x[d, j] = np.where((m > 0) & (m < 1), x[d, j], 0)
    return sides(D, x, -5)


def hedged_buyer(D, sold=True, t=270, n=3):
    """At 14:00: sector ETFs sold beyond 1.5 deviations while their members (dollars) are bought, or bought
    too (control): the three members most bought without retail that moved under one unit. "Without retail"
    mixes two ways of signing: see the fault noted in ``_r4book.flow3``."""
    zf = D.ofi_z(0, t)[1]
    b, s, rb, rs = (np.asarray(D.flow[k][:, : t // 5]).sum(axis=1, dtype=np.float64) for k in ("buy", "sell", "rbuy", "rsell"))
    p, ok = D.price(t), D.top(1000) & ~D.early[:, None]
    net = ratio((b - rb) - (s - rs), b + s)
    e = np.abs(ratio(D.resid(D.ret(0, t)), D.vol(0, t, resid=True)))
    x = np.zeros((D.D, D.N))
    for c in np.unique(D.sector[D.sector >= 0]):
        for d in np.flatnonzero((zf[:, c] < -1.5) if sold else (zf[:, c] > 1.5)):
            j = np.flatnonzero(ok[d] & (D.sector[d] == c) & np.isfinite(net[d]))
            if j.size < 10 or np.nansum(((b - s) * p)[d, j]) <= 0:
                continue
            j = j[e[d, j] < 0.67]
            x[d, j[np.argsort(-net[d, j])[:n]]] = 1
    return sides(D, x, t)


def retail2(D, heavy=False, total=False, t=360, w=60):
    """Net retail buying to 15:30 over a normal day's volume, the session's top and bottom 2%: with it from
    the close. ``heavy``: retail over 10% of volume; ``total``: all signed flow instead (control)."""
    k = ("buy", "sell") if total else ("rbuy", "rsell")
    b, s = (np.asarray(D.flow[f][:, : t // 5]).sum(axis=1, dtype=np.float64) for f in k)
    ok = D.top(2000) & ~D.early[:, None]
    if heavy:
        with np.errstate(invalid="ignore"):
            ok &= ratio(b + s, np.nansum(np.asarray(D.b.volume[:, : t // 5]), axis=1)) > 0.10
    x = extremes(np.where(ok, ratio((b - s) * D.price(t), D.pre["adv"]), np.nan), 0.02)
    return N.put(D, x, T, True)


OC = Spec(entry="moo")
VARIANTS = [
    Variant("NE59", "main: residual over 1.5 with an event of its own", reason, NO),
    Variant("NE59", "only lists and round-ups (control)", partial(reason, real=False), NO),
    Variant("NE59", "first event after 13:00", partial(reason, after=210), NO),
    Variant("NE59", "two events or more", partial(reason, twice=True), NO),
    Variant("NE59", "ranks 1001-2000", partial(reason, lo=1000), NO),
    Variant("LK54", "main: text peers' nights, close to open", peers_nights, NO),
    Variant("LK54", "reversed by day", partial(peers_nights, leg="day"), OC),
    Variant("LK54", "own nights agree", partial(peers_nights, both=True), NO),
    Variant("LK54", "random peers (control)", partial(peers_nights, rand=True), NO),
    Variant("FT37", "main: laggards of the extreme industries at 15:40", laggards, NO),
    Variant("FT37", "leaders of the same industries (control)", partial(laggards, half="leaders"), NO),
    Variant("FT25", "main: spread wider than usual, no news, bought", wide, NO),
    Variant("FT25", "volatile hour, usual spread (control)", partial(wide, side="normal"), NO),
    Variant("FT25", "ranks 1001-2000", partial(wide, lo=1000), NO),
    Variant("PF40", "main: crowded by three measures and down, sold", sinking, NO),
    Variant("PF40", "down, not crowded (control)", partial(sinking, crowd=False), NO),
    Variant("PF40", "ranks 1-500", partial(sinking, top=500), NO),
    Variant("PF12", "main: three days of one-sided flow, open to close", unfinished, OC),
    Variant("PF12", "five days", partial(unfinished, days=5), OC),
    Variant("PF12", "three days of retail flow (control)", partial(unfinished, retail=True), OC),
    Variant("PF16", "main: ETF sold, member bought, 14:00 to the next close", sector(hedged_buyer), Spec(exit="close", days=1)),
    Variant("PF16", "ETF bought too (control)", sector(partial(hedged_buyer, sold=False)), Spec(exit="close", days=1)),
    Variant("PF49", "main: 2% most and least bought by retail", retail2, NO),
    Variant("PF49", "retail over 10% of volume", partial(retail2, heavy=True), NO),
    Variant("PF49", "all signed flow (control)", partial(retail2, total=True), NO),
]  # fmt: skip
