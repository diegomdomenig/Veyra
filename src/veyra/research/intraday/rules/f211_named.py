"""F211: links that a filing, a release or a story names itself (LK7 and FT10, LK8 and FT11, LK13, NE22, NE48,
LK60, LK14, LK9). LK10 is not built: the segment names could not be mapped to pure players without
guessing.

The tables of ``r4_names`` and ``r4_text`` are joined on the filing's or article's id to an event of ``Data`` (which
gives the minute), or looked up by a ``known`` date on or before the session. No pair sign is learned except where
said: a named company follows the one that named it."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r4_names, r4_text

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _links4 as L
from . import _night4 as N
from ._links4 import MOO, moc, moo

C = pl.col
T = 370


@lru_cache(maxsize=8)
def _read(path):
    x = pl.read_parquet(path)
    if "key" in x.columns:  # tagged names may have no key
        x = x.filter(C("key").is_null() | ~C("key").is_in(list(r4_names.STOP)))
    return x


def _j(D):
    return pl.DataFrame({"security_id": D.ids.astype(str), "j2": np.arange(D.N)})


def _put(D, d, j, t, s, **c):
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    x = D.frame(d, j, t, np.sign(s), beta=b, **c).filter(C("side") != 0)
    return x.sort("session", "t", "security_id").unique(
        ["session", "security_id"], keep="first", maintain_order=True
    )


def money(D, d, j):
    """Banks, brokers, advisers, exchanges, insurers' and funds' SIC codes: named for their services."""
    s = D.pre["sic"][d, j]
    return (s >= 6000) & (s < 6800)


def timed(D, x, wait=5):
    """When a pair table (d, j, t) can be acted on: overnight at 09:25, else ``wait`` minutes later; the
    source's residual move ``r`` until then and over its normal size ``z``."""
    a = x.filter(C("t") <= -5).with_columns(t0=pl.lit(-1, pl.Int64), t1=pl.lit(-5, pl.Int64))
    b = E.session(x, wait).with_columns(C("t0", "t1").cast(pl.Int64))
    if a.height:
        d, j = E.cols(a, "d", "j")
        g = E.gap_seen(D, "SPY")
        a = a.with_columns(r=pl.Series(g[0][d, j]), z=pl.Series(g[1][d, j]))
    if b.height:
        d, j, t0, t1 = E.cols(b, "d", "j", "t0", "t1")
        r, z, _ = E.move(D, d, j, t0, t1, to="SPY")
        b = b.with_columns(r=pl.Series(r), z=pl.Series(z))
    return (
        pl.concat([p for p in (a, b) if p.height], how="diagonal_relaxed")
        if a.height or b.height
        else a.with_columns(r=0.0, z=0.0)
    )


def _new(D, d, j, t):
    """Nothing of its own since the last close, and no results a session ago."""
    return ~E.own_news(D, d, j, t, ("story", "8-K", "release", "rating")) & ~L.busy(D, d, j, t, 1)


# ---- LK7 / FT10


def exhibit(
    D,
    z=1.0,
    when="all",
    smaller=True,
    bank=False,
    items=None,
    times=1.0,
    once=False,
    lo=0,
    top=2000,
):
    """An 8-K exhibit names another listed company, smaller than the filer (``times``: by that factor), without news
    of its own: the filer's way, once it has moved ``z`` normal moves (first five minutes, or pre-market).
    ``bank``: only companies of the finance sector named in it (control), else none. ``once``: the pair has not
    been in an exhibit in the 500 days before."""
    e = D.events("8-K").select("d", "j", "t", "tag", accn="ref")
    if items:
        e = e.filter(pl.any_horizontal([C("tag").str.contains(i, literal=True) for i in items]))
    y = _read(r4_names.EXHIBITS).join(_j(D), on="security_id")
    if once:
        y = y.sort("accepted").with_columns(
            ago=(C("accepted") - C("accepted").shift(1).over("cik", "security_id")).dt.total_days()
        )
        y = y.filter(C("ago").is_null() | (C("ago") > 500))
    x = (
        e.join(y.select("accn", "j2", "n"), on="accn")
        .filter(C("j") != C("j2"))
        .sort("d", "t", "j", "j2")
    )
    x = timed(D, x)
    if when != "all":
        x = x.filter((C("t1") < 0) if when == "night" else (C("t1") > 0))
    d, j, o, t, zz = E.cols(x, "d", "j", "j2", "t1", "z")
    cap = D.pre["mcap"]
    with np.errstate(invalid="ignore"):
        k = (np.abs(zz) >= z) & E.member(D, d, o, top, lo) & (money(D, d, o) == bank)
        if smaller:
            k &= cap[d, o] * times < cap[d, j]
    k &= _new(D, d, o, t)
    return _put(D, d[k], o[k], t[k], zz[k])


# ---- LK8 / FT11, NE48


def untagged(D, z=1.5, wait=15, when="all", tagged=False, sign=None, lo=0, top=2000, smaller=True):
    """A first story on one or two tickers whose stock moves ``z`` normal moves in ``wait`` minutes (or gaps):
    a smaller company named in the first 2,000 letters and not tagged, the same way. ``tagged``: the second
    tagged name of such stories instead (control). ``sign``: ``rival``: pairs that have moved against each other in the last
    120 sessions (t over 2), against the lead's move."""
    e = (
        D.events("story")
        .filter(C("flag") & (C("tag") != "earnings"))
        .select("d", "j", "t", id=C("ref").cast(pl.Int64))
    )
    y = _read(r4_names.STORIES).join(_j(D), on="security_id")
    y = y.filter(C("tagged") if tagged else ~C("tagged") & (C("at") <= 2000))
    x = (
        e.join(y.select("j2", C("id").cast(pl.Int64)), on="id")
        .filter(C("j") != C("j2"))
        .sort("d", "t", "j", "j2")
    )
    x = timed(D, x, wait)
    if when != "all":
        x = x.filter((C("t1") < 0) if when == "night" else (C("t1") > 0))
    d, j, o, t, zz = E.cols(x, "d", "j", "j2", "t1", "z")
    cap, s = D.pre["mcap"], np.ones(d.size)
    with np.errstate(invalid="ignore"):
        k = (np.abs(zz) >= z) & E.member(D, d, o, top, lo) & ~money(D, d, o)
        if smaller:
            k &= cap[d, o] < cap[d, j]
    k &= ~L.busy(D, d, o, t, 1)
    if not tagged:
        k &= _new(D, d, o, t)
    if sign and k.any():
        u = np.flatnonzero(k)
        a, b = D.history(d[u], j[u], 120), D.history(d[u], o[u], 120)
        ok = np.isfinite(a) & np.isfinite(b)
        a, b = np.where(ok, a, 0), np.where(ok, b, 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            c = (
                (a * b).sum(axis=1)
                / np.sqrt((a * a).sum(axis=1) * (b * b).sum(axis=1))
                * np.sqrt(ok.sum(axis=1))
            )
        k[u] &= c < -2
        s = -s
    return _put(D, d[k], o[k], t[k], s[k] * zz[k])


@lru_cache(maxsize=1)
def _many():
    y = pl.read_parquet(r4_names.STORIES).filter(C("tagged") & (C("n_tickers") >= 2))
    y = y.filter(C("head").any().over("id") & (~C("head")).any().over("id"))
    t = RD._on_session(
        y.select("id", ts=C("published").cast(pl.Datetime("us", "UTC"))).unique("id")
    ).select("id", "session", "t")
    return y.select("id", "security_id", "head").join(t, on="id")


def _roles(D):
    di = pl.DataFrame({"session": D.dates, "d": np.arange(D.D)})
    x = (
        _many()
        .join(di, on="session")
        .join(_j(D).rename({"j2": "j"}), on="security_id")
        .select("id", "d", "t", "j", "head")
    )
    return x.sort("d", "t", "id", "j")


def _linked(D, d, i, o):
    """Rows (d, i, o) where o is among i's 20 nearest text, coverage, co-moving, customer or supplier links."""
    a, b, _ = L.union(D, d, i, ("tnic3", "cover", "corr", "supplier", "customer"), 20)
    return np.isin(np.arange(d.size) * D.N + o, a * D.N + b)


def dragged(D, swap=False, z=1.0, lo=0):
    """NE48: a story on two to four tickers. One that is not in the headline (``swap``: the one that is) moves ``z``
    normal moves in ten minutes, and is no link of the others: against it."""
    x = _roles(D)
    x = timed(
        D, x.filter(C("head") == swap).unique(["d", "j", "id"], maintain_order=True), 10
    ).filter(C("t1") > 0)
    d, j, t, zz = E.cols(x, "d", "j", "t1", "z")
    y = _roles(D).filter(C("head") != swap).select("id", i="j")
    p = pl.DataFrame({"r": np.arange(x.height), "id": x["id"], "d": d, "o": j}).join(y, on="id")
    tied = np.zeros(d.size, bool)
    q = _linked(D, *E.cols(p, "d", "i", "o"))
    tied[p["r"].to_numpy()[q]] = True
    with np.errstate(invalid="ignore"):
        k = (np.abs(zz) >= z) & ~tied & E.member(D, d, j, 2000, lo) & ~L.busy(D, d, j, t, 1)
    return _put(D, d[k], j[k], t[k], -zz[k])


def partner(D, swap=False, z=1.5, share=1 / 3, lo=0):
    """NE48: the subject moves ``z`` normal moves in ten minutes; a tagged link outside the headline has made under
    ``share`` of beta x that: with the subject. ``swap``: roles exchanged."""
    x = _roles(D)
    s = timed(D, x.filter(C("head") != swap), 10).filter(C("t1") > 0)
    p = s.join(x.filter(C("head") == swap).select("id", o="j"), on="id")
    d, i, o, t0, t1, r, zz = E.cols(p, "d", "j", "o", "t0", "t1", "r", "z")
    with np.errstate(invalid="ignore"):
        k = (
            (np.abs(zz) >= z)
            & _linked(D, d, i, o)
            & E.member(D, d, o, 2000, lo)
            & ~L.busy(D, d, o, t1, 1)
        )
    d, i, o, t0, t1, r = (v[k] for v in (d, i, o, t0, t1, r))
    y = D.pair_beta(d, o, i) * r
    v = E.move(D, d, o, t0, t1, to="SPY")[0]
    with np.errstate(invalid="ignore"):
        k = (y * r > 0) & (v * np.sign(y) < share * np.abs(y))
    return _put(D, d[k], o[k], t1[k], y[k])


# ---- NE22


def neighbour(
    D, story=False, z=2.0, when="day", kinds=("tnic3", "corr", "supplier", "customer"), **kw
):
    """An 8-K without results after which the stock moves ``z`` normal moves in 30 minutes, with no story since the
    last close (``story``: with one, the control): its two closest links in each graph that have made less than a
    third of beta x its move. ``night``: pre-market move, opening auction."""
    e = D.events("8-K").filter(~C("flag"))
    day = {"wait": 30, "late": False, "hi": 300}
    s = L.night(D, e, z) if when == "night" else L.inday(D, e, z, **day)
    if not s.height:
        return D.frame([], [], 0, [])
    d, j, t = E.cols(s, "d", "j", "t1")
    has = D.news_count(d, j, None, t, kinds=("story",)) > 0
    s = s.filter(pl.Series((has == story) & ~E.own_news(D, d, j, t, ("release", "rating"))))
    return L.carry(D, s, kind=kinds, k=2, extra=lambda D, d, j, t: _new(D, d, j, t), **kw)


# ---- LK13


def said(
    D,
    kinds=None,
    reverse=False,
    text=False,
    path=r4_text.NAMED,
    z=2.0,
    share=1 / 3,
    bigger=True,
    **kw,
):
    """An overnight event of a company named in the 10-K of a smaller one, with a move of ``z`` normal nights: the
    one that names it, if quiet and with under ``share`` of beta x the move. ``kinds``: only names near a word on
    rivals, clients or partners. ``reverse``: events of the naming company, trades in the named (control).
    ``text`` False: not where they are text peers."""
    s = N.sources(D, z)
    e = pl.scan_parquet(path).filter(C("known").dt.year() == D.year)
    if kinds:
        e = e.filter(pl.any_horizontal([C(k) for k in kinds]))
    e = e.select("src_id", "dst_id", "known").collect()
    if reverse:
        e = e.rename({"src_id": "dst_id", "dst_id": "src_id"})
    pos = _j(D).rename({"security_id": "id"})
    e = e.join(pos.rename({"id": "src_id", "j2": "j"}), on="src_id").join(
        pos.rename({"id": "dst_id", "j2": "o"}), on="dst_id"
    )
    mon = pl.DataFrame(
        {"d": np.arange(D.D), "known": D.dates.astype("datetime64[M]").astype("datetime64[D]")}
    )
    p = s.select("d", "j").with_row_index("r").join(mon.with_columns(C("known").cast(pl.Date)), on="d").join(
        e, on=["known", "j"]).sort("r", "o")  # fmt: skip
    r, o = p["r"].to_numpy().astype(np.int64), p["o"].to_numpy()
    if not r.size:
        return D.frame([], [], 0, [])
    d, j = s["d"].to_numpy()[r], s["j"].to_numpy()[r]
    cap = D.pre["mcap"]
    with np.errstate(invalid="ignore"):
        k = (cap[d, o] < cap[d, j]) if not reverse else (cap[d, o] > cap[d, j])
        k &= D.top(2000)[d, o]
    if not text:
        a, b, _ = L.nb(D, s["d"].to_numpy(), s["j"].to_numpy(), "tnic3", 50)
        k &= ~np.isin(r * D.N + o, a * D.N + b)
    x = N.join(D, s, r[k], o[k])
    return N.trade(D, N.total(x.filter(C("ok"))), share=share, **kw)


# ---- LK60


def supplier(D, graph="both", least=0.3, share=0.25, guess=0.2, z=None, news=False):
    """At 15:40: revenue share x the residual move of the customer since the last close, summed over a supplier's
    customers, at least ``least`` daily volatilities; its own move under ``share`` of that. ``graph``: ``file``
    (the reported shares), ``named`` (customers named in its 10-K near the word, share taken as ``guess``, not
    in the file), ``both``, ``old`` (named years ago and not since, the control)."""
    r = D.resid(D.ret(None, T), "SPY")
    d, j = np.nonzero(D.top(2000) & np.isfinite(r))
    a, o, w = D.linked(d, j, "customer", 20)
    x = pl.DataFrame({"d": d[a], "j": j[a], "o": o, "w": np.minimum(w, 1.0), "f": True})
    if graph != "file":
        e = pl.scan_parquet(r4_text.OLD if graph == "old" else r4_text.NAMED).filter(
            (C("known").dt.year() == D.year) & C("client")
        )
        e = e.select("src_id", "dst_id", "known").collect()
        pos = _j(D).rename({"security_id": "id"})
        e = e.join(pos.rename({"id": "src_id", "j2": "o"}), on="src_id").join(
            pos.rename({"id": "dst_id", "j2": "j"}), on="dst_id"
        )
        mon = pl.DataFrame(
            {"d": np.arange(D.D), "known": D.dates.astype("datetime64[M]").astype("datetime64[D]")}
        )
        e = e.join(mon.with_columns(C("known").cast(pl.Date)), on="known").select("d", "j", "o")
        cap = D.pre["mcap"]
        u, v, q = E.cols(e, "d", "j", "o")
        with np.errstate(invalid="ignore"):
            e = e.filter(
                pl.Series(
                    D.top(2000)[u, v]
                    & D.pre["member"][u, q]
                    & (cap[u, q] > cap[u, v])
                    & ~money(D, u, q)
                )
            )
        e = e.with_columns(w=pl.lit(guess), f=pl.lit(False)).join(
            x.select("d", "j", "o"), on=["d", "j", "o"], how="anti"
        )
        x = pl.concat(
            [x.select("d", "j", "o", "w", "f"), e.select("d", "j", "o", "w", "f")],
            how="vertical_relaxed",
        )
        if graph in ("named", "old"):
            x = x.filter(~C("f"))
    u, v, q = E.cols(x, "d", "j", "o")
    m = r[u, q]
    if news:
        m = np.where(D.news_count(u, q, None, T) > 0, m, 0)
    x = (
        x.with_columns(m=pl.Series(np.nan_to_num(m)) * C("w"))
        .group_by("d", "j")
        .agg(C("m").sum())
        .sort("d", "j")
    )
    d, j, m = E.cols(x, "d", "j", "m")
    s = D.pre["sigma"][d, j]
    with np.errstate(invalid="ignore"):
        k = (
            (np.abs(m) >= least * s)
            & (r[d, j] * np.sign(m) < share * np.abs(m))
            & ~L.busy(D, d, j, T, 1)
        )
    return _put(D, d[k], j[k], T, m[k])


# ---- LK14


def alike(D, kind="now", k=10, near=False, z=1.5, how=None, **kw):
    """Tonight's reporter with a pre-market move of ``z`` daily volatilities: the ``k`` companies outside its text
    peers whose last results release reads most like tonight's (``prev``: like its own previous one).
    ``near``: ranks 26 to 50 of its text peers instead (control)."""
    e = (
        D.events("8-K")
        .filter(C("flag") & (C("t") <= -5))
        .select("d", "j", "t", accn="ref")
        .unique(["d", "j"], keep="first", maintain_order=True)
    )
    d, j = E.cols(e, "d", "j")
    r = E.gap_seen(D, "SPY")[0][d, j]
    with np.errstate(invalid="ignore"):
        zd, zn = r / D.pre["sigma"][d, j], r / D.pre["sig_on"][d, j]
        ok = (np.abs(zd) >= z) & D.top(2000)[d, j]
    s = e.with_columns(
        r=pl.Series(r),
        zn=pl.Series(zn),
        zd=pl.Series(zd),
        ev=pl.lit("E"),
        side=pl.lit(0),
        value=pl.lit(0.0),
        ref=C("accn"),
    ).filter(pl.Series(ok))
    d, j = E.cols(s, "d", "j")
    a, b, _ = L.nb(D, d, j, "tnic3", 50)
    if near:
        q, o, _ = L.nb(D, d, j, "tnic3", 25)
        far = ~np.isin(a * D.N + b, q * D.N + o)
        r, o = a[far], b[far]
    else:
        y = (
            _read(r4_text.ALIKE)
            .filter(C("kind") == kind)
            .join(_j(D).rename({"security_id": "dst_id"}), on="dst_id")
        )
        p = (
            s.select("accn")
            .with_row_index("r")
            .join(y.select("accn", "j2", "rank"), on="accn")
            .sort("r", "rank")
        )
        r, o = p["r"].to_numpy().astype(np.int64), p["j2"].to_numpy()
        ok = ~np.isin(r * D.N + o, a * D.N + b) & D.top(2000)[d[r], o]
        r, o = r[ok], o[ok]
        n = pl.DataFrame({"r": r}).select(n=pl.int_range(pl.len()).over("r"))["n"].to_numpy()
        r, o = r[n < k], o[n < k]
    if not r.size:
        return D.frame([], [], 0, [])
    x = N.join(D, s, r, o)
    if how == "sign":  # without the beta: the reporter's way
        x = x.with_columns(y=0.3 * C("zd").sign())
    return N.trade(D, N.total(x.filter(C("ok"))), **kw)


# ---- LK9


@lru_cache(maxsize=1)
def _geo():
    return pl.read_parquet(r4_text.GEO)


def exposure(D, country):
    """(D, N) share of revenue from the country in the latest 10-K of the last 460 days."""
    x = (
        _geo()
        .filter((C("country") == country) & (C("known") <= D.dates[-1]))
        .join(_j(D), on="security_id")
        .sort("known")
    )
    at = np.searchsorted(
        D.dates.astype("datetime64[D]"), x["known"].to_numpy().astype("datetime64[D]")
    )
    v, u = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), -1e9)
    day = D.dates.astype("datetime64[D]").astype(float)
    kn = x["known"].to_numpy().astype("datetime64[D]").astype(float)
    for a, j, s, k in zip(at, x["j2"].to_numpy(), x["share"].to_numpy(), kn, strict=True):
        if a < D.D:
            v[a:, j], u[a:, j] = s, k
    return np.where(day[:, None] - u <= 460, v, np.nan)


def abroad(D, country="china", least=0.2, z=2.0, two=False, none=False, share=0.5):
    """A report since the last close by a company with ``least`` of its sales in the country, whose release names it
    three times or more, with a pre-market move of ``z`` normal nights: quiet companies of other two-digit
    industries with ``least`` there, the same way. ``two``: at least two such reporters. ``none``: companies of the
    targets' industries without known sales there (control)."""
    w = _read(r4_names.PLACE)
    out = []
    for c in (
        ("china", "japan", "germany", "brazil", "mexico", "canada", "uk", "europe")
        if country == "all"
        else (country,)
    ):
        X = np.nan_to_num(exposure(D, c))
        e = (
            D.events("8-K")
            .filter(C("flag") & (C("t") <= -5))
            .join(w.filter(C(c) >= 3).select(ref="accn").unique(), on="ref")
        )
        e = E.once(e)
        d, j = E.cols(e, "d", "j")
        g = E.gap_seen(D, "SPY")[1][d, j]
        with np.errstate(invalid="ignore"):
            k = (np.abs(g) >= z) & (X[d, j] >= least)
        d, j, g = d[k], j[k], g[k]
        s2, q = D.pre["sic2"], N.quiet(D)
        for a in np.unique(d):
            u = d == a
            s = np.sign(g[u]).sum()
            if s == 0 or (two and abs(s) < 2):
                continue
            t = q[a] & (X[a] >= least) & ~np.isin(s2[a], s2[a, j[u]])
            if none:
                t = (
                    q[a]
                    & (X[a] == 0)
                    & np.isin(s2[a], s2[a, t])
                    & ~np.isin(s2[a], s2[a, j[u]])
                    & (np.arange(D.N) % 5 == a % 5)
                )
            t &= N.own_z(D)[a] * np.sign(s) < share
            o = np.flatnonzero(t)
            out.append(
                pl.DataFrame({"d": np.full(o.size, a), "j": o, "s": np.full(o.size, np.sign(s))})
            )
    if not out:
        return D.frame([], [], 0, [])
    x = pl.concat(out).group_by("d", "j").agg(C("s").sum()).filter(C("s") != 0).sort("d", "j")
    d, j, s = E.cols(x, "d", "j", "s")
    return _put(D, d, j, -5, s)


def P(fn, **kw):
    return sector(partial(fn, **kw))


NC = Spec(exit="close", days=1)
DEAL = ("1.01", "2.01", "7.01", "8.01")
VARIANTS = [
    Variant("LK7", "main: smaller company named in an exhibit, overnight, open to close", P(exhibit, when="night"), MOO),
    Variant("LK7", "in the session, 5 minutes later, close", P(exhibit, when="day"), Spec()),
    Variant("LK7", "overnight, next close", P(exhibit, when="night"), moo(1)),
    Variant("LK7", "overnight, filer 5 times larger", P(exhibit, when="night", times=5.0), MOO),
    Variant("LK7", "overnight, first time in 500 days", P(exhibit, when="night", once=True), MOO),
    Variant("FT10", "items 1.01, 2.01, 7.01, 8.01, overnight, next close", P(exhibit, when="night", items=DEAL), moo(1)),
    Variant("FT10", "same in the session, next close", P(exhibit, when="day", items=DEAL), NC),
    Variant("LK7", "banks and exchanges named, overnight (control)", P(exhibit, when="night", bank=True), MOO),
    Variant("LK8", "main: named and not tagged, overnight, open to close", P(untagged, when="night"), MOO),
    Variant("LK8", "in the session, 15 minutes later, close", P(untagged, when="day"), Spec()),
    Variant("LK8", "overnight, any size", P(untagged, when="night", smaller=False), MOO),
    Variant("LK8", "overnight, next close", P(untagged, when="night"), moo(1)),
    Variant("LK8", "pairs that move against each other, any time, close", P(untagged, sign="rival", smaller=False), Spec()),
    Variant("LK8", "second tagged name, overnight (control)", P(untagged, when="night", tagged=True), MOO),
    Variant("LK8", "second tagged name, in the session (control)", P(untagged, when="day", tagged=True), Spec()),
    Variant("NE48", "main: bystander dragged along, faded, 60 minutes", P(dragged), hold(60)),
    Variant("NE48", "bystander dragged along, ranks 1001-2000", P(dragged, lo=1000), hold(60)),
    Variant("NE48", "subject faded (control)", P(dragged, swap=True), hold(60)),
    Variant("NE48", "main: linked bystander behind, followed, close", P(partner), Spec()),
    Variant("NE48", "roles exchanged, close (control)", P(partner, swap=True), Spec()),
    Variant("NE22", "main: silent 8-K in the session, links behind, next close", P(neighbour), NC),
    Variant("NE22", "same close", P(neighbour), Spec()),
    Variant("NE22", "ranks 1001-2000, next close", P(neighbour, lo=1000), NC),
    Variant("NE22", "customers and suppliers, next close", P(neighbour, kinds=("supplier", "customer")), NC),
    Variant("NE22", "overnight, opening auction, next close", P(neighbour, when="night"), moo(1)),
    Variant("NE22", "8-K with a story, next close (control)", P(neighbour, story=True), NC),
    Variant("NE22", "8-K with a story, overnight (control)", P(neighbour, story=True, when="night"), moo(1)),
    Variant("LK13", "main: named in the 10-K, not text peers, open to close", P(said), MOO),
    Variant("LK13", "3 sessions", P(said), moo(3)),
    Variant("LK13", "named as rivals", P(said, kinds=("rival",)), MOO),
    Variant("LK13", "named as clients or partners", P(said, kinds=("client", "partner")), MOO),
    Variant("LK13", "text peers too", P(said, text=True), MOO),
    Variant("LK13", "the naming company moves, the named traded (control)", P(said, reverse=True), MOO),
    Variant("LK60", "main: enlarged customer graph, closing auction, 3 sessions", P(supplier), moc(3)),
    Variant("LK60", "reported shares only, 3 sessions", P(supplier, graph="file"), moc(3)),
    Variant("LK60", "new links only, 3 sessions", P(supplier, graph="named"), moc(3)),
    Variant("LK60", "next close", P(supplier), moc(1)),
    Variant("LK60", "customer moved with news, 3 sessions", P(supplier, news=True), moc(3)),
    Variant("LK60", "links ended two years ago, 3 sessions (control)", P(supplier, graph="old"), moc(3)),
    Variant("LK14", "main: releases that read alike, open to close", P(alike), MOO),
    Variant("LK14", "next close", P(alike), moo(1)),
    Variant("LK14", "three nearest", P(alike, k=3), MOO),
    Variant("LK14", "like its previous release", P(alike, kind="prev"), MOO),
    Variant("LK14", "text peers 26 to 50 (control)", P(alike, near=True), MOO),
    Variant("LK9", "main: sales in China, open to close", P(abroad), MOO),
    Variant("LK9", "all countries", P(abroad, country="all"), MOO),
    Variant("LK9", "all countries, next close", P(abroad, country="all"), moo(1)),
    Variant("LK9", "two such reporters, all countries", P(abroad, country="all", two=True), MOO),
    Variant("LK9", "same industries, no sales there, all countries (control)", P(abroad, country="all", none=True), MOO),
]  # fmt: skip
