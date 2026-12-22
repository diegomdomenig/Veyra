"""F92: the opening order flow of an industry, the name itself left out, shows a programme its own
price has only partly followed."""

import numpy as np

from . import Spec, Variant, at, extremes, partial, ratio, sector, sides


def peers(D, w=30, group="sic2", orth=True, top=2000, within=True, q=0.2, own=False, least=5):
    """At the end of the first ``w`` minutes: the dollar-weighted imbalance of a name's industry
    without the name. ``orth``: less what the industry's return explains (across the session's
    names). ``within``: in the fifth of names with the strongest industry flow, those whose own
    return is behind beta x the industry's; else all of them. ``own``: the name's own flow."""
    x, v = D.ofi(0, w)
    p = D.price(w)
    r = D.ret(0, w)
    ok = D.top(top) & np.isfinite(x * p * r)
    g = D.pre["sic2"] if group == "sic2" else D.pre["sic"]
    ok &= g >= 0
    n = int(g.max()) + 1
    key = np.arange(D.D)[:, None] * n + g

    def rest(a):  # the group's sum without the name
        s = np.bincount(key[ok], a[ok], minlength=D.D * n)
        return np.where(ok, s[np.where(ok, key, 0)] - np.where(ok, a, 0), np.nan)

    dv = D.pre["adv"]
    flow = ratio(rest(x * p), rest(v * p))
    ind = ratio(rest(r * dv), rest(dv))
    flow = np.where(rest(ok.astype(float)) >= least - 1, flow, np.nan)
    s = ratio(x, v) if own else flow
    if orth:
        y, e = s, r if own else ind
        k = np.isfinite(y) & np.isfinite(e)
        c = np.maximum(k.sum(axis=1, keepdims=True), 1)
        my, me = (np.where(k, a, 0).sum(axis=1, keepdims=True) / c for a in (y, e))
        b = ratio(np.where(k, (y - my) * (e - me), 0).sum(axis=1, keepdims=True),
                  np.where(k, (e - me) ** 2, 0).sum(axis=1, keepdims=True))  # fmt: skip
        s = np.where(k, y - my - b * (e - me), np.nan)
    z = extremes(s, q)
    if within:
        with np.errstate(invalid="ignore"):
            z = np.where((r - ind) * z < 0, z, 0)
    return sides(D, z, w, flow=s)


main = sector(peers)
VARIANTS = [
    Variant("LL104", "main: laggards of a bought industry, close", main, Spec()),
    Variant("LL104", "exit 12:00", main, at(150)),
    Variant("LL104", "next open", main, Spec(exit="open", days=1)),
    Variant("LL104", "raw flow", sector(partial(peers, orth=False)), Spec()),
    Variant("LL104", "industry timing, SPY hedge", partial(peers, within=False), Spec()),
    Variant("LL104", "industry timing, raw flow", partial(peers, within=False, orth=False), Spec()),
    Variant("LL104", "finer industries (SIC4)", sector(partial(peers, group="sic")), Spec()),
    Variant("LL104", "ranks 1-1000", sector(partial(peers, top=1000)), Spec()),
    Variant("LL104", "the name's own flow (control)", sector(partial(peers, own=True, within=False)),
            Spec()),
]  # fmt: skip
