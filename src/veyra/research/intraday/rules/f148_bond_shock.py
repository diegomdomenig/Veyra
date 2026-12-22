"""F148 / F149 share this rule: a macro ETF jumps, instruments that have not moved as much as
their sensitivity implies follow."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, ratio


def shock(D, src="TLT", w=15, z=3.0, calm=1.5, pool="etf", names=(), top=(0, 1000), least=0.0,
          stable=False, gap=30, frac=0.5, hedge="SPY", sic=None):  # fmt: skip
    """10:00-15:15 every 5 minutes: ``src`` moved more than ``z`` over ``w`` minutes with SPY
    under ``calm``. Instruments (``names``, or stocks with |total beta| over ``least``) whose move
    less beta x SPY is under ``frac`` of (total 5-minute beta, 4 lags) x the shock are traded
    towards it. One trigger per ``gap`` minutes. ``stable``: the beta has the sign it had over
    the first half of the look-back."""
    b = np.nansum(D.lag_betas(src), axis=0)
    e, spy = D.etf[src], D.etf["SPY"]
    if pool == "etf":
        ok = np.zeros((D.D, D.N), bool)
        ok[:, D.etfs(*names)] = True
        if stable:
            ok &= np.sign(np.nansum(D.lag_betas(src, w=40), axis=0)) == np.sign(b)
    else:
        ok = D.top(top[1], top[0]) & (np.abs(b) > least)
        if sic is not None:
            ok &= np.isin(D.pre["sic2"], sic)
    free, out = np.zeros(D.D, np.int64), []
    for t in range(30, 346, 5):
        r = D.ret(t - w, t)
        s = ratio(r, D.vol(t - w, t))
        with np.errstate(invalid="ignore"):
            on = (np.abs(s[:, e]) >= z) & (np.abs(s[:, spy]) < calm) & (free <= t) & ~D.early
        if not on.any():
            continue
        free[on] = t + gap
        x = D.resid(r, "SPY")
        want = b * x[:, [e]]
        with np.errstate(invalid="ignore"):
            q = ok & on[:, None] & (np.sign(want) * x < frac * np.abs(want)) & (want != 0)
        d, j = np.nonzero(q)
        out.append(D.frame(d, j, t, np.sign(want[d, j]), hedge=np.full(d.size, hedge, dtype="U5"),
                           want=want[d, j] * 1e4))  # fmt: skip
    return pl.concat(out) if out else D.frame([], [], 0, [])


RATE = ("XLU", "XLRE", "IYR", "ITB", "XHB", "XLF", "KRE", "XLK", "XLP")
etf = partial(shock, names=RATE, stable=True)
stk = partial(shock, pool="stock", least=0.3)
VARIANTS = [
    Variant("LL85", "main: rate-sensitive ETFs, 45 minutes", etf, hold(45)),
    Variant("LL85", "ETFs, 15 minutes", etf, hold(15)),
    Variant("LL85", "ETFs, to the close", etf, Spec()),
    Variant("LL85", "ETFs, any state of SPY", partial(etf, calm=99), hold(45)),
    Variant("LL85", "ETFs, no stability filter", partial(etf, stable=False), hold(45)),
    Variant("LL85", "stocks with |bond beta| over 0.3, 45 minutes", stk, hold(45)),
    Variant("LL85", "stocks, to the close", stk, Spec()),
]
