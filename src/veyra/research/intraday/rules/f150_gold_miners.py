"""F150: gold moves first, the miners' ETF and the miners after it.

An engine trade has one hedge: GDX is held against GLD at its fitted slope, the SPY part left open."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio
from . import _cross as X
from ._macro import HEADLINE, fomc, last_ext, release_day


def shock(D, y="GDX", x="GLD", h=2, z=3.5, share=0.5):
    """``x`` moves beyond ``z`` over ``h`` buckets and ``y`` has made under ``share`` of what its slopes on
    ``x`` and SPY (120 sessions) imply: ``y`` that way, against ``x``."""
    f = X.fit(D, y, (x, "SPY"), w=120, h=h)
    want = f.b[:, :1] * f.r[:, :, 1]
    did = f.r[:, :, 0] - f.b[:, 1:] * f.r[:, :, 2]
    with np.errstate(invalid="ignore"):
        on = (np.abs(f.z[:, :, 1]) >= z) & (did * np.sign(want) < share * np.abs(want))
    d, k = np.nonzero(X.spaced(on, 30))
    return X.etf(D, y, d, 5 * (k + 1), np.sign(want[d, k]), hedge=X.tag(d.size, x), beta=f.b[d, 0])


def spread(D, z=3.0, h=12):
    """GDX's 60-minute return less its slopes on GLD and SPY beyond ``z``: back."""
    f = X.fit(D, "GDX", ("GLD", "SPY"), w=120, h=h)
    with np.errstate(invalid="ignore"):
        d, k = np.nonzero(X.spaced(np.abs(f.s) >= z, 60, 60))
    return X.etf(
        D, "GDX", d, 5 * (k + 1), -np.sign(f.e[d, k]), hedge=X.tag(d.size, "GLD"), beta=f.b[d, 0]
    )


def miners(D):
    return X.sic_in(D, (1040, 1044)) & D.top(2000)


def stocks(D, h=2, z=3.5, share=0.5):
    """GDX moves beyond ``z``: miners that have made under ``share`` of beta x that follow, against GDX."""
    f = X.fit(D, "GDX", ("GLD",), w=120, h=h)
    with np.errstate(invalid="ignore"):
        d, k = np.nonzero(X.spaced(np.abs(f.z[:, :, 0]) >= z, 30))
    b, out = X.daily_beta(D, partial(_col, c=D.etf["GDX"])), []
    ok = miners(D)
    for t in np.unique(5 * (k + 1)):
        i = d[5 * (k + 1) == t]
        r = D.resid(D.ret(t - 5 * h, t), "SPY")
        want = b[i] * r[i][:, [D.etf["GDX"]]]
        with np.errstate(invalid="ignore"):
            a, j = np.nonzero(ok[i] & (b[i] > 0) & (r[i] * np.sign(want) < share * np.abs(want)))
        out.append(D.frame(i[a], j, t, np.sign(want[a, j]), hedge=X.tag(a.size, "GDX")))
    return X.join(D, out)


def _col(ret, c):
    return ret[:, c]


def overnight(D, z=1.0):
    """GLD has moved over ``z`` usual nights to 09:35 and GDX has made less than half its slope x that since the close:
    GDX that way."""
    f = X.fit(D, "GDX", ("GLD", "SPY"), w=120)
    r, g, m, s = D.ret(None, 5), D.etf["GLD"], D.etf["GDX"], D.etf["SPY"]
    want = f.b[:, 0] * r[:, g]
    did = r[:, m] - f.b[:, 1] * r[:, s]
    with np.errstate(invalid="ignore"):
        on = (np.abs(r[:, g] / D.pre["sig_on"][:, g]) >= z) & (
            did * np.sign(want) < np.abs(want) / 2
        )
    return X.signal(D, "GDX", np.where(on, want, 0), 5, "GLD", f.b[:, 0])


def data_day(D, z=2.0, when="data", pool="GDX"):
    """GLD moved beyond ``z`` from 08:29 to 09:25 on days with an 08:30 release (its usual size: the same window on the last 60
    sessions), or from 14:00 to 14:10 on FOMC days: at 09:35 or 14:10 the gap between slope x GLD and what GDX
    (``stocks``: each miner) has done since the close, or since 14:00, is closed. ``when``: ``data``, ``fomc``, or ``other`` days
    (08:29 to 09:25, control)."""
    f = X.fit(D, "GDX", ("GLD", "SPY"), w=120)
    g = D.etf["GLD"]
    if when == "fomc":
        t, t0 = 280, 270
        v = ratio(D.ret(270, 280), D.vol(270, 280))[:, g]
        on = fomc(D) == 270
    else:
        t, t0 = 5, None
        v = X.zpast(ratio(last_ext(D, 0, 65)[:, g], last_ext(D, 0, 54)[:, g]) - 1)
        on = release_day(D, HEADLINE) == (when == "data")
    with np.errstate(invalid="ignore"):
        on = on & (np.abs(v) >= z)
    r = D.ret(t0, t)
    if pool == "GDX":
        gap = f.b[:, 0] * r[:, g] + f.b[:, 1] * r[:, D.etf["SPY"]] - r[:, D.etf["GDX"]]
        return X.signal(D, "GDX", np.where(on, gap, 0), t, "GLD", f.b[:, 0])
    b = X.daily_beta(D, partial(_col, c=g))
    gap = np.where(miners(D), b * r[:, [g]] - D.resid(r, "SPY"), np.nan)
    n = np.isfinite(gap).sum(axis=1, keepdims=True)
    rank = np.argsort(np.argsort(-np.abs(np.nan_to_num(gap)), axis=1), axis=1)
    d, j = np.nonzero(on[:, None] & np.isfinite(gap) & (rank < np.ceil(n / 3)))
    return D.frame(d, j, t, np.sign(gap[d, j]), hedge=X.tag(d.size, "GDX"))


VARIANTS = [
    Variant("LL93", "main: GLD jumps, GDX follows, 30 minutes", shock, hold(30)),
    Variant("LL93", "15 minutes", shock, hold(15)),
    Variant("LL93", "to the close", shock, Spec()),
    Variant("LL93", "60-minute spread faded, close", spread, Spec()),
    Variant(
        "LL93", "GDX jumps, GLD follows (the reverse)", partial(shock, y="GLD", x="GDX"), hold(30)
    ),
    Variant("LL93", "GDX jumps, miners follow, 30 minutes", stocks, hold(30)),
    Variant("LL93", "overnight gold move, GDX behind at 09:35, close", overnight, Spec()),
    Variant("EV145", "main: 08:30 release days, GDX from 09:35 to the close", data_day, Spec()),
    Variant("EV145", "60 minutes", data_day, hold(60)),
    Variant("EV145", "days without a release (control)", partial(data_day, when="other"), Spec()),
    Variant(
        "EV145",
        "FOMC statements, 14:10 to the close",
        partial(data_day, when="fomc", z=1.0),
        Spec(),
        "z1: with z2 almost no events",
    ),
    Variant("EV145", "release days, miners, close", partial(data_day, pool="stocks"), Spec()),
]
