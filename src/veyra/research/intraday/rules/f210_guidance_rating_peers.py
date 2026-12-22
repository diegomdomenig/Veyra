"""F210: guidance, rating changes, bids and other strong events carried to the linked names, through the
auctions (LK20, LK61, LK62, LK63, LK21, LK69, PF57, LK49).

Main variants were written from the theses. LK69 has no insider holdings: the majority-holder control is
replaced by the target's weaker links."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _events as E
from . import _links4 as L
from . import _ratings as A
from ._links4 import MOC1, MOO, P, T, moc, moo

BOTH = ("tnic3", "cover")


# ---- LK20: guidance outside the season


def _guided(D, back):
    g = E.mask(D, D.events("story").filter(pl.col("tag") == "guidance"))
    return E.lately(g | E.mask(D, D.events("release")), back)


def guidance(D, when="night", z=2.0, guided=False, filed=None, **kw):
    """Guidance stories of names without results today or in the last five sessions. Linked names that have not
    guided or reported in the last 21 sessions (``guided``: in the last 10, the control). ``filed``: with (without)
    an 8-K item 2.02 of the source by then."""
    e = D.events("story").filter(pl.col("tag") == "guidance")
    s = L.night(D, e, z) if when == "night" else L.inday(D, e, z)
    if s.height:
        d, j, t1 = E.cols(s, "d", "j", "t1")
        k = L.busy(D, d, j, t1, 5, ("release",)) | E.own_news(D, d, j, t1, ("release",))
        if filed is not None:
            f = E.mask(D, D.events("8-K").filter(pl.col("flag") & (pl.col("t") <= -5)))[d, j]
            k |= f != filed
        s = s.filter(pl.Series(~k))
    old = _guided(D, 10 if guided else 21)

    def fits(D, d, j, t):
        new = E.own_news(D, d, j, t, ("release", "rating")) | (
            D.news_count(d, j, None, t, kinds=("story", "8-K")) > 0)  # fmt: skip
        return ~new & (old[d, j] if guided else ~old[d, j])

    return L.carry(D, s, kind=BOTH, share=None, extra=fits, fresh=0 if guided else 1,
                   enter=None if when == "night" else T, **kw)  # fmt: skip


# ---- LK61: rating changes


def rating(D, z=1.0, only=-1, small=False, **kw):
    """Rating changes out by 09:20 with a pre-market move of ``z`` daily volatilities their way. ``small``: not
    on one of the five largest names of a four-digit industry."""
    e = D.events("rating").filter(pl.col("t") <= -10).sort("d", "t", "j", "ref")
    if only:
        e = e.filter(pl.col("side") == only)
    s = L.night(D, e, z, "day")
    s = s.filter(pl.col("z") * pl.col("side") > 0)
    if small and s.height:
        d, j = E.cols(s, "d", "j")
        cap, sic = np.where(D.pre["member"], np.nan_to_num(D.pre["mcap"]), 0), D.pre["sic"]
        big = [
            ((sic[a] == sic[a, c]) & (cap[a] > cap[a, c])).sum() < 5
            for a, c in zip(d, j, strict=True)
        ]
        s = s.filter(~pl.Series(big, dtype=pl.Boolean))
    return L.carry(
        D, s, extra=lambda D, d, j, t: ~E.own_news(D, d, j, t, ("rating", "release")), **kw
    )


# ---- LK62: other strong events


def strong(D, when="night", z=2.0, own=1 / 3, guide=True, **kw):
    """First stories and 8-Ks without results or rating changes: names linked in two graphs or more.
    ``guide`` False: without guidance stories."""
    e = D.events("story", "8-K").filter(
        pl.when(pl.col("kind") == "8-K").then(~pl.col("flag")).otherwise(
            pl.col("flag") & (pl.col("tag") != "earnings")))  # fmt: skip
    if not guide:
        g = E.mask(D, D.events("story").filter((pl.col("tag") == "guidance") & (pl.col("t") <= -5)))
        e = e.filter(~pl.Series(g[e["d"].to_numpy(), e["j"].to_numpy()]))
    s = L.night(D, e, z) if when == "night" else L.inday(D, e, z)
    if s.height:
        d, j, t1 = E.cols(s, "d", "j", "t1")
        s = s.filter(~pl.Series(E.own_news(D, d, j, t1, ("release", "rating"))))
    kw = {"kind": L.KINDS, "least": 2, **kw}
    return L.carry(D, s, share=own, extra=lambda D, d, j, t: D.news_count(d, j, None, t) == 0, **kw)


# ---- LK63: reporters, at 15:40


def reporters(D, when="pre", z=2.0, bigger=False, **kw):
    x = E.releases(D, when)
    d, j = E.cols(x, "d", "j")
    r = D.resid(D.ret(None, T), "SPY")[d, j]
    with np.errstate(invalid="ignore"):
        ok = np.abs(r / D.pre["sigma"][d, j]) >= z
    s = x.with_columns(t0=pl.lit(-1), t1=pl.lit(T), r=pl.Series(r)).filter(pl.Series(ok))
    cap = D.pre["mcap"]

    def larger(D, s, r, o, w):
        a, b = E.cols(s, "d", "j")
        return cap[a[r], o] < cap[a[r], b[r]]

    return L.carry(D, s, pick=larger if bigger else None, **{"share": 0.5, **kw})


# ---- LK21: a broker's batch of targets


def batch(D, least=5, one=0.8, only=0, covered=True, two=False, quiet=1.0):
    """Before 09:25 a broker has changed at least ``least`` targets of a two-digit industry, ``one`` of
    them the same way: the industry's other names on which it had an item in the last 12 months
    (``covered`` False: none in 24, the control), without an item today, results or a gap over ``quiet``
    normal nights. ``two``: a second broker's batch in the industry the same way in the last 2 sessions."""
    x = A.items(D).filter((pl.col("broker") != "") & (pl.col("t") <= -5))
    sic2 = D.pre["sic2"]
    x = x.with_columns(g=pl.Series(sic2[x["d"].to_numpy(), x["j"].to_numpy()]))
    y = x.filter(pl.col("pt_dir").is_in([1, -1]) & (pl.col("g") > 0)).unique(
        ["d", "broker", "j"], keep="last", maintain_order=True
    )
    y = y.group_by("d", "broker", "g").agg(n=pl.len(), m=pl.col("pt_dir").cast(pl.Float64).mean()).filter(
        (pl.col("n") >= least) & (pl.col("m").abs() >= 2 * one - 1)).sort("d", "broker", "g")  # fmt: skip
    p = A.past(D, 2).filter(pl.col("broker") != "")
    who = {b: (g["session"].to_numpy().astype("datetime64[D]"), g["j"].to_numpy())
           for (b,), g in p.group_by("broker", maintain_order=True)}  # fmt: skip
    z = np.nan_to_num(E.gap_seen(D, "SPY")[1])
    rel = E.mask(D, E.releases(D)) | E.lately(E.mask(D, D.events("release")), 1)
    today = E.mask(D, x)
    ok = D.top(2000) & ~today & ~rel & (np.abs(z) < quiet)
    rows, seen = [], y.rows()
    for d, b, g, _, m in seen:
        s = np.sign(m)
        if only and s != only:
            continue
        if two and not any(
            d - 2 <= a <= d and c != b and h == g and v * s > 0 for a, c, h, _, v in seen
        ):
            continue
        t, j = who[b]
        day = D.dates[d].astype("datetime64[D]")
        lim = 365 if covered else 730
        q = np.zeros(D.N, bool)
        q[j[(t < day) & (t >= day - np.timedelta64(lim, "D"))]] = True
        c = np.flatnonzero(ok[d] & (sic2[d] == g) & (q if covered else ~q))
        rows.append(pl.DataFrame({"d": np.full(c.size, d), "j": c, "s": np.full(c.size, s)}))
    if not rows:
        return D.frame([], [], 0, [])
    x = (
        pl.concat(rows)
        .group_by("d", "j")
        .agg(pl.col("s").mean())
        .filter(pl.col("s") != 0)
        .sort("d", "j")
    )
    d, j, s = E.cols(x, "d", "j", "s")
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d, j, -5, np.sign(s), beta=b)


# ---- LK69: rivals of a target


def rivals(D, jump=0.10, least=3, take=3, size=0.5, weak=False):
    """Deal items out by 09:25 with a pre-market jump of ``jump``: the ``take`` smaller names (under ``size``
    of the target) that most graphs link to it (at least ``least``; ``weak``: one graph only)."""
    e = D.events("story", "8-K").filter(
        ((pl.col("kind") == "story") & (pl.col("tag") == "m&a"))
        | ((pl.col("kind") == "8-K") & pl.col("tag").str.contains("1.01", literal=True)))  # fmt: skip
    x = E.once(e.filter(pl.col("t") <= -5))
    d, j = E.cols(x, "d", "j")
    r = E.gap_seen(D, "SPY")[0][d, j]
    with np.errstate(invalid="ignore"):
        k = (r >= jump) & E.member(D, d, j)
    d, j = d[k], j[k]
    a, o, n = L.union(D, d, j, L.KINDS, 20, 1)
    if not a.size:
        return D.frame([], [], 0, [])
    cap = D.pre["mcap"]
    with np.errstate(invalid="ignore"):
        q = (cap[d[a], o] < size * cap[d[a], j[a]]) & ((n == 1) if weak else (n >= least))
    hit = np.zeros((D.D, D.N), bool)
    hit[d, j] = True
    q &= E.member(D, d[a], o) & ~hit[d[a], o] & ~L.busy(D, d[a], o, -5)
    a, o, n = a[q], o[q], n[q]
    c = np.abs(np.log(cap[d[a], o] / cap[d[a], j[a]]))
    x = pl.DataFrame({"a": a, "d": d[a], "j": o, "n": -n, "c": c}).sort("a", "n", "c", "j")
    x = x.group_by("a", maintain_order=True).head(take).unique(["d", "j"], maintain_order=True)
    u, v = E.cols(x, "d", "j")
    return D.frame(
        u,
        v,
        -5,
        np.ones(u.size),
        beta=np.clip(np.nan_to_num(D.pre["beta_sec"][u, v], nan=1.0), 0, 3),
    )


# ---- LK49: what the peers say about the reporter


def verdict(D, t=60, z=2.0, say=0.25, agree=True, by="peers", when="any", enter=None):
    """Reporters with a gap of ``z`` daily volatilities. At ``t`` the mean residual move of their ten closest
    text peers since the last close, in daily volatilities, is at least ``say`` the reporter's way
    (followed), or against it (``agree`` False: faded). ``by`` ``etf``: the sector ETF's move against SPY
    instead."""
    x = E.releases(D, when)
    d, j = E.cols(x, "d", "j")
    g = D.resid(D.opening("r_on", t), "SPY")[d, j] / D.pre["sigma"][d, j]
    with np.errstate(invalid="ignore"):
        k = (np.abs(g) >= z) & E.member(D, d, j)
    d, j, g = d[k], j[k], g[k]
    r = D.resid(D.ret(None, t), "SPY")
    if by == "peers":
        a, o, _ = L.nb(D, d, j, "tnic3", 10)
        rel = E.mask(D, E.releases(D))
        v = r[d[a], o] / D.pre["sigma"][d[a], o]
        q = np.isfinite(v) & ~rel[d[a], o]
        n = np.bincount(a[q], minlength=d.size)
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.where(n >= 3, np.bincount(a[q], v[q], minlength=d.size) / n, np.nan)
    else:
        s = D.sector[d, j]
        raw = D.ret(None, t)
        y = raw[d, np.maximum(s, 0)] - raw[d, D.etf["SPY"]]
        h = D.history(d, np.maximum(s, 0), 60, "ret") - D.history(
            d, np.full(d.size, D.etf["SPY"]), 60, "ret"
        )
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.where(s >= 0, y / np.nanstd(h, axis=1), np.nan)
    m = m * np.sign(g)
    with np.errstate(invalid="ignore"):
        k = (m >= say) if agree else (m <= -say)
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(
        d[k],
        j[k],
        t if enter is None else enter,
        np.sign(g[k]) * (1 if agree else -1),
        beta=b[k],
        z=g[k],
    )


# ---- PF57: why the peer lags


def lag(D, t=150, z=2.0, share=0.5, w=60, part=0.25, how="flow", lo=0, top=2000):
    """At noon, names behind (``share``) what reporters imply. ``how`` ``flow``: the signed flow of the
    sector ETF since the open, times the name's slope on it over ``w`` sessions, explains at least ``part`` of
    the lag; ``skip``: it does not (control); ``own``: the name's own signed flow is not against the trade;
    ``all``."""
    x = E.releases(D)
    d, j = E.cols(x, "d", "j")
    r = D.resid(D.ret(None, t), "SPY")
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = np.abs(r[d, j] / D.pre["sigma"][d, j]) >= z
    s = x.with_columns(t0=pl.lit(-1), t1=pl.lit(t), r=pl.Series(r[d, j])).filter(pl.Series(ok))
    p = L.implied(D, s)
    if p is None:
        return D.frame([], [], 0, [])
    g = p.group_by("d", "j").agg(pl.col("y").mean()).sort("d", "j")
    d, j, y = E.cols(g, "d", "j", "y")
    v, u = r[d, j], np.sign(y)
    with np.errstate(invalid="ignore"):
        ok = (v * u < share * np.abs(y)) & (np.abs(y) >= 0.25 * D.pre["sigma"][d, j])
    ok &= E.member(D, d, j, top, lo) & ~L.busy(D, d, j, t)
    d, j, y, v, u = (q[ok] for q in (d, j, y, v, u))
    if how == "own":
        f = D.ofi_z(0, t)[1][d, j]
        k = f * u > -0.5
    elif how != "all":
        c = D.back("close", w)
        o = D.back("open", w)[:, 0] if "open" in D.b.data else c[:, 0]
        with np.errstate(invalid="ignore", divide="ignore"):
            q = np.clip(c[:, t // 5 - 1] / o - 1, -0.1, 0.1).astype(float)
        del c, o
        b1 = np.nan_to_num(D.pre["beta"], nan=1.0)
        q = q - np.concatenate([np.repeat(b1[:1], w, axis=0), b1]) * q[:, [D.etf["SPY"]]]
        n, a = D.ofi(0, t, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            f = n / a
        s = D.sector[d, j]
        e = np.full(d.size, np.nan)
        rows = d[:, None] + np.arange(w)
        F, Q = f[rows, np.maximum(s, 0)[:, None]], q[rows, j[:, None]]
        ok = np.isfinite(F) & np.isfinite(Q)
        n = np.maximum(ok.sum(axis=1), 1)
        mf, mq = np.where(ok, F, 0).sum(axis=1) / n, np.where(ok, Q, 0).sum(axis=1) / n
        F, Q = np.where(ok, F - mf[:, None], 0), np.where(ok, Q - mq[:, None], 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            slope = (F * Q).sum(axis=1) / (F * F).sum(axis=1)
        e = np.where((s >= 0) & (n >= w // 2), slope * (f[d + w, np.maximum(s, 0)] - mf), np.nan)
        with np.errstate(invalid="ignore"):
            k = -e * u >= part * (np.abs(y) - v * u)
            k = k if how == "flow" else ~k & np.isfinite(e)
    else:
        k = np.ones(d.size, bool)
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d[k], j[k], t, u[k], beta=b[k])


DOWN = {"kind": BOTH}
SMALL = {"lo": 1000}
VARIANTS = [
    Variant("LK20", "main: overnight guidance, open to close", P(guidance), MOO),
    Variant("LK20", "overnight, 3 sessions", P(guidance), moo(3)),
    Variant("LK20", "overnight cuts, 3 sessions", P(guidance, only=-1), moo(3)),
    Variant("LK20", "in session, closing auction, next close", P(guidance, when="day"), MOC1),
    Variant("LK20", "peers that guided or reported in 10 sessions (control)", P(guidance, guided=True), MOO),
    Variant("LK20", "same, 3 sessions (control)", P(guidance, guided=True), moo(3)),
    Variant("LK61", "main: downgrades, 2nd close", P(rating, **DOWN), moo(1)),
    Variant("LK61", "downgrades, same close", P(rating, **DOWN), MOO),
    Variant("LK61", "both, 2nd close", P(rating, only=0, **DOWN), moo(1)),
    Variant("LK61", "downgrades, coverage graph, 2nd close", P(rating, kind="cover"), moo(1)),
    Variant("LK61", "downgrades outside the 5 largest, 2nd close", P(rating, small=True, **DOWN), moo(1)),
    Variant("LK61", "downgrades, peers that already moved (control)", P(rating, moved=True, **DOWN), moo(1)),
    Variant("LK62", "main: overnight, ranks 1001-2000, open to close", P(strong, **SMALL), MOO),
    Variant("LK62", "overnight, ranks 1001-2000, 2nd close", P(strong, **SMALL), moo(1)),
    Variant("LK62", "in session, closing auction, ranks 1001-2000", P(strong, when="day", **SMALL), MOC1),
    Variant("LK62", "overnight, ranks 501-1000", P(strong, lo=500, top=1000), MOO),
    Variant("LK62", "overnight, text peers, ranks 1001-2000", P(strong, kind="tnic3", least=1, **SMALL), MOO),
    Variant("LK62", "overnight, ranks 1-500 (control)", P(strong, top=500), MOO),
    Variant("LK62", "in session, closing auction, ranks 1-500 (control)", P(strong, when="day", top=500), MOC1),
    Variant("LK63", "main: closing auction, 2 sessions", P(reporters), moc(2)),
    Variant("LK63", "reporter larger", P(reporters, bigger=True), moc(2)),
    Variant("LK63", "ranks 1001-2000", P(reporters, **SMALL), moc(2)),
    Variant("LK63", "evening reports too", P(reporters, when="any"), moc(2)),
    Variant("LK63", "peers that already moved (control)", P(reporters, moved=True), moc(2)),
    Variant("LK21", "main: covered and untouched, next close", P(batch), moo(1)),
    Variant("LK21", "3 sessions", P(batch), moo(3)),
    Variant("LK21", "cuts, next close", P(batch, only=-1), moo(1)),
    Variant("LK21", "two brokers, next close", P(batch, two=True), moo(1)),
    Variant("LK21", "names it does not cover (control)", P(batch, covered=False), moo(1)),
    Variant("LK69", "main: 3 closest smaller rivals, 5 sessions", P(rivals), moo(5)),
    Variant("LK69", "open to close", P(rivals), MOO),
    Variant("LK69", "15% jump", P(rivals, jump=0.15), moo(5)),
    Variant("LK69", "rivals in one graph only (control)", P(rivals, weak=True), moo(5)),
    Variant("LK49", "main: peers agree, followed, 3 sessions", P(verdict), Spec(exit="close", days=3)),
    Variant("LK49", "peers agree, close", P(verdict), Spec()),
    Variant("LK49", "peers against, faded, close", P(verdict, agree=False), Spec()),
    Variant("LK49", "peers against, faded, 3 sessions", P(verdict, agree=False), Spec(exit="close", days=3)),
    Variant("LK49", "peers agree, closing auction, 3 sessions", P(verdict, t=T), moc(3)),
    Variant("LK49", "sector ETF agrees, 3 sessions (control)", P(verdict, by="etf"), Spec(exit="close", days=3)),
    Variant("LK49", "sector ETF against, faded, 3 sessions (control)", P(verdict, by="etf", agree=False), Spec(exit="close", days=3)),
    Variant("PF57", "main: noon, lag explained by ETF flow, close", P(lag), Spec()),
    Variant("PF57", "next close", P(lag), Spec(exit="close", days=1)),
    Variant("PF57", "own flow not against, close", P(lag, how="own"), Spec()),
    Variant("PF57", "lag not explained (control)", P(lag, how="skip"), Spec()),
    Variant("PF57", "every laggard at noon", P(lag, how="all"), Spec()),
]  # fmt: skip
