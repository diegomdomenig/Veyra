"""F203 (round 4; PF24, LK68, NE67, LK53): a large move of the session without news goes on after the
close. The sign was read from TS90 on 2012-2021. A unit is the median absolute residual (0.67
deviations); not on ex-dates."""

import numpy as np

from . import MAD, Variant, partial, ratio
from . import _flow_more as F
from . import _r4night as N
from ._r4night import N10, NC, NO, T


def z_open(D, t):
    """(D, N) residual return since the open over its normal size."""
    return ratio(D.resid(D.ret(0, t), "SPY"), D.vol(0, t, resid=True))


def _peers(D, s):
    """The text peers' average residual move in deviations, in the direction of the name's own."""
    e = np.clip(z_open(D, T), -5, 5)
    return np.sign(s) * N.group_mean(D, np.where(D.top(2000), e, np.nan))


def follow(D, z=3.0, most=np.inf, vol=(1.5, np.inf), top=1000, lo=0, news=False, night=False,
           foot=None, late=None, peers=None):  # fmt: skip
    """With the residual since the open at 15:40 beyond ``z`` units. ``foot``: off-exchange share of
    volume one deviation above (True) or below (False) its own 60 sessions; ``late``: over half of the
    move after 14:00; ``peers``: "flat" or "moved" text peers."""
    s = z_open(D, T)
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & (np.abs(s) > z * MAD) & (np.abs(s) <= most * MAD)
        v = D.rvol(0, T)
        ok &= (v >= vol[0]) & (v < vol[1]) & (D.pre["dps"] == 0) & (N.news(D, T) == news)
        if foot is not None:
            q = F.zscore(ratio(F.window(D, "trf", 0, T, 60), F.bars(D, "volume", 0, T, 60)), 60)
            ok &= q > 1 if foot else q < -1
        if late is not None:
            part = ratio(D.resid(D.ret(270, T), "SPY"), D.resid(D.ret(0, T), "SPY"))
            ok &= (part > 0.5) == late
        if peers is not None:
            p = _peers(D, s)
            ok &= (p < 0.5) if peers == "flat" else (p >= 0.5)
    return N.put(D, np.where(ok, np.sign(s), 0), T, night, z=s)


def flip(D, z=3.5, still=2.5, back=False, night=False):
    """Without news and beyond ``z`` units at 13:00: with that move at the close if it is still
    beyond ``still`` units (``back``: under one unit, the control)."""
    a, b = z_open(D, 210), z_open(D, T)
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (np.abs(a) > z * MAD) & (D.pre["dps"] == 0) & ~N.news(D, T)
        ok &= (np.abs(b) < MAD) if back else (np.sign(a) * b > still * MAD)
    return N.put(D, np.where(ok, np.sign(a), 0), T, night)


all_ = partial(follow, z=2.5, vol=(0.0, np.inf))
odd = partial(follow, z=4 / MAD, vol=(5.0, np.inf), top=2000, lo=1000)
VARIANTS = [
    Variant("NE67", "main: 3 units, volume over 1.5x, no news, next close", follow, NC),
    Variant("NE67", "next open", partial(follow, night=True), NO),
    Variant("NE67", "next 10:00", partial(follow, night=True), N10),
    Variant("NE67", "volume under 1x, next close (control)", partial(follow, vol=(0.0, 1.0)), NC),
    Variant("NE67", "over half of it after 14:00, next close", partial(follow, late=True), NC),
    Variant("NE67", "ranks 1001-2000, next close", partial(follow, top=2000, lo=1000), NC),
    Variant("NE67", "with news, next close (control)", partial(follow, news=True), NC),
    Variant("LK68", "2.5 units, any volume, next close", all_, NC),
    Variant("LK68", "1-1.5 units, any volume, next close (control)", partial(all_, z=1.0, most=1.5), NC),
    Variant("LK68", "high off-exchange share, next close", partial(all_, foot=True), NC),
    Variant("LK68", "low off-exchange share, next close (control)", partial(all_, foot=False), NC),
    Variant("LK68", "high off-exchange share, next open", partial(all_, foot=True, night=True), NO),
    Variant("LK68", "text peers flat, next close", partial(all_, peers="flat"), NC),
    Variant("LK68", "text peers moved too, next close", partial(all_, peers="moved"), NC),
    Variant("PF24", "faded at 13:00 and still out at 15:40, next close", flip, NC),
    Variant("PF24", "came back by 15:40, next close (control)", partial(flip, back=True), NC),
    Variant("LK53", "ranks 1001-2000, 4 deviations on 5x, peers flat, next close", partial(odd, peers="flat"), NC),
    Variant("LK53", "the same, all, next close", odd, NC),
]  # fmt: skip
