"""Round 5, F303 and F304: last night's list, yesterday's flow as known before the open, and matched controls.

``clean`` (the default) leaves a name's retail marks and signed flow out where they can't be trusted
(``Data.retail_ok``) or where Rule 201 bent the signs (``Data.locked``)."""

import numpy as np
from scipy.optimize import linear_sum_assignment

from . import MAD, extremes, ratio
from . import _r4book as B
from . import _r4night as N

T = N.T  # 15:40
TOP = 1500


def back(x):
    """(D, N) yesterday's row; nothing on the year's first session."""
    x = np.asarray(x, np.float64)
    return np.concatenate([np.full((1, x.shape[1]), np.nan), x[:-1]])


def was(x):
    """(D, N) yesterday's booleans; False on the year's first session."""
    return np.concatenate([np.zeros((1, x.shape[1]), bool), x[:-1]])


def beta_sector(D):
    return np.clip(np.nan_to_num(D.pre["beta_sec"], nan=1.0), 0, 4)


def last_pre(D, start=40):
    """(D, N) last price from 5-minute bucket ``start`` (04:00 is 0; 40: 07:20, 60: 09:00) to 09:25."""
    key = f"_n5_pre_{start}"
    if key not in D.__dict__:
        out = np.full((D.D, D.N), np.nan)
        for k in range(start, 65):
            a = np.asarray(D.m.ext_close[:, :, k], np.float64)
            out = np.where(np.isfinite(a), a, out)
        D.__dict__[key] = out
    return D.__dict__[key]


# --------------------------------------------------------------------------- the night list


def part(D, name, clean=True):
    """``_r4book.night`` for ranks 1-1500; the retail part only where its marks and signs hold."""
    if name != "retail" or not clean:
        return B.night(D, name, TOP)
    key = "_n5_retail"
    if key not in D.__dict__:
        b, s = (
            np.asarray(D.flow[k][:, : T // 5]).sum(axis=1, dtype=np.float64)
            for k in ("rbuy", "rsell")
        )
        ok = D.top(TOP) & ~D.early[:, None] & D.retail_ok & ~D.locked(T)
        x = np.clip(ratio((b - s) * D.price(T), D.pre["adv"]), -0.05, 0.05)
        D.__dict__[key] = B.z(D, x, ok)
    return D.__dict__[key]


def tails(D, parts=B.NIGHT, q=0.05, clean=True, shuffle=False):
    """(D, N) the list of 15:40: +1 the names bought for the night, -1 those sold."""
    key = f"_n5_list_{parts}_{q}_{clean}_{shuffle}"
    if key not in D.__dict__:
        s = B.add([part(D, k, clean) for k in parts])
        if shuffle:
            s = B.shuffled(D, s)
        D.__dict__[key] = extremes(s, q).astype(int)
    return D.__dict__[key]


def ago(D, x, n=1):
    """(D, N) the list ``x`` of ``n`` sessions before, for members of a full session."""
    y = np.zeros_like(x)
    y[n:] = x[:-n]
    return np.where(D.pre["member"] & ~D.early[:, None], y, 0)


def runs(D, x, kind="again"):
    """(D, N) yesterday's list: names on the same side the evening before too (``again``), or not on it
    then (``first``). Nothing where one of the two evenings had no list (early closes)."""
    a, b = ago(D, x, 1), ago(D, x, 2)
    both = (a != 0).any(axis=1, keepdims=True) & (b != 0).any(axis=1, keepdims=True)
    return np.where(both & ((b == a) if kind == "again" else (b == 0)), a, 0)


def fair(D):
    """(D, N) the previous close moved by overnight beta x SPY's move to its last price before 09:25."""
    last, pc, s = last_pre(D, 60), D.pre["pc"], D.etf["SPY"]
    with np.errstate(invalid="ignore"):
        return pc * (1 + N.beta_on(D) * (last[:, [s]] / pc[:, [s]] - 1))


def limited(D, x, base, unit, away, t, night):
    """Orders from the signed (D, N) array ``x`` with a limit ``away`` x ``unit`` better than ``base``."""
    d, j = np.nonzero(x)
    side = np.sign(x[d, j]).astype(int)
    lim = base[d, j] * (1 - side * away * np.nan_to_num(unit[d, j]))
    k = np.isfinite(lim)
    beta = (N.beta_on(D) if night else N.beta_day(D))[d, j]
    return D.frame(d[k], j[k], t, side[k], limit=lim[k], beta=beta[k])


def at_open(D, x, limit=True, away=0.5):
    """``x`` at 09:25 for the opening auction: at market, or ``away`` usual nights better than fair."""
    if not limit:
        return N.put(D, x, -5, False)
    return limited(D, x, fair(D), MAD * D.pre["sig_on"], away, -5, False)


def at_close(D, x, limit=True, away=0.0):
    """``x`` at 15:40 for the closing auction: at market, or by limit at the 15:40 price (``away`` usual
    moves of 15:40-16:00 better)."""
    if not limit:
        return N.put(D, x, T, True)
    return limited(D, x, D.price(T), D.vol(T, 390), away, T, True)


# --------------------------------------------------------------------------- yesterday, known before the open


def trusted(D):
    """(D, N) yesterday's retail marks can be used."""
    return was(D.retail_ok)


def free(D):
    """(D, N) yesterday's trade signs can be used: no Rule 201 at any time of that session."""
    return ~was(D.locked(390))


def total(D, *fields):
    """(D, N) yesterday's shares of these flow fields."""
    return [back(np.asarray(D.flow[k]).sum(axis=1, dtype=np.float64)) for k in fields]


def receipt(D, clean=True):
    """(D, N) +1 (-1): yesterday's short share of off-exchange volume, less what retail explains, was in
    the top (bottom) third of the top 2000."""
    key = f"_n5_receipt_{clean}"
    if key not in D.__dict__:
        ok = D.top(2000) & (trusted(D) if clean else True)
        D.__dict__[key] = extremes(np.where(ok, B.short_beyond_retail(D), np.nan), 1 / 3)
    return D.__dict__[key]


def sector_hedged(D, x, t=-5, beta=True):
    """Trades from the signed (D, N) array ``x`` against each name's sector ETF at its beta (or at 1)."""
    d, j = np.nonzero(np.nan_to_num(x))
    b = np.where(D.sector >= 0, beta_sector(D), N.beta_day(D))[d, j] if beta else np.ones(d.size)
    return D.frame(d, j, t, np.sign(x[d, j]), beta=b, hedge=D.sector_names(d, j))


# --------------------------------------------------------------------------- matching


def match(a, pool, feats, group=None):
    """Partners without replacement, session by session, at the least total distance.

    ``a`` and ``pool`` are (D, N) masks; ``feats`` a list of ((D, N) for ``a``, (D, N) for the pool,
    largest gap allowed); ``group`` (D, N) must be the same. Returns the masks of the matched names of
    ``a`` and of their partners."""
    left, right = np.zeros_like(a), np.zeros_like(a)
    for d in np.flatnonzero(a.any(axis=1) & pool.any(axis=1)):
        i, j = np.flatnonzero(a[d]), np.flatnonzero(pool[d])
        gaps = [np.abs(f[d, i][:, None] - g[d, j][None]) / c for f, g, c in feats]
        gaps = np.nan_to_num(np.stack(gaps), nan=np.inf)
        bad = (gaps > 1).any(axis=0)
        if group is not None:
            bad |= group[d, i][:, None] != group[d, j][None]
        cost = np.where(bad, 1e3, np.where(np.isfinite(gaps), gaps, 0).sum(axis=0))
        r, c = linear_sum_assignment(cost)
        k = ~bad[r, c]
        left[d, i[r[k]]], right[d, j[c[k]]] = True, True
    return left, right
