"""F221 (round 4: PF43, CF41, CF43, LK58): index, asset-class and commodity trades in the ETFs on disk.

PF43 and CF43 take their signs from round 3's tables on 2012-2021 (TS14, FL78): 2018-2021 is no clean judge.
LK57 needs FXI, which isn't among the 32 funds, and is not tested; of LK58 only oil (USO) is, with users
chosen by industry code instead of the filings' text."""

import numpy as np

from . import Spec, Variant, partial, ratio, sector, sides
from . import _calx as X
from ._macro import TEN, last_ext, only, release_day

IDX = ("SPY", "QQQ", "IWM")
SECT = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")
NEW = (*SECT, "SMH", "XBI")


def premarket_fade(D, z=0.3, names=IDX, a=54, b=65, quiet=True, turned=False):
    """At 09:25: against the move between the pre-market buckets ``a`` (08:30) and ``b`` (09:25), beyond ``z``
    normal nights; no release at 08:30 or 10:00. ``turned``: only if the move from the last close to ``a`` had
    the other sign."""
    p = last_ext(D, 0, a)
    r = ratio(last_ext(D, 0, b), p) - 1
    x = (np.abs(ratio(r, D.pre["sig_on"])) > z) & only(D, names)
    if quiet:
        x &= ~(release_day(D) | release_day(D, TEN))[:, None]
    if turned:
        x &= np.sign(ratio(p, D.pre["pc"]) - 1) == -np.sign(r)
    return sides(D, np.where(x, -np.sign(r), 0), -5)


CLASSES = ("SPY", "IWM", "TLT", "LQD", "HYG", "GLD", "IYR")


def classes(D, left=0, side=1, names=CLASSES, n=2, mid=False):
    """At the close ``left`` sessions before the month's last (``mid``: of the tenth session): the ``n`` funds with the
    highest return of the month over daily volatility bought, the lowest sold (``side`` -1: reversed)."""
    days = X.into(D) == 10 if mid else X.left(D) == left
    now, j = D.ret(None, 370), np.array([D.etf[k] for k in names if k in D.etf])
    if (D.early & days).any():
        now = np.where(D.early[:, None], 0.0, now)
    out = np.zeros((D.D, D.N))
    for d in np.flatnonzero(days):
        r = (1 + X.period(D, d, "month")[j]) * (1 + now[d, j]) - 1
        v = r / D.pre["sigma"][d, j]
        ok = np.isfinite(v)
        if ok.sum() < 5:
            continue
        o = np.argsort(np.where(ok, v, 0))
        out[d, j[o[-n:]]], out[d, j[o[:n]]] = side, -side
    return X.place(D, out)


def expiry_pair(D, pair=True, quad=None, weeks=0, by_vix=False):
    """Monday to Thursday of the monthly expiry's week (``weeks`` later: control): SPY bought at the open, IWM
    sold for the same amount. ``by_vix``: weighted by the last close of the VIX over 20."""
    f, i = X.flagged("opex"), X.where(D) - 5 * weeks
    k = np.searchsorted(f, i)
    u = f[np.minimum(k, f.size - 1)] - i
    on = (u >= 1) & (u <= 4)
    if quad is not None:
        on &= np.isin(i + u, X.flagged("quad")) == quad
    x = np.zeros((D.D, D.N))
    x[on, D.etf["SPY"]] = 1
    if pair:
        x[on, D.etf["IWM"]] = -1
    w = np.repeat((D.vix / 20 if by_vix else np.ones(D.D))[:, None], D.N, axis=1)
    return X.place(D, x, -5, weight=w)


USERS = (4512, 4513, 4522, 2810, 2820, 2821, 2851, 2860, 2890, 4210, 4213, 4400, 4412, 4481, 2670, 3080, 3089, 3011)


def oil_users(D, z=2.5, side=1, beta=True, part=1 / 3, narrow=False):
    """At 15:40, after a move of USO over ``z`` daily deviations: airlines, truckers, shippers, chemicals, plastics,
    tyres that moved under ``part`` of what their beta to USO implies (250 days, market removed; ``beta``: negative
    betas only, else users whose beta isn't): short after a rise, long after a fall."""
    u, r = D.etf.get("USO"), D.ret(None, 370)
    out = np.zeros((D.D, D.N))
    m = r[:, u] / D.pre["sigma"][:, u]
    e = D.resid(r, "SPY")
    sic = USERS[:3] if narrow else USERS
    for d in np.flatnonzero((np.abs(m) > z) & ~D.early):
        h, o = X.daily(D, d, 250, "resid").astype(np.float64), X.daily(D, d, 250, "resid")[:, u].astype(np.float64)
        ok = np.isfinite(h) & np.isfinite(o)[:, None]
        b = ratio(np.where(ok, h * np.nan_to_num(o)[:, None], 0).sum(axis=0), np.where(ok, np.nan_to_num(o)[:, None] ** 2, 0).sum(axis=0))
        use = np.isin(D.pre["sic"][d], sic) & D.top(2000)[d] & (ok.sum(axis=0) > 125)
        want = b * e[d, u]
        with np.errstate(invalid="ignore"):
            if beta:
                k = use & (b < -0.02) & (e[d] / want < part)
                out[d] = np.where(k, side * np.sign(want), 0)
            else:
                k = use & (b >= -0.02)
                out[d] = np.where(k, -side * np.sign(e[d, u]), 0)
    return X.place(D, out)


M60 = Spec(entry="moo", exit="minute", at=60, hedge=None)
B2 = Spec(entry="moc", exit="close", days=2, hedge=None)
B4 = Spec(entry="moc", exit="close", days=4, hedge=None)
DAY = Spec(entry="moo", early=True, hedge=None)
P = sector
OPP = "sign from round 3's table"
VARIANTS = [
    Variant("PF43", "main: SPY, QQQ, IWM against 08:30-09:25, open to 10:30", premarket_fade, M60, OPP),
    Variant("PF43", "nine sector funds, SMH, XBI (new instruments)", partial(premarket_fade, names=NEW), M60, OPP),
    Variant("PF43", "beyond 1 normal night", partial(premarket_fade, z=1.0), M60, OPP),
    Variant("PF43", "against the earlier night as well", partial(premarket_fade, turned=True), M60, OPP),
    Variant("PF43", "every day", partial(premarket_fade, quiet=False), M60, OPP),
    Variant("PF43", "to the close", premarket_fade, Spec(entry="moo", hedge=None), OPP),
    Variant("PF43", "the 07:30-08:25 move (control)", partial(premarket_fade, a=42, b=53), M60),
    Variant("CF41", "main: winners of the month sold, losers bought, 4 sessions to its last close", partial(classes, left=4, side=-1), B4),
    Variant("CF41", "main: winners bought back at the last close, 2 sessions", classes, B2),
    Variant("CF41", "the same without SPY and TLT, 2 sessions", partial(classes, names=("IWM", "LQD", "HYG", "GLD", "IYR")), B2),
    Variant("CF41", "tenth session, winners bought, 2 sessions (control)", partial(classes, mid=True), B2),
    Variant("CF43", "main: expiry week, SPY over IWM, open to close", expiry_pair, DAY, OPP),
    Variant("CF43", "SPY alone", partial(expiry_pair, pair=False), DAY, OPP),
    Variant("CF43", "quarterly expiries", partial(expiry_pair, quad=True), DAY, OPP),
    Variant("CF43", "weighted by the VIX", partial(expiry_pair, by_vix=True), DAY, OPP),
    Variant("CF43", "the week after (control)", partial(expiry_pair, weeks=1), DAY),
    Variant("LK58", "main: oil moves 2.5 deviations, late users, close to close", P(oil_users), Spec(entry="moc", exit="close", days=1)),
    Variant("LK58", "3 sessions", P(oil_users), Spec(entry="moc", exit="close", days=3)),
    Variant("LK58", "airlines alone, 3 sessions", P(partial(oil_users, narrow=True)), Spec(entry="moc", exit="close", days=3)),
    Variant("LK58", "1.5 deviations, close to close", P(partial(oil_users, z=1.5)), Spec(entry="moc", exit="close", days=1)),
    Variant("LK58", "users without a measured beta (control)", P(partial(oil_users, beta=False)), Spec(entry="moc", exit="close", days=3)),
]  # fmt: skip
