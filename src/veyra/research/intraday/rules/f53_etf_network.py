"""F53: index ETFs and sectors complete each other's moves minutes later.

LL102: the thesis trades forecasts over twice the ETF's own cost; here the bar is a fixed 4 bp (the
figure it names). The penalty is the universal one, allowing for overlapping forecast windows."""

import numpy as np

from . import Spec, Variant, hold, partial
from . import _cross as X


def gap(D, y="IWM", x="SPY", h=3, z=2.5, shock=0.0, cap=30, half=True):
    """``y``'s return over ``h`` buckets beyond ``z`` from slope x ``x``'s: ``y`` towards it, against
    ``x``. Out when half the gap has closed, at most ``cap`` minutes later. ``shock``: only after a
    move of ``x`` beyond this many usual ones."""
    f = X.fit(D, y, (x,), h=h)
    with np.errstate(invalid="ignore"):
        on = (np.abs(f.s) >= z) & (np.abs(f.z[:, :, 1]) >= shock)
    d, k = np.nonzero(X.spaced(on, 30))
    c = {"exit_t": X.halved(f, d, k, cap)} if half else {}
    return X.etf(D, y, d, 5 * (k + 1), -np.sign(f.e[d, k]), hedge=X.tag(d.size, x),
                 beta=f.b[d, 0], **c)  # fmt: skip


def lasso(A, Y, lam, tol=2e-3, most=3000):
    """Coefficients (p, m) of ``Y`` (n, m) on ``A`` (n, p), both with unit variance: for each target
    the coefficient that would change most is updated, until none would by ``tol``."""
    n = len(A)
    G, R = A.T @ A / n, A.T @ Y / n  # R: correlation of the predictors with the residual
    B, v = np.zeros(R.shape, R.dtype), np.maximum(np.diag(G), 1e-6)[:, None]
    m = np.flatnonzero((np.abs(R) > lam).any(axis=0))
    r, b = R[:, m], B[:, m]
    for _ in range(most):
        u = r + v * b
        step = np.sign(u) * np.maximum(np.abs(u) - lam, 0) / v - b
        j, c = np.abs(step).argmax(axis=0), np.arange(m.size)
        s = step[j, c]
        go = np.abs(s) >= tol
        if not go.all():
            B[:, m[~go]] = b[:, ~go]
            m, r, b, j, s = m[go], r[:, go], b[:, go], j[go], s[go]
            c = np.arange(m.size)
        if not m.size:
            break
        b[j, c] += s
        r -= G[:, j] * s
    B[:, m] = b
    return B


FREE = ("SPY", "TLT", "GLD", "USO", "LQD")  # not hedged


def network(D, h=3, least=4e-4, seasons=(0, 12, 54, 78), most=6, w=60):
    """Each ETF's next ``h`` buckets (less beta x SPY) on the last three 5-minute returns of all, a
    sparse regression refitted every fifth session on the previous ``w``, for the open hour, midday
    and the last two hours apart. The ``most`` largest forecasts over ``least`` are traded."""
    c = D.etfs()
    names = {v: k for k, v in D.etf.items()}
    p = X.fwd(np.concatenate([X.RD._tail(D.year, "close", w)[:, :, c],
                              np.asarray(D.b.close[:, :, c])]))  # fmt: skip
    r = np.zeros(p.shape)
    r[:, 1:] = np.nan_to_num(np.clip(p[:, 1:] / p[:, :-1] - 1, -0.05, 0.05))
    x = np.concatenate([np.roll(r, q, axis=1) for q in range(3)], axis=2)  # right from bucket 3
    y = np.full(p.shape, np.nan)
    y[:, :-h] = p[:, h:] / p[:, :-h] - 1
    free = np.array([names[i] in FREE for i in c])
    beta = np.where(free, 0.0, np.nan_to_num(D.pre["beta"][:, c], nan=1.0))
    spy = list(c).index(D.etf["SPY"])
    F = np.full((D.D, X.NB, c.size), np.nan)
    for d0 in range(0, D.D, 5):
        past, now = slice(d0, d0 + w), slice(d0, min(d0 + 5, D.D))
        yy = y[past] - beta[d0] * y[past][:, :, [spy]]
        for a, b in zip(seasons[:-1], seasons[1:], strict=True):
            k = slice(max(a, 3), b)
            A, B = x[past][:, k].reshape(-1, x.shape[2]), yy[:, k].reshape(-1, c.size)
            live = np.isfinite(B).mean(axis=0) > 0.5  # an ETF listed later has no past yet
            B = np.where(live, B, 0.0)
            q = np.isfinite(B).all(axis=1) & (A != 0).any(axis=1)
            if q.sum() < 200:
                continue
            A, B = A[q], B[q]
            sa, sb = A.std(axis=0) + 1e-7, B.std(axis=0) + 1e-9
            lam = np.sqrt(2 * np.log(A.shape[1]) * h / len(A))
            C = lasso(A / sa, (B - B.mean(axis=0)) / sb, lam)
            F[now, k] = (x[w:][now][:, k] / sa) @ C * sb
    out = []
    for k in range(5, X.NB - h):  # 10:00 on
        f = np.nan_to_num(F[:, k])
        rank = np.argsort(np.argsort(-np.abs(f), axis=1, kind="stable"), axis=1)
        d, i = np.nonzero((np.abs(f) >= least) & (rank < most))
        out.append(D.frame(d, c[i], 5 * (k + 1), np.sign(f[d, i]), beta=beta[d, i],
                           forecast=f[d, i] * 1e4))  # fmt: skip
    return X.join(D, out)


OUT = Spec(exit="minute", at=390)
VARIANTS = [
    Variant("LL16", "main: IWM behind SPY by 2.5, 15 minutes, half back or 30 minutes", gap, OUT),
    Variant("LL16", "after SPY moves beyond 3 only", partial(gap, shock=3.0), OUT),
    Variant("LL16", "MDY", partial(gap, y="MDY"), OUT),
    Variant("LL16", "QQQ (control: as fast as SPY)", partial(gap, y="QQQ"), OUT),
    Variant("LL16", "5-minute window", partial(gap, h=1), OUT),
    Variant("LL16", "30-minute window", partial(gap, h=6), OUT),
    Variant("LL16", "to the close", partial(gap, half=False), Spec()),
    Variant("LL102", "main: 15 minutes, by time of day, over 4 bp", network, hold(15)),
    Variant("LL102", "over 2 bp", partial(network, least=2e-4), hold(15)),
    Variant("LL102", "5 minutes, over 2 bp", partial(network, h=1, least=2e-4), hold(5)),
    Variant("LL102", "30 minutes, over 4 bp", partial(network, h=6), hold(30)),
    Variant("LL102", "one model for the whole day, over 4 bp", partial(network, seasons=(0, 78)), hold(15)),
]  # fmt: skip
