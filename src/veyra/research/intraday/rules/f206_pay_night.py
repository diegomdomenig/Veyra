"""F206e (round 4, after F206b): dividends are reinvested in the opening auction of the pay date.

F206b's test of that reading found 15.7 bp from the last close before the pay date to its opening auction
(t 7, 10 of 10 years), given back within the first half hour. These variants, written after it, ask what
the reading implies: more with the yield, more with retail holders, nothing a month earlier or in names
that aren't paid. The yields' cut-off is F186's; nothing else was chosen."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _r4dated as R4
from .f177_pay_date import _paid
from .f186_dividend_control import _marks
from .f206_pay_date import paid, retail

EVE = {"after": -1, "side": 1, "t": None}
eve = partial(paid, **EVE)


def yielded(D, after=-1, side=1, t=None, cap=0.05):
    """Every payer with the yield (cut at ``cap``) as weight."""
    p = _paid().filter(~pl.col("special"))
    y = R4.mark(D, p["security_id"], R4.nth(p["pay_date"]) + after, p["y"].to_numpy())
    y = np.where(D.top(2000), y, np.nan)
    return X.place(D, np.where(y > 0, side, 0), t, weight=np.clip(np.nan_to_num(y), 0, cap) * 100)


def special(D, after=-1, side=1, t=None):
    p = _paid().filter(pl.col("special"), pl.col("y") >= 0.01)
    x = R4.mark(D, p["security_id"], R4.nth(p["pay_date"]) + after) & D.top(2000)
    return X.place(D, np.where(x, side, 0), t)


def not_paid(D, least=8):
    """The night before days with ``least`` payers or more, high yielders that aren't among them."""
    y, ago, _ = _marks(D)
    p = _paid().filter(~pl.col("special"))
    eve = R4.mark(D, p["security_id"], R4.nth(p["pay_date"]) - 1)
    q = p.filter(pl.col("y") >= 0.01)
    n = (R4.mark(D, q["security_id"], R4.nth(q["pay_date"]) - 1) & D.top(2000)).sum(axis=1)
    x = (y >= 0.01) & (ago >= 2) & (ago <= 60) & ~eve & D.top(2000) & (n >= least)[:, None]
    return X.place(D, np.where(x, 1, 0))


def ordinary(D):
    """High yielders 5 to 8 sessions after their pay date, or the last ex-date (control)."""
    y, ago, pay = _marks(D)
    p = _paid().filter(~pl.col("special"))
    s = R4.nth(p["pay_date"])
    x = np.zeros((D.D, D.N), bool)
    for k in (5, 6, 7):
        x |= R4.mark(D, p["security_id"], s + k)
    return X.place(D, np.where(x & (y >= 0.01) & ~pay & (ago > 0) & D.top(2000), 1, 0))


N, P = R4.night, sector
NIGHT, OC = Spec(entry="moc", exit="open", days=1), Spec(entry="moo")
VARIANTS = [
    Variant("PF41", "pay night, weighted by yield", N(yielded), NIGHT),
    Variant("PF41", "pay day short, weighted by yield, open to close", P(partial(yielded, after=0, side=-1, t=-5)), OC),
    Variant("PF41", "pay night, yield 0.5-1%", N(partial(eve, lo=0.005, hi=0.01)), NIGHT),
    Variant("PF41", "pay night, yield under 0.5%", N(partial(eve, lo=0.0, hi=0.005)), NIGHT),
    Variant("PF41", "pay night, over 1%, retail share above the median", N(partial(eve, extra=retail)), NIGHT),
    Variant("PF41", "pay night, over 1%, retail share below the median", N(partial(eve, extra=partial(retail, high=False))), NIGHT),
    Variant("PF41", "pay night, over 1%, ranks 1-500", N(partial(eve, top=500)), NIGHT),
    Variant("PF41", "pay day short, over 1%, ranks 1-500", P(partial(paid, top=500)), OC),
    Variant("PF41", "pay night, special dividends over 1%", N(special), NIGHT),
    Variant("PF41", "pay day short, special dividends over 1%", P(partial(special, after=0, side=-1, t=-5)), OC),
    Variant("PF41", "nights 5 to 7 sessions after the pay date (control)", N(ordinary), NIGHT),
    Variant("PF41", "pay nights of others, high yielders not paid (control)", N(not_paid), NIGHT),
    Variant("PF41", "night after the pay date's open: its close to the next open", N(partial(paid, after=0, side=1, t=None)), NIGHT),
]  # fmt: skip
