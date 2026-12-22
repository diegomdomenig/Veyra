"""F80: one-sided signed flow from 15:00 to 15:30 goes on into the close."""

import numpy as np

from . import Spec, Variant, extremes, partial, sides


def late(D, z=2.0, rvol=1.3, day=False, room=False, rank=0.0, top=1000, lo=0, side=1, t=360):
    """The half hour before ``t``: imbalance beyond ``z`` of the name's own history. ``day``: the
    whole day's flow has the same sign. ``room``: the price moved under half a normal move."""
    _, s = D.ofi_z(t - 30, t)
    ok = D.top(top, lo) & np.isfinite(s)
    if rvol:
        ok &= D.rvol(t - 30, t) > rvol
    if day:
        ok &= np.sign(D.ofi(0, t)[0]) == np.sign(s)
    if room:
        with np.errstate(invalid="ignore"):
            ok &= np.abs(D.ret(t - 30, t) / D.vol(t - 30, t)) < 0.5
    s = np.where(ok, s, np.nan)
    x = extremes(s, rank) if rank else np.where(np.abs(s) > z, np.sign(s), 0)
    return sides(D, side * x, t, z=s)


VARIANTS = [
    Variant("TS78", "main: z2, volume over 1.3x, close", late, Spec()),
    Variant("TS78", "whole day agrees", partial(late, day=True), Spec()),
    Variant("TS78", "price has moved little", partial(late, room=True), Spec()),
    Variant("TS78", "z3", partial(late, z=3.0), Spec()),
    Variant("TS78", "top and bottom 5%", partial(late, rank=0.05, rvol=0.0), Spec()),
    Variant("TS78", "ranks 1001-2000", partial(late, top=2000, lo=1000), Spec()),
    Variant("TS78", "faded overnight: close to open", partial(late, side=-1),
            Spec(entry="moc", exit="open", days=1)),
    Variant("TS78", "faded overnight, whole day agrees", partial(late, side=-1, day=True),
            Spec(entry="moc", exit="open", days=1)),
]  # fmt: skip
