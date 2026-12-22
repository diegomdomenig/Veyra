"""F209, the links: which linked names of an overnight event are still to follow (LK1, LK2, LK3, LK12, LK15,
LK16, LK40, LK41, LK43, LK44, LK45, LK46, LK47, LK52, NE46, FT36).

All decide at 09:25 from pre-market prices and enter in the opening auction. LK40 ranks names by the shrunken
mean of what they still did after the open on past peer events, not by a ratio, which is unstable for single
names. The past tables of ``r4_links2`` are read up to the session before."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r4_links2

from . import Variant, at, partial, sector
from . import _events as E
from . import _links4 as L
from . import _macro as M
from . import _night4 as N
from ._links4 import MOO, moo

C = pl.col
RES, REST = C("ev").is_in(["E", "M"]), C("ev").is_in(["M", "G", "R", "F", "A", "O"])
CALM = C("ev").is_in(["G", "R", "F", "A", "O"])  # no results at all
FIVE = sum(C(g).cast(pl.Int32) for g in ("tnic3", "cover", "news_bz", "own13f", "corr"))
PEER = C("tnic3") | C("cover")
DAY = 2.0  # a source's move in daily volatilities, as in F67


def follow(D, q=None, z=None, swap=None, least=1, agree=0.0, w=None, add=(), pick=None, **kw):
    """The pairs of ``_night4.pairs`` that fulfil ``q`` (after the columns ``add(D, x)``), whose source has moved
    ``z`` daily volatilities: the average implied move of a quiet name, traded by ``_night4.trade``. ``swap``:
    linked names redrawn in their sector (``random``, or ``size``: the next in size without a link)."""
    x = N.pairs(D)
    if z:
        x = x.filter(C("zd").abs() >= z)
    for f in add:
        x = f(D, x)
    if q is not None:
        x = x.filter(q)
    if swap:
        x = N.swapped(D, x, swap == "size")
    g = N.total(x.filter(C("ok")), w).filter((C("k") >= least) & (C("agree") >= agree))
    if not g.height:
        return D.frame([], [], 0, [], want=[], beta=[])
    extra = None if pick is None else (lambda d, j: pick(D, d, j))
    return N.trade(D, g, extra=extra, **kw)


# ---- columns


def sic(D, x):
    s = D.pre["sic2"]
    d, i, j = E.cols(x, "d", "src", "j")
    cap = D.pre["mcap"]
    with np.errstate(invalid="ignore", divide="ignore"):
        return x.with_columns(
            same=pl.Series(s[d, i] == s[d, j]), size=pl.Series(cap[d, i] / cap[d, j])
        )


def order(D, x):
    """``old``: how many of the source's text and coverage peers have reported in the last 30 sessions."""
    rel = E.lately(E.mask(D, D.events("release")), 30)
    d, j = E.cols(x, "d", "j")
    y = x.with_columns(rel=pl.Series(rel[d, j])).filter(PEER)
    y = y.group_by("d", "src").agg(old=C("rel").sum(), of=pl.len())
    return x.join(y, on=["d", "src"], how="left", maintain_order="left")


def weekend(D, x):
    gap = np.r_[1, np.diff(D.dates).astype("timedelta64[D]").astype(int)]
    return x.with_columns(gap=pl.Series(gap[x["d"].to_numpy()]))


def crowd(D, x):
    """``load``: results since the last close over the mean of the five sessions before; ``macro``: a large
    08:30 release this morning or an FOMC statement today."""
    n = E.mask(D, E.releases(D)).sum(axis=1).astype(float)
    m = np.array([n[max(a - 5, 0) : a].mean() if a >= 3 else np.nan for a in range(D.D)])
    mac = M.release_day(D) | (M.fomc(D) >= 0)
    d = x["d"].to_numpy()
    return x.with_columns(
        load=pl.Series(((n + 1) / (m + 1))[d]), many=pl.Series(n[d]), macro=pl.Series(mac[d])
    )


def named(D, x):
    """``ment``: the linked name is only mentioned in somebody else's articles since the last close; ``ok`` lets
    such names in."""
    d, j = E.cols(x, "d", "j")
    m = (
        (D.news_count(d, j, None, -5) > 0)
        & ~E.own_news(D, d, j, -5)
        & ~L.busy(D, d, j, -5)
        & D.top(2000)[d, j]
    )
    return x.with_columns(ment=pl.Series(m), ok=C("ok") | pl.Series(m))


@lru_cache(maxsize=24)
def _old(year, day, kind, back):
    """Pairs (as text) of the graph ``back`` years before ``day`` and the names that had any."""
    from datetime import date

    from veyra.links import graph
    from veyra.research.intraday import r4_links

    then = date(day.year - back, day.month, 1)
    if kind == "cover":
        e = (
            pl.scan_parquet(r4_links.COVER)
            .filter(C("known") == then)
            .select("src_id", "dst_id")
            .collect()
        )
    else:
        e = graph.neighbors(then, kind, 50)
    pairs = set(zip(e["src_id"].to_list(), e["dst_id"].to_list(), strict=True))
    return pairs, set(e["src_id"].to_list())


def age(D, x, kinds=("cover", "tnic3")):
    """``young``: in one of ``kinds`` now and not a year ago, when both names had links there; ``aged``: there
    three years ago too."""
    young, aged = np.zeros(x.height, bool), np.zeros(x.height, bool)
    d, i, j = E.cols(x, "d", "src", "j")
    mon = D.dates[d].astype("datetime64[M]").astype("datetime64[D]")
    ids = D.ids.astype(str)
    for kind in kinds:
        now = x[kind].to_numpy()
        for m in np.unique(mon):
            u = np.flatnonzero(now & (mon == m))
            p1, h1 = _old(D.year, m.astype(object), kind, 1)
            p3, _ = _old(D.year, m.astype(object), kind, 3)
            for r in u:
                a, b = ids[i[r]], ids[j[r]]
                if a in h1 and b in h1 and (a, b) not in p1:
                    young[r] = True
                aged[r] |= (a, b) in p3
    return x.with_columns(young=pl.Series(young & ~aged), aged=pl.Series(aged))


# ---- conditions on the linked name


def volume(D):
    """(D, N) shares traded before 09:25 and their mean over the 20 sessions before."""
    if "_pmv" not in D.__dict__:
        v = np.zeros((D.D, D.N))
        for k in range(65):
            v += np.nan_to_num(np.asarray(D.m.ext_volume[:, :, k], np.float64))
        c = np.concatenate([np.zeros((1, D.N)), np.cumsum(v, axis=0)])
        a = np.arange(D.D)
        lo = np.maximum(a - 20, 0)
        n = (c[a] - c[lo]) / np.maximum(a - lo, 1)[:, None]
        n[:5] = np.nan
        D.__dict__["_pmv"] = v, n
    return D.__dict__["_pmv"]


def silent(D, d, j, lo=0.0, hi=0.0):
    """Pre-market volume between ``lo`` and ``hi`` times its 20-session mean, which is above zero."""
    v, n = (q[d, j] for q in volume(D))
    with np.errstate(invalid="ignore"):
        return (n > 0) & (v >= lo * n) & (v <= hi * n)


def desk(D, d, j, high=True):
    """The brokers that cover the name have more (less) of their covered names reporting since the last close
    than the brokers of two thirds of this morning's candidates."""
    rel = E.mask(D, E.releases(D))
    out = np.full(d.size, np.nan)
    for day in np.unique(d):
        inc = L.desks(D, day)
        if inc is None:
            continue
        u = d == day
        n = inc[:, rel[day]].sum(axis=1)
        m = inc[:, j[u]]
        with np.errstate(invalid="ignore", divide="ignore"):
            v = n @ m / m.sum(axis=0)
        ok = np.isfinite(v)
        if ok.sum() >= 6:
            r = np.full(v.size, np.nan)
            r[ok] = np.argsort(np.argsort(v[ok], kind="stable")) / ok.sum()
            out[u] = r
    with np.errstate(invalid="ignore"):
        return out >= 2 / 3 if high else out < 1 / 3


@lru_cache(maxsize=2)
def _past(path):
    return pl.read_parquet(path).sort("session")


def panel(D, x, value, n):
    """(D, N) running sums over the rows of ``x`` before each session of the columns ``value`` and ``n``."""
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    x = x.join(pos, on="security_id")
    s = x["session"].to_numpy().astype("datetime64[D]")
    at_ = np.searchsorted(
        D.dates.astype("datetime64[D]"), s, side="right"
    )  # usable from the next session on
    ok = at_ < D.D
    out = []
    for c in (value, n):
        a = np.zeros((D.D, D.N))
        np.add.at(a, (at_[ok], x["j"].to_numpy()[ok]), x[c].to_numpy().astype(float)[ok])
        out.append(np.cumsum(a, axis=0))
    return out


def late(D, d, j, third=2):
    """Terciles (2: slowest) of what a name still did after the open, towards the implied move, on at least 12
    past peer events, shrunk by 25 events to the mean of its size group."""
    if "_late4" not in D.__dict__:
        x = _past(r4_links2.PEERS).filter(C("day").is_finite() & C("gap").is_finite())
        x = x.with_columns(v=(C("y").sign() * (C("day") - C("gap"))).clip(-5, 5), one=pl.lit(1.0))
        s, n = panel(D, x, "v", "one")
        g = np.digitize(np.nan_to_num(D.pre["rank"], nan=9999), [501, 1001])
        with np.errstate(invalid="ignore", divide="ignore"):
            score = np.full(s.shape, np.nan)
            for a in range(3):
                m = g == a
                mean = np.where(m, s, 0).sum(axis=1) / np.where(m, n, 0).sum(axis=1)
                score = np.where(m & (n >= 12), (s + 25 * mean[:, None]) / (n + 25), score)
        D.__dict__["_late4"] = _third(score)
    return D.__dict__["_late4"][d, j] == third


def _third(score):
    ok = np.isfinite(score)
    r = np.argsort(np.argsort(np.where(ok, score, np.inf), axis=1, kind="stable"), axis=1)
    n = ok.sum(axis=1, keepdims=True)
    return np.where(ok & (n >= 60), np.floor(3 * r / np.maximum(n, 1)), -1).astype(int)


def leader(D, x):
    """``bell``: tercile of the source among reporters by the slope of its peers' day moves on its own over
    the last 12 quarters (at least 4), shrunk by 4 average reports to its two-digit industry; ``small``: it is
    not one of the 300 largest."""
    if "_bell4" not in D.__dict__:
        y = _past(r4_links2.REPORTERS).filter(C("r").is_finite() & C("m").is_finite())
        y = y.with_columns(C("r").clip(-10, 10)).with_columns(
            rm=C("r") * C("m"), rr=C("r") ** 2, one=pl.lit(1.0)
        )
        lo = D.dates[0].astype("datetime64[D]").astype(object).replace(year=D.year - 3, day=1)
        y = y.filter(C("session") >= lo)
        s, n = panel(D, y, "rm", "one")
        q, _ = panel(D, y, "rr", "one")
        g = D.pre["sic2"].astype(int)
        score = np.full(s.shape, np.nan)
        for a in range(D.D):
            h = np.maximum(g[a], 0)
            u, v = (np.bincount(h, z[a], minlength=100) for z in (s, q))
            al, be = s[a].sum(), q[a].sum()
            mean = (u + 50 * al / max(n[a].sum(), 1)) / (v + 50 * be / max(n[a].sum(), 1) + 1e-9)
            lam = 4 * be / max(n[a].sum(), 1)
            score[a] = np.where(n[a] >= 4, (s[a] + lam * mean[h]) / (q[a] + lam), np.nan)
        D.__dict__["_bell4"] = _third(score)
    d, i = E.cols(x, "d", "src")
    return x.with_columns(
        bell=pl.Series(D.__dict__["_bell4"][d, i]), small=pl.Series(D.pre["rank"][d, i] > 300)
    )


# ---- LK12: industries


def upstream(D, least=3, z=0.5, reverse=False, none=False, small=False):
    """Mean pre-market move (daily volatilities) of at least ``least`` reporters of an industry since the last
    close, ``z`` or more: members without results in this or the last 2 sessions of the industries that sell 15%
    or more of their output to it, the same way. ``reverse``: industries that it sells to; ``none``:
    industries with under 0.5% of their output there (the control), as many names."""
    ind = L.industry(D)
    W = L.io_shares(D)
    s = N.own_z(D)
    rel = E.mask(D, E.releases(D)) & D.top(2000) & np.isfinite(E.premarket(D))
    ok = N.quiet(D) & ~E.lately(E.mask(D, D.events("release")), 2) & (np.abs(s) < 0.5)
    if small:
        ok &= D.top(2000, 1000)
    out = np.zeros((D.D, D.N))
    for a in range(D.D):
        r = rel[a] & (ind[a] >= 0)
        n = np.bincount(ind[a][r], minlength=W.shape[0])
        if n.max(initial=0) < least:
            continue
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.bincount(ind[a][r], np.clip(s[a][r], -4, 4), minlength=W.shape[0]) / n
        m = np.where((n >= least) & (np.abs(m) >= z), m, 0)
        w = W.T if reverse else W  # rows sell to columns
        q = np.where((w < 0.005) if none else (w >= 0.15), 1.0, 0.0)
        np.fill_diagonal(q, 0)
        v = q @ np.sign(m)
        out[a] = np.where(ok[a] & (ind[a] >= 0), np.sign(v)[np.maximum(ind[a], 0)], 0)
    d, j = np.nonzero(out)
    if none:  # one in eight, fixed by position
        k = (d * 31 + j * 17) % 8 == 0
        d, j = d[k], j[k]
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d, j, -5, out[d, j], beta=b)


# ---- NE46


def evening(D, k=3, z=3.0, least=0.02, only=None, swap=None, share=0.25):
    s = N.sources(D, z).filter(
        C("ev").is_in(["G"] if only else ["G", "R", "F", "A", "O"]) & (C("r").abs() >= least)
    )
    d, j = E.cols(s, "d", "j")
    r, o, n = L.union(D, d, j, ("tnic3", "cover"), k)
    if not r.size:
        return D.frame([], [], 0, [], want=[], beta=[])
    x = N.join(D, s, r, o, n=n)
    if swap:
        x = N.swapped(D, x)
    return N.trade(D, N.total(x.filter(C("ok"))), share=share, floor=0.1)


def P(fn=follow, **kw):
    return sector(partial(fn, **kw))


COVER, NEW = C("cover") & RES, ~C("text")
K1 = {"q": COVER & NEW, "z": 1.5, "lo": 300}
ODD = (C("cover") | C("supplier") | C("customer") | C("tech")) & NEW
K2 = {"add": (sic,), "z": DAY}
K3 = {"z": DAY}
VARIANTS = [
    Variant("LK1", "main: coverage peers that are not text peers, open to close", P(**K1), MOO),
    Variant("LK1", "next close", P(**K1), moo(1)),
    Variant("LK1", "3 sessions", P(**K1), moo(3)),
    Variant("LK1", "coverage and text peers", P(**{**K1, "q": COVER & C("text")}), MOO),
    Variant("LK1", "same sector and size, no common broker (control)", P(**K1, swap="size"), MOO),
    Variant("LK2", "main: other industry, not text peers, any event", P(**K2, q=ODD & ~C("same")), MOO),
    Variant("LK2", "3 sessions", P(**K2, q=ODD & ~C("same")), moo(3)),
    Variant("LK2", "source 3 times larger", P(**K2, q=ODD & ~C("same") & (C("size") >= 3)), MOO),
    Variant("LK2", "same industry, same graphs (control)", P(**K2, q=(C("cover") | C("supplier") | C("customer") | C("tech")) & C("same")), MOO),
    Variant("LK3", "main: three graphs or more, without evening results", P(**K3, q=REST & (FIVE >= 3)), MOO),
    Variant("LK3", "four or more", P(**K3, q=REST & (FIVE >= 4)), MOO),
    Variant("LK3", "two", P(**K3, q=REST & (FIVE == 2)), MOO),
    Variant("LK3", "exactly one (control)", P(**K3, q=REST & (FIVE == 1)), MOO),
    Variant("LK3", "three or more, next close", P(**K3, q=REST & (FIVE >= 3)), moo(1)),
    Variant("LK15", "main: patent neighbours of another industry", P(**K2, q=C("tech") & NEW & ~C("same")), MOO),
    Variant("LK15", "3 sessions", P(**K2, q=C("tech") & NEW & ~C("same")), moo(3)),
    Variant("LK15", "patent neighbours of the same industry", P(**K2, q=C("tech") & C("same")), MOO),
    Variant("LK16", "main: links under a year old", P(add=(age,), z=DAY, q=C("young")), MOO),
    Variant("LK16", "young coverage links", P(add=(partial(age, kinds=("cover",)),), z=DAY, q=C("young")), MOO),
    Variant("LK16", "links over three years old (control)", P(add=(age,), z=DAY, q=C("aged")), MOO),
    Variant("LK40", "main: slowest third, without evening results", P(z=DAY, q=REST, pick=late), MOO),
    Variant("LK40", "slowest third, all events", P(z=DAY, pick=late), MOO),
    Variant("LK40", "fastest third (control)", P(z=DAY, q=REST, pick=partial(late, third=0)), MOO),
    Variant("LK41", "main: bellwethers, top third", P(add=(leader,), z=DAY, q=RES & PEER & (C("bell") == 2)), MOO),
    Variant("LK41", "top third, not one of the 300 largest", P(add=(leader,), z=DAY, q=RES & PEER & (C("bell") == 2) & C("small")), MOO),
    Variant("LK41", "bottom third (control)", P(add=(leader,), z=DAY, q=RES & PEER & (C("bell") == 0)), MOO),
    Variant("LK43", "main: first two of the season", P(add=(order,), z=DAY, q=RES & PEER & (C("old") <= 1) & (C("of") >= 8)), MOO),
    Variant("LK43", "third to eighth", P(add=(order,), z=DAY, q=RES & PEER & C("old").is_between(2, 7) & (C("of") >= 8)), MOO),
    Variant("LK43", "ninth and later (control)", P(add=(order,), z=DAY, q=RES & PEER & (C("old") >= 8)), MOO),
    Variant("LK44", "main: evening more crowded than the week before", P(add=(crowd,), z=DAY, q=RES & PEER & (C("load") >= 1.25)), MOO),
    Variant("LK44", "macro mornings", P(add=(crowd,), z=DAY, q=RES & PEER & C("macro")), MOO),
    Variant("LK44", "less crowded (control)", P(add=(crowd,), z=DAY, q=RES & PEER & (C("load") <= 0.8)), MOO),
    Variant("LK45", "main: its brokers are busy tonight", P(z=DAY, q=RES & PEER, pick=desk), MOO),
    Variant("LK45", "its brokers are free (control)", P(z=DAY, q=RES & PEER, pick=partial(desk, high=False)), MOO),
    Variant("LK46", "main: every quiet peer, not mentioned", P(z=DAY, q=PEER), MOO),
    Variant("LK46", "mentioned tonight (control)", P(add=(named,), z=DAY, q=PEER & C("ment")), MOO),
    Variant("LK47", "main: no pre-market trade, without results", P(z=DAY, q=CALM & PEER, pick=silent), MOO),
    Variant("LK47", "to 10:30", P(z=DAY, q=CALM & PEER, pick=silent), at(60, entry="moo")),
    Variant("LK47", "traded but unmoved", P(z=DAY, q=CALM & PEER, pick=partial(silent, lo=0.5, hi=2.0)), MOO),
    Variant("LK47", "twice normal volume (control)", P(z=DAY, q=CALM & PEER, pick=partial(silent, lo=2.0, hi=1e9), share=None), MOO),
    Variant("FT36", "main: under half its normal pre-market volume, without results", P(z=1.0, q=CALM & PEER, pick=partial(silent, hi=0.5), share=None), MOO),
    Variant("FT36", "leader larger", P(add=(sic,), z=1.0, q=CALM & PEER & (C("size") > 1), pick=partial(silent, hi=0.5), share=None), MOO),
    Variant("FT36", "ranks 1001-2000", P(z=1.0, q=CALM & PEER, pick=partial(silent, hi=0.5), share=None, lo=1000), MOO),
    Variant("FT36", "at least its normal volume (control)", P(z=1.0, q=CALM & PEER, pick=partial(silent, lo=1.0, hi=1e9), share=None), MOO),
    Variant("LK52", "main: after a weekend or holiday", P(add=(weekend,), z=DAY, q=PEER & (C("gap") > 1)), MOO),
    Variant("LK52", "other mornings (control)", P(add=(weekend,), z=DAY, q=PEER & (C("gap") == 1)), MOO),
    Variant("NE46", "main: three closest peers, no results, to 10:30", P(evening), at(60, entry="moo")),
    Variant("NE46", "open to close", P(evening), MOO),
    Variant("NE46", "guidance only, open to close", P(evening, only="G"), MOO),
    Variant("NE46", "names of the same sector (control)", P(evening, swap="random"), at(60, entry="moo")),
    Variant("LK12", "main: reporters of the customer industry, next close", P(upstream), moo(1)),
    Variant("LK12", "3 sessions", P(upstream), moo(3)),
    Variant("LK12", "upstream names of ranks 1001-2000, 3 sessions", P(upstream, small=True), moo(3)),
    Variant("LK12", "reversed: supplier industry reports, 3 sessions (control)", P(upstream, reverse=True), moo(3)),
    Variant("LK12", "unrelated industries, 3 sessions (control)", P(upstream, none=True), moo(3)),
]  # fmt: skip
