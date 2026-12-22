"""F209: every overnight event of a year with every name linked to it, once per year of ``Data``.

``pairs(D)`` has one row per source (a name with an event since the last close and a pre-market residual move of
at least 1.5 normal nights at 09:25) and linked name: ``d``, ``src``, ``j``; the source's event ``ev`` (``E`` results
after the last close, ``M`` this morning's, then without results ``G`` guidance, ``R`` a rating change, ``F``
FDA, ``A`` a deal, ``O`` any other first story or 8-K) and its ``side``; its move ``r`` and the same over a normal
night (``zn``) and a normal day (``zd``); a column per graph (true: among the source's 15 nearest) with their
number ``n``, ``text``: among its 50 nearest text peers; ``y``: the linked name's 60-session beta to the source x ``r`` over its own daily
volatility (NaN where the beta is negative or unknown); ``own``: the linked name's pre-market residual move in the
same unit (0 without a price); ``ok``: the linked name is a member without results in this or the last session
and without a story, 8-K or rating of its own since the last close."""

import numpy as np
import polars as pl

from . import _events as E
from . import _links4 as L

GRAPHS = ("tnic3", "cover", "news_bz", "own13f", "corr", "supplier", "customer", "tech")
K = 15


def betas(D, d, i, j, step=200_000):
    out = np.full(d.size, np.nan)
    for a in range(0, d.size, step):
        s = slice(a, a + step)
        out[s] = D.pair_beta(d[s], i[s], j[s])
    return out


def sources(D, z=1.5):
    """The names with an event known by 09:25 and a move, one row each."""
    e = D.events("release", "story", "8-K", "rating").filter(pl.col("t") <= -5)
    rel = (pl.col("kind") == "release") | ((pl.col("kind") == "8-K") & pl.col("flag"))
    story = (pl.col("kind") == "story") & (pl.col("tag") != "earnings")
    e = e.with_columns(
        c=pl.when(rel & (pl.col("t") < E.PRE)).then(0).when(rel).then(1)
        .when(story & (pl.col("tag") == "guidance")).then(2).when(pl.col("kind") == "rating").then(3)
        .when(story & (pl.col("tag") == "fda")).then(4)
        .when((story & (pl.col("tag") == "m&a")) | pl.col("tag").str.contains("1.01", literal=True)).then(5)
        .when(story & pl.col("flag")).then(6).when(pl.col("kind") == "8-K").then(6).otherwise(9)
    ).filter(pl.col("c") < 9)  # fmt: skip
    x = e.sort("d", "j", "c", "t").group_by("d", "j", maintain_order=True).agg(
        pl.col("c").first(), pl.col("side").first(), pl.col("t").first(), pl.col("value").first(), pl.col("ref").first())  # fmt: skip
    d, j = E.cols(x, "d", "j")
    r = E.gap_seen(D, "SPY")[0][d, j]
    with np.errstate(invalid="ignore"):
        zn, zd = r / D.pre["sig_on"][d, j], r / D.pre["sigma"][d, j]
        ok = (np.abs(zn) >= z) & E.member(D, d, j)
    names = np.array(["E", "M", "G", "R", "F", "A", "O"])
    return x.with_columns(ev=pl.Series(names[x["c"].to_numpy()]), r=pl.Series(r), zn=pl.Series(zn), zd=pl.Series(zd)
                          ).filter(pl.Series(ok)).drop("c")  # fmt: skip


def quiet(D):
    """(D, N) members that could be traded at 09:25: nothing of their own, no results now or a session ago."""
    if "_quiet4" not in D.__dict__:
        d, j = np.nonzero(D.top(2000))
        k = ~L.busy(D, d, j, -5, 1, ("release",)) & (D.news_count(d, j, None, -5) == 0)
        k &= ~E.own_news(D, d, j, -5, ("rating", "story", "8-K", "release", "offering", "13D"))
        q = np.zeros((D.D, D.N), bool)
        q[d[k], j[k]] = True
        D.__dict__["_quiet4"] = q
    return D.__dict__["_quiet4"]


def own_z(D):
    """(D, N) the name's own pre-market residual move over its daily volatility; 0 without a price."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nan_to_num(E.gap_seen(D, "SPY")[0] / D.pre["sigma"])


def join(D, s, r, o, **cols):
    """Pairs of the sources ``s`` (rows ``r``) and names ``o`` with the columns described above."""
    d, i = (s[c].to_numpy()[r] for c in ("d", "j"))
    ok = o != i
    r, o, d, i = r[ok], o[ok], d[ok], i[ok]
    b = betas(D, d, o, i)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.where(b > 0, b * s["r"].to_numpy()[r] / D.pre["sigma"][d, o], np.nan)
    x = {c: s[c].gather(r) for c in ("ev", "side", "t", "value", "ref", "r", "zn", "zd")}
    return pl.DataFrame({"d": d, "src": i, "j": o, **x, "y": y, "own": own_z(D)[d, o], "ok": quiet(D)[d, o],
                         **{c: v[ok] for c, v in cols.items()}})  # fmt: skip


def pairs(D):
    if "_pairs4" not in D.__dict__:
        s = sources(D)
        d, j = E.cols(s, "d", "j")
        parts = []
        for q in GRAPHS:
            r, o, _ = L.nb(D, d, j, q, K)
            parts.append(
                pl.DataFrame(
                    {"r": r, "o": o, "g": q}, schema_overrides={"r": pl.Int64, "o": pl.Int64}
                ).unique()
            )
        x = (
            pl.concat(parts)
            .group_by("r", "o")
            .agg(*[(pl.col("g") == q).any().alias(q) for q in GRAPHS], n=pl.len())
        )
        x = x.sort("r", "o")
        r, o = E.cols(x, "r", "o")
        a, b, _ = L.nb(D, d, j, "tnic3", 50)
        text = np.isin(r * D.N + o, a * D.N + b)
        D.__dict__["_pairs4"] = join(
            D, s, r, o, text=text, **{c: x[c].to_numpy() for c in (*GRAPHS, "n")}
        )
    return D.__dict__["_pairs4"]


def redraw(D, x, same_size=False, seed=7):
    """The pairs ``x`` with each linked name replaced by another of its sector: drawn at random among the
    session's members, or (``same_size``) the next in size that is not linked to the source in ``x``."""
    rng_key = (D.dates.astype("datetime64[D]").astype(np.int64) + seed).tolist()
    d, j, i = E.cols(x, "d", "j", "src")
    out = np.full(d.size, -1)
    taken = set((d * D.N * D.N + i * D.N + j).tolist()) if same_size else ()
    order = np.argsort(d, kind="stable")
    cut = np.searchsorted(d[order], np.arange(D.D + 1))
    member, rank = D.top(2000), D.pre["rank"]
    for a in np.unique(d):
        rows = order[cut[a] : cut[a + 1]]
        sec = D.sector[a]
        rng = np.random.default_rng(rng_key[a])
        for g in np.unique(sec[j[rows]]):
            u = rows[sec[j[rows]] == g]
            c = np.flatnonzero(member[a] & (sec == g))
            if c.size < 5:
                continue
            if not same_size:
                out[u] = c[rng.integers(0, c.size, u.size)]
                continue
            c = c[np.argsort(rank[a, c], kind="stable")]
            at = np.searchsorted(rank[a, c], rank[a, j[u]])
            for m, p in zip(u, at, strict=True):
                for h in (1, -1, 2, -2, 3, -3, 4, -4, 5, -5):
                    q = p + h
                    if (
                        0 <= q < c.size
                        and c[q] != i[m]
                        and (int(a) * D.N * D.N + int(i[m]) * D.N + int(c[q])) not in taken
                    ):
                        out[m] = c[q]
                        break
    return out


def swapped(D, x, same_size=False):
    """The pairs ``x`` after :func:`redraw`."""
    if not x.height:
        return x
    o = redraw(D, x, same_size)
    x = x.with_columns(j=pl.Series(o)).filter(pl.col("j") >= 0).filter(pl.col("j") != pl.col("src"))
    d, i, j = E.cols(x, "d", "src", "j")
    b = betas(D, d, j, i)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.where(b > 0, b * x["r"].to_numpy() / D.pre["sigma"][d, j], np.nan)
    return x.with_columns(
        y=pl.Series(y), own=pl.Series(own_z(D)[d, j]), ok=pl.Series(quiet(D)[d, j])
    )


def total(x, weight=None):
    """One row per session and name: ``y`` the (weighted) mean implied move, ``agree`` its size over the mean
    of the sizes, ``k`` the number of sources, ``own``."""
    w = pl.lit(1.0) if weight is None else weight
    x = x.filter(pl.col("y").is_finite()).with_columns(_w=w.cast(pl.Float64))
    a = pl.col("_w") * pl.col("y")
    return x.group_by("d", "j").agg(
        y=a.sum() / pl.col("_w").sum(), agree=a.sum().abs() / a.abs().sum(), k=pl.len(), own=pl.col("own").first(),
        n=pl.col("n").max() if "n" in x.columns else pl.lit(0)).sort("d", "j")  # fmt: skip


def trade(D, g, share=1 / 3, floor=0.25, moved=False, top=2000, lo=0, extra=None, **cols):
    """Trades at 09:25 from :func:`total`: with the implied move (at least ``floor`` daily volatilities) where
    the name has made less than ``share`` of it (None: whatever; ``moved``: more)."""
    d, j, y, v = E.cols(g, "d", "j", "y", "own")
    ok = E.member(D, d, j, top, lo) & (np.abs(y) >= floor)
    if share is not None:
        u = v * np.sign(y)
        ok &= (u >= share * np.abs(y)) if moved else (u < share * np.abs(y))
    if extra is not None:
        ok &= extra(d, j)
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d[ok], j[ok], -5, np.sign(y[ok]), want=y[ok], beta=b[ok])
