"""F16: stocks that earn their returns overnight keep doing so, and give them back by day."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio, sector_rel, sides

T = 370


def past(D, w=21, spread=False, top=1000, sign=1, t=T):
    """Deciles, within sector, of the past ``w`` sessions' overnight returns (``spread``: less the
    day returns)."""
    s = D.trailing("r_on", w, "sum")
    if spread:
        s = 2 * s - D.trailing("ret", w, "sum")
    return sides(D, sign * extremes(sector_rel(D, np.where(D.top(top), s, np.nan), D.top(top))), t)


def habit(D, w=60, z=2.0, top=2000, t=T):
    """Night less day return over ``w`` sessions, beyond ``z`` standard errors."""
    on, tot = D.trailing("r_on", w), D.trailing("ret", w)
    se = np.sqrt((D.pre["sig_on"] ** 2 + D.pre["sig_id"] ** 2) / w)
    s = ratio(2 * on - tot, se)
    return sides(D, np.where(D.top(top) & (np.abs(s) > z), np.sign(s), 0), t, z=s)


def etf_habit(D, w=60, z=1.0):
    on, tot = D.trailing("r_on", w), D.trailing("ret", w)
    s = ratio(2 * on - tot, np.sqrt((D.pre["sig_on"] ** 2 + D.pre["sig_id"] ** 2) / w))
    x = np.zeros_like(s)
    c = D.etfs()
    x[:, c] = np.where(np.abs(s[:, c]) > z, np.sign(s[:, c]), 0)
    return sides(D, x, T)


O = Spec(entry="moc", exit="open", days=1)  # noqa: E741
VARIANTS = [
    Variant("FL23", "main: 21 sessions, close to open", past, O),
    Variant("FL23", "5 sessions", partial(past, w=5), O),
    Variant("FL23", "63 sessions", partial(past, w=63), O),
    Variant("FL23", "night less day, 21 sessions", partial(past, spread=True), O),
    Variant("FL23", "close to 10:00", past, Spec(entry="moc", exit="minute", at=30, days=1)),
    Variant("FL23", "the day leg: open to close, reversed", partial(past, sign=-1, t=-5), Spec(entry="moo")),
    Variant("TS92", "main: 60 sessions, 2 s.e.", habit, O),
    Variant("TS92", "20 sessions", partial(habit, w=20), O),
    Variant("TS92", "120 sessions", partial(habit, w=120), O),
    Variant("TS92", "ranks 1-1000", partial(habit, top=1000), O),
    Variant("TS92", "ETFs, 1 s.e.", etf_habit, Spec(entry="moc", exit="open", days=1, hedge=None)),
]  # fmt: skip
