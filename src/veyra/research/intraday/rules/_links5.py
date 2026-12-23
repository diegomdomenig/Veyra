"""F301, what the L ideas share: the linked trade itself, the past opening prints it is graded by, and the jury.

The tables are built by ``python -m veyra.research.intraday.rules._links5`` and hold **opening prints only**, never a
day's return (``r5/tables``):

- ``links5_events``: one row per source event (a move of 1.5 daily volatilities, no deal, no FDA letter) and
  session: ``n`` 1, ``xy`` the sum over its quiet linked names of print x implied move, ``yy`` the sum of the
  squared implied moves (the source's move capped at 5 daily volatilities);
- ``links5_names``: the same per linked name and session, with the mean implied move over its sources;
- ``links5_sources``: each source of the linked trade with the trait of its cluster, and ``links5_trades``:
  each candidate trade with the trait, the name's own slope and its rank. They hold what was known at
  09:25 and are read for past quantiles only.

A print is known when the auction has printed, so a row may be used from the next session on (``known``). The
rules read rows at least one session old (quantiles), 5 sessions old (own slope) or 40 (trait)."""

from __future__ import annotations

import gc
from functools import lru_cache

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3
from veyra.research.intraday import r3_ref as R

from . import _events as E
from . import _night4 as N

C = pl.col
TABLES = R.ROOT.parent / "r5" / "tables"
EVENTS, NAMES = TABLES / "links5_events.parquet", TABLES / "links5_names.parquet"
SOURCES, TRADES = TABLES / "links5_sources.parquet", TABLES / "links5_trades.parquet"
NO_SIGN = ["F", "A"]  # FDA letters and deals: no common sign
TRAIT, OWN, YEAR = (40, 250), (5, 250), (1, 250)  # sessions back
GROUPS = (500, 1000)


# ---- the linked trade


def linked(D, z=2.0, cap=False, drop=False, text=True, only=None):
    """Pairs of an overnight source (``z`` daily volatilities by 09:25) and its quiet names, linked in at least two
    of the eight graphs (``text=False``: of the seven without ``tnic3``). ``cap``: at most 5 daily volatilities
    of the source's move count; ``drop``: without deals and FDA letters."""
    x = N.pairs(D).filter(C("ok") & (C("zd").abs() >= z) & C("y").is_finite())
    if not text:
        x = x.with_columns(n=C("n") - C("tnic3").cast(pl.UInt32))
    x = x.filter(C("n") >= 2)
    if drop:
        x = x.filter(~C("ev").is_in(NO_SIGN))
    if cap:
        x = x.with_columns(y=C("y") * (5 / C("zd").abs()).clip(None, 1.0))
    return x if only is None else x.filter(only)


def order(D, g, share=1 / 3, lo=0.25, hi=np.inf, **cols):
    """Orders at 09:25 for the opening auction from ``_night4.total``: with the implied move, at a limit of
    ``share`` of it beyond the previous close and SPY's pre-market gap (None: at the market)."""
    d, j, y = E.cols(g, "d", "j", "y")
    ok = E.member(D, d, j) & (np.abs(y) >= lo) & (np.abs(y) < hi)
    d, j, y = d[ok], j[ok], y[ok]
    cols = {k: v[ok] for k, v in cols.items()}
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    if share is not None:
        spy, pc = D.etf["SPY"], D.pre["pc"]
        with np.errstate(invalid="ignore"):
            m = np.nan_to_num(E.premarket(D)[:, spy] / pc[:, spy] - 1)
        r = np.nan_to_num(D.pre["beta"][d, j], nan=1.0) * m[d] + share * y * D.pre["sigma"][d, j]
        cols["limit"] = pc[d, j] * (1 + r)
    return D.frame(d, j, -5, np.sign(y), beta=b, want=y, **cols)


def none(D, limit=True):
    return D.frame([], [], 0, [], beta=[], want=[], **({"limit": []} if limit else {}))


# ---- past prints


def prints(D):
    """The linked names' opening prints (``build`` only: they are known after the open): against the sector
    fund, in daily volatilities, cut at 5, less the median print of the sector's quiet unlinked names."""
    with np.errstate(invalid="ignore", divide="ignore"):
        r = D.resid(D.at_open["r_on"], "sector") / D.pre["sigma"]
    r = np.where(D.at_open["open_ok"], np.clip(r, -5, 5), np.nan)
    x = linked(D, z=1.5, cap=True, drop=True).filter(C("y").abs() > 0.05)
    d, j = E.cols(x, "d", "j")
    tied = np.zeros((D.D, D.N), bool)
    tied[d, j] = True
    free = N.quiet(D) & np.isfinite(r) & ~tied
    med = np.full((D.D, D.N), np.nan)
    for a in range(D.D):
        for s in np.unique(D.sector[a]):
            m = D.sector[a] == s
            if (m & free[a]).sum() >= 8:
                med[a, m] = np.median(r[a, m & free[a]])
    x = x.with_columns(q=pl.Series((r - med)[d, j])).filter(C("q").is_finite())
    x = x.with_columns(xy=C("q") * C("y"), yy=C("y") ** 2)
    e = x.group_by("d", "src").agg(C("xy", "yy").sum(), n=pl.lit(1.0)).sort("d", "src")
    m = x.group_by("d", "j").agg(y=C("y").mean(), q=C("q").first()).filter(C("y").abs() >= 0.1)
    m = m.with_columns(xy=C("q") * C("y"), yy=C("y") ** 2, n=pl.lit(1.0)).drop("q", "y")
    return dated(D, e, "src"), dated(D, m.sort("d", "j"), "j")


def dated(D, x, name):
    """``x`` with the session's date, the security and the first date on which it may be used."""
    d, j = E.cols(x, "d", name)
    cal = sessions()
    day = D.dates[d].astype("datetime64[D]")
    nxt = cal[np.minimum(np.searchsorted(cal, day) + 1, cal.size - 1)]
    return x.drop("d", name).with_columns(
        date=pl.Series(day), known=pl.Series(nxt), id=pl.Series(D.ids[j].astype(str), dtype=pl.String)
    )  # fmt: skip


def sessions():
    return r3.calendar()["date"].to_numpy().astype("datetime64[D]")


@lru_cache(maxsize=8)
def table(path):
    return pl.read_parquet(path)


def back(D, t, cols, span):
    """(D, N) sums of ``cols`` of the table ``t`` over the sessions ``span`` = (nearest, furthest) before
    each session; the nearest is at least 1, so nothing of the session itself is read."""
    assert span[0] >= 1
    cal = sessions()
    now = np.searchsorted(cal, D.dates.astype("datetime64[D]"))
    first = now[0] - span[1]
    pos = pl.DataFrame({"id": D.ids.astype(str), "j": np.arange(D.N)})
    t = t.filter(C("date").is_between(cal[max(first, 0)], cal[now[-1]], closed="left"))
    t = t.join(pos, on="id")
    s, j = (
        np.searchsorted(cal, t["date"].to_numpy().astype("datetime64[D]")) - first,
        t["j"].to_numpy(),
    )
    out = []
    for c in cols:
        a = np.zeros((now[-1] - first + 1, D.N))
        np.add.at(a, (s, j), t[c].to_numpy())
        a = np.concatenate([np.zeros((1, D.N)), np.cumsum(a, axis=0)])
        i = now - first
        out.append(a[i - span[0] + 1] - a[np.maximum(i - span[1], 0)])
    return out


def summed(x, keys, **cols):
    """Sums of ``cols`` by ``keys``, added strictly row by row: the group sums of polars depend, in the last
    digit, on where a group stands in the frame, and the look-ahead test compares exactly."""
    u = x.select(keys).unique().sort(keys)
    g = x.select(keys).join(u.with_row_index("_g"), on=keys, how="left", maintain_order="left")[
        "_g"
    ]
    g = g.to_numpy().astype(np.int64)
    return u.with_columns(
        **{k: pl.Series(np.bincount(g, np.asarray(v, float), u.height)) for k, v in cols.items()}
    )


def traits(D, x, t=None):
    """The sources of the pairs ``x``: how much of the implied move the opening prints of its cluster (the
    source and tonight's linked names) made when one of them was the source, 40 to 250 sessions ago; at least
    five such events, else null."""
    n, xy, yy = back(D, table(EVENTS) if t is None else t, ("n", "xy", "yy"), TRAIT)
    e = pl.concat([x.select("d", "src", k="j"), x.select("d", "src", k="src").unique()])
    d, k = E.cols(e, "d", "k")
    e = summed(e, ["d", "src"], n=n[d, k], xy=xy[d, k], yy=yy[d, k])
    return e.select(
        "d", "src", trait=pl.when((C("n") > 4.5) & (C("yy") > 0)).then(C("xy") / C("yy"))
    )


def graded(D, x, t=None):
    return x.join(traits(D, x, t), on=["d", "src"], how="left", maintain_order="left")


def own_slope(D, t=None):
    """(D, N) the name's own slope as a linked name, 5 to 250 sessions ago, on at least 8 mornings."""
    n, xy, yy = back(D, table(NAMES) if t is None else t, ("n", "xy", "yy"), OWN)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n > 7.5, xy / yy, np.nan)


def cuts(D, date, value, qs, least=100):
    """(D, len(qs)) quantiles of the rows (``date``, ``value``) of the 250 sessions before each session."""
    cal = sessions()
    s = np.searchsorted(cal, np.asarray(date).astype("datetime64[D]"))
    o = np.argsort(s, kind="stable")
    s, v = s[o], np.asarray(value, float)[o]
    out = np.full((D.D, len(qs)), np.nan)
    for a, i in enumerate(np.searchsorted(cal, D.dates.astype("datetime64[D]"))):
        w = v[np.searchsorted(s, i - YEAR[1]) : np.searchsorted(s, i - YEAR[0], side="right")]
        if w.size >= least:
            out[a] = np.quantile(w, qs)
    return out


def fifths(D, x):
    """``x`` graded, with ``fifth`` 1 (news hardly travels) to 5 among the sources of the year before; 0: no trait."""
    x = graded(D, x)
    t = table(SOURCES)
    q = cuts(D, t["date"].to_numpy(), t["trait"].to_numpy(), (0.2, 0.4, 0.6, 0.8))[
        x["d"].to_numpy()
    ]
    v = x["trait"].fill_null(np.nan).to_numpy()
    with np.errstate(invalid="ignore"):
        f = np.where(np.isfinite(v) & np.isfinite(q[:, 0]), 1 + (v[:, None] >= q).sum(axis=1), 0)
    return x.with_columns(fifth=pl.Series(f))


def per_trade(x):
    """One row per session and name: ``_night4.total`` with the trait averaged over the sources that have one."""
    g = N.total(x, C("n"))
    x = x.filter(C("trait").is_not_null())
    n, v = (x[c].cast(pl.Float64).to_numpy() for c in ("n", "trait"))
    t = summed(x, ["d", "j"], nv=n * v, w=n).select("d", "j", trait=C("nv") / C("w"))
    return g.join(t, on=["d", "j"], how="left", maintain_order="left")


def group(rank):
    return np.digitize(np.nan_to_num(rank, nan=9999), GROUPS)


# ---- the jury


def jury(D, x):
    """Per linked name with at least three other quiet names of the same sources that have traded before the
    bell: ``q``, the slope through zero of these jurors' moves against the sector fund (daily volatilities, cut
    at 5) on their implied moves. The sector's other quiet traded names (at least five): ``rest``, their mean move
    in normal nights, and ``net``, the slope after their mean move is taken off the jurors' moves."""
    seen = np.isfinite(E.premarket(D))
    g, gz = E.gap_seen(D, "sector")
    with np.errstate(invalid="ignore", divide="ignore"):
        o = np.clip(np.nan_to_num(g / D.pre["sigma"]), -5, 5)
    a, b = E.cols(x, "d", "j")
    v = (
        x.select("d", "src", k="j", v="y")
        .with_columns(o=pl.Series(o[a, b]))
        .filter(pl.Series(seen[a, b]))
    )
    t = x.select("d", "src", "j").join(v, on=["d", "src"]).filter(C("j") != C("k"))
    f = t.group_by("d", "j").agg(
        ov=(C("o") * C("v")).sum(), v=C("v").sum(), vv=(C("v") ** 2).sum(), m=C("k").n_unique()
    ).filter(C("m") >= 3).sort("d", "j")  # fmt: skip
    # the sector's sums less the jurors and the name itself
    use = N.quiet(D) & np.isfinite(gz)
    z = np.clip(np.nan_to_num(gz), -5, 5)
    sec, S = D.sector + 1, D.N + 1
    key = np.arange(D.D)[:, None] * S + sec
    tot = [np.bincount(key[use], w[use], minlength=D.D * S) for w in (np.ones(use.shape), o, z)]
    t = t.select("d", "j", "k").unique()
    d, j, k = E.cols(t, "d", "j", "k")
    same = (sec[d, j] == sec[d, k]) & use[d, k]
    off = t.with_columns(
        n=pl.Series(same * 1.0), o=pl.Series(same * o[d, k]), z=pl.Series(same * z[d, k])
    )
    off = off.group_by("d", "j").agg(C("n", "o", "z").sum())
    f = f.join(off, on=["d", "j"], how="left", maintain_order="left")
    d, j = E.cols(f, "d", "j")
    me = use[d, j]
    n, so, sz = (
        q[key[d, j]] - f[c].to_numpy() - me * w[d, j]
        for q, c, w in zip(tot, "noz", (np.ones(use.shape), o, z), strict=True)
    )
    with np.errstate(invalid="ignore", divide="ignore"):
        so, sz = (np.where(n > 4.5, w / n, np.nan) for w in (so, sz))
    return f.select(
        "d", "j", "m", q=C("ov") / C("vv"),
        net=(C("ov") - pl.Series(so) * C("v")) / C("vv"), rest=pl.Series(sz),
    )  # fmt: skip


# ---- builder


def build(years=range(2012, 2022)):
    from veyra.research.intraday import r3_data as RD

    TABLES.mkdir(parents=True, exist_ok=True)
    parts = {p: [] for p in (EVENTS, NAMES, SOURCES, TRADES)}
    for y in years:
        D = RD.load(y)
        for p, t in zip((EVENTS, NAMES), prints(D), strict=True):
            parts[p].append(t)
        x = graded(D, linked(D), pl.concat(parts[EVENTS]))
        s = x.select("d", "src", "trait", "ev").unique().drop_nulls("trait").sort("d", "src")
        parts[SOURCES].append(dated(D, s, "src"))
        g = per_trade(x).filter((C("y").abs() >= 0.25) & C("trait").is_not_null())
        d, j = E.cols(g, "d", "j")
        own = own_slope(D, pl.concat(parts[NAMES]))[d, j]
        g = g.select("d", "j", "trait", "y").with_columns(
            own=pl.Series(own), size=pl.Series(group(D.pre["rank"][d, j]))
        )
        parts[TRADES].append(dated(D, g, "j"))
        print(y, {p.stem: t[-1].height for p, t in parts.items()}, flush=True)
        del D
        gc.collect()
    for p, t in parts.items():
        write_parquet_atomic(pl.concat(t), p)


if __name__ == "__main__":
    build()
