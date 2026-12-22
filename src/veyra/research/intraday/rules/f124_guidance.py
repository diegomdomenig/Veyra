"""F124: guidance changed outside the results release is absorbed slowly."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E


def guide(D, z=1.0, night=False, only=0, top=2000, lo=0):
    """Guidance stories of names without results in the last five sessions; the first reaction
    beyond ``z`` gives the direction. In the session five minutes after the story; ``night``: at 09:25
    from the last pre-market price."""
    e = D.events("story").filter(pl.col("tag") == "guidance")
    rel = E.mask(D, D.events("release"))
    old = E.lately(rel, 5)
    if night:
        d, j = E.cols(E.once(e.filter(pl.col("t") <= -5)), "d", "j")
        out = D.events("release", "8-K").filter(
            ((pl.col("kind") == "release") | pl.col("flag")) & (pl.col("t") <= -5))  # fmt: skip
        s, t1 = E.gap_seen(D)[1][d, j], np.full(d.size, -5)
        now = E.mask(D, out)[d, j]
    else:
        d, j, t0, t1 = E.cols(E.once(E.session(e)), "d", "j", "t0", "t1")
        _, s, _ = E.move(D, d, j, t0, t1)
        r = E.once(D.events("release"))
        at = np.full((D.D, D.N), 9999)
        at[r["d"].to_numpy(), r["j"].to_numpy()] = r["t"].to_numpy()
        now = at[d, j] <= t1
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) >= z) & ~old[d, j] & ~now & E.member(D, d, j, top, lo)
        if only:
            k &= np.sign(s) == only
    return D.frame(d[k], j[k], t1[k], np.sign(s[k]), z=s[k])


def nxt(n, **kw):
    return Spec(exit="close", days=n, **kw)


day, night = sector(guide), sector(partial(guide, night=True))
VARIANTS = [
    Variant("EV39", "main: in the session, next close", day, nxt(1)),
    Variant("EV39", "in the session, same close", day, Spec()),
    Variant("EV39", "in the session, 3 sessions", day, nxt(3)),
    Variant("EV39", "in the session, cuts only, 3 sessions", sector(partial(guide, only=-1)), nxt(3)),
    Variant("EV39", "overnight, open to close", night, Spec(entry="moo")),
    Variant("EV39", "overnight, open to next close", night, nxt(1, entry="moo")),
    Variant("EV39", "overnight, 3 sessions", night, nxt(3, entry="moo")),
    Variant("EV39", "overnight, cuts only, 3 sessions", sector(partial(guide, night=True, only=-1)), nxt(3, entry="moo")),
]  # fmt: skip
