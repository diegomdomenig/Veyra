"""F302, W-01: names linked to a stock that has moved before the bell and nobody knows why.

Source: top 2000, moved 1.5 normal nights by 09:25 against SPY **and** against its sector, on at least normal pre-market
volume, with no story, release, 8-K, rating, offering, 13D or insider form since the last close and no ex-date. Linked
names: in at least two of five graphs, quiet, less than a third of the implied move made. Decided at 09:25, market
order in the opening auction, implied move of at least 0.25 daily volatilities, out in the closing auction, against
the sector fund.

Forecast: 7-10 bp gross, cost 4.6 (8 was the bar of the pair's probe, which gave 9.4). Refuted by names that are **not**
linked to the source: if they earn as much at an equal implied move (the pair: near 14 bp per daily volatility), W-01 is struck
out. Also under 5 bp on days with fewer than 20 nameless sources.

Three controls without a link, all of the same sector and quiet:
- ``pairs``: every linked name replaced by the nearest in size and volatility without a link to that source in any of the
  eight graphs (nor among its 50 nearest texts), traded on its **own** implied move;
- ``twin``: for every trade, the nearest name in size and volatility that is not linked to any source of the
  morning, on the **same side** and with the same implied move, each used once; ``twins=True`` is the linked trades
  that have one, so that both sides are the same mornings, sectors, sizes and implied moves;
- ``redraw``: the next in size (``_night4.redraw``), as the thesis names it.

Fixed for 2018-2021, after 2012-2017 had been seen: the main variant earns 7 bp gross or more, linked trades less
their unlinked twins 5 or more, and days with fewer than 20 sources 5 or more."""

import numpy as np
import polars as pl

from . import Variant, partial, sector
from . import _events as E
from . import _links4 as L
from . import _night4 as N
from . import f209_peer_links as F
from ._links4 import MOO

C = pl.col
FIVE = ("tnic3", "cover", "news_bz", "own13f", "corr")
OWN = ("rating", "story", "8-K", "release", "offering", "13D", "insider")
NEAR = (0.4, 0.3)  # largest difference in log(rank + 20) and in log volatility


def nameless(D, z=1.5, dollars=0.0):
    """The sources, one row each, with the columns of ``_night4.sources`` that ``join`` reads."""
    r, rs = E.gap_seen(D, "SPY")[0], E.gap_seen(D, "sector")[0]
    vol, norm = F.volume(D)
    with np.errstate(invalid="ignore", divide="ignore"):
        zn, zd, zs = r / D.pre["sig_on"], r / D.pre["sigma"], rs / D.pre["sig_on"]
        m = D.top(2000) & (np.abs(zn) >= z) & (np.abs(zs) >= z) & (rs * r > 0)
        m &= (vol >= norm) & (norm > 0) & (vol * D.pre["pc"] >= dollars)
    d, j = np.nonzero(m)
    q = (D.news_count(d, j, None, -5) == 0) & ~L.busy(D, d, j, -5, 1, ("release",))
    q &= ~E.own_news(D, d, j, -5, OWN) & (D.pre["dps"][d, j] == 0)
    d, j = d[q], j[q]
    k = d.size
    return pl.DataFrame({
        "d": d, "j": j, "ev": ["N"] * k, "side": np.zeros(k, np.int8), "t": np.full(k, -5), "value": np.zeros(k),
        "ref": [""] * k, "r": r[d, j], "zn": zn[d, j], "zd": zd[d, j]})  # fmt: skip


def links(D, s, graphs, k=N.K):
    """Row of ``s``, linked name and number of ``graphs``."""
    d, j = E.cols(s, "d", "j")
    parts = [np.stack(L.nb(D, d, j, q, k)[:2]) for q in graphs]
    x = pl.concat([pl.DataFrame({"r": p[0], "o": p[1]}).cast(pl.Int64).unique() for p in parts])
    return x.group_by("r", "o").agg(n=pl.len()).sort("r", "o")


def tied(D, s):
    """(sources, N) which names are linked to a source in any graph, or are the source."""
    out = np.zeros((s.height, D.N), bool)
    for g, k in ((N.GRAPHS, N.K), (("tnic3",), 50)):
        out[tuple(E.cols(links(D, s, g, k), "r", "o"))] = True
    out[np.arange(s.height), s["j"].to_numpy()] = True
    return out


def nearest(D, d, j, banned, once):
    """For each row (session, name) the quiet name of its sector nearest in size and volatility that
    ``banned(rows)`` (rows, N) does not exclude; -1 where none is near. ``once``: no name twice in a session."""
    out = np.full(d.size, -1)
    q, size = N.quiet(D), np.log(D.pre["rank"] + 20.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        vol = np.log(D.pre["sigma"])
    sec = D.sector
    for a in np.unique(d):
        day = np.flatnonzero(d == a)
        for g in np.unique(sec[a, j[day]]):
            u = day[sec[a, j[day]] == g]
            c = np.flatnonzero(q[a] & (sec[a] == g) & np.isfinite(vol[a]))
            if not c.size:
                continue
            x = np.abs(size[a, j[u]][:, None] - size[a, c]) / NEAR[0]
            y = np.abs(vol[a, j[u]][:, None] - vol[a, c]) / NEAR[1]
            w = np.where((x <= 1) & (y <= 1) & ~banned(u)[:, c], x + y, np.inf)
            if not once:
                b = w.argmin(axis=1)
                ok = np.isfinite(w[np.arange(u.size), b])
                out[u[ok]] = c[b[ok]]
                continue
            for _ in range(min(w.shape)):  # the nearest pair first
                m, n = np.unravel_index(np.argmin(w), w.shape)
                if not np.isfinite(w[m, n]):
                    break
                out[u[m]] = c[n]
                w[m], w[:, n] = np.inf, np.inf
    return out


def pairs(D, least=2, dollars=0.0, graphs=FIVE, control=None):
    s = nameless(D, dollars=dollars)
    if not s.height:
        return s, None
    x = links(D, s, graphs).filter(C("n") >= least)
    r, o = E.cols(x, "r", "o")
    if control == "pairs":
        t = tied(D, s)
        o = nearest(D, s["d"].to_numpy()[r], o, lambda u: t[r[u]], False)
        r, o = r[o >= 0], o[o >= 0]
        x = pl.DataFrame({"r": r, "o": o}).unique().sort("r", "o")
        r, o = E.cols(x, "r", "o")
        return s, N.join(D, s, r, o)
    y = N.join(D, s, r, o, n=x["n"].to_numpy())
    return s, (N.swapped(D, y, True) if control == "redraw" else y)


def go(D, control=None, twins=False, few=None, even=False, share=1 / 3, **kw):
    s, x = pairs(D, control=control if control != "twin" else None, **kw)
    if x is None or not x.height:
        return D.frame([], [], 0, [], want=[], beta=[])
    g = N.total(x.filter(C("ok")))
    if few:  # sessions with fewer sources than this
        n = np.bincount(s["d"].to_numpy(), minlength=D.D)
        g = g.filter(pl.Series(n[g["d"].to_numpy()] < few))
    if control != "twin" and not twins:
        y = N.trade(D, g, share=share)
    else:
        d, j, y, v = E.cols(g, "d", "j", "y", "own")
        k = E.member(D, d, j) & (np.abs(y) >= 0.25) & (v * np.sign(y) < share * np.abs(y))
        d, j, y = d[k], j[k], y[k]
        t = tied(D, s)
        near = np.zeros((D.D, D.N), bool)  # linked to any source of the morning
        np.logical_or.at(near, s["d"].to_numpy(), t)
        o = nearest(D, d, j, lambda u: near[d[u]], True)
        k = o >= 0
        d, j, o, y = d[k], j[k], o[k], y[k]
        # the same condition on what the twin itself has made
        k = N.own_z(D)[d, o] * np.sign(y) < share * np.abs(y)
        d, y, c = d[k], y[k], (o if control == "twin" else j)[k]
        b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, c], nan=1.0), 0, 3)
        y = D.frame(d, c, -5, np.sign(y), want=y, beta=b)
    if even:  # each session counts alike
        y = y.with_columns(weight=1.0 / pl.len().over("session"))
    return y


def P(**kw):
    return sector(partial(go, **kw))


VARIANTS = [
    Variant("W-01", "main: linked in two graphs or more", P(), MOO),
    Variant("W-01", "control: not linked, nearest in size and volatility, own implied move", P(control="pairs"), MOO),
    Variant("W-01", "linked, those that have a twin", P(twins=True), MOO),
    Variant("W-01", "control: their twins, not linked, same side", P(control="twin"), MOO),
    Variant("W-01", "control: not linked, next in size", P(control="redraw"), MOO),
    Variant("W-01", "days with under 20 sources, days alike", P(few=20, even=True), MOO),
    Variant("W-01", "sources with $250,000 before the bell", P(dollars=250_000), MOO),
    Variant("W-01", "linked in three graphs or more", P(least=3), MOO),
    Variant("W-01", "links counted without tnic3", P(graphs=FIVE[1:]), MOO),
]  # fmt: skip
DIFFS = [
    ("W-01 main: linked in two graphs or more", "W-01 control: not linked, nearest in size and volatility, own implied move"),
    ("W-01 linked, those that have a twin", "W-01 control: their twins, not linked, same side"),
    ("W-01 main: linked in two graphs or more", "W-01 control: not linked, next in size"),
]  # fmt: skip
