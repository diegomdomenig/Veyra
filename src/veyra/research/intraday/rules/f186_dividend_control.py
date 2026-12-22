"""F186 (round 4, CF1 and PF41): do high yielders lose from open to close on dividend dates only,
or on every day? The control FL59 (pay date) and FL61 (ex-date) did not have. All day legs are
short, sold in the opening auction and covered in the closing auction."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from .f177_pay_date import _paid
from .f178_ex_dividend import _ex


def _marks(D):
    """(D, N) yield of the last regular dividend that went ex before the session or on it (NaN
    after 70 sessions), sessions since that ex-date, and whether the session is within one of a pay
    date. The yield is over the close before the ex-date; dividends declared before it only."""
    if "_div_marks" in D.__dict__:
        return D.__dict__["_div_marks"]
    pos, a, s = X.ids(D), int(X.where(D)[0]), X.sessions()
    y, ago = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), 999)
    e = _ex().filter(~_ex()["special"], _ex()["k"] < _ex()["x"],
                     _ex()["security_id"].is_in(list(pos))).sort("x")  # fmt: skip
    for i, x, v in zip(e["security_id"], e["x"].to_list(), e["y"].to_list(), strict=True):
        lo, hi = max(x - a, 0), min(x - a + 70, D.D)
        if lo < hi:
            y[lo:hi, pos[i]] = v
            ago[lo:hi, pos[i]] = np.arange(lo, hi) - (x - a)
    pay = np.zeros((D.D, D.N), bool)
    p = _paid().filter(_paid()["security_id"].is_in(list(pos)))
    n = np.searchsorted(s, p["pay_date"].to_numpy().astype(s.dtype)) - a
    for i, d in zip(p["security_id"], n.tolist(), strict=True):
        if -1 <= d <= D.D:
            pay[max(d - 1, 0) : d + 2, pos[i]] = True
    D.__dict__["_div_marks"] = y, ago, pay
    return y, ago, pay


def ordinary(D, lo=0.01, hi=9.9, since=(2, 55), side=-1, t=-5, top=2000):
    """Payers on sessions ``since`` their last ex-date, away from pay dates and results. The next
    ex-date is about 63 sessions after the last one."""
    y, ago, pay = _marks(D)
    ok = (y >= lo) & (y < hi) & (ago >= since[0]) & (ago <= since[1]) & ~pay & D.top(top)
    return X.place(D, np.where(ok & ~E.mask(D, E.releases(D)), side, 0), t)


def dated(D, on="ex", lo=0.01, hi=9.9, side=-1, top=2000):
    """The same names and yields on the ex-date, or on the session of the pay date."""
    y, ago, _ = _marks(D)
    if on == "ex":
        ok = ago == 0
    else:
        pos, ok = X.ids(D), np.zeros((D.D, D.N), bool)
        p = _paid().filter(~_paid()["special"], _paid()["security_id"].is_in(list(pos)))
        d = np.searchsorted(D.dates, p["pay_date"].to_numpy().astype(D.dates.dtype))
        j = np.array([pos[i] for i in p["security_id"]], np.int64)
        use = (d < D.D) & (p["pay_date"].to_numpy().astype(D.dates.dtype) >= D.dates[0])
        ok[d[use], j[use]] = True
        ok &= ago > 0
    return X.place(D, np.where(ok & (y >= lo) & (y < hi) & D.top(top), side, 0), -5)


OC = Spec(entry="moo")
P = sector
NIGHT = Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("CF1", "main: ordinary days, yield over 1%, short open to close", P(ordinary), OC),
    Variant("CF1", "ordinary days, yield 0.5-1%", P(partial(ordinary, lo=0.005, hi=0.01)), OC),
    Variant("CF1", "ordinary days, yield under 0.5%", P(partial(ordinary, lo=0.0, hi=0.005)), OC),
    Variant("CF1", "10 sessions after the ex-date, yield over 1%", P(partial(ordinary, since=(9, 11))), OC),
    Variant("CF1", "ordinary days, yield over 1%, ranks 1-500", P(partial(ordinary, top=500)), OC),
    Variant("CF1", "ordinary nights, yield over 1%, long close to open", P(partial(ordinary, side=1, t=None)), NIGHT),
    Variant("PF41", "ex-date, yield over 1%, short open to close", P(dated), OC),
    Variant("PF41", "pay date, yield over 1%, short open to close", P(partial(dated, on="pay")), OC),
    Variant("PF41", "ex-date, yield over 0.75%", P(partial(dated, lo=0.0075)), OC),
    Variant("PF41", "pay date, yield over 0.75%", P(partial(dated, on="pay", lo=0.0075)), OC),
]  # fmt: skip
