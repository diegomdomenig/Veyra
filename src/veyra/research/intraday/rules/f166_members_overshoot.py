"""F166: on days of large index flow, S&P 500 members move more than similar names outside it, and give
that back. Members are the point-in-time estimate, at its weakest in just this size range."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _calx as X


def book(D, t=370, side=-1, z=1.5, busy=1.5, flow=False, small=False, calm=False):
    """Sessions with a move of the index ETF to ``t`` over ``z`` daily volatilities on ``busy`` times its
    normal volume (``flow``: with signed volume 1.5 deviations from its mean instead; ``calm``: a move
    under half a volatility). ``side`` -1: members against the move, others with it, equal amounts per
    sector. ``small``: the Russell 2000 proxy (ranks 900 to 1,300 by market value) against 600 to 900."""
    e = D.etf["IWM" if small else "SPY"]
    r = D.ret(None, t)[:, e]
    with np.errstate(invalid="ignore"):
        if flow:
            s = D.ofi_z(0, 360)[1][:, e]
            go = np.where(np.abs(s) > 1.5, np.sign(s), 0)
        else:
            u = r / D.pre["sigma"][:, e]
            hit = np.abs(u) < 0.5 if calm else (np.abs(u) > z) & (D.rvol(0, t)[:, e] > busy)
            go = np.where(hit, np.sign(r), 0)
    c = X.caprank(D)
    if small:
        a, b = (c >= 900) & (c < 1300), (c >= 600) & (c < 900)
    else:
        m, band = X.sp500(D), (c >= 250) & (c < 500)
        a, b = m & band, ~m & band
    ok = D.top(2000) & (D.sector >= 0)
    a, b = a & ok, b & ok
    x, w = np.zeros((D.D, D.N)), np.ones((D.D, D.N))
    for d in np.flatnonzero(np.nan_to_num(go)):
        n = [np.bincount(D.sector[d][q[d]], minlength=D.N).astype(float) for q in (a, b)]
        both = np.minimum(*n)
        for q, k, sign in ((a, n[0], 1), (b, n[1], -1)):
            j = np.flatnonzero(q[d] & (both[np.maximum(D.sector[d], 0)] > 0))
            x[d, j] = side * go[d] * sign
            w[d, j] = ratio(both, k)[D.sector[d, j]]
    beta = np.nan_to_num(D.pre["beta"], nan=1.0)
    return X.place(D, x, t, weight=w, beta=beta)


O = Spec(entry="moc", exit="open", days=1)  # noqa: E741
VARIANTS = [
    Variant("FL92", "main: members faded, next open", book, O),
    Variant("FL92", "next close", book, Spec(entry="moc", exit="close", days=1)),
    Variant("FL92", "with the flow, 15:30 to close", partial(book, t=360, side=1), Spec()),
    Variant("FL92", "by the ETF's signed volume, next open", partial(book, flow=True), O),
    Variant("FL92", "calm days (control)", partial(book, calm=True), O),
    Variant("FL92", "Russell 2000 against the 1000's smallest, next open", partial(book, small=True), O),
]  # fmt: skip
