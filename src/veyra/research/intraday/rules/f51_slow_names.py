"""F51: names measurably slow to follow their sector ETF still have some of its last move to go."""

import numpy as np
import polars as pl

from . import Variant, hold, partial, ratio, sector


def slow(D, third="slow", least=0.001, big=0.0, w=60, lags=6, every=30):
    """Every half hour 10:00-15:00. Slopes of each name's 5-minute returns on its sector ETF's
    now and up to 30 minutes before, over 60 sessions; delay = the share of fit due to the lags.
    In the slowest (``third``) names of the sector: the return still to come from the ETF's last 30
    minutes, when over ``least``; the top and bottom tenth. ``big``: only after an ETF move beyond
    this many volatilities."""
    b = D.lag_betas("sector", w=w, lags=lags, resid=False)
    delay = 1 - ratio(b[0] ** 2, (b**2).sum(axis=0))
    ok = D.top(2000) & np.isfinite(delay) & (D.sector >= 0)
    cut = np.nanquantile(np.where(ok, delay, np.nan), [1 / 3, 2 / 3], axis=1)[:, :, None]
    with np.errstate(invalid="ignore"):
        ok &= delay >= cut[1] if third == "slow" else delay <= cut[0]
    c = np.maximum(D.sector, 0)
    left = np.cumsum(b[::-1], axis=0)[::-1]  # left[k]: what lags k and later still add
    out = []
    for t in range(max(30, 5 * lags + 5), 331, every):
        pred = np.zeros((D.D, D.N))
        for s in range(lags):
            r = D.ret(t - 5 * s - 5, t - 5 * s)
            pred += np.take_along_axis(r, c, axis=1) * left[s + 1]
        x = np.where(ok, pred, np.nan)
        if big:
            z = ratio(D.ret(t - 5 * lags, t), D.vol(t - 5 * lags, t))
            with np.errstate(invalid="ignore"):
                x = np.where(np.abs(np.take_along_axis(z, c, axis=1)) >= big, x, np.nan)
        hi, lo = np.nanquantile(np.where(ok, pred, np.nan), [0.9, 0.1], axis=1)[:, :, None]
        with np.errstate(invalid="ignore"):
            g = ((x >= hi) & (x >= least)).astype(int) - ((x <= lo) & (x <= -least))
        d, j = np.nonzero(g)
        out.append(D.frame(d, j, t, g[d, j], pred=pred[d, j] * 1e4))
    return pl.concat(out)


main = sector(slow)
VARIANTS = [
    Variant("LL4", "main: slowest third, 30 minutes", main, hold(30)),
    Variant("LL4", "60 minutes", main, hold(60)),
    Variant("LL4", "120 minutes", main, hold(120)),
    Variant("LL4", "after ETF moves over 2 sigma", sector(partial(slow, big=2.0)), hold(30)),
    Variant("LL4", "20 bp predicted", sector(partial(slow, least=0.002)), hold(30)),
    Variant("LL4", "fastest third (control)", sector(partial(slow, third="fast", least=0.0003)), hold(30)),
    Variant("LL4", "entered 5 minutes later", main, hold(30, delay=5), "a gain that vanishes was the bounce"),
]  # fmt: skip
