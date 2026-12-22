"""Round 4, F200: how far a name has gone from its peers since the open, measured five ways, and the
equal-weight average of the five. Positive: it is up against them."""

import numpy as np

from . import _r4night as N
from . import demean, ratio
from .f30_vwap import _gaps
from .f35_residual_reversion import _loadings, _steps

PARTS = ("corr", "text", "pca", "vwap", "slow")
CAP = 4.0


def _pca(D, t, factors=15, w=10):
    r = _steps(D)
    r[:, 0] = np.nan_to_num(ratio(D.px[:, 0].astype(np.float64), D.opening("open", 5)) - 1)
    out = np.full((D.D, D.N), np.nan)
    for d, (j, sd, v) in enumerate(_loadings(D, w)):
        if D.early[d]:
            continue
        z = np.nan_to_num(r[d, : t // 5][:, j] / sd)
        e = z - (z @ v[:, :factors]) @ v[:, :factors].T
        out[d, j] = e.sum(axis=0) / np.sqrt(t / 5)
    return out


def _slow(D, t, days=10, top=1000):
    """The s-score of the residual on the sector ETF over ``days`` sessions (as in F35), at ``t``."""
    r = _steps(D)
    flat = np.nan_to_num(r.reshape(-1, D.N))
    bad = np.cumsum(~np.isfinite(r).any(axis=1), axis=0)
    out, n = np.full((D.D, D.N), np.nan), 78 * days
    for d in range(days, D.D):
        c = np.flatnonzero(
            D.top(top)[d] & (D.sector[d] >= 0) & (bad[d] == bad[max(d - days - 1, 0)])
        )
        if D.early[d] or not c.size:
            continue
        e = 78 * d + t // 5
        y, x = flat[e - n : e, c], flat[e - n : e, D.sector[d, c]]
        y, x = y - y.mean(axis=0), x - x.mean(axis=0)
        u = np.cumsum(y - x * ratio((x * y).sum(axis=0), (x * x).sum(axis=0)), axis=0)
        a, b = u[:-1], u[1:]
        am, bm = a.mean(axis=0), b.mean(axis=0)
        f = ratio(((a - am) * (b - bm)).sum(axis=0), ((a - am) ** 2).sum(axis=0))
        z = b - bm - f * (a - am)
        with np.errstate(invalid="ignore", divide="ignore"):
            m = (bm - f * am) / (1 - f)
            s = (u[-1] - m) / np.sqrt((z * z).mean(axis=0) / (1 - f * f))
            out[d, c] = np.where((f > 0) & (f < 1), s, np.nan)
    return out


def _vwap(D, t, w=60):
    """Distance from the day's VWAP against the 3-digit industry over its own past size."""
    from veyra.research.intraday import r3_data as RD

    group = D.pre["sic"] // 10
    e = demean(
        _gaps(D, t, "vwap", w), np.concatenate([np.repeat(group[:1], w, axis=0), group]), least=4
    )
    return ratio(e[w:], RD._past_moments(e, w)[1][w:])


def part(D, name, t):
    """(D, N) one part in its own standard deviations, cut at 4."""
    key = f"_r4_{name}_{t}"
    if key not in D.__dict__:
        if name == "pca":
            x = _pca(D, t)
        elif name == "slow":
            x = _slow(D, t)
        elif name == "vwap":
            x = _vwap(D, t)
        else:
            r, v = D.ret(0, t), D.vol(0, t, resid=True)
            ok = D.top(1000)
            if name == "sector":
                x = ratio(D.resid(r), v)
            else:
                how, k, least = {
                    "corr": ("corr", 20, 5),
                    "text": ("tnic3", 10, 3),
                    "partner": ("corr", 1, 1),
                }[name]
                x = ratio(r - N.group_mean(D, r, how, ok, k, least), v)
        x = np.where(D.top(1000), x, np.nan)
        with np.errstate(invalid="ignore"):  # each in units of its spread over the session's names
            s = np.nanstd(np.clip(x, -CAP, CAP), axis=1, keepdims=True)
            D.__dict__[key] = np.clip(np.clip(x, -CAP, CAP) / s, -CAP, CAP).astype(np.float32)
    return D.__dict__[key].astype(np.float64)


def score(D, t=210, parts=PARTS, least=3):
    """(D, N) mean of the parts that exist (``least`` at the least), ranks 1-1000."""
    key = f"_r4_score_{t}_{len(parts)}_{least}_{parts[0]}"
    if key not in D.__dict__:
        n = m = 0.0
        for p in parts:
            x = part(D, p, t)
            ok = np.isfinite(x)
            n, m = n + ok, m + np.where(ok, x, 0)
        D.__dict__[key] = np.where(n >= least, ratio(m, n), np.nan)
    return D.__dict__[key]


def cheap(D, top=600, lo=20.0, hi=300.0):
    """(D, N) names whose spread is about a cent on a high enough price: ranks 1-600 at $20-300."""
    with np.errstate(invalid="ignore"):
        return D.top(top) & (D.pre["pc"] >= lo) & (D.pre["pc"] <= hi)
