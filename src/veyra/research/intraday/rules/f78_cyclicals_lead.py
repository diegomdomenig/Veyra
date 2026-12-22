"""F78: financials, chips, retail and builders show the cycle before the index does."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _cross as X

CYC, DEF = ("XLF", "KRE", "SMH", "XRT", "XHB", "XLI", "XLY"), ("XLP", "XLU")


def resid_z(D, t0, t):
    return ratio(D.resid(D.ret(t0, t), "SPY"), D.vol(t0, t, resid=True))


def composite(D, t=150, z=2.0, cyc=CYC, dfn=DEF, own=False, name="SPY"):
    """Cyclical less defensive ETFs' residual moves since the previous close (each over its usual size), beyond ``z`` of
    the last 60 sessions at that time: SPY that way. ``own``: SPY's own move, the same rule (control)."""
    s = resid_z(D, None, t)
    if own:
        x = X.zpast(ratio(D.ret(None, t), D.vol(None, t))[:, D.etf["SPY"]])
    else:
        x = X.zpast(np.nanmean(s[:, D.etfs(*cyc)], axis=1) - np.nanmean(s[:, D.etfs(*dfn)], axis=1))
    with np.errstate(invalid="ignore"):
        return X.signal(D, name, np.where(np.abs(x) >= z, x, 0), t)


def banks(D, z=3.0, names=("KRE", "KBE"), tlt=False, side=-1):
    """These ETFs' 60-minute returns less slope x SPY's all under -``z`` (``side`` 1: over ``z``): SPY goes the same way.
    Once a session. ``tlt``: with TLT up over the hour."""
    on = None
    for q in names:
        f = X.fit(D, q, ("SPY",), h=12)
        with np.errstate(invalid="ignore"):
            a = side * f.s >= z
        on = a if on is None else on & a
    if tlt:
        f = X.fit(D, "TLT", ("SPY",), h=12)
        with np.errstate(invalid="ignore"):
            on = on & (-side * f.r[:, :, 0] > 0)
    d, k = np.nonzero(X.spaced(on, 390, 60, 345))
    return X.etf(D, "SPY", d, 5 * (k + 1), np.full(d.size, side))


HARD, SOFT = ((3570, 3579), (3661, 3669)), ((7370, 7374),)


def chips(D, pool=("XLK", "QQQ"), z=2.0, share=0.5, w=None, times=range(60, 301, 60), sic=None):
    """Hourly 10:30-14:30: SMH's residual since the previous close (``w``: over the last ``w`` minutes) beyond ``z``;
    targets that have made under ``share`` of slope x that (lagged 5-minute slopes added up) follow, once a session."""
    b = np.nansum(D.lag_betas("SMH"), axis=0)
    c = D.etf["SMH"]
    ok = np.zeros((D.D, D.N), bool)
    if sic is None:
        ok[:, D.etfs(*pool)] = True
    else:
        ok = X.sic_in(D, *sic) & D.top(1000)
    done, out = np.zeros(ok.shape, bool), []
    for t in times:
        t0 = None if w is None else t - w
        r, s = D.resid(D.ret(t0, t), "SPY"), resid_z(D, t0, t)[:, [c]]
        want = b * r[:, [c]]
        with np.errstate(invalid="ignore"):
            on = (
                ok & ~done & (np.abs(s) >= z) & (r * np.sign(want) < share * np.abs(want)) & (b > 0)
            )
        done |= on
        d, j = np.nonzero(on)
        out.append(D.frame(d, j, t, np.sign(want[d, j])))
    return X.join(D, out)


own = Spec(hedge=None)
night = Spec(entry="moc", exit="open", days=1, hedge=None)
NC = Spec(exit="close", days=1, hedge=None)
VARIANTS = [
    Variant("LL103", "main: 15:40 to the next open", partial(composite, t=370), night),
    Variant("LL103", "12:00 to the close", composite, own),
    Variant("LL103", "SPY's own move, 15:40 to the open (control)", partial(composite, t=370, own=True), night),
    Variant("LL103", "SPY's own move, 12:00 to the close (control)", partial(composite, own=True), own),
    Variant("LL103", "banks alone, 15:40 to the open", partial(composite, t=370, cyc=("XLF", "KRE")), night),
    Variant("LL97", "main: KRE and KBE break down, TLT up, next close", partial(banks, tlt=True), NC),
    Variant("LL97", "without TLT, next close", banks, NC),
    Variant("LL97", "without TLT, same close", banks, own),
    Variant("LL97", "XLF alone, next close", partial(banks, names=("XLF",)), NC),
    Variant("LL97", "the mirror: banks strong, next close", partial(banks, side=1), NC),
    Variant("LL98", "main: hardware names behind chips, close", partial(chips, sic=HARD), Spec()),
    Variant("LL98", "software names (placebo)", partial(chips, sic=SOFT), Spec()),
    Variant("LL98", "XLK and QQQ, close", chips, Spec()),
    Variant("LL98", "hardware, 30-minute shock", partial(chips, sic=HARD, w=30, z=3.0), Spec()),
]  # fmt: skip
