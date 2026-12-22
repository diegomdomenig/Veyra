"""F43: short sellers buy back before the close and before the weekend, and sell again on Monday.

Crowding: short interest from January 2018, before that the short share of off-exchange volume."""

import numpy as np

from . import Spec, Variant, demean, extremes, partial, sector, sides
from . import _levels as L


def bounce(D, t=345, z=1.0, hit=None, down=0.06):
    """At 15:15: a stock down 2.5 daily volatilities and 6%, still falling in the last hour, with short
    volume over the last 5 sessions ``z`` above its norm (None: any): bought. ``hit``: 10% down at some
    point already (Rule 201), or not."""
    r = D.ret(None, t)
    with np.errstate(invalid="ignore"):
        x = D.top(2000) & (r < -2.5 * D.pre["sigma"]) & (r < -down) & (D.ret(t - 60, t) <= 0)
        if z is not None:
            x &= L.short_volume(D, 5)[1] > z
        if hit is not None:
            low = np.fmin.reduce(D.b.low[:, : t // 5], axis=1)
            x &= (low <= 0.9 * D.pre["ref"]) == hit
    return sides(D, x.astype(float), t)


def into_close(D, t=360, day="down", side=1, enter=None, crowd=True):
    """At 15:30: the tenth most crowded shorts of ranks 1-1000 (before 2018 by 5 sessions of short
    volume) that are down a daily volatility since the open (``up``: up one, ``any``)."""
    c = L.crowded(D, top=1000, w=5)
    x = (c if crowd else D.top(1000) & ~c) & ~D.early[:, None]
    z = D.ret(0, t) / D.pre["sigma"]
    with np.errstate(invalid="ignore"):
        x &= {"down": z < -1, "up": z > 1, "any": np.isfinite(z)}[day]
    return sides(D, side * x.astype(float), enter or t)


def _groups(D):
    """(D, N) +1 for the fifth of ranks 1-1000 most shorted for its sector, -1 for the least."""
    return extremes(demean(np.where(D.top(1000), L.crowding(D, 1000), np.nan), D.sector), 0.2)


def weekend(D, t=270, day="fri"):
    """Before a weekend at 14:00: long the most shorted fifth, short the least, within sectors."""
    f = D.cal["fri"].to_numpy()
    on = f if day == "fri" else ~f
    return sides(D, _groups(D) * on[:, None] * ~D.early[:, None], t)


def monday(D, day="mon"):
    """The first session of a week: the opposite book, from the opening auction."""
    wk = np.array([d.astype(object).isocalendar()[1] for d in D.dates])
    first = np.concatenate([[True], wk[1:] != wk[:-1]])
    first[0] = D.dates[0].astype(object).weekday() == 0
    on = first if day == "mon" else ~first
    return sides(D, -_groups(D) * on[:, None], -5)


B = Spec(hedge=None)
NO = Spec(exit="open", days=1)
NIGHT = Spec(entry="moc", exit="open", days=1)
NOON = Spec(entry="moo", exit="minute", at=150, hedge=None)
VARIANTS = [
    Variant("FL19", "main: down 6%, much shorted, 15:15 to close", sector(bounce), Spec()),
    Variant("FL19", "10% down already (Rule 201)", sector(partial(bounce, hit=True)), Spec()),
    Variant("FL19", "never 10% down", sector(partial(bounce, hit=False)), Spec()),
    Variant("FL19", "any short volume (control)", sector(partial(bounce, z=None)), Spec()),
    Variant("FL19", "15:00", sector(partial(bounce, t=330)), Spec()),
    Variant("FL19", "15:30", sector(partial(bounce, t=360)), Spec()),
    Variant("FL19", "next open", sector(bounce), NO),
    Variant("TS87", "main: crowded and down, 15:30 to close", into_close, Spec()),
    Variant("TS87", "crowded, any day", partial(into_close, day="any"), Spec()),
    Variant("TS87", "crowded and up", partial(into_close, day="up"), Spec()),
    Variant("TS87", "15:00", partial(into_close, t=330), Spec()),
    Variant("TS87", "down, not crowded (control)", partial(into_close, crowd=False), Spec()),
    Variant("TS87", "crowded and down, sold close to open", partial(into_close, side=-1, enter=370), NIGHT),
    Variant("TS87", "down, not crowded, sold close to open (control)",
            partial(into_close, side=-1, enter=370, crowd=False), NIGHT),
    Variant("TS87", "crowded, any day, sold close to open", partial(into_close, day="any", side=-1, enter=370), NIGHT),
    Variant("FL35", "main: Friday 14:00 to close", weekend, B),
    Variant("FL35", "main: Monday open to 12:00", monday, NOON),
    Variant("FL35", "Friday from 15:00", partial(weekend, t=330), B),
    Variant("FL35", "other days 14:00 to close (control)", partial(weekend, day="other"), B),
    Variant("FL35", "other days open to 12:00 (control)", partial(monday, day="other"), NOON),
]  # fmt: skip
