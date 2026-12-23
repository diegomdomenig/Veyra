"""Round 6, family "results": what the modules f434 to f438 share.

``first45`` measures the first minutes of a results call as F207 does (same units, clocks and control: reporters
whose call is over, on a drawn clock) and adds what else is known at that minute, as columns ``k_*``:

- ``k_z``: the call's own sector-relative move, in normal moves for that time of day (a results day has twice as much);
- ``k_day``: the move from the last close to the call, ``k_gap`` the opening gap (over a normal night), ``k_wait``
  the move from 09:45 to the call: each times the sign of the call's move, so positive means "the call confirms it";
- ``k_nod``: the mean move, in units, of the three closest text peers over the same minutes, times the sign of the
  call's move; ``k_rnd`` the same for three names drawn from the industry. Peers with results in this session or the
  three before, or with an item of their own since the last close, are no jurors; NaN with fewer than two;
- ``k_pace``: volume over normal during the call, over the same from 09:45 to the call; ``k_c``: the call's start.

Only ``Data`` is read; every number ends at the decision minute."""

import numpy as np
import polars as pl

from . import _calls as C
from . import _events as E
from . import _more as M

KINDS = ("story", "8-K", "release", "rating", "offering", "13D")


def held(D, lo, hi, by=390):
    """The first call of a name that starts in minutes ``lo`` to ``hi``: d, j, start. Results known by 09:25 and the 8-K, whose
    text gives the hour, in before the call and by minute ``by``. (``_calls.calls`` picks a name's first call before
    it asks when it was known, so a second one, announced later, could displace it.)"""
    f = D.events("8-K").select("d", "j", "ref", t8="t").unique(["d", "j", "ref"])
    q = (pl.col("x").is_between(lo, hi) & (pl.col("t") < pl.col("x")) & (pl.col("t") <= -5) & pl.col("flag")
         & ~pl.col("tag").str.starts_with("/") & ~pl.col("tag").str.ends_with("guess"))  # fmt: skip
    e = M.ev(D, "+call", q=q).join(f, on=["d", "j", "ref"]).filter(
        (pl.col("t8") < pl.col("x")) & (pl.col("t8") <= by))  # fmt: skip
    e = e.sort("d", "x", "j", "ref").unique(["d", "j"], keep="first", maintain_order=True)
    d, j, x = E.cols(e, "d", "j", "x")
    return d.astype(np.int64), j.astype(np.int64), x


def callers(D, who="call", lo=0, hi=270, by=390):
    """d, j and the call's start on the 5-minute grid. ``early``: reporters whose call was over by the open."""
    if who == "early":
        d, j, c = C.early(D)
        k = (c >= lo) & (c <= hi)
        return d[k], j[k], c[k].astype(np.int64)
    d, j, x = held(D, lo, hi, by)
    return d, j, C.grid(x)


def _reported(D):
    """(D, N) results in the session's window or in the three sessions before."""
    if "_c6_rep" not in D.__dict__:
        e = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
        D.__dict__["_c6_rep"] = E.lately(E.mask(D, e), 3)
    return D.__dict__["_c6_rep"]


def first_seen(D, d, j):
    """The minute at which results of the session's window were first known (evenings before: under -600)."""
    if "_c6_seen" not in D.__dict__:
        e = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
        e = E.once(e)
        t = np.full((D.D, D.N), 9_999)
        t[e["d"].to_numpy(), e["j"].to_numpy()] = e["t"].to_numpy()
        D.__dict__["_c6_seen"] = t
    return D.__dict__["_c6_seen"][d, j]


def _drawn(D, d, j, n=12):
    """Up to ``n`` names of the same two-digit industry for each row, in an order fixed by date and names."""
    sic, mem, day = D.pre["sic2"], D.pre["member"], D.dates.astype("datetime64[D]").astype(np.int64)
    r, o = [], []
    for i, (a, b) in enumerate(zip(d, j, strict=True)):
        if sic[a, b] < 0:
            continue
        c = np.flatnonzero((sic[a] == sic[a, b]) & mem[a])
        c = c[c != b]
        h = (c * 104_729 + day[a] * 7_919 + b * 31_337) % 1_000_003
        c = c[np.argsort(h, kind="stable")][:n]
        r.append(np.full(c.size, i))
        o.append(c)
    if not r:
        return np.zeros(0, np.int64), np.zeros(0, np.int64)
    return np.concatenate(r), np.concatenate(o)


def jury(D, d, j, t0, t1, who="peers"):
    """Mean move in units of three jurors of each row from ``t0`` to ``t1`` (NaN with fewer than two)."""
    r, o = _drawn(D, d, j) if who == "random" else D.linked(d, j, "tnic3", 5)[:2]
    out = np.full(d.size, np.nan)
    if not r.size:
        return out
    ok = E.member(D, d[r], o) & ~_reported(D)[d[r], o] & ~E.own_news(D, d[r], o, t1[r], KINDS)
    r, o = r[ok], o[ok]
    _, u, _ = E.move(D, d[r], o, t0[r], t1[r])
    ok = np.isfinite(u)
    r, u = r[ok], u[ok]
    first = np.searchsorted(r, r)  # rows come in order: the place of each juror in its row
    ok = np.arange(r.size) - first < 3
    r, u = r[ok], u[ok]
    n = np.bincount(r, minlength=d.size)
    s = np.bincount(r, u, minlength=d.size)
    return np.where(n >= 2, s / np.maximum(n, 1), np.nan)


def first45(D, who="call", wait=45, z=1.0, lo=0, hi=270, day="", nod="", wide=False):
    """Follow the first ``wait`` minutes of the call where they moved the stock by ``z`` units. ``day``:
    ``with`` only where the move from the last close to the call was at least one unit the same way, ``quiet``
    where it was under one unit. ``nod``: only where the jury (``peers`` or ``random``) moved the same way by 0.3."""
    d, j, c = callers(D, who, lo, hi)
    t1 = c + wait
    r, u, v = E.move(D, d, j, c, t1)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(u) >= z)
    d, j, c, t1, r, u, v = (x[k] for x in (d, j, c, t1, r, u, v))
    s = np.sign(r)
    b = E.move(D, d, j, np.full(d.size, -1), np.maximum(c, 5))[1]
    b = np.where(c >= 5, b, np.nan)
    more = {"k_z": np.abs(u), "k_day": s * b, "k_c": c}
    with np.errstate(invalid="ignore", divide="ignore"):
        k = {
            "": np.ones(d.size, bool),
            "with": s * b >= 1,
            "quiet": np.abs(b) < 1,
            "not against": s * b > -1,
        }[day]
        if nod or wide:
            for name in ("peers", "random") if wide else (nod,):
                q = s * jury(D, d, j, c, t1, name)
                more["k_nod" if name == "peers" else "k_rnd"] = q
                if name == nod:
                    k = k & (q > 0.3)
        if wide:
            gap = D.resid(D.at_open["r_on"]) / D.pre["sig_on"]
            more["k_gap"] = np.where(D.at_open["open_t"][d, j] <= t1, s * gap[d, j], np.nan)
            late = c > 15
            w = E.move(D, d, j, np.full(d.size, 15), np.maximum(c, 20))
            more["k_wait"] = np.where(late, s * w[1], np.nan)
            more["k_pace"] = np.where(late, v / w[2], np.nan)
    return D.frame(d[k], j[k], t1[k], s[k], **{a: x[k] for a, x in more.items()})
