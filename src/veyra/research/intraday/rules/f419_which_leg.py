"""F419 (FA-06, LD-06, OF-05): when two look-alikes part without news, which leg comes back?

Events (all variants): LK64's. Pairs formed every 21 sessions from the 252 before: tested pairs of one industry and
closest text peers correlated over 0.6, ranks 1-1000. The gap since the previous close reaches 2 daily deviations of the
pair between 11:00 and 14:30 and stands 1.5 deviations from its mean the same way, no story or 8-K on either name.
**Text peers come from our own 10-K lists** (``tenk``, usable live), not from TNIC-3; the yardstick is priced with both.
Entry one minute after the deciding bucket, closing auction; one-leg trades take a name once a session, sector fund as hedge.

Story: an impatient order pushed one of the two; the other is the ruler. So the pushed leg should carry the return and
the ruler nothing, and holding the ruler costs a spread for no gain. "Pushed" can be read in three ways: the leg that is
loud today (relative volume, LK64's 13.4), the leg whose signed flow agrees with its departure (FA-06), the leg that was
swept (OF-05: intermarket sweeps along the departure at least 2% of volume above the name's habit and 2 points above
the partner's). LD-06 adds: in a stock that fund and neighbours explain well, nothing but a push is left.

Decisions of the editor: FA-06, LD-06 and OF-05 are one table (both critics). OF-05's threshold of 4% with a stop left
80-130 events a year by the critics' count, so 2%. LD-06's four cells are replaced by one split at the median. The
controls are the mirror trades. Flow and sweeps mean nothing under Rule 201: such legs are left out of the flow rules.

Forecasts (gross / cost): FA-06 12 / 5.5 in ranks 1-500, LD-06 14 / 7, OF-05 13 / 7.8. Kills on 2012-2017: FA-06 under 10 in
ranks 1-500 or not above the same leg with flow against it; LD-06 under 4 bp between the halves; OF-05 pushed not above
unpushed; for all three: no more left after cost than the plain loud leg.

**One repair, written after the first 15 variants had been seen on 2012-2017.** Loud beats quiet (11.8 against 6.1), but flow,
sweeps and explained share add nothing to it, and the quiet "ruler" earns 6.1 as well: a pair and its tape can't say who
was pushed. A second ruler can. ``odd``: a name that has parted the same way from at least two of its twins, at
the minute of the second parting, against exactly these twins (one bet, hedged by the partners, not a bet a pair).
Control: couples of which neither name has parted from anyone else by then. Forecast 14 against 10 at 5.5; kill: under 3 of difference.

**Fixed for 2018-2021, after 2012-2017 had been seen** (18 variants priced here). FA-06 as written, LD-06 and OF-05 failed their
controls (differences 1.3, -1.0 and 1.2, none with a t of 1): flow, sweeps and explained share don't name the leg, and waiting for
the sweeps to stop is worse than not waiting (5.7 against 9.0). What is left to be judged is the repair (14.5 at 5.4, t 3.3;
control 8.0; difference 6.5, t 1.7, but 3 to 4 once the best and worst sessions are cut): it must earn at least 10 bp gross at the same
close and at least 3 bp more than the couples parted from nobody else. Second: the yardstick with our own 10-K lists
(11.8 at 5.4) must earn at least 8, and the loud leg more than the quiet one.
"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _twins6 as T

C = T.C


def both(D, src="tenk", lists=T.BASE):
    return T.both_legs(D, T.quiet(T.couples(D, lists, src)))


def loud_legs(D, src="tenk"):
    """Both legs of every quiet couple, with ``loud``: the higher volume since the open over its normal."""
    e = T.legs(T.quiet(T.couples(D, T.BASE, src)))
    d, j, o, t = (e[k].to_numpy() for k in ("d", "j", "o", "t"))
    v, w = np.empty(e.height), np.empty(e.height)
    for q in np.unique(t):
        i, r = t == q, T.kept(D, ("rvol", int(q)), lambda q=q: D.rvol(0, int(q)))
        v[i], w[i] = r[d[i], j[i]], r[d[i], o[i]]
    first = e["y"].to_numpy() == j  # a tie goes to y
    return e, np.where(first, v >= w, v > w)


def locked(D, d, j, t):
    out = np.zeros(d.size, bool)
    for q in np.unique(t):
        i = t == q
        out[i] = T.kept(D, ("locked", int(q)), lambda q=q: D.locked(int(q)))[d[i], j[i]]
    return out


def volume(D, loud=True, flow=None, top=1000, half=None):
    """FA-06 and LD-06: the loud (or quiet) leg back to the other. ``flow``: ``with`` / ``against``, the sign of its net
    signed volume since the open (less its habit) and its departure. ``half``: 1 / 0, explained share over / under the
    median of the formation's pairs."""
    e, is_loud = loud_legs(D)
    d, j, t, a = (e[k].to_numpy() for k in ("d", "j", "t", "away"))
    ok = (is_loud == loud) & D.top(top)[d, j]
    if flow and e.height:
        f = T.flow(D, d, j, 0, t) * a
        with np.errstate(invalid="ignore"):
            ok &= (f > 0 if flow == "with" else f < 0) & ~locked(D, d, j, t)
    if half is not None and e.height:
        p = T.formed_pairs(D, T.BASE, "tenk")
        s, all_ = T.share_of(D, e), {}
        for q in np.unique(e["d0"].to_numpy()):
            m = p.filter(C("d0") == q)
            x = T.explained(D, int(q))[0][np.unique(np.r_[m["y"].to_numpy(), m["x"].to_numpy()])]
            all_[q] = np.nanmedian(x) if np.isfinite(x).any() else np.nan
        cut = np.array([all_[q] for q in e["d0"].to_numpy()])
        with np.errstate(invalid="ignore"):
            ok &= (s >= cut) if half else (s < cut)
    return T.one_leg(D, d[ok], j[ok], t[ok], -a[ok])


def swept(D, how="pushed", wait=0, least=0.02, still=None):
    """OF-05. ``pushed``: the swept leg; ``partner``: its innocent twin; ``unswept``: couples where neither leg was swept
    1% along its departure, the leg that moved further in its own daily deviations. ``wait``: enter that many
    minutes later, and only if the sweeps of these minutes along the departure are over (``still``) or under 2%."""
    e = T.legs(T.quiet(T.couples(D)))
    if not e.height:
        return T.X.none(D)
    d, j, o, t, a = (e[k].to_numpy() for k in ("d", "j", "o", "t", "away"))
    s, so = T.sweeps(D, d, j, 0, t) * a, T.sweeps(D, d, o, 0, t) * -a
    free = ~locked(D, d, j, t) & ~locked(D, d, o, t)
    with np.errstate(invalid="ignore"):
        if how == "unswept":
            m, mo = np.empty(d.size), np.empty(d.size)
            for q in np.unique(t):
                i, r = t == q, T.moves(D, int(q))
                u = r / D.pre["sigma"]
                m[i], mo[i] = u[d[i], j[i]] * a[i], -u[d[i], o[i]] * a[i]
            ok = free & (s < 0.01) & (so < 0.01) & (m > mo)
        else:
            ok = free & (s >= least) & (s - so >= 0.02)
        if wait:
            late = T.sweeps(D, d, j, t, t + wait) * a
            ok &= (late >= 0.02) if still else (late < 0.02)
            ok &= T.X.quiet(D, d, j, t + wait) & T.X.quiet(D, d, o, t + wait)
    if how == "partner":
        return T.one_leg(D, d[ok], o[ok], t[ok] + wait, a[ok])
    return T.one_leg(D, d[ok], j[ok], t[ok] + wait, -a[ok])


def odd(D, lone=False):
    """The name that has parted the same way from two twins against them; ``lone``: couples whose names have parted from
    nobody else so far, both legs."""
    e = T.legs(T.quiet(T.couples(D)))
    if not e.height:
        return T.X.none(D)
    if lone:
        e = e.sort("d", "t", "n", "j")
        # partings of each name up to the end of the minute of its own row
        k = e.group_by("d", "j", "t").agg(m=pl.len()).sort("d", "j", "t")
        k = k.with_columns(m=C("m").cum_sum().over("d", "j"))
        e = e.join(k, on=["d", "j", "t"], how="left", maintain_order="left")
        e = e.with_columns(most=C("m").max().over("n")).filter(
            (C("most") == 1) & (C("j") == C("y"))
        )
        return T.both_legs(D, e)
    e = e.with_columns(h=pl.when(C("j") == C("y")).then(C("beta")).otherwise(1 / C("beta")))
    e = e.sort("d", "j", "away", "t", "o").with_columns(
        t2=C("t").shift(-1).first().over("d", "j", "away")
    )
    e = e.filter((pl.len().over("d", "j", "away") >= 2) & (C("t") <= C("t2")))
    e = e.with_columns(h=C("h") / pl.len().over("d", "j", "away"))
    a = e.unique(["d", "j", "away"], keep="first", maintain_order=True)
    d, j, t, w = (np.concatenate([a[u].to_numpy(), e[v].to_numpy()]) for u, v in (
        ("d", "d"), ("j", "o"), ("t2", "t2"), ("away", "away")))  # fmt: skip
    w = w * np.r_[-np.ones(a.height), e["h"].to_numpy()]
    return T.X.net(D, d, j, t, w)


PAIR = Spec(delay=1, hedge=None)
LEG = Spec(delay=1)
VARIANTS = [
    Variant("LK64", "yardstick: both legs, TNIC lists", partial(both, src="tnic3"), PAIR),
    Variant("LK64", "yardstick: both legs, our 10-K lists", both, PAIR),
    Variant("LK64", "yardstick: the loud leg", volume, LEG),
    Variant("LK64", "control: the quiet leg", partial(volume, loud=False), LEG),
    Variant("FA-06", "main: loud leg, flow with its move, ranks 1-500", partial(volume, flow="with", top=500), LEG),
    Variant("FA-06", "control: loud leg, flow against its move, ranks 1-500", partial(volume, flow="against", top=500), LEG),
    Variant("FA-06", "loud leg, flow with its move, ranks 1-1000", partial(volume, flow="with"), LEG),
    Variant("FA-06", "main, three sessions", partial(volume, flow="with", top=500), Spec(delay=1, days=3)),
    Variant("LD-06", "main: loud leg, well explained", partial(volume, half=1), LEG),
    Variant("LD-06", "control: loud leg, poorly explained", partial(volume, half=0), LEG),
    Variant("OF-05", "main: the swept leg", swept, LEG),
    Variant("OF-05", "control: its innocent partner", partial(swept, how="partner"), LEG),
    Variant("OF-05", "control: no sweeps, the leg that moved further", partial(swept, how="unswept"), LEG),
    Variant("OF-05", "swept leg, 15 minutes later, sweeps over", partial(swept, wait=15, still=False), LEG),
    Variant("OF-05", "control: 15 minutes later, still swept", partial(swept, wait=15, still=True), LEG),
    Variant("FA-06", "repair: parted from two twins, against both", odd, PAIR),
    Variant("FA-06", "control of the repair: couples parted from nobody else", partial(odd, lone=True), PAIR),
    Variant("FA-06", "repair, three sessions", odd, Spec(delay=1, days=3, hedge=None)),
]  # fmt: skip
DIFFS = [
    ("LK64 yardstick: both legs, our 10-K lists", "LK64 yardstick: both legs, TNIC lists"),
    ("LK64 yardstick: the loud leg", "LK64 control: the quiet leg"),
    (
        "FA-06 main: loud leg, flow with its move, ranks 1-500",
        "FA-06 control: loud leg, flow against its move, ranks 1-500",
    ),
    ("LD-06 main: loud leg, well explained", "LD-06 control: loud leg, poorly explained"),
    ("OF-05 main: the swept leg", "OF-05 control: its innocent partner"),
    ("OF-05 main: the swept leg", "OF-05 control: no sweeps, the leg that moved further"),
    (
        "OF-05 swept leg, 15 minutes later, sweeps over",
        "OF-05 control: 15 minutes later, still swept",
    ),
    (
        "FA-06 repair: parted from two twins, against both",
        "FA-06 control of the repair: couples parted from nobody else",
    ),
]
