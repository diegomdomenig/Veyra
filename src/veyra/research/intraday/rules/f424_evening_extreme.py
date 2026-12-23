"""F424 (round 6; TR-01, EV60 turned round): the evening's extreme, joined in the opening auction, left at ten.

**Story.** News in the evening moves the stock over two daily volatilities within ten minutes. Most holders
read it at breakfast and send market orders; what comes after 09:28 misses the auction and buys in the first
half hour at any price. Market makers refill at every step. The late ones pay.

**Why two populations.** EV60 faded this move after *results* and lost; the sign was turned after a table of
2012-2021. For results, 2018-2021 is therefore no clean judge. The same trade after evening news *without
results* (outlooks, contracts, drug and court decisions) was never looked at: that is the test (TR-01), the
results trade is only repeated (EV60).

**Rule (main).** Ranks 1-2000. First evening item (16:00-19:59) of a name without results since the close
before yesterday, without a deal, an offering or an 8-K under 2.02. Move from the official close to the last
price 10-15 minutes after it over 2 daily volatilities; the last pre-market price at 09:25 still shows over half
of it. Market-on-open with it, out at 10:00, against SPY.

**Controls.** (a) The same trades bought at the 09:31-09:33 average: must keep two thirds, or the profit is the
opening price. (b) Moves of 1 to 2 volatilities: must earn clearly less.

**Forecast** 25 gross at a cost of 9-10, about 60-100 trades a year. **Dead** if the main rule is under 15 or not above
control (b); if (a) keeps under half, the profit can't be told from the auction's own error.

**After 2012-2017 of these seven variants had been seen.** The clean test fails: -5.0 (t -0.3) on 417 trades, no better
than smaller moves; "late readers" is not the reason. The results trade repeats (47.3, t 6.7, also when bought at
09:31, and nothing for smaller moves), so whatever pays belongs to *results*. One repair (TR-01r): results that EV60 never
read, those released the same morning, 06:00-08:55. Move from the previous close to the last price 10-15 minutes
after the release over 2 volatilities, over half of it left at 09:25, market-on-open with it, out at 10:00. *Controls:*
moves of 1 to 2 volatilities; the same trades bought at 09:31. *Forecast* 25 at 10. *Dead* if under 15 or not above the control.

**Bar for 2018-2021, set after 2012-2017 had been seen (ten variants priced).** TR-01 and TR-01r are dead: -5.0 (t -0.3, error 17)
and 12.0 (t 1.7) at 8.5, the latter all from two years. No trade is proposed from them; 2018-2021 is read for them only
as a record. EV60 turned round is alive (47.3 at 10.0, six years of six, 45.3 when bought at 09:31), but these years helped to choose
its sign: they can only refute it. It falls if results at 2 volatilities earn under 25 gross or under t 2.5, if the 09:31 entry keeps
under two thirds, or if moves of 1 to 2 volatilities (-3.7) come within 20 of it. Passing is no proof: that needs unseen years.
"""

import numpy as np

from . import Spec, Variant, partial
from . import _open6 as O


def join(D, news=True, lo=2.0, hi=np.inf, top=2000):
    """At 09:25: with evening moves of ``lo`` to ``hi`` daily volatilities that are still more than half there;
    after items without results (``news``) or after results."""
    e = O.first_move(D, O.evening_news(D) if news else O.evening_results(D), top)
    d, j, m, z, g = (e[c].to_numpy() for c in ("d", "j", "m", "z", "gap"))
    with np.errstate(invalid="ignore"):
        ok = (np.abs(z) >= lo) & (np.abs(z) < hi) & (g * np.sign(m) > np.abs(m) / 2)
    e = e.filter(O.pl.Series(ok))
    return D.frame(
        d[ok], j[ok], -5, np.sign(m[ok]), z=z[ok], gap=g[ok], what=e["what"], far=e["far"]
    )


def breakfast(D, lo=2.0, hi=np.inf):
    """At 09:25: with the move after results of the same morning (06:00-08:55), ``lo`` to ``hi`` daily
    volatilities from the previous close, that is still more than half there."""
    e = O.E.once(D.events("release")).filter(O.pl.col("t").is_between(-210, -35))
    d, j, t = O.E.cols(e, "d", "j", "t")
    n = O.E.member(D, d, j, 2000)
    d, j, b = d[n], j[n], (t[n].astype(np.int64) + 330) // 5
    p = np.asarray(D.m.ext_close[d, j], np.float64)
    r, x = np.arange(d.size), np.full(d.size, np.nan)
    for q in range(3):  # ends at least 15 minutes before 09:25
        x = np.where(np.isfinite(p[r, b + q]), p[r, b + q], x)
    pc = D.pre["pc"][d, j]
    m, g = O.ratio(x, pc) - 1, O.ratio(O.last_ext(D, 0, 65)[d, j], pc) - 1
    z = O.ratio(m, D.pre["sigma"][d, j])
    with np.errstate(invalid="ignore"):
        ok = (np.abs(z) >= lo) & (np.abs(z) < hi) & (g * np.sign(m) > np.abs(m) / 2)
    return D.frame(d[ok], j[ok], -5, np.sign(m[ok]), z=z[ok], gap=g[ok])


TEN = Spec(entry="moo", exit="minute", at=30)
LATE = Spec(delay=1, exit="minute", at=30)
results = partial(join, news=False)
VARIANTS = [
    Variant(
        "TR-01", "main: evening news without results, 2 volatilities, open to 10:00", join, TEN
    ),
    Variant("TR-01", "control: moves of 1 to 2 volatilities", partial(join, lo=1.0, hi=2.0), TEN),
    Variant("TR-01", "control: the same bought at 09:31", join, LATE),
    Variant("TR-01", "open to close", join, Spec(entry="moo")),
    Variant("EV60", "turned round: results, open to 10:00 (sign not clean)", results, TEN),
    Variant("EV60", "turned round, bought at 09:31 (sign not clean)", results, LATE),
    Variant(
        "EV60",
        "results, moves of 1 to 2 volatilities",
        partial(join, news=False, lo=1.0, hi=2.0),
        TEN,
    ),
    Variant("TR-01r", "repair: results of the same morning, open to 10:00", breakfast, TEN),
    Variant(
        "TR-01r",
        "control: moves of 1 to 2 volatilities, same morning",
        partial(breakfast, lo=1.0, hi=2.0),
        TEN,
    ),
    Variant("TR-01r", "control: the same morning's results bought at 09:31", breakfast, LATE),
]
DIFFS = [
    ("TR-01 main: evening news without results, 2 volatilities, open to 10:00",
     "TR-01 control: moves of 1 to 2 volatilities"),
    ("EV60 turned round: results, open to 10:00 (sign not clean)",
     "EV60 results, moves of 1 to 2 volatilities"),
    ("TR-01r repair: results of the same morning, open to 10:00",
     "TR-01r control: moves of 1 to 2 volatilities, same morning"),
]  # fmt: skip
