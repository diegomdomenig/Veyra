"""F410 (round 6; RG-02 and FA-08, base PF23): fades on the days when SPY moved, and on which side.

**Story.** When the index has travelled, those who carry inventories in single stocks have used up their risk
limits on the market, so the same stretch pays more (RG-02). If that is why, it must pay on the side on
which they are already full: on a falling day they are long everywhere, charge for the next seller and
welcome buyers, so falls overshoot and rises don't (FA-08).

**Rule.** 13:00. *Moved*: SPY's move from 10:00 to 13:00 beyond 1.5 of its units (PF6's state in ``f200_reversal_state``;
the thesis FA-08 copied it wrongly as "since the open"). PF23's tails on those days, out at the next opening
auction with SPY at beta for the net. *Jumped*: a 5-minute return of SPY beyond 3 units between 12:30 and
13:00; *calm*: none. *Crowded side*: names whose residual has the sign of SPY's move, faded; *other side*: the rest.

**Editor's choice.** RG-02's main number (11.7 to the next open) was seen when the thesis was written, so 2012-2017
can't confirm it: it is here to be re-priced in this family's form, and only 2018-2021 can kill it. As the truth critic
asks, main is the state without the jump filter; the jump split is a row beside it. FA-08 is judged to the
close, where the noise is smaller.

**Controls.** For RG-02: the jumped days, and all other days of the base (from the trades of f409). For FA-08: the other side
on the same days, and *matched names*: same day, same side as the crowded trades, but not stretched (|score| under
half a deviation), weighted to the crowded trades' distribution over the day's fifths of beta. They hold the
market's own bounce and a beta measured too low.

**Forecast.** RG-02 8.5 to the next open at 4.5, some 1,200 trades a year on 30 days; calm less jumped +4 to the close. FA-08
crowded 11 / other 4 to the next open, 600 a year at 5.8. **Dead:** RG-02 if it leads the base by under 3 bp or if
the lead is made by one year; FA-08 if crowded less other is under 4 to the close, or the matched names make half as much.

**Result 2012-2017** (8 variants, and the base's other days as a ninth). RG-02 11.7 (t 6.6) at 4.7, other days 5.6 (t 9.7), lead 6.1 (t 3.4); 6 of 6
years, SPY up 12.1 and down 11.3; calm 12.7, jumped 8.9 (difference t 0.9). FA-08 crowded 9.6 at 6.4, other side 4.6 (difference 5.0,
t 2.1), matched names 1.6; but to the next open the sides differ by 2.1 only, and in 2016 and 2017 the other side was ahead.

**Bar for 2018-2021, set after 2012-2017 had been seen.** RG-02 main to the next open: at least 7.5 gross, at least 2.5 more than on the
other days ("control: SPY had not moved") and positive in 3 of 4 years, else it is dead. FA-08 to the close: at least 7 gross, at least 3
more than the other side, and the matched names under half of it, else the side doesn't matter and only RG-02 is kept."""

import numpy as np

from . import Variant, ratio
from . import _fades6 as F
from . import _r4night as N
from . import _r4score as S


def moved(D, t=F.T, z=1.5):
    """(D,) the sign of SPY's move from 10:00 to ``t`` on the days when it is beyond ``z`` units, else 0."""
    m = ratio(D.ret(30, t), D.vol(30, t))[:, D.etf["SPY"]]
    with np.errstate(invalid="ignore"):
        return np.where(np.abs(m) > z, np.sign(m), 0)


def jumped(D, t=F.T, back=30, z=3.0):
    """(D,) a 5-minute return of SPY beyond ``z`` units in the last ``back`` minutes."""
    out = np.zeros(D.D, bool)
    for e in range(t - back + 5, t + 1, 5):
        m = ratio(D.ret(e - 5, e), D.vol(e - 5, e))[:, D.etf["SPY"]]
        out |= np.abs(np.nan_to_num(m)) >= z
    return out


def cut(D, which="all"):
    x, m = F.base(D), moved(D)[:, None]
    k = m == 0 if which == "still" else m != 0
    if which in ("calm", "jump"):
        k = k & (jumped(D)[:, None] == (which == "jump"))
    elif which == "crowded":  # the trade goes against SPY's move
        k = x * m < 0
    elif which == "other":
        k = x * m > 0
    return F.put(D, np.where(k, x, 0))


def matched(D):
    """The names that are not stretched on the side of the crowded trades, weighted to their betas."""
    x, m = F.base(D), moved(D)[:, None]
    s, b = S.score(D, F.T), N.beta_day(D)
    ok = S.cheap(D) & ~N.news(D, F.T) & ~D.early[:, None] & np.isfinite(s)
    s = np.where(ok, s, np.nan)
    with np.errstate(invalid="ignore"):
        still = ok & (np.abs(ratio(s, np.nanstd(s, axis=1, keepdims=True))) < 0.5) & (m != 0)
    w = np.zeros(x.shape)
    for d in np.flatnonzero((m[:, 0] != 0) & ok.any(axis=1)):
        q = np.searchsorted(np.nanquantile(b[d, ok[d]], [0.2, 0.4, 0.6, 0.8]), b[d])
        for g in range(5):
            a, c = np.flatnonzero((x[d] * m[d] < 0) & (q == g)), np.flatnonzero(still[d] & (q == g))
            if a.size and c.size:
                w[d, c] = a.size / c.size
    return F.put(D, np.where(w > 0, -m, 0), weight=w)


VARIANTS = [
    Variant("RG-02", "main: SPY moved, next open", F.night(cut, which="all"), F.NIGHT),
    Variant("RG-02", "moved and calm, next open", F.night(cut, which="calm"), F.NIGHT),
    Variant("RG-02", "control: moved and jumped, next open", F.night(cut, which="jump"), F.NIGHT),
    Variant("RG-02", "control: SPY had not moved, next open", F.night(cut, which="still"), F.NIGHT),
    Variant("FA-08", "main: crowded side, to the close", F.night(cut, which="crowded"), F.DAY),
    Variant("FA-08", "control: other side, to the close", F.night(cut, which="other"), F.DAY),
    Variant("FA-08", "crowded side, next open", F.night(cut, which="crowded"), F.NIGHT),
    Variant("FA-08", "control: other side, next open", F.night(cut, which="other"), F.NIGHT),
    Variant("FA-08", "control: matched names not stretched, to the close", matched, F.DAY),
]  # fmt: skip
DIFFS = [
    ("RG-02 main: SPY moved, next open", "RG-02 control: SPY had not moved, next open"),
    ("RG-02 moved and calm, next open", "RG-02 control: moved and jumped, next open"),
    ("FA-08 main: crowded side, to the close", "FA-08 control: other side, to the close"),
    ("FA-08 crowded side, next open", "FA-08 control: other side, next open"),
    ("FA-08 main: crowded side, to the close", "FA-08 control: matched names not stretched, to the close"),
]  # fmt: skip
