"""F63: pairs that move together part inside the day and come back.

LL57's exit at half the divergence is left out: a name can be in several pairs, whose positions are added
up."""

from functools import lru_cache

import numpy as np

from veyra.research import pairs as PR

from . import Spec, Variant, partial, ratio
from . import _cross as X


@lru_cache(maxsize=1)
def same_company():
    from veyra.links import common

    return {(a, b) for a, b in common.company_pairs().select("a", "b").iter_rows()}


def capped(a, b, score, most):
    """Rows by falling ``score``, each name in at most ``most`` of them."""
    n, keep = {}, []
    for i in np.argsort(-score, kind="stable"):
        if n.get(a[i], 0) < most and n.get(b[i], 0) < most:
            n[a[i]], n[b[i]] = n.get(a[i], 0) + 1, n.get(b[i], 0) + 1
            keep.append(i)
    return np.array(sorted(keep), np.int64)


def formed(D, d0, graph="sic", most=5):
    """Pairs as of session ``d0`` from the 252 sessions before: (y, x, slope, constant, spread's deviation, deviation of its
    daily change, first history row). ``sic``: same industry and an Engle-Granger test at 5%; ``text``: text peers with
    daily returns correlated over 0.6."""
    H = X.RD._history(D.year)
    s = int(np.searchsorted(H["dates"], D.dates[d0]))
    if s < 252:
        return None
    r = H["ret"][s - 252 : s].astype(np.float64)
    c = np.flatnonzero(D.top(1000)[d0] & (np.isfinite(r).sum(axis=0) >= 240))
    r = np.log1p(np.clip(np.nan_to_num(r[:, c]), -0.9, None))
    L, sic, at = np.cumsum(r, axis=0), D.pre["sic2"][d0, c], np.full(D.N, -1)
    at[c] = np.arange(c.size)
    with np.errstate(invalid="ignore", divide="ignore"):
        Q = np.corrcoef(r, rowvar=False)
    if graph == "sic":
        a, b = np.nonzero(
            np.triu((sic[:, None] == sic[None]) & (sic[:, None] >= 0) & (Q >= 0.5), 1)
        )
    else:
        i, o, _ = D.linked(np.full(c.size, d0), c, "tnic3", 10)
        o = at[o]
        i, o = i[o >= 0], o[o >= 0]
        m = np.zeros(Q.shape, bool)
        m[np.minimum(i, o), np.maximum(i, o)] = True
        a, b = np.nonzero(m & (Q >= 0.6))
    twin = same_company()
    k = np.array([(D.ids[c[i]], D.ids[c[j]]) not in twin for i, j in zip(a, b, strict=True)], bool)
    a, b = a[k], b[k]
    if not a.size:
        return None
    ab, ba = PR.engle_granger(L[:, a], L[:, b]), PR.engle_granger(L[:, b], L[:, a])
    flip = ba["t"] < ab["t"]
    q = {n: np.where(flip, ba[n], ab[n]) for n in ab}
    y, x = np.where(flip, b, a), np.where(flip, a, b)
    ok = (q["beta"] >= 0.2) & (q["beta"] <= 5) & (q["sd"] > 0)
    if graph == "sic":
        ok &= (q["t"] <= -3.34) & (q["hl"] >= 3) & (q["hl"] <= 40)
    y, x, q = y[ok], x[ok], {n: v[ok] for n, v in q.items()}
    if not y.size:
        return None
    i = capped(y, x, -q["t"] if graph == "sic" else Q[y, x], most)
    y, x, q = y[i], x[i], {n: v[i] for n, v in q.items()}
    step = np.std(r[:, y] - q["beta"] * r[:, x], axis=0)
    return c[y], c[x], q["beta"], q["alpha"], q["sd"], step, s - 252


def moves(D, t):
    """(D, N) log return from the previous close to ``t``, kept for the other variants."""
    kept = D.__dict__.setdefault("_moves", {})
    if t not in kept:
        kept[t] = np.log1p(np.clip(D.ret(None, t), -0.9, None)).astype(np.float32)
    return kept[t]


def diverge(D, times=range(30, 346, 5), z=2.0, level=1.5, graph="sic", news="none"):
    """Pairs whose spread has changed since the previous close by ``z`` daily deviations and is
    ``level`` deviations from its mean the same way, once a session: closed. ``news``: ``none`` on either
    name; ``one``: exactly one has some, and the other follows it."""
    H = X.RD._history(D.year)
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    out = []
    for d0 in range(0, D.D, 21):
        p = formed(D, d0, graph)
        if p is None:
            continue
        y, x, beta, alpha, sd, step, s0 = p
        ds = np.arange(d0, min(d0 + 21, D.D))
        s = np.searchsorted(H["dates"], D.dates[ds])
        e0 = (cum[s][:, y] - cum[s0, y]) - beta * (cum[s][:, x] - cum[s0, x]) - alpha
        done = np.zeros(e0.shape, bool)
        both = D.pre["member"][ds][:, y] & D.pre["member"][ds][:, x]
        for t in times:
            r = moves(D, t)[ds]
            c = r[:, y] - beta * r[:, x]
            with np.errstate(invalid="ignore"):
                on = both & ~done & (np.abs(c) >= z * step) & (np.sign(c) * (e0 + c) >= level * sd)
            i, n = np.nonzero(on)
            ny, nx = X.quiet(D, ds[i], y[n], t), X.quiet(D, ds[i], x[n], t)
            done[i, n] = True
            g = -np.sign(c[i, n])
            if news == "none":
                k = ny & nx
                d, j = np.r_[ds[i[k]], ds[i[k]]], np.r_[y[n[k]], x[n[k]]]
                w = np.r_[g[k], -g[k] * beta[n[k]]]
            else:
                k = ny != nx
                d, w = ds[i[k]], np.where(ny[k], g[k], -g[k])
                j = np.where(ny[k], y[n[k]], x[n[k]])
            out.append(X.net(D, d, j, t, w))
    return X.join(D, out)


def decoupled(D, times=(210, 330), z=3.0, leg="loud", text=False, least=0.6):
    """Names whose 5-minute residual returns correlated over ``least`` in the last 20 sessions and that
    have parted by ``z`` since the open, no news on either: the one with the higher relative volume
    (``quiet``: the lower; ``both``) back to the other, half the size of the other against it."""
    c5 = D.back("close", 20)
    cols = np.flatnonzero(D.top(1000).any(axis=0))
    spy = D.etf["SPY"]
    c5 = c5[:, :, np.r_[cols, spy]]
    r = np.clip(c5[:, 1:] / c5[:, :-1] - 1, -0.05, 0.05)
    del c5
    r = np.nan_to_num(r)
    twin, out = same_company(), []
    at = {t: (D.resid(D.ret(0, t), "SPY"), D.vol(0, t, resid=True), D.rvol(0, t)) for t in times}
    for d0 in range(0, D.D, 5):
        m = np.flatnonzero(D.top(1000)[d0, cols])
        b = np.nan_to_num(D.pre["beta"][d0, cols[m]], nan=1.0)
        h = r[d0 : d0 + 20]
        e = (h[:, :, m] - b * h[:, :, [-1]]).reshape(-1, m.size)
        live = (e != 0).mean(axis=0) > 0.5
        e = np.where(live, e - e.mean(axis=0), 0)
        e = e / np.maximum(e.std(axis=0), 1e-9)
        Q = e.T @ e / len(e)
        i, j = np.nonzero(np.triu(least <= Q, 1))
        q, i, j = Q[i, j], cols[m[i]], cols[m[j]]
        k = np.array([(D.ids[u], D.ids[v]) not in twin for u, v in zip(i, j, strict=True)], bool)
        if text and k.any():
            a, o, _ = D.linked(np.full(cols.size, d0), cols, "tnic3", 20)
            near = set(zip(cols[a], o, strict=True))
            k &= np.array(
                [(u, v) in near or (v, u) in near for u, v in zip(i, j, strict=True)], bool
            )
        q, i, j = q[k], i[k], j[k]
        if not i.size:
            continue
        k = capped(i, j, q, 5)
        q, i, j = q[k], i[k], j[k]
        ds = np.arange(d0, min(d0 + 5, D.D))
        for t in times:
            f, v, rv = at[t][0][ds], at[t][1][ds], at[t][2]
            g = f[:, i] - q * ratio(v[:, i], v[:, j]) * f[:, j]
            with np.errstate(invalid="ignore"):
                on = np.abs(g) >= z * v[:, i] * np.sqrt(1 - np.minimum(q, 0.99) ** 2)
            on &= D.top(1000)[ds][:, i] & D.top(1000)[ds][:, j]
            a, n = np.nonzero(on)
            k = X.quiet(D, ds[a], i[n], t) & X.quiet(D, ds[a], j[n], t)
            a, n = a[k], n[k]
            sg = np.sign(g[a, n])
            first = rv[ds[a], i[n]] >= rv[ds[a], j[n]]
            wi = np.where(first == (leg == "loud"), 1.0, 0.5) if leg != "both" else np.ones(a.size)
            wj = np.where(wi == 1.0, 0.5, 1.0) if leg != "both" else np.ones(a.size)
            out.append(
                X.net(D, np.r_[ds[a], ds[a]], np.r_[i[n], j[n]], t, np.r_[-sg * wi, sg * wj])
            )
    return X.join(D, out)


def C(n, **kw):
    return Spec(exit="close", days=n, hedge=None, **kw)


VARIANTS = [
    Variant("LL57", "main: tested pairs, any time, no news, 3 sessions", diverge, C(3)),
    Variant("LL57", "same close", diverge, C(0)),
    Variant("LL57", "at 10:30 and 14:00 only, 3 sessions", partial(diverge, times=(60, 270)), C(3)),
    Variant("LL57", "text peers that correlate, 3 sessions", partial(diverge, graph="text"), C(3)),
    Variant("LL57", "text peers that correlate, same close", partial(diverge, graph="text"), C(0)),
    Variant("LL57", "news on one, the other follows, close", partial(diverge, news="one"), Spec()),
    Variant("LL73", "main: the louder leg comes back, next close", decoupled, C(1)),
    Variant("LL73", "same close", decoupled, C(0)),
    Variant("LL73", "both legs, next close", partial(decoupled, leg="both"), C(1)),
    Variant("LL73", "the quieter leg, next close", partial(decoupled, leg="quiet"), C(1)),
    Variant("LL73", "text peers too, next close", partial(decoupled, text=True), C(1)),
]
