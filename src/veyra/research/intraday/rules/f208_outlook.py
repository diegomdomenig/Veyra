"""F208: the outlook against the quarter, a beat of a bar that was lowered, figures that do not compare, and
results in the middle of the day."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector, to_sector
from . import _events as E
from . import _head as H
from . import _more as M
from .f123_session_release import wave


def outlook(D, clash=True, cap=5.0, gap=0, fy=None, top=2000):
    """EPS against the estimate one way, the outlook the other: the outlook's side at 09:25 unless the price
    has gone ``cap`` normal nights that way (about 1.5 usual reactions). ``gap`` -1: only where it still
    stands on the side of the quarter. ``clash=False``: both agree (control)."""
    d, j = H.reporters(D)
    s = H.signs(D, d, j, -5)
    q, o = s[:, 0], s[:, 2]
    z = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top) & (q * o == (-1 if clash else 1)) & ~(z * o >= cap)
        if gap:
            k &= z * o * gap > 0
    if fy is not None:
        e = E.once(M.ev(D, "+n_geps", q=pl.col("flag") == fy))
        k &= E.mask(D, e.filter(pl.col("t") <= -5))[d, j]
    return D.frame(d[k], j[k], -5, o[k])


def bar(D, col="y", side=1, low=True, z=1.0, turn=False):
    """A beat (``side`` 1) of today's estimate that is below the one quoted with the last outlook (``y``) or
    the company's own range then (``value``), gap over ``z`` normal nights its way: against it.
    ``low=False``: beats both (control). ``turn``: with the gap."""
    e = E.once(M.ev(D, "+n_bar", q=pl.col("t") <= -5))
    d, j, x, old = E.cols(e, "d", "j", "x", col)
    g = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (x * side > 0.004) & (g * side >= z)
        k &= (old * side < -0.004) if low else (old * side > 0.004)
    return D.frame(d[k], j[k], -5, np.full(k.sum(), side if turn else -side))


def raw(D, how="nc", z=1.5, least=0.0, auction=False):
    """Results marked as not comparable, gap over ``z`` normal nights on the side of the raw difference: against
    it at 09:45 unless the first 15 minutes went further. ``how`` ``est``: comparable ones (control)."""
    v, t = H.first(D, "eps", (how,))
    d, j = np.nonzero(t <= -5)
    s = np.sign(v[d, j])
    if auction:
        g = E.gap_seen(D)[1][d, j]
        u = np.zeros(d.size)
    else:
        g = (D.resid(D.opening("r_on", 15)) / D.pre["sig_on"])[d, j]
        _, u, _ = E.move(D, d, j, 0, 15)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (s != 0) & (g * s >= z) & (np.abs(v[d, j]) >= least) & (u * s <= 0)
    return D.frame(d[k], j[k], -5 if auction else 15, -s[k])


def midday(D, want=1, close=False):
    """EV62's burst after results in the session, only where EPS and sales in the headline (those given, none
    against) point the same way (``want`` -1: the other way, control)."""
    x = wave(D)
    if not x.height:
        return to_sector(D, x)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    s, _ = H.agree(H.signs(D, d, j, x["t"].to_numpy())[:, :2], 1)
    x = x.filter(pl.Series(s * x["side"].to_numpy() == want))
    if close:
        x = x.filter(pl.col("t") <= 370).with_columns(t=pl.lit(370, pl.Int32))
    return to_sector(D, x)


def stretch(D, against=True, z=1.0, u=0.0, top=2000):
    """Results before 09:25 with a gap over ``z`` normal nights: with it, where the residual move of the ten
    sessions before (over ``u`` times its normal size) points the other way (else: the same way)."""
    e = E.releases(D)
    d, j = E.cols(e, "d", "j")
    g = E.gap_seen(D)[1][d, j]
    r = M.runup(D, d, j, 10) / (D.pre["sigma"][d, j] * np.sqrt(10))
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top) & (np.abs(g) >= z) & (np.abs(r) > u) & ((r * g < 0) == against)
    return D.frame(d[k], j[k], -5, np.sign(g[k]))


DAY, NEXT = Spec(entry="moo"), Spec(entry="moo", exit="close", days=1)
THREE = Spec(entry="moo", exit="close", days=2)
VARIANTS = [
    Variant("NE10", "main: outlook against the quarter, its side, open to close", sector(outlook), DAY),
    Variant("NE10", "next close", sector(outlook), NEXT),
    Variant("NE10", "price still on the side of the quarter", sector(partial(outlook, gap=-1)), DAY),
    Variant("NE10", "outlook and quarter agree (control)", sector(partial(outlook, clash=False)), DAY),
    Variant("NE12", "main: beat of a lowered bar, gap up, short, open to close", sector(bar), DAY),
    Variant("NE12", "below the company's own range", sector(partial(bar, col="value")), DAY),
    Variant("NE12", "mirror: miss of a raised bar, gap down, bought", sector(partial(bar, side=-1)), DAY),
    Variant("NE12", "beat of both bars, same gap (control)", sector(partial(bar, low=False)), DAY),
    Variant("NE12", "reversed: beat of a lowered bar, gap up, bought, open to close", sector(partial(bar, turn=True)), DAY, "the reverse of the thesis: side from 2012-2017, seen with the whole table"),
    Variant("NE12", "reversed, to the next close", sector(partial(bar, turn=True)), NEXT, "the reverse of the thesis: side from 2012-2017, seen with the whole table"),
    Variant("NE13", "main: not comparable, against the gap 09:45-11:30", sector(raw), Spec(exit="minute", at=120)),
    Variant("NE13", "in the auction", sector(partial(raw, auction=True)), Spec(entry="moo", exit="minute", at=120)),
    Variant("NE13", "comparable, same gap (control)", sector(partial(raw, how="est")), Spec(exit="minute", at=120)),
    Variant("NE66", "main: burst in the session with the headline figures, next close", midday, Spec(exit="close", days=1), minutes=True),
    Variant("NE66", "3 sessions", midday, Spec(exit="close", days=2), minutes=True),
    Variant("NE66", "entered in the closing auction", partial(midday, close=True), Spec(entry="moc", exit="close", days=1), minutes=True),
    Variant("NE66", "burst against the figures (control)", partial(midday, want=-1), Spec(exit="close", days=1), minutes=True),
    Variant("PF59", "main: gap after results against the last ten sessions, third close", sector(stretch), THREE),
    Variant("PF59", "same close", sector(stretch), DAY),
    Variant("PF59", "stretch over 2 normal sizes", sector(partial(stretch, u=2.0)), THREE),
    Variant("PF59", "ranks 1-500", sector(partial(stretch, top=500)), THREE),
    Variant("PF59", "gap in the direction of the stretch (control)", sector(partial(stretch, against=False)), THREE),
]  # fmt: skip
