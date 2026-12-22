"""F28: a morning move made in many small steps goes on; one made in a jump comes back."""

import numpy as np

from . import MAD, Spec, Variant, at, partial, ratio, sides


def path(D, arm="smooth", z=1.5, eff=0.5, resid=False, t0=5, t1=150, enter=180):
    p = D.px[:, t0 // 5 - 1 : t1 // 5].astype(np.float64)
    r5 = p[:, 1:] / p[:, :-1] - 1
    r = D.ret(t0, t1)
    if resid:
        spy = D.etf["SPY"]
        b = np.nan_to_num(D.pre["beta"], nan=1.0)
        r5 = r5 - b[:, None] * r5[:, :, [spy]]
        r = D.resid(r, "SPY")
    e = ratio(np.abs(r), np.nansum(np.abs(r5), axis=1))
    big = np.nanmax(np.nan_to_num(r5) * np.sign(np.nan_to_num(r))[:, None], axis=1)
    s = ratio(r, MAD * D.vol(t0, t1, resid=resid))
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (np.abs(s) > z)
        ok &= (e > eff) if arm == "smooth" else (big > 0.6 * np.abs(r))
    x = np.where(ok, np.sign(s) * (1 if arm == "smooth" else -1), 0)
    if arm == "jumpy":
        d, j = np.nonzero(x)
        x[d, j] *= D.news_count(d, j, None, t1) == 0
    return sides(D, x, enter, z=s)


VARIANTS = [
    Variant("TS43", "main: smooth, follow 12:30 to close", path, Spec()),
    Variant("TS43", "smooth, efficiency 0.6", partial(path, eff=0.6), Spec()),
    Variant("TS43", "smooth, efficiency 0.4", partial(path, eff=0.4), Spec()),
    Variant("TS43", "smooth, residual returns", partial(path, resid=True), Spec()),
    Variant("TS43", "smooth, to the next open", path, Spec(exit="open", days=1)),
    Variant("TS43", "jumpy without news, fade to 14:30", partial(path, arm="jumpy"), at(300)),
    Variant("TS43", "jumpy, residual returns", partial(path, arm="jumpy", resid=True), at(300)),
]
