"""F206b (round 4: PF41's puzzle): why do high yielders fall on their pay date?

F186 found 16 bp from the opening to the closing auction on pay dates of yields over 1%, nothing on
ordinary days. Three readings: reinvested dividends lift the opening auction (then the night before
gains and the fall comes early and with heavy auctions); the dates sit on bad days for high yielders
(then other high yielders fall on the same days); holders who waited for the cash leave (then the fall
goes on after the day). The variants were written to separate them."""

import numpy as np

from . import Spec, Variant, partial, ratio, sector
from . import _calx as X
from . import _events as E
from . import _r4dated as R4
from .f77_retail_theme import retail_share
from .f177_pay_date import _paid
from .f186_dividend_control import _marks


def paid(D, lo=0.01, hi=9.9, after=0, side=-1, t=-5, top=2000, extra=None):
    """Names paid this session (first session on or after the pay date), or ``after`` sessions ago
    (negative: to come), yield in [lo, hi)."""
    p = _paid().filter(~_paid()["special"])
    y = R4.mark(D, p["security_id"], R4.nth(p["pay_date"]) + after, p["y"].to_numpy())
    with np.errstate(invalid="ignore"):
        x = (y >= lo) & (y < hi) & D.top(top)
    if extra is not None:
        x &= extra(D)
    return X.place(D, np.where(x, side, 0), t)


def others(D, lo=0.01, least=8):
    """High yielders that are not paid, on sessions when at least ``least`` others are."""
    y, ago, pay = _marks(D)
    p = _paid().filter(~_paid()["special"], _paid()["y"] >= lo)
    n = (R4.mark(D, p["security_id"], R4.nth(p["pay_date"])) & D.top(2000)).sum(axis=1)
    x = (y >= lo) & (ago >= 2) & (ago <= 60) & ~pay & D.top(2000) & (n >= least)[:, None]
    return X.place(D, np.where(x, -1, 0), -5)


def busy(D, least=8, lo=0.01, many=True):
    p = _paid().filter(~_paid()["special"], _paid()["y"] >= lo)
    n = (R4.mark(D, p["security_id"], R4.nth(p["pay_date"])) & D.top(2000)).sum(axis=1)
    return np.repeat(((n >= least) == many)[:, None], D.N, axis=1)


def retail(D, high=True):
    r = retail_share(D)
    m = np.nanmedian(np.where(D.top(2000), r, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        return r > m if high else r <= m


def seen(D, up=True):
    g = E.gap_seen(D)[0]
    with np.errstate(invalid="ignore"):
        return g > 0 if up else g < 0


def crowd(D, k=1.5, over=True):
    """The opening auction, once printed, was ``k`` times its normal size."""
    with np.errstate(invalid="ignore"):
        v = ratio(D.opening("open_vol", 30), D.pre["open_vol20"])
        return v > k if over else v <= k


P, N = sector, R4.night
OC, NIGHT = Spec(entry="moo"), Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("PF41", "pay date by part: open to 10:00", P(paid), Spec(entry="moo", exit="minute", at=30)),
    Variant("PF41", "pay date by part: 10:00 to close", P(partial(paid, t=30)), Spec()),
    Variant("PF41", "night before the pay date, long", N(partial(paid, after=-1, side=1, t=None)), NIGHT),
    Variant("PF41", "session before the pay date", P(partial(paid, after=-1)), OC),
    Variant("PF41", "session after the pay date", P(partial(paid, after=1)), OC),
    Variant("PF41", "to the close 3 sessions later", P(paid), Spec(entry="moo", exit="close", days=3)),
    Variant("PF41", "high yielders not paid, on days when 8 others are (control)", P(others), OC),
    Variant("PF41", "days with 8 or more payers", P(partial(paid, extra=busy)), OC),
    Variant("PF41", "days with fewer than 8", P(partial(paid, extra=partial(busy, many=False))), OC),
    Variant("PF41", "retail share above the median", P(partial(paid, extra=retail)), OC),
    Variant("PF41", "retail share below the median", P(partial(paid, extra=partial(retail, high=False))), OC),
    Variant("PF41", "seen above the last close at 09:25", P(partial(paid, extra=seen)), OC),
    Variant("PF41", "seen below the last close at 09:25", P(partial(paid, extra=partial(seen, up=False))), OC),
    Variant("PF41", "opening auction over 1.5 times normal, from 10:00", P(partial(paid, t=30, extra=crowd)), Spec()),
    Variant("PF41", "opening auction under 1.5 times normal, from 10:00", P(partial(paid, t=30, extra=partial(crowd, over=False))), Spec()),
]  # fmt: skip
