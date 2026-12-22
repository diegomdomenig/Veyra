"""F82: signs that a new large order is being worked: trades bunched on the clock, or bigger clips.

FL83 needs signed flow by the minute, which we lack: not tested. FL84: the prints of the first two
seconds of a minute are not signed on their own; the sign is that of all signed flow in the window."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _flow_more as F
from . import _levels as L


def clock(D, times=3.0, imb=0.5, half=False, after=False):
    """Every quarter hour 10:15-15:15: over the last 15 minutes the share of volume printed in seconds 0-1 is 3
    times an even share and 3 times its median of 20 sessions, with an imbalance beyond ``imb``:
    with the flow, to the next half hour at least 15 minutes away. ``half``: seconds 30-31 too.
    ``after``: against it, once the share has dropped back 15 minutes later."""
    even, out, before = (4 if half else 2) / 60, [], None
    names = ("sec01", "sec30") if half else ("sec01",)
    thick = np.nanmedian(np.asarray(D.tr20), axis=1) >= 150
    for t in range(45, 346, 15):
        s = sum(F.window(D, f, t - 15, t, 20) for f in names)
        s = ratio(s, F.bars(D, "volume", t - 15, t, 20))
        now = s[20:]
        x, v = D.ofi(t - 15, t)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & thick & (now >= times * even)
            if ok.any():
                ok &= now >= times * F.past_quantile(s, 20, 0.5, ok)
            g = np.where(ok & (np.abs(ratio(x, v)) > imb), np.sign(x), 0)
        g = g * ~D.early[:, None]
        if after:
            with np.errstate(invalid="ignore"):
                z = np.where(now < times * even, -before, 0) if before is not None else 0 * g
            before, g = g, z
        if t < 60 or (after and t > 330):
            continue
        d, j = np.nonzero(g)
        e = t + 30 if t % 30 == 0 or after else t + 15
        out.append(D.frame(d, j, t, g[d, j], exit_t=np.full(d.size, e)))
    return L.concat(D, out)


def clips(D, size=2.5, vol=2.0, z=1.5, dollars=False, times=range(30, 331, 30)):
    """Every half hour, the first time of a name: the mean size of its on-exchange trades over the last
    30 minutes 2.5 times that of 20 sessions, twice the volume, imbalance beyond 1.5 deviations:
    with the flow."""
    seen, out = np.zeros((D.D, D.N), bool), []
    for t in times:
        a, w = t - 30, 20
        v = F.bars(D, "volume", a, t, w) - F.window(D, "trf", a, t, w)
        n = F.bars(D, "trades", a, t, w) - F.window(D, "trf_n", a, t, w)
        m = np.where((n > 20) & (v > 0), ratio(v, np.where(n > 0, n, 1)), np.nan)
        if dollars:
            p = D.back("close", w)[:, t // 5 - 1].astype(np.float64)
            m = m * p
        norm = L.RD._past_moments(m, w)[0][w:]
        with np.errstate(invalid="ignore"):
            x = (
                D.top(1000)
                & ~seen
                & (m[w:] > size * norm)
                & (D.rvol(a, t) > vol)
                & ~D.early[:, None]
            )
        if not x.any():
            continue
        s = D.ofi_z(a, t)[1]
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero(x & (np.abs(s) > z))
        seen[d, j] = True
        out.append(D.frame(d, j, t, np.sign(s[d, j])))
    return L.concat(D, out)


HALF = Spec(exit="minute", at=390, width=2)
proxy = "signed by all flow of the window, not by the clock prints"
VARIANTS = [
    Variant("FL84", "main: clock share 3x, imbalance 0.5", clock, HALF, proxy),
    Variant("FL84", "imbalance 0.2", partial(clock, imb=0.2), HALF, proxy),
    Variant("FL84", "clock share 2x, imbalance 0.2", partial(clock, times=2.0, imb=0.2), HALF, proxy),
    Variant("FL84", "30-second cycle, 2x, imbalance 0.2", partial(clock, times=2.0, imb=0.2, half=True), HALF, proxy),
    Variant("FL84", "after it ends, against, 30 minutes (2x, 0.2)", partial(clock, times=2.0, imb=0.2, after=True), HALF, proxy),
    Variant("TS74", "main: clips 2.5x, volume 2x, to the close", clips, Spec()),
    Variant("TS74", "3 sessions", clips, Spec(exit="close", days=3)),
    Variant("TS74", "in dollars", partial(clips, dollars=True), Spec()),
    Variant("TS74", "10:30-15:00 only", partial(clips, times=range(60, 331, 30)), Spec()),
    Variant("TS74", "clips 1.5x", partial(clips, size=1.5), Spec()),
]  # fmt: skip
