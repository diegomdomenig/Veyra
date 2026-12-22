"""F218d (round 4, PF4): until November 2019 Nasdaq took closing orders for five minutes (ten from October
2018 to March 2019) after NYSE had published its imbalances. An industry's NYSE names jump; its Nasdaq names
are offered the other side in their own auction. No trades later: ``calendar`` puts both at 15:50."""

import numpy as np

from veyra.research.intraday import calendar as CAL
from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, demean, partial
from . import _r4dated as R4


def _grid(D):
    """(D,) NYSE's and Nasdaq's publication minutes after 09:30."""
    return tuple(CAL.regime_minute(e, D.dates) - 570 for e in (CAL.NYSE, CAL.NASDAQ))


def _px(D, d, m):
    """(N,) last price in the 5 minutes that end with minute ``m`` - 1."""
    x = np.asarray(D.m.px[d, :, m - 5 : m], np.float64)
    out = np.full(D.N, np.nan)
    for k in range(5):
        out = np.where(np.isfinite(x[:, k]), x[:, k], out)
    return out


def moves(D, before=False, market=False):
    """(D, N) mean residual move of an industry's NYSE names (five or more) from NYSE's publication to
    two minutes before Nasdaq's cut-off, laid on every name of the industry (``market``: of all NYSE names); its
    distance from zero in deviations of 60 sessions; and the last prices. ``before``: the same number of minutes
    before the publication."""
    key = f"_nq_{before}_{market}"
    if key in D.__dict__:
        return D.__dict__[key]
    ny, nq = _grid(D)
    r, last = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), np.nan)
    for d in np.flatnonzero((nq > ny) & ~D.early):
        a, b = int(ny[d]), int(nq[d]) - 2
        last[d] = _px(D, d, b)
        r[d] = _px(D, d, a) / _px(D, d, a - (b - a)) - 1 if before else last[d] / _px(D, d, a) - 1
    r = np.clip(D.resid(r, "SPY") if not market else r, -0.05, 0.05)
    nyse = D.top(2000) & (np.abs(D.pre["cutoff"] - 570 - ny[:, None]) < 0.5)
    g = np.where(D.pre["sic2"] >= 0, D.pre["sic2"], -1).astype(int) if not market else np.zeros((D.D, D.N), int)
    y = np.where(nyse, r, np.nan)
    mean = y - demean(y, g, 5)  # the group's mean, on its NYSE members
    out = np.full((D.D, D.N), np.nan)
    for d in range(D.D):
        k = np.isfinite(mean[d])
        if k.any():
            v = np.full(g.max() + 1, np.nan)
            v[g[d, k]] = mean[d, k]
            out[d] = np.where(g[d] >= 0, v[np.maximum(g[d], 0)], np.nan)
    z = out / np.sqrt(_roll(out * out, 60, 20))
    D.__dict__[key] = out, z, last
    return D.__dict__[key]


def provide(D, z=2.5, away=0.5, before=False, market=False, order="limit", side=-1, top=2000):
    """Nasdaq names of an industry whose NYSE names moved over ``z`` deviations: against that move, by a limit
    in the closing auction ``away`` normal late moves (15:50 to the close) beyond the last price."""
    _, s, last = moves(D, before, market)
    ny, nq = _grid(D)
    q = np.abs(D.pre["cutoff"] - 570 - nq[:, None]) < 0.5
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(s) > z) & q & D.top(top) & np.isfinite(last), side * np.sign(s), 0)
    d, j = np.nonzero(x)
    sd = x[d, j]
    if order != "limit":
        return D.frame(d, j, nq[d] - 2, sd)
    u = D.vol(380, 390)[d, j]
    ok = np.isfinite(u)
    d, j, sd, u = d[ok], j[ok], sd[ok], u[ok]
    return D.frame(d, j, nq[d] - 2, sd, limit=last[d, j] * (1 - sd * away * u))


LO, LC = Spec(entry="loc", exit="open", days=1), Spec(entry="loc", exit="close", days=1)
M = Spec(entry="moc", exit="open", days=1)


def V(name, fn, spec):
    return Variant("PF4", name, fn, spec, minutes=True)


N = R4.night
VARIANTS = [
    V("main: against the industry's NYSE jump, limit half a unit away, next open", provide, LO),
    V("limit at the last price", partial(provide, away=0.0), LO),
    V("market on close", N(partial(provide, order="market")), M),
    V("1.5 deviations", partial(provide, z=1.5), LO),
    V("whole market's NYSE jump", partial(provide, market=True), LO),
    V("next close", provide, LC),
    V("move of the minutes before NYSE's publication (control)", partial(provide, before=True), LO),
    V("the same, market on close (control)", N(partial(provide, before=True, order="market")), M),
]  # fmt: skip
