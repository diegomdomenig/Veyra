"""F413 (round 6; the family "fades" together, base PF23): fade where several reasons to pay for patience meet.

**What came before** (2012-2017, f409-f412). Who made the move doesn't matter: net flow with the move 3.6, against it 3.2.
Whether he has stopped doesn't matter either (AF-01, OF-04). Within PF23's own trades three things did grow the gain, and
they are causes of three kinds: *the day* (SPY has moved, so the makers' limits are used: RG-02), *the name* (more daily
volatility, so the same stretch is more bp: BG-07) and *the crowd* (volume over twice normal, a real order against ordinary hands).

**Rule.** 13:00, PF23's 5% tails, one point for each of
- day: SPY's move from 10:00 to 13:00 beyond 1.5 of its units (``f410_moved_days.moved``);
- name: daily ``sigma`` in the upper two fifths of the day's cheap list;
- crowd: dollar volume since the open over 2 times normal.
Main: at least two points, against the score, out at the next opening auction, SPY at beta for the net. Beside it the same to the
closing auction, and the whole book with the points as weights (0 to 3): what the family would trade.
**Control.** No point at all: must earn less than the base (6.4 to the next open).

**Honest.** All three cuts were *seen* on 2012-2017 before this rule was written: "day" in PF6 (11.7), "name" and "crowd" as cuts of
f409's trades (sigma fifths 2.9 / 4.9 / 6.3 / 8.8 / 8.4 to the next open; volume over 2: 9.6). The thresholds are round numbers and
were not varied. 2012-2017 therefore shows only whether they add up; 2018-2021 is the test.
**Forecast** on 2012-2017: main 12 at 5.5, some 1,200 trades a year; no point 3.5. **Dead** if main doesn't lead the base by 4 bp, if
the points don't rise in order, or if one reason alone does as well as two.

**Result 2012-2017** (6 variants). Main 14.7 (t 5.0) at 6.3, 5,093 trades, 6 of 6 years, 12.0 without the six best days; one reason 7.0 at 5.5; none 4.3
at 4.2; to the close 10.4 at 7.1 against 2.0. The whole book by weights 9.4 (t 8.1) at 5.6. By cell: day and name together 17.1 (t 5.0); name and
crowd on ordinary days 14.0 (t 2.5); day and crowd without the name 6.3 (t 1.3). So the crowd is the weakest of the three. Main leads all
names of the moved days (RG-02, 11.7) by 3.0 only (t 1.4), and shares two thirds of its trades with it: the two don't add up.

**Bar for 2018-2021, set after 2012-2017 had been seen.** Main to the next open: at least 10 gross, at least 5 more than no reason, the points
in order (none under one under two or three), positive in 3 of 4 years. Under any of these it is dead. The weighted book must earn its cost plus 1."""

import numpy as np

from . import Variant
from . import _fades6 as F
from . import _r4score as S
from .f410_moved_days import moved


def points(D):
    """(D, N) how many of the three reasons hold, and each of them."""
    v = np.where(S.cheap(D) & (D.pre["sigma"] > 0), D.pre["sigma"], np.nan)
    n = np.isfinite(v).sum(axis=1, keepdims=True)
    r = np.argsort(np.argsort(np.where(np.isfinite(v), v, np.inf), axis=1, kind="stable"), axis=1)
    name = np.isfinite(v) & (r >= 0.6 * n)
    day = np.broadcast_to((moved(D) != 0)[:, None], v.shape)
    with np.errstate(invalid="ignore"):
        crowd = D.rvol(0, F.T) > 2
    return day.astype(np.int8), name.astype(np.int8), crowd.astype(np.int8)


def cut(D, least=0, most=3, by_points=False):
    x, (a, b, c) = F.base(D), points(D)
    p = a + b + c
    x = np.where((p >= least) & (p <= most), x, 0)
    w = {"weight": p.astype(np.float64)} if by_points else {}
    return F.put(D, x, day=a, wild=b, heavy=c, **w)


VARIANTS = [
    Variant("FADES", "main: two or three reasons, next open", F.night(cut, least=2), F.NIGHT),
    Variant("FADES", "control: no reason, next open", F.night(cut, most=0), F.NIGHT),
    Variant("FADES", "exactly one reason, next open", F.night(cut, least=1, most=1), F.NIGHT),
    Variant("FADES", "two or three reasons, to the close", F.day(cut, least=2), F.DAY),
    Variant("FADES", "control: no reason, to the close", F.day(cut, most=0), F.DAY),
    Variant("FADES", "all, weighted by the number of reasons, next open", F.night(cut, least=1, by_points=True), F.NIGHT),
]  # fmt: skip
DIFFS = [
    ("FADES main: two or three reasons, next open", "FADES control: no reason, next open"),
    ("FADES main: two or three reasons, next open", "FADES exactly one reason, next open"),
    ("FADES two or three reasons, to the close", "FADES control: no reason, to the close"),
]  # fmt: skip
