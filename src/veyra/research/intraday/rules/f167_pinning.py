"""F167: on option expiry Fridays stocks are pulled to the nearest strike, and let go after it. No
option data: the strike is the nearest multiple of $5 (or $10). Weekly options expire on the other
Fridays, so the clean control is Wednesday."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, partial, ratio
from . import _calx as X
from . import _events as E


def session(D, which):
    c = D.cal
    if which == "wed":
        return (D.dates.astype("datetime64[D]").astype(np.int64) + 3) % 7 == 2
    return (c["opex"] if which == "opex" else c["fri"] & ~c["opex"]).to_numpy()


def pull(D, t=210, lo=0.003, hi=0.015, grid=5.0, days="opex", target=True, crossed=0, calm=False,
         left=False, sized=True, news=True, low=25.0):  # fmt: skip
    """The 300 most traded names, ``lo`` to ``hi`` away from the strike at ``t``: towards it, out when it
    is touched (``target``) or at the close. ``crossed``: it crossed the strike this often before;
    ``calm``: SPY within a volatility; ``left``: further away than an hour ago; ``news``: none of its
    own that day."""
    p = D.price(t)
    k = np.round(p / grid) * grid
    with np.errstate(invalid="ignore"):
        g = ratio(p - k, p)
        ok = D.top(300) & (p >= low) & (p <= 500) & (np.abs(g) > lo) & (np.abs(g) < hi)
        ok &= session(D, days)[:, None]
        if calm:
            i = D.etf["SPY"]
            ok &= (np.abs(D.ret(None, t)[:, i]) < D.pre["sigma"][:, i])[:, None]
        if left:
            ok &= np.abs(g) > np.abs(ratio(D.price(t - 60) - k, p))
    d, j = np.nonzero(ok)
    keep = np.ones(d.size, bool)
    if news:
        keep &= ~E.own_news(D, d, j, t)
    if crossed:
        s = np.sign(D.px[d, : t // 5, j].astype(np.float64) - k[d, j][:, None])
        keep &= (s[:, 1:] * s[:, :-1] < 0).sum(axis=1) >= crossed
    d, j = d[keep], j[keep]
    extra = {"target": k[d, j]} if target else {}
    if sized:
        extra["weight"] = 0.02 / np.clip(np.nan_to_num(D.pre["sigma"][d, j], nan=0.02), 0.005, 0.2)
    return D.frame(d, j, t, -np.sign(g[d, j]), gap=g[d, j], **extra)


def release(D, days="opex", by="trend", pinned=True):
    """At the closing auction: names within 0.5% of the strike since 13:00 on a range under 0.6 of its
    normal one (``pinned`` False: names that were not), in the direction of the sector-relative return
    of the 10 sessions before expiry week, if over a volatility (``by="flow"``: of the day's signed
    volume)."""
    hi, lo = (np.asarray(x, np.float64) for x in (D.b.high, D.b.low))
    with np.errstate(invalid="ignore", divide="ignore"):
        ref = D.pre["pc"]
        full = (np.nanmax(hi, axis=1) - np.nanmin(lo, axis=1)) / ref
        usual = _roll(np.where(np.isfinite(full), full, np.nan), 20, 10)
        rng = (np.nanmax(hi[:, :74], axis=1) - np.nanmin(lo[:, :74], axis=1)) / ref
        p = D.price(210)
        k = np.round(p / 5) * 5
        near = (np.nanmax(hi[:, 42:74], axis=1) <= k * 1.005) & (
            np.nanmin(lo[:, 42:74], axis=1) >= k * 0.995
        )
        tied = near & (rng < 0.6 * usual)
    ok = D.top(300) & (p >= 25) & (p <= 500) & np.isfinite(usual) & (tied == pinned)
    ok &= session(D, days)[:, None]
    ok[:15] = False  # the 10 sessions before expiry week
    d, j = np.nonzero(ok)
    if by == "flow":
        s = D.ofi_z(0, 360)[1][d, j]
        keep = np.abs(s) > 1
    else:
        s = X.rel(D, d - 4, j, 10) / (D.pre["sigma"][d, j] * np.sqrt(10))
        keep = np.abs(s) > 1
    d, j, s = d[keep], j[keep], s[keep]
    return D.frame(d, j, X.cut(D)[d], np.sign(s))


ts = partial(pull, t=240, hi=0.01, sized=False, news=False, target=False)
C2 = Spec(entry="moc", exit="close", days=2, early=True)
W = "weekly options expire then"
VARIANTS = [
    Variant("FL76", "main: monthly expiry, 13:00", pull, Spec()),
    Variant("FL76", "held to the close", partial(pull, target=False), Spec()),
    Variant("FL76", "other Fridays", partial(pull, days="other"), Spec(), W),
    Variant("FL76", "Wednesdays (control)", partial(pull, days="wed"), Spec()),
    Variant("FL76", "11:00", partial(pull, t=90), Spec()),
    Variant("FL76", "14:30", partial(pull, t=300), Spec()),
    Variant("FL76", "$10 strikes", partial(pull, grid=10.0), Spec()),
    Variant("FL76", "strike crossed twice already", partial(pull, crossed=2), Spec()),
    Variant("FL76", "calm markets", partial(pull, calm=True), Spec()),
    Variant("TS63", "main: monthly expiry, 14:00 to close", ts, Spec()),
    Variant("TS63", "out at the strike", partial(ts, target=True), Spec()),
    Variant("TS63", "15:00", partial(ts, t=330), Spec()),
    Variant("TS63", "$10 strikes, price over $100", partial(ts, grid=10.0, low=100.0), Spec()),
    Variant("TS63", "moved away since 13:00", partial(ts, left=True), Spec()),
    Variant("TS63", "other Fridays", partial(ts, days="other"), Spec(), W),
    Variant("TS63", "Wednesdays (control)", partial(ts, days="wed"), Spec()),
    Variant("FL77", "main: earlier trend resumes, 2 sessions", release, C2),
    Variant("FL77", "direction from the day's signed volume", partial(release, by="flow"), C2),
    Variant("FL77", "1 session", release, Spec(entry="moc", exit="close", days=1, early=True)),
    Variant("FL77", "5 sessions", release, Spec(entry="moc", exit="close", days=5, early=True)),
    Variant("FL77", "names that were not pinned (control)", partial(release, pinned=False), C2),
    Variant("FL77", "other Fridays", partial(release, days="other"), C2, W),
]  # fmt: skip
