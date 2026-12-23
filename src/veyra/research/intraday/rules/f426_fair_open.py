"""F426 (round 6; BG-02, UD-03): limit-on-open orders around a fair price, where nobody has an opinion.

**BG-02, the odd print.** A market-on-open order can't look at the price. In a giant that hardly traded before the
bell nobody has an opinion, so its print can be wrong; where the morning was busy the print is right. *Rule:* at
09:25, ranks 1-200 at $20 or more, no article or 8-K since the close, no results yesterday or today, under 0.05% of a
normal day traded since 04:00. Fair = last close moved by beta x the sector fund's change to 09:25; no order when the
fund has not traded since 09:00 (truth critic: else we sell the news of crude or rates). Buy at fair less k,
sell at fair plus k; k = 2.5 robust deviations of the stock's own print less fair over 60 sessions (practice critic:
27 bp, one deviation, is a third of a normal night and can't pay 3 of cost; TS27 pays by distance). Out at 10:15 at
the market. The jury of partners is left out: quiet partners have no price. *Control:* the same orders with over 0.5%
of a day traded: they must not pay. *Variants:* 1.5 deviations (its fills hold the deeper ones: the gain by distance is
read from it); out in the closing auction. *Forecast* 5 at 3, 850 a year. *Dead* under 4, or if busy names pay as well.
Reported: lone fills against two or more on one side of a sector; days with many fills.

**UD-03, the signed price.** A takeover target's worth is fixed; whoever reads of the deal in the evening sells at the
open at any price. *Rule:* pinned targets (``_open6.build_pinned``), limit-on-open buy 12 bp below the mean of the
last close and yesterday's last-half-hour average (so a high last print isn't a dip), no order after an overnight
article or when the last pre-market price is below the limit. Out in the closing auction (both critics); 11:00 is the
variant. No hedge. *Control:* calm stocks without a deal, same ten-day volatility band (under 50 bp), same order.
*Forecast* 5 at 2.6, 350 a year, under $9,000 a fill. *Dead* under 4 or if the calm stocks earn half of it.

**After 2012-2017 had been seen (eight variants priced; the control "morning not silent" at 1.5 deviations was added
because the busy one had 291 trades and an error of 12).**
BG-02 fails its control as a story: silent 9.2 (t 5.6) at 5.2, not silent 8.3 (t 2.3) at 1.5 deviations; at 2.5 deviations 14.6
(t 3.6) at 5.5 against 15.1 (t 1.2). Lone fills pay no more than clusters. What pays is the limit away from a fair price that knows the
sector, a cousin of TS27 (a quarter of the 1.5-deviation trades are TS27's), steadier in silent names. *Bar for 2018-2021:* main over 8 gross and
t over 2; 1.5 deviations over 6.5 and t over 2.5. As a story it lives only if silent beats not silent by 4.
UD-03: 13.2 (t 9.7) at 2.4, six years of six, but calm stocks earn 8.5 (t 3.7), over half: by the line above the *signed value* is not
shown. At equal ten-day volatility targets earn 4.9 more; most of the gain is the bounce of a thin auction. *Bar for 2018-2021:* main
over 7 gross, t over 3, broken deals in; as a story only if the control stays under half of it. The table's ``known`` rules
(papers public before the session; volatility, volume, range and close end the session before) were read twice.
"""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _open6 as O
from ._macro import last_ext


def odd(D, k=2.5, quiet=(0.0, 0.0005), top=200, least=20.0):
    """At 09:25: a buy ``k`` usual misses under the fair opening price and a sell as far above, in names whose
    pre-market volume is in ``quiet`` (share of a normal day)."""
    fair = O.fair_open(D)
    miss = O.usual_miss(D, fair)
    v = O.morning_share(D)
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (D.pre["pc"] >= least) & (miss > 0) & np.isfinite(fair)
        ok &= (v >= quiet[0]) & (v < quiet[1]) & ~O.results_near(D)
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, -5) == 0
    d, j = np.tile(d[q], 2), np.tile(j[q], 2)
    sd = np.repeat([1, -1], q.sum())
    f, m = fair[d, j], miss[d, j]
    return D.frame(d, j, -5, sd, limit=f * (1 - sd * k * m), beta=np.nan_to_num(D.pre["beta"][d, j], nan=1.0),
                   fair=f, miss=m * 1e4, sect=D.sector[d, j])  # fmt: skip


def signed(D, kind="deal", bps=12.0):
    """At 09:25: a buy ``bps`` below the fair start of pinned targets (``calm``: of quiet stocks without a deal)."""
    ok, s10 = O.pinned(D, kind)
    pc, close = D.pre["pc"], D.after["close"]
    v, p = (np.asarray(x[:, 72:78], np.float64) for x in (D.b.volume, D.b.vwap))
    half = ratio(np.nansum(v * p, axis=1), np.nansum(np.where(np.isfinite(p), v, 0), axis=1))
    lean = np.full(pc.shape, np.nan)
    lean[1:] = ratio(half, close)[:-1]  # yesterday's last half hour over its close
    lim = pc * (1 + lean) / 2 * (1 - bps / 1e4)
    pre = last_ext(D, 0, 65)
    with np.errstate(invalid="ignore"):
        ok = ok & D.top(2000) & np.isfinite(lim) & ~(pre < lim)
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, -5) == 0
    d, j = d[q], j[q]
    return D.frame(d, j, -5, np.ones(d.size, np.int8), limit=lim[d, j], s10=s10[d, j] * 1e4)


OUT = Spec(entry="loo", exit="minute", at=45)
NONE = Spec(entry="loo", hedge=None)
VARIANTS = [
    Variant("BG-02", "main: silent giants, 2.5 deviations from fair, to 10:15", odd, OUT),
    Variant(
        "BG-02", "control: busy morning without news", partial(odd, quiet=(0.005, np.inf)), OUT
    ),
    Variant("BG-02", "1.5 deviations", partial(odd, k=1.5), OUT),
    Variant(
        "BG-02",
        "control: 1.5 deviations, morning not silent",
        partial(odd, k=1.5, quiet=(0.0005, np.inf)),
        OUT,
    ),
    Variant("BG-02", "main, to the close", odd, Spec(entry="loo")),
    Variant("UD-03", "main: pinned targets 12 bp under the fair start, to the close", signed, NONE),
    Variant("UD-03", "control: calm stocks without a deal", partial(signed, kind="calm"), NONE),
    Variant(
        "UD-03", "main, out at 11:00", signed, Spec(entry="loo", exit="minute", at=90, hedge=None)
    ),
]
DIFFS = [
    ("BG-02 1.5 deviations", "BG-02 control: 1.5 deviations, morning not silent"),
    ("BG-02 main: silent giants, 2.5 deviations from fair, to 10:15", "BG-02 control: busy morning without news"),
    ("UD-03 main: pinned targets 12 bp under the fair start, to the close",
     "UD-03 control: calm stocks without a deal"),
]  # fmt: skip
