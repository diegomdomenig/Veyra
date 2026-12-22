"""F137: an insider purchase or a new 13D is public at the filing, but most people learn of it from a story
hours or days later, and the price moves again."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial
from . import _events as E
from . import _more as M


def kick(D, side=1, wait=2, back=3, min_age=0, max_age=10**6, match=True, go=1, top=2000):
    """Two minutes (rounded up to 5) after a story about an insider's trade or a holder's stake, where a filing of
    that sign on the name became public in the ``back`` sessions before (or this one): its way. ``min_age`` /
    ``max_age``: minutes between them within the same session, longer over a night. ``match`` False: no
    such filing."""
    e = M.ev(D, "+stake", q=(pl.col("side") == side) & pl.col("t").is_between(1, 330))
    e = E.once(E.session(e, wait, lo=1))
    d, j, t, at = E.cols(e, "d", "j", "t", "t1")
    f = M.ev(D, *(("+buy", "13D") if side > 0 else ("+sale",)))
    fd, fj, ft = E.cols(f, "d", "j", "t")
    # time of the last such filing before the story, sessions counted as a day each
    key = np.sort(fj.astype(np.int64) * 10**7 + fd * 1440 + ft + 5000)
    now = j.astype(np.int64) * 10**7 + d * 1440 + t + 5000
    i = np.searchsorted(key, now, side="right") - 1
    age = (
        np.where(i >= 0, now - key[np.maximum(i, 0)], 10**9)
        if key.size
        else np.full(now.size, 10**9)
    )
    has = age <= back * 1440
    k = E.member(D, d, j, top) & (has == match)
    if match:
        k &= (age >= min_age) & (age < max_age)
    age = np.where(has, age, -1).astype(float)
    return D.frame(d[k], j[k], at[k], np.full(k.sum(), go * side), age=age[k])


VARIANTS = [
    Variant("EV51", "main: purchase or 13D behind the story, close", kick, Spec()),
    Variant("EV51", "30 minutes", kick, hold(30)),
    Variant("EV51", "next close", kick, M.NEXT),
    Variant("EV51", "story within 2 hours of the filing", partial(kick, max_age=120), Spec()),
    Variant("EV51", "story the next day or later", partial(kick, min_age=390), Spec()),
    Variant("EV51", "no filing found (control)", partial(kick, match=False), Spec()),
    Variant("EV51", "large sales, short", partial(kick, side=-1), Spec()),
    Variant("EV51", "faded after 30 minutes", partial(kick, wait=30, go=-1), Spec()),
]  # fmt: skip
