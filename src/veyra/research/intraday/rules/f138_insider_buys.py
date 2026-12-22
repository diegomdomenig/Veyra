"""F138: insider purchases, acted on when the form appears."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E


def buys(D, when="any", least=50e3, most=np.inf, who=None, cluster=False, fell=0.0, chased=None, top=2000,
         sig=False):  # fmt: skip
    """Long after a purchase by an officer or director: a minute after the filing in the session
    (``day``), in the next opening auction (``night``), or either (``any``, from 09:30).
    ``least`` / ``most``: dollars; ``cluster``: another insider bought in the 14 days before; ``fell``:
    the residual return of the last 10 sessions is under minus this; ``chased``: the gap to expect
    is over (True) or under (False) 3%; ``sig``: 15 minutes later, if the price has not fallen."""
    e = D.events("insider").filter(pl.col("value").is_between(least, most))
    if who:
        e = e.filter(pl.col("tag").is_in(list(who)))
    if cluster:
        e = e.filter(pl.col("flag"))
    if when != "any":
        e = e.filter((pl.col("t") <= -5) if when == "night" else (pl.col("t") >= 5))
    e = E.once(e.filter(pl.col("t") <= 360))
    d, j, t, v = E.cols(e, "d", "j", "t", "value")
    at = np.where(t <= -5, -5, np.maximum(t, 0))
    k = E.member(D, d, j, top)
    with np.errstate(invalid="ignore"):
        if fell:
            h = D.history(d, j, 10)
            k &= (np.isfinite(h).sum(axis=1) >= 8) & (np.nansum(h, axis=1) < -fell)
        if chased is not None:
            k &= (np.nan_to_num(E.gap_seen(D)[0][d, j]) > 0.03) == chased
        if sig:
            at = -(-(t + 15) // 5) * 5
            k &= E.move(D, d, j, (t - 1) // 5 * 5, at)[0] >= 0
    return D.frame(d[k], j[k], at[k], np.ones(k.sum()), dollars=v[k])


def to(n, **kw):
    return Spec(exit="close", days=n, **kw)


def P(**kw):
    return sector(partial(buys, **kw))


day, night = P(when="day"), P(when="night", chased=False)
BOSS = ("cxo", "officer")
VARIANTS = [
    Variant("EV110", "main: filed in the session, 3 sessions", day, to(3)),
    Variant("EV110", "60 minutes", day, hold(60)),
    Variant("EV110", "same close", day, Spec()),
    Variant("EV110", "10 sessions", day, to(10)),
    Variant("EV110", "over $250k, 3 sessions", P(when="day", least=250e3), to(3)),
    Variant("EV110", "over $1m, 3 sessions", P(when="day", least=1e6), to(3)),
    Variant("EV110", "officers over $250k, 10 sessions", P(when="day", least=250e3, who=BOSS), to(10)),
    Variant("EV110", "15 minutes later if not down, 3 sessions", P(when="day", sig=True), to(3)),
    Variant("EV111", "main: filed overnight, open, 3 sessions", night, to(3, entry="moo")),
    Variant("EV111", "open to close", night, Spec(entry="moo")),
    Variant("EV111", "10 sessions", night, to(10, entry="moo")),
    Variant("EV111", "over $250k, 3 sessions", P(when="night", chased=False, least=250e3), to(3, entry="moo")),
    Variant("EV111", "gap over 3%, 3 sessions", P(when="night", chased=True), to(3, entry="moo")),
    Variant("EV112", "main: second insider in 14 days, 5 sessions", P(cluster=True), to(5)),
    Variant("EV112", "3 sessions", P(cluster=True), to(3)),
    Variant("EV112", "20 sessions", P(cluster=True), to(20)),
    Variant("EV112", "officers, 5 sessions", P(cluster=True, who=BOSS), to(5)),
    Variant("EV112", "first insider (control), 5 sessions", P(), to(5), "all purchases, clusters included"),
    Variant("EV113", "main: after a 10% fall, 5 sessions", P(fell=0.10), to(5)),
    Variant("EV113", "after a 20% fall", P(fell=0.20), to(5)),
    Variant("EV113", "CEO or CFO after a 10% fall", P(fell=0.10, who=("cxo",)), to(5)),
    Variant("EV113", "after a 10% fall, 20 sessions", P(fell=0.10), to(20)),
]  # fmt: skip
