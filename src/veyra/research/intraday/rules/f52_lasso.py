"""F52: a sparse regression over the last 30 minutes finds the names that lead right now.

Closest version of LL9: twelve moments a session instead of every minute; predictors are the 300 most
liquid stocks and the ETFs, not all 1,000; the penalty is the universal one instead of yesterday's best;
a forecast must pass 2.5 bp (about 1.5 half-spreads of these names)."""

import numpy as np

from . import Spec, Variant, extremes, hold, partial, sector
from . import _cross as X
from .f53_etf_network import lasso

TIMES = range(40, 371, 30)  # 10:10, 10:40, ... 15:40


def forecasts(D, etfs_only=False):
    """At each time: (sessions, names, minute, next minute's return, last minute's price), and the
    share of targets that picked each stock as a predictor."""
    key = f"_lasso_{etfs_only}"
    if key in D.__dict__:
        return D.__dict__[key]
    out = {t: [] for t in TIMES}
    ec = D.etfs()
    for d in range(D.D):
        c = np.flatnonzero(D.top(300)[d])
        if D.early[d] or c.size < 100:
            continue
        cols = np.concatenate([c, ec])
        p = np.asarray(D.m.px[d], np.float64)[cols]
        for i in range(1, p.shape[1]):
            p[:, i] = np.where(np.isfinite(p[:, i]), p[:, i], p[:, i - 1])
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.nan_to_num(np.clip(p[:, 1:] / p[:, :-1] - 1, -0.05, 0.05)).T.astype(np.float32)
        r = np.vstack([np.zeros((1, r.shape[1]), np.float32), r])  # row i: the return of minute i
        use = slice(c.size, None) if etfs_only else slice(None)
        P = np.arange(cols.size)[use].size
        for t in TIMES:
            i = np.arange(t - 30, t)
            A = np.concatenate([r[i - q][:, use] for q in (1, 2, 3)], axis=1)
            Y = r[i][:, : c.size]
            now = np.concatenate([r[t - q][use] for q in (1, 2, 3)])
            ma, my = A.mean(axis=0), Y.mean(axis=0)
            sa, sy = A.std(axis=0), Y.std(axis=0)
            A = np.where(sa > 1e-6, (A - ma) / np.maximum(sa, 1e-6), 0).astype(np.float32)
            Y = np.where(sy > 1e-6, (Y - my) / np.maximum(sy, 1e-6), 0).astype(np.float32)
            lam = np.float32(np.sqrt(2 * np.log(A.shape[1]) / 30))
            B = lasso(A, Y, lam)
            z = np.where(sa > 1e-6, (now - ma) / np.maximum(sa, 1e-6), 0)
            hit = (np.abs(B) > 1e-6).any(axis=1)
            f = np.where((np.abs(B) > 1e-6).any(axis=0), z @ B * sy + my, 0.0)
            n = (
                (np.abs(B) > 1e-6).reshape(3, P, -1).any(axis=0).mean(axis=1)
                if hit.any()
                else np.zeros(P)
            )
            lead = np.zeros(c.size) if etfs_only else n[: c.size]
            out[t].append((d, c, f.astype(np.float64), p[: c.size, t - 1], lead))
    D.__dict__[key] = out
    return out


def trade(D, least=2.5e-4, etfs_only=False, rank=0):
    """Forecasts of the next minute beyond ``least`` (``rank``: the 20 highest and lowest instead), as a limit order at the last
    price good for a minute (or at the market, with that ``Spec``)."""
    parts = []
    for t, rows in forecasts(D, etfs_only).items():
        for d, c, f, p, _ in rows:
            if rank:
                f = np.where(extremes(np.where(f != 0, f, np.nan)[None], 0.5, 2)[0] != 0, f, 0)
                o = np.argsort(f, kind="stable")
                k = np.zeros(f.size, bool)
                k[o[:rank]] = k[o[-rank:]] = True
                k &= f != 0
            else:
                k = np.abs(f) >= least
            k &= np.isfinite(p)
            n = int(k.sum())
            parts.append(D.frame(np.full(n, d), c[k], t, np.sign(f[k]), limit=p[k], forecast=f[k] * 1e4,
                                 expire=np.full(n, t + 1)))  # fmt: skip
    return X.join(D, parts)


def leaders(D, share=0.03, z=2.0):
    """The up to three stocks picked by most targets (at least ``share`` of them) with a 15-minute
    residual move beyond ``z``: names of their industry that have moved less than half a usual move
    the same way, the leader's way."""
    parts, sic, ok = [], D.pre["sic2"], D.top(2000)
    for t, rows in forecasts(D).items():
        s = D.resid(D.ret(t - 15, t), "SPY") / D.vol(t - 15, t, resid=True)
        for d, c, _, _, lead in rows:
            top = c[np.argsort(-lead, kind="stable")[:3]]
            top = [j for j in top if lead[c == j][0] >= share and abs(s[d, j]) >= z]
            for j in top:
                with np.errstate(invalid="ignore"):
                    f = np.flatnonzero(
                        ok[d] & (sic[d] == sic[d, j]) & (np.sign(s[d, j]) * s[d] < 0.5)
                    )
                f = f[f != j]
                parts.append(D.frame(np.full(f.size, d), f, t, np.full(f.size, np.sign(s[d, j]))))
    return X.join(D, parts).unique(
        ["session", "security_id", "t"], keep="first", maintain_order=True
    )


M = {"minutes": True}
VARIANTS = [
    Variant("LL9", "main: limit at the last price for a minute, 5 minutes", trade, Spec(entry="limit", exit="hold", hold=5, width=1), **M),
    Variant("LL9", "at the market, 5 minutes", trade, hold(5, width=1), **M),
    Variant("LL9", "at the market, 1 minute", trade, hold(1, width=1), **M),
    Variant("LL9", "at the market, 3 minutes", trade, hold(3, width=1), **M),
    Variant("LL9", "predictors: ETFs only, at the market, 5 minutes", partial(trade, etfs_only=True), hold(5, width=1), **M),
    Variant("LL9", "20 highest against 20 lowest, at the market, 5 minutes", partial(trade, rank=20), hold(5, width=1, hedge=None), **M),
    Variant("LL9", "today's leaders: their industry, 30 minutes", sector(leaders), hold(30), "the picked names' moves carried to laggards of their industry", **M),
]  # fmt: skip
