"""F21: leveraged ETFs and hedgers trade in the day's direction before the close."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio

IDX = ("SPY", "QQQ", "IWM")
LEV = (*IDX, "XLF", "XLE", "SMH", "XBI", "GDX", "XOP", "KRE")
# industries whose funds have large leveraged products
GROUPS = {"SMH": ((3674, 3674),), "XBI": ((2836, 2836), (8731, 8731)), "GDX": ((1040, 1044),),
          "KRE": ((6020, 6036),), "XOP": ((1311, 1311),), "OIH": ((1381, 1389), (3533, 3533))}  # fmt: skip


def etf(D, names=IDX, z=1.0, t=360, start=None, down=False, vix=0.0):
    m = D.ret(start, t)
    s = ratio(m, D.pre["sigma"])
    x = np.zeros_like(s)
    c = D.etfs(*names)
    x[:, c] = np.where(np.abs(s[:, c]) > z, np.sign(s[:, c]), 0)
    x[D.vix <= vix] = 0
    if down:
        x = np.minimum(x, 0)
    d, j = np.nonzero(x)
    return D.frame(d, j, t, x[d, j], z=s[d, j])


def members(D, z=1.5, t=360, mode="pressure"):
    """On a day an industry fund has moved beyond ``z`` daily volatilities by 15:30: the third
    of its stocks with the most market value per dollar traded against the third with the least
    (``pressure``), or all of them in the fund's direction (``basket``)."""
    m = ratio(D.ret(None, t), D.pre["sigma"])
    sic = D.pre["sic"]
    out = np.zeros((D.D, D.N))
    pr = ratio(D.pre["mcap"], D.pre["adv"])
    for k, spans in GROUPS.items():
        if k not in D.etf:
            continue
        s = m[:, D.etf[k]]
        mem = D.top(2000) & np.any([(sic >= a) & (sic <= b) for a, b in spans], axis=0)
        on = np.where(np.abs(s) > z, np.sign(s), 0)[:, None]
        if mode == "basket":
            out += mem * on
        else:
            out += extremes(np.where(mem, pr, np.nan), 1 / 3, least=9) * on
    d, j = np.nonzero(out)
    return D.frame(d, j, t, np.sign(out[d, j]))


own = Spec(hedge=None)
VARIANTS = [
    Variant("FL1", "main: SPY QQQ IWM, over 1 sigma", etf, own),
    Variant("FL1", "over 0.5 sigma", partial(etf, z=0.5), own),
    Variant("FL1", "over 1.5 sigma", partial(etf, z=1.5), own),
    Variant("FL1", "over 2 sigma", partial(etf, z=2.0), own),
    Variant("FL1", "from 15:00", partial(etf, t=330), own),
    Variant("FL1", "from 15:45", partial(etf, t=375), own),
    Variant("FL1", "IWM, 1.5 sigma", partial(etf, names=("IWM",), z=1.5), own),
    Variant("TS2", "main: ten ETFs, over 1 sigma", partial(etf, names=LEV), own),
    Variant("TS2", "over 2 sigma", partial(etf, names=LEV, z=2.0), own),
    Variant("TS2", "down days", partial(etf, names=LEV, down=True), own),
    Variant("TS2", "VIX over 20", partial(etf, names=LEV, vix=20.0), own),
    Variant("TS2", "10:00-15:30 move", partial(etf, names=LEV, start=30), own),
    Variant("FL2", "main: pressure thirds, 1.5 sigma", members, Spec()),
    Variant("FL2", "1 sigma", partial(members, z=1.0), Spec()),
    Variant("FL2", "whole basket", partial(members, mode="basket"), own),
]  # fmt: skip
