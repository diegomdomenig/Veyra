"""F88: aggressive buying that does not lift the price meets a patient seller; the price follows the
passive side."""

import numpy as np
import polars as pl

from . import MAD, Spec, Variant, hold, partial


def raw(D, t, w, z, top):
    """Flow beyond ``z`` of its own history with a residual return against it: against the flow."""
    _, s = D.ofi_z(t - w, t)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = D.resid(D.ret(t - w, t), "SPY") / D.vol(t - w, t, resid=True)
        return np.where((np.abs(s) > z) & (r * np.sign(s) < -0.25 * MAD), -np.sign(s), 0), s


def fitted(D, t, w, z, top):
    """The return less what the name's flow normally brings (slope over 60 sessions), beyond ``z``
    of its own deviation: with the price, if the flow went the other way."""
    x, v = D.ofi(t - w, t, 60)
    q = np.where(v > 0, x / np.where(v > 0, v, 1), np.nan)
    c = D.back("close", 60)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = c[:, t // 5 - 1] / c[:, (t - w) // 5 - 1] - 1
        b = np.concatenate([np.repeat(D.pre["beta"][:1], 60, axis=0), D.pre["beta"]])
        r = r - np.nan_to_num(b, nan=1.0) * r[:, [D.etf["SPY"]]]
    ok = np.isfinite(q) & np.isfinite(r)
    q0, r0 = np.where(ok, q, 0.0), np.where(ok, r, 0.0)

    def past(a):
        s = np.concatenate([np.zeros((1, D.N)), np.cumsum(a, axis=0)])
        return s[60:-1] - s[: D.D]

    n = past(ok.astype(float))
    with np.errstate(invalid="ignore", divide="ignore"):
        mq, mr = past(q0) / n, past(r0) / n
        cov, vq = past(q0 * r0) / n - mq * mr, past(q0 * q0) / n - mq * mq
        lam = cov / vq
        sd = np.sqrt(np.maximum(past(r0 * r0) / n - mr * mr - lam * cov, 0))
        s = (r[60:] - mr - lam * (q[60:] - mq)) / sd
        s = np.where((n >= 30) & (lam > 0), s, np.nan)
        return np.where((np.abs(s) > z) & (q[60:] * s < 0), np.sign(s), 0), s


def diverge(D, how=fitted, z=2.0, w=90, times=range(120, 271, 30), top=1000, side=1):
    """Every half hour, the first signal a name has in the session."""
    seen, out = np.zeros((D.D, D.N), bool), []
    for t in times:
        x, s = how(D, t, w, z, top)
        d, j = np.nonzero((x != 0) & D.top(top) & ~seen & ~D.early[:, None])
        seen[d, j] = True
        out.append(D.frame(d, j, t, side * x[d, j], z=s[d, j]))
    return pl.concat(out)


day = partial(diverge, w=330, times=(360,))
VARIANTS = [
    Variant("TS68", "main: return given flow, z2, 120 minutes", diverge, hold(120)),
    Variant("TS68", "return given flow, close", diverge, Spec()),
    Variant("TS68", "return given flow, z3, 120 minutes", partial(diverge, z=3.0), hold(120)),
    Variant("TS68", "flow z2, price against it, 120 minutes", partial(diverge, how=raw), hold(120)),
    Variant("TS68", "flow z2, price against it, close", partial(diverge, how=raw), Spec()),
    Variant("TS68", "flow z2, price against it, next close", partial(diverge, how=raw),
            Spec(exit="close", days=1)),
    Variant("TS68", "whole day at 15:30, close", partial(day, how=raw), Spec()),
    Variant("TS68", "whole day at 15:30, close to open", partial(day, how=raw),
            Spec(entry="moc", exit="open", days=1)),
]  # fmt: skip
