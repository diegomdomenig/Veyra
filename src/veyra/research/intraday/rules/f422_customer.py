"""F422 (UD-04): the customer jumps during the session, the supplier has not moved.

Story: a supplier sells a tenth or more of its goods to one firm. When that firm moves hard at noon, the supplier's
holders don't look: the link stands in a 10-K footnote. LL29 took 09:45, 12:00 and the close, whatever the hour of
the shock, and made 55-75 in three sessions.

Rule: at each half hour 10:30-15:00 the customer's move since the open less beta x SPY exceeds 2.5 of its daily residual
deviations (60 sessions) for the first time today, and it has a story, 8-K or results since the last close (LL29 asks the same;
both critics want to see what is dropped). Suppliers by the reported customer lists (10-K, 10% of sales or more, as
known): no news since the close, moved less than a quarter of share of sales x customer's move, the customer's way. One
trade a supplier and session, weight |share x move| up to 5%. Marketable a minute after the decision, sector fund as hedge,
out in the third closing auction. No minimum on share x move: 40 bp would halve a thin sample.

**The control that decides** is the same event entered in that day's closing auction: events that last to the close are
already in LL29, so the session entry is worth only what it earns above the auction, less the 4-5 bp it costs more.
Other rows: customers without news; thresholds 2 and 3 (the story orders them 2 < 2.5 < 3); out the same day.

Forecast 25 / 8 (the critics' cost). Kill on 2012-2017: main under 12, or not 5 above the auction entry, or the order of the
thresholds upside down. About 450 a year by the critic's count; the error is near 10-15.

**One repair, written after the six variants had been seen on 2012-2017.** All orders are as predicted (2, 2.5, 3 deviations:
26, 44, 79; auction 28; no news 11), but the weight |share x move| puts 45% of the profit into three days (10.6 without
the six best). The same trades with equal weights, at once and in the auction.

**Fixed for 2018-2021, after 2012-2017 had been seen** (8 variants priced). Judged is the version with equal weights: at once 23.2 at
9.9 (t 2.1), in the auction 17.3 at 5.3 (t 2.0). It must earn at least 15 bp gross and at least 5 more than the auction entry,
which is what the earlier entry costs; 3 deviations must again earn more than 2. If only the second condition fails, the link is
alive and the closing auction is the way to trade it. The gain is on the long side and in ranks 1-1000; an error near 11 will remain.
"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _twins6 as T

TIMES = tuple(range(60, 331, 30))


def unit(D):
    """(D, N) deviation of daily residual returns over the previous 60 sessions."""

    def make():
        H = T.RD._history(D.year)
        _, sd = T.RD._past_moments(H["resid"].astype(np.float64), 60)
        return sd[np.searchsorted(H["dates"], D.dates)]

    return T.kept(D, ("residual deviation",), make)


def late(D, z=2.5, news=True, times=TIMES, equal=False):
    results, done, out = E.mask(D, E.releases(D)), np.zeros((D.D, D.N), bool), []
    for t in times:
        r = D.resid(D.ret(0, t), "SPY")
        with np.errstate(invalid="ignore", divide="ignore"):
            on = (np.abs(r) >= z * unit(D)) & ~done & D.top(2000)
        done |= on
        d, j = np.nonzero(on)
        has = results[d, j] | (D.news_count(d, j, None, t) > 0)
        d, j = d[has == news], j[has == news]
        a, o, w = D.linked(d, j, "supplier", 20)
        if not a.size:
            continue
        want = np.minimum(w, 1.0) * r[d[a], j[a]]
        sd = np.sign(want)
        with np.errstate(invalid="ignore"):
            k = (r[d[a], o] * sd < 0.25 * np.abs(want)) & (sd != 0) & E.member(D, d[a], o)
        k &= (D.news_count(d[a], o, None, t) == 0) & ~results[d[a], o]
        x = D.frame(d[a][k], o[k], t, sd[k], want=want[k] * 1e4, customer=j[a][k],
                    weight=np.minimum(np.abs(want[k]), 0.05))  # fmt: skip
        out.append(
            x.sort(
                "session",
                "security_id",
                "weight",
                "customer",
                descending=[False, False, True, False],
            )
        )
    x = T.X.join(D, out)
    x = x.unique(["session", "security_id"], keep="first", maintain_order=True)
    return x.with_columns(weight=pl.lit(1.0)) if equal else x


def P(**kw):
    return sector(partial(late, **kw))


def to(n, **kw):
    return Spec(exit="close", days=n, **kw)


VARIANTS = [
    Variant("UD-04", "main: 2.5 deviations, at once, 3 sessions", P(), to(3, delay=1)),
    Variant(
        "UD-04",
        "control: same events, that day's closing auction, 3 sessions",
        P(),
        to(3, entry="moc"),
    ),
    Variant("UD-04", "same events, out the same day", P(), Spec(delay=1)),
    Variant("UD-04", "customer without news, 3 sessions", P(news=False), to(3, delay=1)),
    Variant("UD-04", "2 deviations, 3 sessions", P(z=2.0), to(3, delay=1)),
    Variant("UD-04", "3 deviations, 3 sessions", P(z=3.0), to(3, delay=1)),
    Variant("UD-04", "repair: main with equal weights", P(equal=True), to(3, delay=1)),
    Variant("UD-04", "control: closing auction, equal weights", P(equal=True), to(3, entry="moc")),
]
DIFFS = [
    ("UD-04 main: 2.5 deviations, at once, 3 sessions",
     "UD-04 control: same events, that day's closing auction, 3 sessions"),
    ("UD-04 main: 2.5 deviations, at once, 3 sessions", "UD-04 customer without news, 3 sessions"),
    ("UD-04 3 deviations, 3 sessions", "UD-04 2 deviations, 3 sessions"),
    ("UD-04 repair: main with equal weights", "UD-04 control: closing auction, equal weights"),
]  # fmt: skip
