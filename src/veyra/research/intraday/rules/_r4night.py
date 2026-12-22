"""Round 4, F200-F205: overnight betas, linked names' moves, and trades held over a night."""

import numpy as np
import polars as pl

from . import Spec, ratio
from . import _levels as L

NO = Spec(entry="moc", exit="open", days=1)
NC = Spec(entry="moc", exit="close", days=1)
N10 = Spec(entry="moc", exit="minute", at=30, days=1)
T = 370  # 15:40


def beta_on(D, w=120, keep=0.7):
    """(D, N) slope of each name's overnight returns on SPY's over the ``w`` sessions before (cut at
    10%), pulled towards the name's daily beta by 1 - ``keep``. Nights up to the previous one."""
    key = f"_beta_on_{w}_{keep}"
    if key not in D.__dict__:
        r = np.clip(L.hist(D, "r_on", w), -0.1, 0.1)
        m = r[:, [D.etf["SPY"]]]
        ok = np.isfinite(r) & np.isfinite(m)
        z = np.zeros((1, D.N))
        a, b, n = (
            np.concatenate([z, np.cumsum(np.where(ok, v, 0), axis=0)])
            for v in (r * m, np.broadcast_to(m * m, r.shape), np.ones(r.shape))
        )
        i = np.arange(w, w + D.D)
        day = np.clip(np.nan_to_num(D.pre["beta"], nan=1.0), 0, 4)
        x = np.where(n[i] - n[i - w] >= w // 3, ratio(a[i] - a[i - w], b[i] - b[i - w]), day)
        D.__dict__[key] = np.clip(keep * x + (1 - keep) * day, 0, 4)
    return D.__dict__[key]


def beta_day(D):
    return np.clip(np.nan_to_num(D.pre["beta"], nan=1.0), 0, 4)


def news(D, t, back=None):
    """(D, N) members with a story or an 8-K since the previous close."""
    d, j = np.nonzero(D.pre["member"])
    out = np.zeros((D.D, D.N), bool)
    out[d, j] = D.news_count(d, j, None if back is None else t - back, t) > 0
    return out


def put(D, x, t=T, night=None, **cols):
    """Trades from a signed (D, N) array, hedged with SPY at the overnight beta (``night`` True), the
    daily one (False) or 1 (None)."""
    x = np.nan_to_num(x)
    d, j = np.nonzero(x)
    c = {k: v[d, j] for k, v in cols.items()}
    if night is not None:
        c["beta"] = (beta_on(D) if night else beta_day(D))[d, j]
    return D.frame(d, j, t, np.sign(x[d, j]), **c)


def group_mean(D, v, how="tnic3", ok=None, k=10, least=3):
    """(D, N) weighted mean of ``v`` over each name's linked names (``how``: a graph of ``Data.linked``)."""
    d, j = np.nonzero(D.top(2000) if ok is None else ok)
    a, o, w = D.linked(d, j, how, k)
    x = v[d[a], o]
    q = np.isfinite(x)
    a, w, x = a[q], np.maximum(w[q], 1e-6), x[q]
    n, m, s = (np.bincount(a, y, minlength=d.size) for y in (None, w * x, w))
    out = np.full(v.shape, np.nan)
    out[d, j] = np.where(n >= least, ratio(m, s), np.nan)
    return out


def concat(D, out):
    out = [x for x in out if x.height]
    return pl.concat(out, how="diagonal_relaxed") if out else D.frame([], [], 0, [])
