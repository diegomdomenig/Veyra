"""Round 6, family twins: couples that part inside the day, with everything known about each leg at that minute.

``couples(D, lists, src, ...)`` finds the events of f63 and f223: pairs formed every 21 sessions from the 252 before
(``sic``: tested pairs of one industry; ``text``: closest text peers with daily correlation over 0.6), whose gap since
the previous close reaches ``z`` daily deviations and stands ``level`` deviations from its mean the same way, once a
session. One row a couple. ``src`` is the text graph: ``tenk`` (our 10-K lists, monthly, usable live) or ``tnic3``.

Labels, all of the session before or of the minutes before ``t``: ``shares`` (sweeps and signed flow since the open),
``explained`` (part of a name's half-hour variance that SPY, its sector fund and five neighbours explain), ``blood``
(joint 5-minute shocks over the number expected), ``named`` (one is among the other's ten closest in the news graph).
"""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_flow

from . import _cross as X
from . import _flow_more as FM
from . import ratio, to_sector
from .f63_stat_pairs import moves
from .f223_pairs import pairs
from .f309_tenk_peers import Peers

RD = X.RD
NOON = tuple(range(90, 301, 5))  # 11:00 to 14:30 (LK64)
DAY = tuple(range(30, 346, 5))  # 10:00 to 15:15 (LL57)
BASE = ("sic", "text")
C = pl.col


def kept(D, key, make):
    """``make()`` once per ``D`` (a part of a year in the look-ahead test is another ``D``)."""
    box = D.__dict__.setdefault("_twins6", {})
    if key not in box:
        box[key] = make()
    return box[key]


def couples(D, lists=BASE, src="tenk", times=NOON, z=2.0, level=1.5):
    """Frame of the couples that part: ``d``, ``t``, ``y``, ``x``, ``beta``, ``g`` (+1: y has run up against x), ``gap``
    (since the previous close), ``z`` (the gap in daily deviations), ``corr``, ``d0`` (formation), ``ny`` / ``nx`` (no news)."""
    return kept(
        D,
        ("couples", lists, src, times, z, level),
        lambda: _couples(D, lists, src, times, z, level),
    )


def _couples(D, lists, src, times, z, level):
    H, P, Q = RD._history(D.year), Peers(D, src), formed_pairs(D, lists, src)
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    out = []
    for d0 in range(0, D.D, 21):
        p = pairs(P, d0, lists, 5)
        if p is None:
            continue
        y, x, beta, alpha, sd, step, s0 = p
        corr = Q.filter(C("d0") == d0)["corr"].to_numpy()  # same order as the pairs
        ds = np.arange(d0, min(d0 + 21, D.D))
        s = np.searchsorted(H["dates"], D.dates[ds])
        e0 = (cum[s][:, y] - cum[s0, y]) - beta * (cum[s][:, x] - cum[s0, x]) - alpha
        done = np.zeros(e0.shape, bool)
        top = D.top(1000)[ds]
        both = top[:, y] & top[:, x]
        for t in times:
            r = moves(D, t)[ds]
            c = r[:, y] - beta * r[:, x]
            with np.errstate(invalid="ignore"):
                on = both & ~done & (np.abs(c) >= z * step) & (np.sign(c) * (e0 + c) >= level * sd)
            i, n = np.nonzero(on)
            done[i, n] = True
            if i.size:
                out.append(pl.DataFrame({
                    "d": ds[i], "t": np.full(i.size, t), "y": y[n], "x": x[n], "beta": beta[n],
                    "g": np.sign(c[i, n]), "gap": np.abs(c[i, n]), "z": np.abs(c[i, n]) / step[n],
                    "corr": corr[n], "d0": np.full(i.size, d0),
                    "ny": X.quiet(D, ds[i], y[n], t), "nx": X.quiet(D, ds[i], x[n], t),
                }))  # fmt: skip
    if not out:
        return pl.DataFrame(schema={k: pl.Int64 for k in ("d", "t", "y", "x", "d0")}
                            | {k: pl.Float64 for k in ("beta", "g", "gap", "z", "corr")}
                            | {"ny": pl.Boolean, "nx": pl.Boolean})  # fmt: skip
    return pl.concat(out).sort("d", "t", "y", "x")


def quiet(e):
    """No news on either name."""
    return e.filter(C("ny") & C("nx"))


def both_legs(D, e):
    """Both legs against the gap, the positions of a name in several couples of a minute added up."""
    d, t, y, x, g, b = (e[k].to_numpy() for k in ("d", "t", "y", "x", "g", "beta"))
    return X.net(D, np.r_[d, d], np.r_[y, x], np.r_[t, t], np.r_[-g, g * b])


def one_leg(D, d, j, t, side):
    """One trade a name and session, the first; opposite wishes of one minute cancel. Sector fund as hedge."""
    x = X.net(D, d, j, t, side).with_columns(weight=pl.lit(1.0))
    x = x.sort("session", "t", "security_id").unique(
        ["session", "security_id"], keep="first", maintain_order=True
    )
    return to_sector(D, x)


def legs(e):
    """Both legs of each couple as rows: ``d``, ``t``, ``j``, ``o`` (the other), ``away`` (+1: this leg stands high)."""
    a = e.with_columns(j=C("y"), o=C("x"), away=C("g"), n=pl.int_range(pl.len()))
    b = e.with_columns(j=C("x"), o=C("y"), away=-C("g"), n=pl.int_range(pl.len()))
    return pl.concat([a, b]).sort("n", "j")


# --------------------------------------------------------------------------- what the tape says of a leg


def _cum(D, name, w=40):
    """(w + D, 79, N) shares of the field from the open to each bucket's end, ``w`` sessions of last year in front."""
    if name == "volume":
        p, x = RD._tail(D.year, "volume", w), np.asarray(D.b.volume, np.float32)
    else:
        x, p = np.asarray(D.flow[name], np.float32), np.full((w, 78, D.N), np.nan, np.float32)
        f = (FM.load if name in FM.FIELDS else r3_flow.load)(D.year - 1)
        if f:
            old = {s: i for i, s in enumerate(RD.B.load_year(D.year - 1, fields=()).ids)}
            take = np.array([old.get(s, -1) for s in D.ids])
            p[:, :, take >= 0] = np.asarray(f[name][-w:])[:, :, take[take >= 0]]
    x = np.concatenate([p, x])
    none = ~np.isfinite(x).any(axis=1)  # no data that session is not zero
    c = np.cumsum(np.nan_to_num(x), axis=1, dtype=np.float32)
    c[none[:, None].repeat(78, 1)] = np.nan
    return np.concatenate([np.zeros_like(c[:, :1]), c], axis=1)


def shares(D, buy, sell, d, j, t0, t1, w=40):
    """Rows (d, j): buys less sells over all volume of the minutes [t0, t1), less the name's mean of the same window over
    its last ``w`` sessions (at least half of them)."""
    n = kept(D, ("net", buy, sell), lambda: _cum(D, buy, w) - _cum(D, sell, w))
    v = kept(D, ("volume",), lambda: _cum(D, "volume", w))
    a, z = np.asarray(t0) // 5, np.asarray(t1) // 5
    a, z = np.broadcast_to(a, d.shape), np.broadcast_to(z, d.shape)
    i = d[:, None] + np.arange(w + 1)  # the last column is today
    q = ratio(n[i, z[:, None], j[:, None]] - n[i, a[:, None], j[:, None]],
              v[i, z[:, None], j[:, None]] - v[i, a[:, None], j[:, None]])  # fmt: skip
    past, ok = q[:, :-1], np.isfinite(q[:, :-1])
    m = np.where(ok, past, 0).sum(axis=1) / np.maximum(ok.sum(axis=1), 1)
    return np.where(ok.sum(axis=1) >= w // 2, q[:, -1] - m, np.nan)


def sweeps(D, d, j, t0, t1):
    return shares(D, "iso_b", "iso_s", d, j, t0, t1)


def flow(D, d, j, t0, t1):
    return shares(D, "buy", "sell", d, j, t0, t1)


# --------------------------------------------------------------------------- slow labels


def half_hours(D, w=60):
    """(w + D, 11, N) returns of the half hours from 10:00 to 15:30, 0 where a name did not trade."""

    def make():
        c = D.back("close", w)[:, 5:72:6]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = c[:, 1:] / c[:, :-1] - 1
        return np.nan_to_num(np.clip(r, -0.1, 0.1))

    return kept(D, ("half hours", w), make)


def explained(D, d0, src="tenk", top=1200, w=60):
    """At session ``d0``, from the ``w`` before: explained share (N,), the columns of the seven yardsticks (N, 7: SPY, sector
    fund, the five best correlated of the 20 closest text peers) and their slopes (N, 7). NaN / -1 where there are none."""
    return kept(D, ("explained", d0, src, top, w), lambda: _explained(D, d0, src, top, w))


def _explained(D, d0, src, top, w):
    r = half_hours(D, w)[d0 : d0 + w].reshape(-1, D.N).astype(np.float64)
    live = (r != 0).mean(axis=0) > 0.5
    c = np.flatnonzero(D.top(top)[d0] & live)
    share, use, slope = np.full(D.N, np.nan), np.full((D.N, 7), -1), np.full((D.N, 7), np.nan)
    sd = np.maximum(r.std(axis=0), 1e-9)
    a, o, _ = D.linked(np.full(c.size, d0), c, src, 20)
    k = live[o]
    a, o = a[k], o[k]
    q = (r[:, c[a]] * r[:, o]).mean(axis=0) / (sd[c[a]] * sd[o]) if a.size else np.zeros(0)
    i = np.lexsort((o, -q, a))
    a, o = a[i], o[i]
    nth = np.arange(a.size) - np.searchsorted(a, a)
    five = np.full((c.size, 5), -1)
    five[a[nth < 5], nth[nth < 5]] = o[nth < 5]
    good = five[:, 4] >= 0
    c, five = c[good], five[good]
    if not c.size:
        return share, use, slope
    s = D.sector[d0, c]
    spy = D.etf["SPY"]
    f = np.column_stack([np.full(c.size, spy), np.where(s >= 0, s, spy), five])
    A = np.empty((c.size, 7, 7))
    b = np.empty((c.size, 7))
    for u in range(7):
        b[:, u] = (r[:, f[:, u]] * r[:, c]).mean(axis=0)
        for v in range(u, 7):
            A[:, u, v] = A[:, v, u] = (r[:, f[:, u]] * r[:, f[:, v]]).mean(axis=0)
    A += np.eye(7) * (0.01 * np.trace(A, axis1=1, axis2=2)[:, None, None] / 7)
    k = np.linalg.solve(A, b[:, :, None])[:, :, 0]
    fit = 2 * (k * b).sum(axis=1) - np.einsum("ni,nij,nj->n", k, A, k)
    share[c], use[c], slope[c] = fit / (r[:, c] ** 2).mean(axis=0), f, k
    return share, use, slope


def share_of(D, e, name="j"):
    """The explained share of the names in column ``name`` of an event frame, at the event's formation session."""
    out = np.full(e.height, np.nan)
    d0, j = e["d0"].to_numpy(), e[name].to_numpy()
    for q in np.unique(d0):
        i = d0 == q
        out[i] = explained(D, int(q))[0][j[i]]
    return out


def shocks(D, d0, w=250, z=3.0):
    """Quarters of an hour x names (int8): +1 / -1 where a 5-minute residual bar of the ``w`` sessions before ``d0`` was
    ``z`` times its half hour's usual size. Bars of the first quarter of an hour are left out."""

    def bars():
        c = D.back("close", w)
        cols = np.flatnonzero(D.top(1000).any(axis=0))
        spy = c[:, :, D.etf["SPY"]].copy()
        c = c[:, :, cols]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.clip(c[:, 1:] / c[:, :-1] - 1, -0.1, 0.1)
            m = np.clip(spy[:, 1:] / spy[:, :-1] - 1, -0.1, 0.1)
        return cols, np.nan_to_num(r), np.nan_to_num(m)

    cols, r, m = kept(D, ("bars", w), bars)
    r, m = r[d0 : d0 + w, 2:], m[d0 : d0 + w, 2:, None]  # returns of buckets 3 to 77
    now = D.top(1000)[d0, cols]  # the crowd counts today's names only: later members are not known
    cols, r = cols[now], r[:, :, now]
    b = np.nan_to_num(D.pre["beta"][d0, cols], nan=1.0).astype(np.float32)
    e = r - b * m
    out = []
    for h in range(0, 75, 3):
        near = e[:, max(h - 3, 0) : h + 6]
        sd = np.sqrt((near * near).mean(axis=(0, 1)))
        q = e[:, h : h + 3]
        up, dn = (q >= z * sd).any(axis=1) & (sd > 0), (q <= -z * sd).any(axis=1) & (sd > 0)
        out.append(up.astype(np.int8) - dn.astype(np.int8))
    return cols, np.concatenate(out)


def blood(D, e):
    """Per couple: joint shocks of the last 250 sessions on the same side in the same quarter of an hour, each weighing one
    over the number of names shocked with them, over the number the two names' own rates give."""
    out = np.full(e.height, np.nan)
    d0, y, x = (e[k].to_numpy() for k in ("d0", "y", "x"))
    for q in np.unique(d0):
        cols, s = kept(D, ("shocks", int(q)), lambda q=q: shocks(D, int(q)))
        at = np.full(D.N, -1)
        at[cols] = np.arange(cols.size)
        i = np.flatnonzero((d0 == q) & (at[y] >= 0) & (at[x] >= 0))
        u, v = at[y[i]], at[x[i]]
        got, want = np.zeros(i.size), np.zeros(i.size)
        for sg in (1, -1):
            h = (s == sg).astype(np.float32)
            m, n = h.sum(axis=1), h.sum(axis=0)
            w = np.where(m > 0, 1 / np.maximum(m, 1), 0)
            got += np.einsum("qn,qn,q->n", h[:, u], h[:, v], w)
            want += n[u] * n[v] / len(h)
        out[i] = ratio(got, want)
    return out


def thirds(D, e, lists, src):
    """0, 1, 2: the third of ``blood`` within the couple's fifth of daily correlation, among all pairs formed at the same
    session (-1: no value)."""
    p = formed_pairs(D, lists, src)

    def make():
        v, d0, q, out = blood(D, p), p["d0"].to_numpy(), p["corr"].to_numpy(), np.full(p.height, -1)
        for s in np.unique(d0):
            i = np.flatnonzero((d0 == s) & np.isfinite(v))
            f = np.searchsorted(np.quantile(q[i], [0.2, 0.4, 0.6, 0.8]), q[i]) if i.size else i
            for k in range(5):
                m = i[f == k]
                if m.size >= 6:  # ties (no joint shock at all) go to the lowest third
                    out[m] = np.searchsorted(np.quantile(v[m], [1 / 3, 2 / 3]), v[m])
        return p.select("d0", "y", "x").with_columns(third=pl.Series(out))

    t = kept(D, ("thirds", lists, src), make)
    return (
        e.join(t, on=["d0", "y", "x"], how="left", maintain_order="left")["third"]
        .fill_null(-1)
        .to_numpy()
    )


def formed_pairs(D, lists, src):
    """Every pair of every formation: ``d0``, ``y``, ``x``, ``corr``."""
    return kept(D, ("formed", lists, src), lambda: _formed(D, lists, src))


def _formed(D, lists, src):
    H, P, out = RD._history(D.year), Peers(D, src), []
    for d0 in range(0, D.D, 21):
        p = pairs(P, d0, lists, 5)
        if p is None:
            continue
        y, x, s0 = p[0], p[1], p[6]
        a = H["ret"][s0 : s0 + 252].astype(np.float64)
        a, b = np.nan_to_num(a[:, y]), np.nan_to_num(a[:, x])
        a, b = a - a.mean(axis=0), b - b.mean(axis=0)
        q = (a * b).sum(axis=0) / np.sqrt((a * a).sum(axis=0) * (b * b).sum(axis=0))
        out.append(pl.DataFrame({"d0": np.full(y.size, d0), "y": y, "x": x, "corr": q}))
    none = {k: pl.Int64 for k in ("d0", "y", "x")} | {"corr": pl.Float64}
    return pl.concat(out) if out else pl.DataFrame(schema=none)


def named(D, e, k=10):
    """Per couple: one of the two is among the other's ``k`` closest in the news graph."""
    d, y, x = (e[c].to_numpy().astype(np.int64) for c in ("d", "y", "x"))
    out = np.zeros(e.height, bool)
    for a, b in ((y, x), (x, y)):
        r, o, _ = D.linked(d, a, "news_bz", k)
        out[r[o == b[r]]] = True
    return out
