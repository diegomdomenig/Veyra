"""F9: the jump when the exchange publishes its closing imbalance goes on to the close."""

import numpy as np

from . import Spec, Variant, partial, ratio

A = 320  # first minute read (14:50)


def jump(D, z=3.0, vol=3.0, shift=0, events=None, side=1):
    """Publication is at the exchange's order cut-off. The minute after it against the sector,
    beyond ``z`` median minute moves of the 15 minutes before and ``vol`` times their volume."""
    c = np.flatnonzero(D.top(1000).any(axis=0) | np.isin(np.arange(D.N), list(D.etf.values())))
    p = np.asarray(D.m.px[:, :, A:])[:, c].astype(np.float64)
    v = np.asarray(D.m.volume[:, :, A:])[:, c]
    ok = D.top(1000)[:, c] & ~D.early[:, None]
    if events is not None:
        k = D.cal
        e = (k["quad"] | k["sp_change"] | k["russell"] | k["msci"]).to_numpy()
        ok &= (e == events)[:, None]
    d, i = np.nonzero(ok)
    t = D.pre["cutoff"][d, c[i]].astype(np.int64) - 570 + shift
    good = (t - 16 >= A) & (t < 388)
    d, i, t = d[good], i[good], t[good]
    pos = {j: q for q, j in enumerate(c)}
    s = np.array([pos.get(q, pos[D.etf["SPY"]]) for q in D.sector[d, c[i]]])
    b = np.nan_to_num(D.pre["beta_sec"][d, c[i]], nan=1.0)
    q = t[:, None] - A + np.arange(-16, 1)
    w, h = p[d[:, None], i[:, None], q], p[d[:, None], s[:, None], q]
    r = ratio(w[:, 1:], w[:, :-1]) - 1 - b[:, None] * (ratio(h[:, 1:], h[:, :-1]) - 1)
    usual = np.nanmedian(np.where(np.isfinite(r[:, :-1]), np.abs(r[:, :-1]), 0), axis=1)
    vv = v[d[:, None], i[:, None], q]
    with np.errstate(invalid="ignore"):
        hit = (np.abs(r[:, -1]) > z * np.maximum(usual, 1e-4)) & (
            vv[:, -1] > vol * np.median(np.nan_to_num(vv[:, 1:-1]), axis=1))  # fmt: skip
    return D.frame(d[hit], c[i[hit]], t[hit] + 1, side * np.sign(r[hit, -1]))


X = Spec(exit="minute", at=387, width=2)


def V(name, fn, spec=X):
    return Variant("FL9", name, fn, spec, minutes=True)


VARIANTS = [
    V("main: 3 units and volume, to 15:57", jump),
    V("5 units", partial(jump, z=5.0)),
    V("next open", jump, Spec(exit="open", days=1, width=2)),
    V("index event days", partial(jump, events=True)),
    V("placebo: 5 minutes earlier", partial(jump, shift=-5)),
    V("placebo: 5 minutes later", partial(jump, shift=5)),
]
