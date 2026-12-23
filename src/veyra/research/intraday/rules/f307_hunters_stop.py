"""F307b (round 5, E-02): the dividend hunters stop buying.

**Story.** Private investors buy a stock for its coming dividend. Their net buying climbs for five sessions,
peaks on the eve and ends overnight: they don't sell on the ex-day, they stop. What their buying had
added to the price goes back in one session.

**Rule.** Ranks 1-2000, regular dividend over 1% of the last close with it, declared before that session;
net retail buying of the five sessions to the eve in the top third of the members. Short in the ex-day's
opening auction, covered in the closing auction. Hedge: the sector ETF.

**Known when.** The dividend from ``declaration_date`` (at least one full session before the ex-date), the
retail tape to the eve's close. **The dividend itself:** the short opens at the ex-day's opening price,
already without the dividend, and closes the same day, so it neither pays nor earns one.

**Forecast** (thesis): 15-20 bp, cost 4.8; 23.4 in 2012-2017 but 2 in 2017. **Bar:** above its cost, and
above the ex-days where private investors had bought least, at the same yield and size.

**Controls.** The least-bought third, weighted to the main rule's mix of yields and liquidity tiers; ordinary
days of the same payers; and the thesis's own test of the split by five-day return, the same double
sort on ordinary days (if risen beats fallen by 15 bp there too, the split is plain reversal).
"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from . import _events5 as V
from . import _r4dated as R4
from .f178_ex_dividend import _ex
from .f186_dividend_control import _marks

YIELD, RANK = (0.0075, 0.01, 0.015), (500, 1000)
# dollars traded by the main rule over those of the least bought, 2012-2017, per cell of yield (rows,
# from the edges above) and liquidity tier; from counts and auction sizes, no return went in
MIX = [[1.37, 1.04, 0.94], [2.08, 1.83, 1.46], [6.49, 3.49, 2.49], [6.0, 6.0, 5.5]]


def _cell(D, y):
    return np.digitize(np.nan_to_num(y), YIELD), np.digitize(D.pre["rank"], RANK)


def _pick(D, third, ok, fallen):
    c = V.bought(D, ok)
    with np.errstate(invalid="ignore"):
        k = c > 2 / 3 if third > 0 else c < 1 / 3
    if fallen is not None:
        d, j = np.nonzero(k)
        r = np.asarray(X.rel(D, d, j, 5))
        with np.errstate(invalid="ignore"):
            k[d, j] = np.isfinite(r) & ((r < 0) if fallen else (r >= 0))
    return k


def ex_day(D, lo=0.01, third=1, ok=True, fallen=None, mix=False):
    e = _ex().filter(~pl.col("special"), pl.col("k") <= pl.col("x") - 1)
    y = R4.mark(D, e["security_id"], e["x"].to_numpy(), e["y"].to_numpy())
    with np.errstate(invalid="ignore"):
        x = (y >= lo) & D.top(2000) & _pick(D, third, ok, fallen)
    if not mix:
        return X.place(D, np.where(x, -1, 0), -5)
    return X.place(D, np.where(x, -1, 0), -5, weight=np.asarray(MIX)[_cell(D, y)])


def ordinary(D, lo=0.01, third=1, ok=True, fallen=None):
    """The same payers 6 to 50 sessions after an ex-date, away from pay dates and results."""
    y, ago, pay = _marks(D)
    with np.errstate(invalid="ignore"):
        x = (y >= lo) & (ago >= 6) & (ago <= 50) & ~pay & D.top(2000)
    x &= ~E.mask(D, E.releases(D)) & _pick(D, third, ok, fallen)
    return X.place(D, np.where(x, -1, 0), -5)


def Q(name, fn=ex_day, **kw):
    return Variant("E-02", name, sector(partial(fn, **kw)), Spec(entry="moo"))


VARIANTS = [
    Q("main"),
    Q("without the retail check", ok=False),
    Q("control: least bought, same yields and sizes", third=-1, mix=True),
    Q("control: least bought, as they come", third=-1),
    Q("control: ordinary days, most bought", ordinary),
    Q("not down on five days", fallen=False),
    Q("down on five days", fallen=True),
    Q("control: ordinary days, most bought, not down", ordinary, fallen=False),
    Q("control: ordinary days, most bought, down", ordinary, fallen=True),
    Q("yield over 0.5%", lo=0.005),
    Q(
        "control: yield over 0.5%, least bought, same yields and sizes",
        lo=0.005,
        third=-1,
        mix=True,
    ),
]
DIFFS = [
    ("E-02 main", "E-02 control: least bought, same yields and sizes"),
    ("E-02 main", "E-02 control: ordinary days, most bought"),
    ("E-02 not down on five days", "E-02 down on five days"),
    (
        "E-02 control: ordinary days, most bought, not down",
        "E-02 control: ordinary days, most bought, down",
    ),
    ("E-02 yield over 0.5%", "E-02 control: yield over 0.5%, least bought, same yields and sizes"),
]
