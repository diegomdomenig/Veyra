"""F13: index ETFs bought at a weak close and sold at the next open."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from ._macro import only, vix_rank

T = 370
IDX = ("SPY", "QQQ", "IWM")
SECT = (*IDX, "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")


def weak(D, start=330, z=0.75, names=IDX, side=1, always=False, vix=0.0, flow=False, low=False):
    r = D.ret(start, T)
    s = ratio(r, D.vol(start, T))
    x = np.where(s * side < -z, side, 0) if not always else np.where(np.isfinite(s), 1, 0)
    if vix:
        x = np.where((vix_rank(D, 63) > vix)[:, None], x, 0)
    if flow:
        x = np.where(D.ofi_z(330, 360)[1] < 0, x, 0)
    if low:  # the session's low came after 15:00
        a, b = (np.nanmin(np.asarray(D.b.low[:, k]), axis=1) for k in (slice(0, 66), slice(66, 74)))
        x = np.where(b < a, x, 0)
    return sides(D, np.where(only(D, names), x, 0), T, z=s)


O = Spec(entry="moc", exit="open", days=1, hedge=None)  # noqa: E741
VARIANTS = [
    Variant("FL20", "main: weak last hour", weak, O),
    Variant("FL20", "every night (baseline)", partial(weak, always=True), O),
    Variant("FL20", "and selling flow", partial(weak, flow=True), O),
    Variant("FL20", "after strong last hours, short", partial(weak, side=-1), O),
    Variant("FL20", "sector ETFs too", partial(weak, names=SECT), O),
    Variant("TS4", "main: weak since the open", partial(weak, start=0, names=SECT), O),
    Variant("TS4", "index ETFs", partial(weak, start=0), O),
    Variant("TS4", "VIX above its 3-month median", partial(weak, start=0, names=SECT, vix=0.5), O),
    Variant("TS4", "low made after 15:00", partial(weak, start=0, names=SECT, low=True), O),
    Variant("TS4", "to 10:30", partial(weak, start=0, names=SECT),
            Spec(entry="moc", exit="minute", at=60, days=1, hedge=None)),
    Variant("TS4", "after strong days, short", partial(weak, start=0, names=SECT, side=-1), O),
]  # fmt: skip
