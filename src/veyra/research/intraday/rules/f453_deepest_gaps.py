"""F453 (round 6, family "locks", third batch): the deepest opening gaps of a session, sold in the auction.

Where it comes from: nobody planned it. A control of F450 (the five names of a session that show the deepest gap at
09:25, 2% or more, ranks 1-1500, bought) lost 35.7 to the close (t -5.5; 25.9 at gaps of 2-5%, 41.6 beyond, in every size
group). These six years therefore chose the sign: they can explain it or take it apart, they can't prove it.

**Seen before this was written.** Besides F450: F216's CF11b (down 3% against the fund with a filing or story and
without results, sold: 48.4 at 4.8 on 2012-2017; 15.8 without news), NE68 of F204 (news and 8% down: 70.0; 4-8%: 26.2),
FT1 (over twice the expected gap, followed: 20.8), EV31 (offerings, down 3%, bought: -7.2), CF11b's mirror (up 3% with
news, bought: -15.2). So the first guess is that this is no new trade but CF11b and NE68 seen from the control.

**Story.** Bad news before the open; the owners are many and sell all day. At the open they meet people who buy what
has moved. Those come for risers and for fallers alike, so the first price of a mover is too high both ways. After
bad news the late sellers and the early buyers' regret add up; after good news the late buyers and that regret cancel.
That is why a gap down goes on and a gap up doesn't. It follows that (a) the gap up, bought, must earn in names with
few retail trades and lose in those with many; (b) the gap down, sold, must earn more where retail is thick;
(c) with news of its own more than without; (d) through the day, not in its first minutes.

**Rule.** At 09:25: ranks 1-1500, over $5, no early close, not on the threshold list (``lendable``), last pre-market price 2%
or more under the previous close (dividends taken out); the five deepest are sold in the opening auction, out in the
closing one, hedged with the name's own industry fund. A name under Rule 201 from the day before is dropped by the engine.
A name that opens 10% down locks itself with that print: the auction order is in it, a later one can't take the bid.

**Control: twins.** For every trade a name of the same sector, nearest in volatility and beta, that shows a gap within one
normal night, sold the same way: if these five are just wild names on bad mornings, the twins earn as much.

**Forecast.** Main 33 at 5, twins 4. Against SPY the same. 2 / 5 / 10 / 20 deepest: 45 / 33 / 26 / 20. News: results 40,
other news 45, brokers 70, offerings 5, none 10. Depth 2-3 / 3-5 / 5-10 / over 10%: 15 / 25 / 35 / 55. Mornings with SPY
down 0.5% or more no better than the others. Up, bought: -4; low retail third +15, high -20. To 10:00 14, noon 24, close 33,
next open 35. Sold at 09:31 instead: 22 at 20, a third of them locked by then. Without ``lendable`` the same.

**Dead** if under 20, or under 15 more than the twins, or under 10 without its six best days. **Not new**, whatever it
earns, if over half of its trades are CF11b's, NE68's or FT1's and the rest earns under 10 more than the twins.
The story is dead if (a) and (b) don't hold: retail in the top third must lose at least 15 more than in the bottom
third on both sides.

**Results 2012-2017** (ten variants; everything else is a cut of their trades). Main 36.0 at 5.1 (7,105 trades, t 5.5, 31.7
without the six best days, by year 31, 0, 53, 40, 38, 54), twins 8.3, difference 27.7 (t 4.1). SPY as hedge 40.9, threshold names
left in 35.9. Rule 201 takes 151 trades.

*Not new, by the line above.* 64% of the trades are CF11b's, NE68's or FT1's and make 48.3; the rest makes 8.6, no more than the
twins (difference 0.2). EV60, EV59, NE3 and the morning results hold 19%, EV13's news side 45% (50.6), NE65 12% (97.2).

*News:* brokers 73, other 48, results 39, none 14 (t 1.5), offerings 10. *Depth:* 18 / 28 / 28 / 65; in daily volatilities no
order (52 / 34 / 27 / 42). *Number:* deepest 2 / 5 / 10 / 20: 46 / 36 / 27 / 19, places 11-20 make 2. *Mornings:* SPY down 0.5% 36, a little
41, up 33: not the market. *Clock:* 10:00 19.2 (cost 12.4), noon 24.9, close 36.0, next open 43.5 (cost 5.3).

*Retail, forecast (b), holds:* by share of retail prints over the 20 sessions before, lowest third -2.3, middle 11.1, top third
67.6 (t 6.5, 59.6 without its six best days); top less bottom 69.9 (t 4.6). It holds inside each third of volatility and
each size group of the twenty deepest, and inside CF11b (105 against -7). *Forecast (a) fails:* up, bought, makes -2.0, and
-2.9 / 10.4 / -8.0 by retail: high less low -5 (t -0.4), not -15. So the story is dead as written. What is left, seen after:
sold on both sides, gaps make 19 (37 in the top retail third, nothing in the others); followed on both sides, 17
(results 32, brokers 43, no news 0). Down the two add up, up they cancel, but why the drift too should live in
names with many retail trades this story doesn't say.

*Execution.* All openings are auction prints. The same 5,206 trades make 20.8 from the auction and 22.9 from 09:31 (cost
15.3): the opening price isn't the profit. But 1,899 names can't be sold at 09:31 (nearly all locked) and they make
72.8 of the auction, so the auction order is needed. $25,000 is 0.7 / 2.5 / 6.0% of the median auction by size group and is cut
in 57% of the trades beyond rank 1000. Worst trades -40, -39, -36, -36, -31%; worst day of five equal places -12.1%; one trade
in a hundred loses over 12%, one in a hundred makes over 14.6%. No borrow fee is known before 2018: 31 is left for it.

**Bar for 2018-2021, set after 2012-2017 had been seen.** Main at least 18 gross, 12 over its twins, above its cost without the six best
days. Its base trades (CF11b, NE68) were first found on 2012-2021, so passing proves little. The clean question is
the ``retail`` column of the main trades: top third at least 30 above the bottom third, and the bottom third under 15."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from . import _events as E
from . import _locks6 as K
from ._jumps6 import gap, largest, rose
from ._levels import pct_rank
from .f77_retail_theme import retail_share
from .f407_jumps_sold import own_fund

LEAST = 0.02
NONE, OTHER, BROKER, OFFER, RESULTS = range(5)


def able(D, lend=True):
    x = D.top(1500) & (D.pre["pc"] > 5) & ~D.early[:, None]
    return x & K.lendable(D) if lend else x


def kinds(D):
    """(D, N) what is known of the name since the last close at 09:25: results before an offering before a broker's
    change before any other item of its own; 0: none."""
    if "_f453_kinds" not in D.__dict__:
        e = D.events("release", "8-K", "offering", "story", "rating").filter(E.pl.col("t") <= -5)
        k, tag = E.pl.col("kind"), E.pl.col("tag")
        d, j = np.nonzero(D.top(2000))
        out = np.zeros((D.D, D.N), int)
        out[d, j] = np.where(E.own_news(D, d, j, -5), OTHER, NONE)
        out[E.mask(D, e.filter(k == "rating"))] = BROKER
        out[E.mask(D, e.filter((k == "offering") | ((k == "story") & (tag == "offerings"))))] = (
            OFFER
        )
        out[E.mask(D, e.filter((k == "release") | ((k == "8-K") & E.pl.col("flag"))))] = RESULTS
        D.__dict__["_f453_kinds"] = out
    return D.__dict__["_f453_kinds"]


def beside(D, ok, g, up):
    """What is written beside each trade, for the cuts: all known at 09:25."""
    spy = D.etf["SPY"]
    wide = lambda x: np.broadcast_to(x[:, None], (D.D, D.N)).astype(np.float64)  # noqa: E731
    r = np.where(ok, -np.abs(np.nan_to_num(g)), np.inf)
    return {
        "gap": g, "z": ratio(g, D.pre["sigma"]), "left": E.gap_seen(D)[0], "what": kinds(D), "up": rose(D),
        "place": np.argsort(np.argsort(r, axis=1, kind="stable"), axis=1) + 1, "many": wide(ok.sum(axis=1)),
        "spy": wide(gap(D)[:, spy]), "retail": pct_rank(np.where(D.top(2000), retail_share(D), np.nan)),
        "lend": K.lendable(D).astype(int), "b_spy": D.pre["beta"],
    }  # fmt: skip


def picked(D, n, up, lend):
    g = gap(D)
    with np.errstate(invalid="ignore"):
        ok = able(D, lend) & ((g if up else -g) >= LEAST)
    return ok, g, largest(ok, g if up else -g, n)


def deepest(D, n=5, up=False, lend=True, t=-5):
    """The ``n`` deepest gaps of a session, sold; ``up``: the largest gaps up, bought."""
    ok, g, x = picked(D, n, up, lend)
    return sides(D, np.where(x, 1 if up else -1, 0), t, **beside(D, ok, g, up))


def twins(D, n=5, far=1.0):
    """For each of the ``n`` deepest a name of the same sector with a gap within ``far`` normal nights and under 2%,
    nearest in log volatility and beta; none is used twice in a session."""
    ok, g, x = picked(D, n, False, True)
    z, v = E.gap_seen(D)[1], np.log(np.where(D.pre["sigma"] > 0, D.pre["sigma"], np.nan))
    b, share = np.nan_to_num(D.pre["beta"], nan=1.0), beside(D, ok, g, False)
    with np.errstate(invalid="ignore"):
        free = able(D) & (np.abs(z) < far) & (np.abs(g) < LEAST) & np.isfinite(v)
    out = np.zeros((D.D, D.N), bool)
    for d, j in zip(*np.nonzero(x), strict=True):
        q = np.flatnonzero(free[d] & (D.sector[d] == D.sector[d, j]))
        if q.size and np.isfinite(v[d, j]):
            i = q[np.argmin(np.abs(v[d, q] - v[d, j]) + 0.5 * np.abs(b[d, q] - b[d, j]))]
            out[d, i], free[d, i] = True, False
    return sides(
        D, np.where(out, -1, 0), -5, **{k: share[k] for k in ("gap", "spy", "retail", "many")}
    )


def _fund(D, fn):
    return own_fund(D, fn(D))


def _spy(D, fn):
    x = fn(D)
    return x.with_columns(beta=E.pl.col("b_spy").fill_nan(1.0).fill_null(1.0))


def V(name, spec=None, fn=deepest, hedge=_fund, **kw):
    return Variant("DG", name, partial(hedge, fn=partial(fn, **kw)), spec or MOO)


MOO = Spec(entry="moo")
MAIN, TWIN = "main: the five deepest gaps, sold, own fund", "control: twins without a gap, sold"
UP = "mirror: the five largest gaps up, bought"
PRICED = [
    V(MAIN),
    V(TWIN, fn=twins),
    V("the same five against SPY", hedge=_spy),
    V("the twenty deepest (dose)", n=20),
    V("with names on the threshold list", lend=False),
    V(UP, up=True),
    V("out at 10:00", Spec(entry="moo", exit="minute", at=30)),
    V("out at noon", Spec(entry="moo", exit="minute", at=150)),
    V("out at the next open", Spec(entry="moo", exit="open", days=1)),
    V("sold at 09:31 at the market, if not locked", Spec(), t=1),
]
# only these go on to 2018-2021
VARIANTS = PRICED[:2]
DIFFS = [(f"DG {MAIN}", f"DG {TWIN}")]
