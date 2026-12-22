"""F208: the figures and the estimate of the same headline, before the open."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _head as H


def small_gap(D, mix=False, least=2, top=2000, lo=0, cap=1.5, turn=False):
    """At least ``least`` of EPS, sales and outlook beat (miss) the estimate and none does not; the gap to
    expect goes the same way but is under ``cap`` normal nights (about half of a usual reaction): with it.
    ``mix``: two of the figures disagree (control), side of the gap. ``turn``: the other way."""
    d, j = H.reporters(D)
    s, clash = H.agree(H.signs(D, d, j, -5), least)
    z = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        side = np.where(clash, np.sign(z), 0) if mix else s
        k = E.member(D, d, j, top, lo) & (side != 0) & (z * side > 0) & (np.abs(z) < cap)
    return D.frame(d[k], j[k], -5, side[k] * (-1 if turn else 1), z=z[k])


def with_gap(D, how="agree", z=1.5, least=0.05, top=1000):
    """EV55 with the estimate of that minute: at 10:00, reporters of the morning whose gap over ``z`` normal
    nights agrees (``clash``: disagrees) with an EPS surprise over ``least``, and has held since."""
    d, j = H.reporters(D)
    v = H.upto(D, d, j, -5, "eps")
    t = H.first(D, "eps")[1][d, j]
    g = D.resid(D.opening("r_on", 30))
    q = (g / D.pre["sig_on"])[d, j]
    g = g[d, j]
    r, u, _ = E.move(D, d, j, 0, 30)
    with np.errstate(invalid="ignore"):
        k = (t >= E.PRE) & (np.abs(q) >= z) & (np.abs(v) >= least) & E.member(D, d, j, top)
        k &= np.sign(v) * np.sign(g) == (1 if how == "agree" else -1)
        k &= u * np.sign(g) >= -0.25
    return D.frame(d[k], j[k], 30, np.sign(g[k]), z=q[k])


def untraded(D, most=0.001, least=None, top=2000, lo=500):
    """Agreeing figures of names that hardly traded since the close: extended-hours dollars under ``most`` of
    a normal day's (``least``: over it, control): with the figures in the auction."""
    d, j = H.reporters(D)
    s, _ = H.agree(H.signs(D, d, j, -5))
    k = (s != 0) & E.member(D, d, j, top, lo) & (d > 0)
    d, j, s = d[k], j[k], s[k]
    px, vol = D.m.data["ext_close"], D.m.data["ext_volume"]
    usd = np.nansum(np.asarray(px[d - 1, j, 66:114], np.float64) * np.asarray(vol[d - 1, j, 66:114]), axis=1)
    usd += np.nansum(np.asarray(px[d, j, :65], np.float64) * np.asarray(vol[d, j, :65]), axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        q = usd / D.pre["adv"][d, j]
        k = q >= least if least is not None else q <= most
    return D.frame(d[k], j[k], -5, s[k], ext=q[k])


NEXT, DAY = Spec(entry="moo", exit="close", days=1), Spec(entry="moo")
VARIANTS = [
    Variant("NE9", "main: figures agree, small gap their way, next close", sector(small_gap), NEXT),
    Variant("NE9", "to the close", sector(small_gap), DAY),
    Variant("NE9", "all three given and agree", sector(partial(small_gap, least=3)), NEXT),
    Variant("NE9", "ranks 1001-2000", sector(partial(small_gap, lo=1000)), NEXT),
    Variant("NE9", "same gap, figures disagree (control)", sector(partial(small_gap, mix=True)), NEXT),
    Variant("NE9", "reversed: against the figures the gap ignores, next close", sector(partial(small_gap, turn=True)), NEXT, "the reverse of the thesis: side from 2012-2017, seen with the whole table"),
    Variant("NE9", "reversed, to the close", sector(partial(small_gap, turn=True)), DAY, "the reverse of the thesis: side from 2012-2017, seen with the whole table"),
    Variant("EV55", "headline estimate: gap agrees with EPS, held to 10:00, next close", sector(with_gap), Spec(exit="close", days=1)),
    Variant("EV55", "headline estimate: gap against EPS, held to 10:00, next close", sector(partial(with_gap, how="clash")), Spec(exit="close", days=1)),
    Variant("NE11", "main: agreeing figures nobody traded, ranks 501-2000, open to close", sector(untraded), DAY),
    Variant("NE11", "3 sessions", sector(untraded), Spec(entry="moo", exit="close", days=2)),
    Variant("NE11", "no trade at all", sector(partial(untraded, most=0.0)), DAY),
    Variant("NE11", "over 1% of a day traded (control)", sector(partial(untraded, least=0.01)), DAY),
]  # fmt: skip
