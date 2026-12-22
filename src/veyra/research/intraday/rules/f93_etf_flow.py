"""F93: one-way trading in a sector ETF reaches its members later, the least liquid most of all.

Members by SIC code (no point-in-time holdings)."""

import numpy as np

from . import Spec, Variant, extremes, hold, partial, ratio, sides
from . import _levels as L

SECT = ("XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY")
EQUAL = {  # equal-weighted ETFs and the SIC codes of their constituents
    "XBI": ((2836, 2836), (8731, 8731), (2834, 2835)), "KRE": ((6020, 6036),), "XOP": ((1311, 1311), (2911, 2911)),
    "XRT": ((5200, 5990),), "XHB": ((1520, 1531), (2510, 2520), (3420, 3449), (3630, 3639)),
}  # fmt: skip
CAP = {
    "SMH": ((3674, 3674), (3559, 3559)),
    "GDX": ((1040, 1044),),
    "IBB": ((2833, 2836), (8731, 8731)),
}


def _flow_z(D, t, w=60):
    """(D, N) signed flow since the open over its deviation of the last ``w`` sessions at that hour (mean not
    taken out)."""
    x, _ = D.ofi(0, t, w)
    return ratio(x[w:], L.RD._past_moments(x, w)[1][w:])


def rotate(D, still=0.5, times=(90, 270), n=3, what="etf"):
    """At 11:00 and 14:00: sector ETFs by flow less what SPY's explains (across the 60 sessions before): the three highest
    bought, the three lowest sold, if their residual price move is under half a deviation (``still``). ``members``: the
    fifth of their members (ranks 1-1000) that lag their ETF most, or lead when it is sold."""
    out, c, spy = [], D.etfs(*SECT), D.etf["SPY"]
    for t in times:
        f = _flow_z(D, t)
        a, m = f[:, c], f[:, [spy]]
        b = np.full((D.D, c.size), np.nan)
        for d in range(20, D.D):
            y, x = a[max(d - 60, 0) : d], m[max(d - 60, 0) : d]
            k = np.isfinite(y) & np.isfinite(x)
            b[d] = ratio(np.where(k, y * x, 0).sum(axis=0), np.where(k, x * x, 0).sum(axis=0))
        s = a - b * m
        ok = np.isfinite(s) & ~D.early[:, None]
        r = np.argsort(np.argsort(np.where(ok, s, np.inf), axis=1), axis=1)
        k = ok.sum(axis=1, keepdims=True)
        g = np.where(ok & (k >= 2 * n + 2), (r >= k - n).astype(int) - (r < n), 0)
        if still:
            z = ratio(D.resid(D.ret(0, t), "SPY"), D.vol(0, t, resid=True))[:, c]
            with np.errstate(invalid="ignore"):
                g = np.where(np.abs(z) < still, g, 0)
        x = np.zeros((D.D, D.N))
        if what == "etf":
            x[:, c] = g
        else:
            e = ratio(D.resid(D.ret(0, t)), D.vol(0, t, resid=True))
            for q, j in enumerate(c):
                for d in np.flatnonzero(g[:, q]):
                    m1 = D.top(1000)[d] & (D.sector[d] == j)
                    y = extremes(np.where(m1, e[d], np.nan)[None], 0.2)[0]
                    x[d, y == -g[d, q]] = g[d, q]
        out.append(sides(D, x, t))
    return L.concat(D, out)


def lead(D, names, over=1.0, t=270):
    """At 14:00: flow in these ETFs beyond ``over`` deviations, less SPY's own: SPY the same way (TLT: the other)."""
    f, x = _flow_z(D, t), np.zeros((D.D, D.N))
    s = np.nanmean(
        [(-1 if k == "TLT" else 1) * f[:, D.etf[k]] for k in names if k in D.etf], axis=0
    )
    with np.errstate(invalid="ignore"):
        x[:, D.etf["SPY"]] = np.where(np.abs(s) > over, np.sign(s), 0) * ~D.early
    return sides(D, x, t)


def baskets(D, groups="equal", z=1.5, vol=1.5, t=360, side=1, enter=None):
    """At 15:30, an industry ETF with signed flow beyond 1.5 deviations of its history on 1.5 times the volume: its least
    liquid third of members bought (flow positive), the most liquid third sold, sized to equal betas."""
    s, v = D.ofi_z(0, t)[1], D.rvol(0, t)
    sic, x, wt = D.pre["sic"], np.zeros((D.D, D.N)), np.ones((D.D, D.N))
    for k, codes in (EQUAL if groups == "equal" else CAP).items():
        if k not in D.etf:
            continue
        e = D.etf[k]
        mine = np.zeros(sic.shape, bool)
        for lo, hi in codes:
            mine |= (sic >= lo) & (sic <= hi)
        mine &= D.top(2000)
        with np.errstate(invalid="ignore"):
            on = (np.abs(s[:, e]) > z) & (v[:, e] > vol) & ~D.early
        for d in np.flatnonzero(on):
            j = np.flatnonzero(mine[d])
            if j.size < 9:
                continue
            j = j[np.argsort(D.pre["adv"][d, j])]
            n, g = j.size // 3, np.sign(s[d, e])
            b = np.clip(np.nan_to_num(D.pre["beta"][d], nan=1.0), 0.3, 3)
            x[d, j[:n]], x[d, j[-n:]] = g, -g
            wt[d, j[:n]], wt[d, j[-n:]] = 1 / b[j[:n]].mean(), 1 / b[j[-n:]].mean()
    return sides(D, side * x, enter or t, weight=wt)


B = Spec(hedge=None)
B2 = Spec(hedge=None, width=2)
VARIANTS = [
    Variant("LL106", "main: ETFs with flow not in the price, to the close", rotate, B2),
    Variant("LL106", "whatever the price did", partial(rotate, still=0), B2),
    Variant("LL106", "60 minutes", rotate, hold(60, hedge=None, width=2)),
    Variant("LL106", "next open", rotate, Spec(exit="open", days=1, hedge=None, width=2)),
    Variant("LL106", "members that lag, to the close", partial(rotate, what="members"), B2),
    Variant("LL106", "members that lag, whatever the price did", partial(rotate, what="members", still=0), B2),
    Variant("LL106", "high-yield bond flow, SPY to the close", partial(lead, names=("HYG",)), B),
    Variant("LL106", "Treasury flow, SPY the other way", partial(lead, names=("TLT",)), B),
    Variant("LL106", "gold flow, SPY to the close", partial(lead, names=("GLD",)), B),
    Variant("FL50", "main: equal-weighted ETFs, 15:30 to close", baskets, B),
    Variant("FL50", "15:00", partial(baskets, t=330), B),
    Variant("FL50", "cap-weighted ETFs", partial(baskets, groups="cap"), B),
    Variant("FL50", "reversed, close to next close", partial(baskets, side=-1, enter=370),
            Spec(entry="moc", exit="close", days=1, hedge=None)),
]  # fmt: skip
