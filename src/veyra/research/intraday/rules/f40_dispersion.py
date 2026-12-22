"""F40: residual moves go on when stocks move apart, and come back when they move together."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector_rel, sides


def regime(D, t=150, use="both", when="follow", plain=False):
    """At ``t``: the dispersion of residuals since the open over its usual level, and SPY's
    variance over the average stock's. Both in their outer thirds of the last 60 sessions decide
    whether the residual deciles are followed or faded; ``when`` picks the regime traded."""
    ok = D.top(1000)
    e = np.where(ok, sector_rel(D, D.ret(0, t), ok), np.nan)
    disp = np.nanstd(e, axis=1)
    p = np.concatenate([D.opening("open", 5)[:, None], D.px[:, : t // 5]], axis=1)
    big = np.where(D.top(100)[:, None], p, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = big[:, 1:] / big[:, :-1] - 1
        spy = p[:, 1:, D.etf["SPY"]] / p[:, :-1, D.etf["SPY"]] - 1
        corr = np.nanvar(spy, axis=1) / np.nanmean(np.nanvar(r, axis=1), axis=1)

    def rank(x):  # share of the previous 60 sessions below today's value
        out = np.full(x.size, np.nan)
        for i in range(20, x.size):
            h = x[max(i - 60, 0) : i]
            out[i] = np.nanmean(h < x[i])
        return out

    a, c = rank(disp), rank(corr)
    hi, lo = (a > 2 / 3, a < 1 / 3) if use != "corr" else (c < 1 / 3, c > 2 / 3)
    if use == "both":
        hi, lo = hi & (c < 1 / 3), lo & (c > 2 / 3)
    x = extremes(e)
    if plain:
        return sides(D, x, t)
    on, sg = (hi, 1) if when == "follow" else (lo, -1)
    return sides(D, x * on[:, None] * sg, t)


VARIANTS = [
    Variant("LL78", "main: high dispersion, low correlation: follow", regime, Spec()),
    Variant("LL78", "low dispersion, high correlation: fade", partial(regime, when="fade"), Spec()),
    Variant("LL78", "dispersion alone: follow", partial(regime, use="disp"), Spec()),
    Variant("LL78", "dispersion alone: fade", partial(regime, use="disp", when="fade"), Spec()),
    Variant("LL78", "correlation alone: follow", partial(regime, use="corr"), Spec()),
    Variant("LL78", "correlation alone: fade", partial(regime, use="corr", when="fade"), Spec()),
    Variant("LL78", "every day: follow (baseline)", partial(regime, plain=True), Spec()),
    Variant("LL78", "at 11:00: follow", partial(regime, t=90), Spec()),
    Variant("LL78", "follow, to the next open", regime, Spec(exit="open", days=1)),
]
