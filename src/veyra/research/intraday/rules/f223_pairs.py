"""F223 (LK64, PF27): two look-alikes that split during the day on no news meet again by the close. Against
F63 and F65: later in the day, when spreads are half the morning's, both legs liquid, and the split wider.
LK64's setting (same close, tested pairs) was seen in the round-3 table on 2012-2021."""

import numpy as np

from . import Spec, Variant, partial, sector, sector_rel
from . import _cross as X
from . import _r4f as R
from .f63_stat_pairs import C, capped, formed, moves, same_company

NOON = tuple(range(90, 301, 5))  # 11:00 to 14:30
HOURS = (90, 150, 210, 270)


def pairs(D, d0, lists, most):
    """Pairs as of session ``d0``: (y, x, slope, constant, spread's deviation, its daily step, first history row), from
    ``sic`` and ``text`` (``f63_stat_pairs.formed``)."""
    out = [p for p in (formed(D, d0, k, most) for k in lists) if p is not None]
    if not out:
        return None
    s0 = out[0][6]
    a = [np.concatenate([p[i] for p in out]) for i in range(6)]
    _, i = np.unique(np.minimum(a[0], a[1]) * D.N + np.maximum(a[0], a[1]), return_index=True)
    return (*[v[i] for v in a], s0)


def split(D, times=NOON, z=2.0, level=1.5, lists=("sic",), legs="both", news=False, top=1000):
    """LK64: F63's divergence (``z`` daily deviations since the previous close and ``level`` deviations from the mean)
    between 11:00 and 14:30, once a session. ``legs`` ``loud``: only the name with the higher relative volume
    since the open; ``news``: pairs with news on exactly one name (should not close)."""
    H = X.RD._history(D.year)
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    out = []
    for d0 in range(0, D.D, 21):
        p = pairs(D, d0, lists, 5)
        if p is None:
            continue
        y, x, beta, alpha, sd, step, s0 = p
        ds = np.arange(d0, min(d0 + 21, D.D))
        s = np.searchsorted(H["dates"], D.dates[ds])
        e0 = (cum[s][:, y] - cum[s0, y]) - beta * (cum[s][:, x] - cum[s0, x]) - alpha
        done = np.zeros(e0.shape, bool)
        both = D.top(top)[ds][:, y] & D.top(top)[ds][:, x]
        for t in times:
            r = moves(D, t)[ds]
            c = r[:, y] - beta * r[:, x]
            with np.errstate(invalid="ignore"):
                on = both & ~done & (np.abs(c) >= z * step) & (np.sign(c) * (e0 + c) >= level * sd)
            i, n = np.nonzero(on)
            done[i, n] = True
            ny, nx = X.quiet(D, ds[i], y[n], t), X.quiet(D, ds[i], x[n], t)
            k = (ny != nx) if news else (ny & nx)
            i, n = i[k], n[k]
            if not i.size:
                continue
            g, d = -np.sign(c[i, n]), ds[i]
            if legs == "both":
                out.append(X.net(D, np.r_[d, d], np.r_[y[n], x[n]], t, np.r_[g, -g * beta[n]]))
            else:
                v = D.rvol(0, t)
                loud = v[d, y[n]] >= v[d, x[n]]
                out.append(X.net(D, d, np.where(loud, y[n], x[n]), t, np.where(loud, g, -g)))
    return X.join(D, out)


def twins(D, d0, how):
    """PF27's list among the cheap names, equal dollars: tested pairs, text peers and names whose daily returns
    correlated over 0.9, or (``random``) as many pairs drawn within industries. (y, x, daily step)."""
    H = X.RD._history(D.year)
    s = int(np.searchsorted(H["dates"], D.dates[d0]))
    if s < 252:
        return None
    ok = R.cheap(D)[d0]
    r = np.log1p(np.clip(np.nan_to_num(H["ret"][s - 252 : s].astype(np.float64)), -0.9, None))
    c = np.flatnonzero(ok & (np.isfinite(H["ret"][s - 252 : s]).sum(axis=0) >= 240))
    p = pairs(D, d0, ("sic", "text"), 5)
    y, x = (p[0], p[1]) if p is not None else (np.zeros(0, np.int64),) * 2
    k = ok[y] & ok[x]
    y, x = y[k], x[k]
    with np.errstate(invalid="ignore", divide="ignore"):
        Q = np.corrcoef(r[:, c], rowvar=False)
    a, b = np.nonzero(np.triu(np.nan_to_num(Q) >= 0.9, 1))
    same = same_company()
    m = np.array([(D.ids[c[i]], D.ids[c[j]]) not in same for i, j in zip(a, b, strict=True)], bool)
    y, x = np.r_[y, c[a[m]]].astype(np.int64), np.r_[x, c[b[m]]].astype(np.int64)
    _, i = np.unique(np.minimum(y, x) * D.N + np.maximum(y, x), return_index=True)
    y, x = y[i], x[i]
    if how == "random":
        rng, sic = np.random.default_rng(D.year * 1000 + d0), D.pre["sic2"][d0]
        want = {(min(a, b), max(a, b)) for a, b in zip(y, x, strict=True)}
        n, u, v = max(y.size, 1), [], []
        for a in rng.choice(c, 6 * n):
            peers = c[(sic[c] == sic[a]) & (c != a)]
            if peers.size:
                b = rng.choice(peers)
                if (min(a, b), max(a, b)) not in want and (D.ids[min(a, b)], D.ids[max(a, b)]) not in same:
                    u.append(a), v.append(b)
        y, x = np.array(u[: 3 * n], np.int64), np.array(v[: 3 * n], np.int64)
    if not y.size:
        return None
    return y, x, np.std(r[:, y] - r[:, x], axis=0)


def stretched(D, times=HOURS, z=3.0, opposite=True, how="lists"):
    """PF27: at each of ``times``, pairs whose difference since the previous close is over ``z`` times its
    normal size by then, with no news on either and the names on opposite sides of their sector: against
    it. A name is in at most two pairs at a time, a pair trades once a session."""
    out = []
    for d0 in range(0, D.D, 21):
        p = twins(D, d0, how)
        if p is None:
            continue
        y, x, step = p
        ds = np.arange(d0, min(d0 + 21, D.D))
        done = np.zeros((ds.size, y.size), bool)
        live = D.pre["member"][ds][:, y] & D.pre["member"][ds][:, x]
        for t in times:
            r = moves(D, t)
            rel = sector_rel(D, r)[ds]
            c = r[ds][:, y] - r[ds][:, x]
            u = step * np.sqrt(0.25 + 0.75 * t / 390)  # the night is about a quarter of a day's variance
            with np.errstate(invalid="ignore"):
                on = live & ~done & (np.abs(c) >= z * u)
                far = rel[:, y] * rel[:, x] < 0
                on &= far if opposite else ~far & np.isfinite(rel[:, y] * rel[:, x])
            i, n = np.nonzero(on)
            k = X.quiet(D, ds[i], y[n], t) & X.quiet(D, ds[i], x[n], t)
            i, n = i[k], n[k]
            if not i.size:
                continue
            score = np.abs(c[i, n]) / u[n]
            k = capped(i * D.N + y[n], i * D.N + x[n], score, 2)
            i, n = i[k], n[k]
            done[i, n] = True
            g, d = -np.sign(c[i, n]), ds[i]
            out.append(X.net(D, np.r_[d, d], np.r_[y[n], x[n]], t, np.r_[g, -g]))
    return X.join(D, out)


OPEN = Spec(exit="open", days=1, hedge=None)
VARIANTS = [
    Variant("LK64", "main: tested pairs, 11:00-14:30, both legs, close", split, C(0)),
    Variant("LK64", "news on one leg (control), both legs, close", partial(split, news=True), C(0)),
    Variant("LK64", "only the leg with abnormal volume, close", sector(partial(split, legs="loud")), Spec()),
    Variant("LK64", "both legs in ranks 1-700, close", partial(split, top=700), C(0)),
    Variant("LK64", "text peers and tested pairs, close", partial(split, lists=("sic", "text")), C(0)),
    Variant("LK64", "split by 3 deviations, close", partial(split, z=3.0), C(0)),
    Variant("PF27", "main: three lists, cheap names, 3 units, opposite sides, close", stretched, C(0)),
    Variant("PF27", "random pairs of the industry (control), close", partial(stretched, how="random"), C(0)),
    Variant("PF27", "at 13:00 only, close", partial(stretched, times=(210,)), C(0)),
    Variant("PF27", "4 units, close", partial(stretched, z=4.0), C(0)),
    Variant("PF27", "both on the same side of the sector, close", partial(stretched, opposite=False), C(0)),
    Variant("PF27", "next open", stretched, OPEN),
]  # fmt: skip
