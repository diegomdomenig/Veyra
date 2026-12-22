"""F18: thin after-hours moves without news come back after the open. The after-hours limit entry
cannot be tested (no after-hours fills): this enters in the next opening auction."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from ._macro import last_ext


def fade(D, least=0.01, keep=0.5, news=False, top=1000, side=-1, thin=None):
    """At 09:25: names that moved ``least`` between the close and 20:00 (less beta x SPY) and still
    show ``keep`` of it before the open."""
    c = D.after["close"]
    late = last_ext(D, 66, 114) / c - 1
    late = D.resid(late, "SPY")
    a = np.full((D.D, D.N), np.nan)
    a[1:] = late[:-1]
    g = D.resid(ratio(last_ext(D, 0, 65), D.pre["pc"]) - 1, "SPY")
    ok = D.top(top) & (np.abs(a) >= least) & (g * np.sign(a) > keep * least)
    if thin is not None:
        v = np.full((D.D, D.N), np.nan)
        v[1:] = (np.nansum(np.asarray(D.m.ext_volume[:, :, 66:114]), axis=2) * c)[:-1]
        ok &= (ratio(v, D.pre["adv"]) < 0.002) == thin
    d, j = np.nonzero(ok)
    hit = (D.news_count(d, j, None, -5) > 0) == news
    x = np.zeros((D.D, D.N))
    x[d[hit], j[hit]] = side * np.sign(a[d[hit], j[hit]])
    return sides(D, x, -5, z=a)


M = Spec(entry="moo", exit="minute", at=60)
VARIANTS = [
    Variant("FL91", "main: 1%, no news, open to 10:30", fade, M),
    Variant("FL91", "to 10:00", fade, Spec(entry="moo", exit="minute", at=30)),
    Variant("FL91", "to the close", fade, Spec(entry="moo")),
    Variant("FL91", "thin evening volume", partial(fade, thin=True), M),
    Variant("EV46", "main: 2%, gap still 1%, all 2000", partial(fade, least=0.02, top=2000), M),
    Variant("EV46", "to the close", partial(fade, least=0.02, top=2000), Spec(entry="moo")),
    Variant("EV46", "with news, followed, close", partial(fade, least=0.02, top=2000, news=True, side=1), Spec(entry="moo")),
]  # fmt: skip
