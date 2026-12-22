"""F22: whether to follow or fade an intraday move, decided by the regime the day before."""

import numpy as np
import polars as pl

from veyra.research.intraday.r3_data import _roll

from . import MAD, Spec, Variant, extremes, hold, partial, ratio, sector
from ._macro import HEADLINE, TEN, day_vwap, only, release_day, vix_rank
from .f23_trend import band
from .f34_shock import shocks

IDX = ("SPY", "QQQ", "IWM")


def gamma(D):
    """(D,) -1: dealers likely short gamma (high VIX, SPY 3% under its high), +1: long gamma."""
    i, v = D.etf["SPY"], vix_rank(D)
    far = D.pre["pc"][:, i] / D.trailing("close", 20, "max")[:, i] - 1
    return np.where((v > 0.5) & (far < -0.03), -1, np.where((v < 0.5) & (far > -0.01), 1, 0))


def moves(D, regime, side, w=30, z=0.75, t0=90, t1=360, names=IDX, days=None, down=False):
    """Every half hour: the last ``w``-minute return beyond ``z`` normal ones, on the sessions
    ``regime``, followed (``side`` 1) or faded."""
    on = regime(D)
    if days is not None:
        on = on & days(D)
    out = []
    for t in range(t0, t1 + 1, 30):
        s = ratio(D.ret(t - w, t), D.vol(t - w, t))
        with np.errstate(invalid="ignore"):
            ok = (np.abs(s) > z) & only(D, names) & on[:, None] & (not down or s < 0)
        d, j = np.nonzero(ok)
        out.append(D.frame(d, j, t, side * np.sign(s[d, j]), z=s[d, j]))
    return pl.concat(out)


def short_g(D):
    return gamma(D) < 0


def long_g(D):
    return gamma(D) > 0


def anyday(D):
    return np.ones(D.D, bool)


def stress(D, over=0.8):
    return vix_rank(D) > over


def calm(D):
    return vix_rank(D) <= 0.8


def expiry(D):
    return D.cal["fri"].to_numpy()


def monthly(D):
    return D.cal["opex"].to_numpy()


def no_expiry(D):
    return ~D.cal["fri"].to_numpy()


def switch(D, w=5, least=0.1, z=1.0):
    """The sign of the past ``w`` sessions' autocorrelation of 30-minute returns decides."""
    c = D.etfs(*IDX)
    p = D.px[:, 5::6][:, :, c].astype(np.float64)
    r = p[:, 1:] / p[:, :-1] - 1
    xy, xx = np.nansum(r[:, 1:] * r[:, :-1], axis=1), np.nansum(r[:, :-1] ** 2, axis=1)
    rho = ratio(_roll(xy, w, w), _roll(xx, w, w))
    out = []
    for t in range(60, 331, 30):
        s = ratio(D.ret(t - 30, t), D.vol(t - 30, t))[:, c]
        x = np.where((np.abs(s) > z) & (np.abs(rho) > least), np.sign(s) * np.sign(rho), 0)
        d, i = np.nonzero(x)
        out.append(D.frame(d, c[i], t, x[d, i]))
    return pl.concat(out)


def score(D):
    """(D, N) how many of five signs of a trend day an ETF shows at 10:00."""
    hi, lo = (np.asarray(x, np.float64) for x in (D.b.high, D.b.low))
    with np.errstate(all="ignore"):
        rng = ratio(np.nanmax(hi, axis=1) - np.nanmin(lo, axis=1), D.pre["pc"])
        h, q = np.nanmax(hi[:, :6], axis=1), np.nanmin(lo[:, :6], axis=1)
        place = (D.price(30) - q) / (h - q)
        prev = np.vstack([np.full((1, D.N), np.nan), rng[:-1]])
        n = (np.abs(D.opening("r_on", 30)) > 0.75 * D.pre["sigma"]).astype(int)
        n = n + (prev < 0.7 * _roll(rng, 14, 7)) + (D.rvol(0, 30) > 1.3)
        n = n + ((place > 0.8) | (place < 0.2)) + release_day(D, HEADLINE + TEN)[:, None]
    return n


def trend_day(D, lo=3, hi=9):
    x = band(D, k=0.5)
    p = score(D)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()], np.int64)
    k = p[d, j]
    return x.filter(pl.Series((k >= lo) & (k <= hi)))


def range_day(D, lo=0, hi=1, z=1.5):
    p, out = score(D), []
    for t in range(60, 331, 30):
        s = ratio(D.price(t) / day_vwap(D, t) - 1, D.vol(0, t))
        d, j = np.nonzero((np.abs(s) > z * MAD) & only(D, IDX) & (p >= lo) & (p <= hi))
        out.append(D.frame(d, j, t, -np.sign(s[d, j])))
    return pl.concat(out)


def ratio_group(D, w=20):
    """(D, N) +1: names whose residual moves trended over the past sessions (top fifth of the
    30- to 5-minute variance ratio), -1: names that reverted."""
    key = f"_vr_{w}"
    if key not in D.__dict__:
        c = D.back("close", w)[:, 6:72]
        b = np.nan_to_num(D.pre["beta"], nan=1.0).astype(np.float32)
        b = np.concatenate([np.repeat(b[:1], w, axis=0), b])[:, None]
        spy = D.etf["SPY"]

        def var(k):
            r = c[:, k::k] / c[:, :-k:k][:, : c[:, k::k].shape[1]] - 1
            r = r - b * r[:, :, [spy]]
            return np.nansum(r * r, axis=1) / k

        v = ratio(_roll(var(6), w, w // 2), _roll(var(1), w, w // 2))[w:]
        D.__dict__[key] = extremes(np.where(D.top(1000), v, np.nan), 0.2)
    return D.__dict__[key]


def typed(D, group, side):
    x = shocks(D, 30, 2.5).filter(
        (pl.col("rank_") < 1000) & (pl.col("n_day") == 0) & (pl.col("z").abs() > 2.5)
    )
    x = x.unique(["d", "j"], keep="first", maintain_order=True)
    d, j, t, z = (x[c].to_numpy() for c in ("d", "j", "t", "z"))
    ok = ratio_group(D)[d, j] == group
    return D.frame(d[ok], j[ok], t[ok], side * np.sign(z[ok]))


own, H = Spec(hedge=None), hold(30, hedge=None)
S11 = partial(moves, regime=stress, side=-1, z=2.0, t0=60, t1=300)
F79 = partial(moves, regime=long_g, side=-1, t0=150, t1=330)
VARIANTS = [
    Variant("FL5", "main: short gamma, followed", partial(moves, regime=short_g, side=1, w=60), H),
    Variant("FL5", "short gamma, 15:00 and 15:30", partial(moves, regime=short_g, side=1, w=60, t0=330), H),
    Variant("FL5", "short gamma, to the close", partial(moves, regime=short_g, side=1, w=60), own),
    Variant("FL5", "long gamma, faded", partial(moves, regime=long_g, side=-1, w=60), H),
    Variant("FL5", "every day, followed (control)", partial(moves, regime=anyday, side=1, w=60), H),
    Variant("FL79", "main: Fridays, long gamma, faded", partial(F79, days=expiry), H),
    Variant("FL79", "monthly expiries", partial(F79, days=monthly), H),
    Variant("FL79", "other days (control)", partial(F79, days=no_expiry), H),
    Variant("TS23", "main: 5 sessions", switch, H),
    Variant("TS23", "20 sessions", partial(switch, w=20), H),
    Variant("TS24", "main: 3 signs or more, trend", trend_day, own),
    Variant("TS24", "1 sign or none, trend (control)", partial(trend_day, lo=0, hi=1), own),
    Variant("TS24", "1 sign or none, fade", range_day, hold(60, hedge=None)),
    Variant("TS24", "3 signs or more, fade (control)", partial(range_day, lo=3, hi=9), hold(60, hedge=None)),
    Variant("TS66", "main: reverting names faded", sector(partial(typed, group=-1, side=-1)), hold(60)),
    Variant("TS66", "trending names faded (control)", sector(partial(typed, group=1, side=-1)), hold(60)),
    Variant("TS66", "trending names followed, close", sector(partial(typed, group=1, side=1)), Spec()),
    Variant("TS11", "main: VIX in its top fifth, faded", partial(S11, names=(*IDX, "HYG")), H),
    Variant("TS11", "60 minutes", partial(S11, names=(*IDX, "HYG")), hold(60, hedge=None)),
    Variant("TS11", "falls only", partial(S11, names=(*IDX, "HYG"), down=True), H),
    Variant("TS11", "calm markets (control)", partial(S11, names=(*IDX, "HYG"), regime=calm), H),
]  # fmt: skip
