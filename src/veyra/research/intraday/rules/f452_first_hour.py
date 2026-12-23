"""F452 (round 6, second batch of "openings"): five trades of the first hour. All forecasts and kill numbers were
written before anything was priced.

**1. BG-03, the neighbour's evening at the giant's price.** Silent giants (ranks 1-200) beside an evening reporter (LL25) or
another strong overnight event (LK62), its way, in the opening auction, against SPY; out at 10:30, or in the closing auction
(an equal second main). *Control:* silent giants of the same sector without a link to any source, same mornings, same side.
*Forecast* 5 at 3.2, 600 a year. *Dead* under 4.5 or less than 3 above the control.

**2. FH-05, the volume that did not go home.** Ranks 1-1000, an event of its own before the open, gap over a normal night. At
10:30: volume at least 1.5 times normal in the first half hour and no lower, relative to its norm, in the second, the price within 0.3 daily
volatilities of 09:45. The critic is right that a still price has no sign, so the event must give it: results or outlook against
the estimate, rating, dividend, agreeing with the gap. With the gap to the closing auction, sector hedge. *Controls:* volume
that fell under 0.6 of the first half hour's; gaps against the event; gaps without news. *Forecast* 5 at 4.7. *Dead* if held less decayed is
under 4 among those that agree.

**3. OF-09, losers from the bell.** Ranks 1-500, over 1.5 normal days down against the sector in the last session, no news
then or overnight, not under Rule 201: short in the opening auction, cover at 10:15, sector hedge. Main: companies
without repurchases or in the blackout. *Controls:* those with an active issuer; winners. The other critic's version:
2.5 days down on over 1.5 times normal volume, any issuer. *Forecast* 6 at 5, 1,500 a year. *Dead* under 5; the issuer explains
nothing under 4 of difference.

**4. FH-08, the night went too far back.** TS27's own order (limit-on-open 1.35 normal nights from the last close moved by the
sector fund), ranks 1-1000, no news, only against a gap that undoes a last session of over one normal day. Out in the closing auction;
second: 10:15. *Control:* the same order after a session that went the way of the gap. *Forecast* 7 at 4.8, 830 a year.
*Dead* if either side (gaps up, gaps down) is less than 4 above its control. Its sign was seen to 09:45: only later years can prove it.

**5. FH-09, let the spread halve first.** PF44's list (ranks 1-500, first five minutes over 10 times normal, news, the first break
of their range by 10:15): enter at 10:15 if still beyond the edge, out in the closing auction, sector hedge. *Controls:* back inside
the range; the same names at the break. *Forecast* 8 at 4.5, 150-200 a year. *Dead* under 8.

**After 2012-2017 had been seen (21 variants priced, no repair).** Four are dead and leave ``VARIANTS``:

- FH-05: -1.2 (t -0.3) at 8.0; held less decayed -0.7. The volume says nothing.
- OF-09: 6.3 (t 2.7) at 7.6. The clock is real but under its cost; the issuer explains 3.4 (t 1.1), under the 4 asked for.
- FH-08: to the close 11.8 (t 2.1) at 4.7, but its control, the gap that goes on with the day, made 34.3 (t 3.3). The story is wrong.
- FH-09: 5.6 (t 0.7) at 7.7, and names back inside the range made 20.0.

BG-03 is alive: 6.4 (t 3.5) at 5.2 to 10:30 and 7.7 (t 3.0) at 3.8 to the closing auction, 6.9 and 9.0 above unlinked giants
(t 3.3 and 3.2). It isn't new, though: on names that NE60's list doesn't hold on the same side it makes 4.1 at 5.1 and 5.2 (t 1.6) at
3.8, and ranks 1-100 make 2.5 and 2.7. It is a cheaper corner of NE60 and LL25, not a second source of income.

**Bar for 2018-2021, set after 2012-2017 had been seen.** The closing-auction variant decides, as only it is clearly above its cost: at least
4.5 gross and t 1.5, and at least 3 above its control. The 10:30 variant must be above 0 and above its control. To count beside NE60 it must
also make more than its cost on the names outside NE60's list.
"""

import numpy as np

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from . import _open6 as O
from . import _open6b as B

# ---------------------------------------------------------------------- 1. giants beside a reporter


def giants(D, linked=True):
    """``made``: the name's own pre-market move to 09:25 on the side of the trade, in daily volatilities (0: no price)."""
    x = B.neighbours(D)
    if not linked:
        x = B.unlinked(D, x)
    d, j, s = E.cols(x, "d", "j", "side")
    own = np.nan_to_num(ratio(E.gap_seen(D, "SPY")[0], D.pre["sigma"]))[d, j] * s
    cols = {"what": x["what"]} if linked else {"weight": x["weight"]}
    return D.frame(d, j, -5, s, made=own, **cols)


# ---------------------------------------------------------------------- 2. volume that stayed


def stayed(D, held=True, agree=1, news=True):
    """At 10:30, see the docstring. ``agree``: the event points with (1) or against (-1) the gap."""
    a, b = D.rvol(0, 30), D.rvol(30, 60)
    a, b = (np.where(np.isfinite(x), x, np.nan) for x in (a, b))
    g = D.resid(D.opening("r_on", 60))
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (np.abs(g) > D.pre["sig_on"]) & (a >= 1.5)
        ok &= np.abs(D.resid(D.ret(15, 60))) < 0.3 * D.pre["sigma"]
        ok &= (b >= a) if held else (b < 0.6 * a)
    side = np.sign(np.nan_to_num(g))
    if news:
        ok &= E.mask(D, D.events(*B.OWN).filter(O.pl.col("t") <= -5)) & (
            B.direction(D) * side == agree
        )
    d, j = np.nonzero(ok & (side != 0))
    if not news:
        k = (D.news_count(d, j, None, 60) == 0) & ~E.own_news(D, d, j, 60, B.OWN)
        d, j = d[k], j[k]
    return D.frame(d, j, 60, side[d, j], v1=a[d, j], v2=b[d, j])


# ---------------------------------------------------------------------- 3. losers from the bell


def losers(D, who=("none", "blackout"), z=1.5, volume=0.0, winners=False):
    """At 09:25: short what fell over ``z`` normal days against its sector yesterday without news. ``winners``: rose,
    bought (the mirror)."""
    y, v, w = B.day_before(D), B.LV.yesterday(D).rvol, B.issuer(D)
    with np.errstate(invalid="ignore"):
        ok = D.top(500) & B.no_news(D) & ((y > z) if winners else (y < -z)) & (v >= volume)
    ok &= ~np.asarray(D.pre["ssr_prev"]).astype(bool)
    if who:
        ok &= np.isin(w.astype(str), who)
    d, j = np.nonzero(ok)
    res = E.lately(E.mask(D, D.events("release")), 3)
    return D.frame(d, j, -5, np.full(d.size, 1 if winners else -1), y=y[d, j], v=v[d, j], who=w[d, j].astype(str),
                   results=res[d, j], vola=D.pre["sigma"][d, j] * 1e4)  # fmt: skip


# ---------------------------------------------------------------------- 4. the night against the day


def back(D, against=True):
    """At 09:25: limit-on-open 1.35 normal nights from the fair price, with yesterday's move (``against``: the gap that
    fills it undoes that move) or against it (the control: the gap goes on with it)."""
    y, f, u = B.day_before(D), O.fair_open(D), D.pre["sig_on"]
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (np.abs(y) > 1) & np.isfinite(f) & (u > 0)
    d, j = np.nonzero(ok)
    k = D.news_count(d, j, None, -5) == 0
    d, j = d[k], j[k]
    s = np.sign(y[d, j]) * (1 if against else -1)
    return D.frame(
        d, j, -5, s, limit=f[d, j] * (1 - s * 1.35 * u[d, j]), hs=O.normal_spread(D, 1)[d, j] * 1e4
    )


# ---------------------------------------------------------------------- 5. breaks after the spread has halved


def broke(D, when="beyond"):
    """PF44's names whose range of the first five minutes broke by 10:15. ``beyond``: at 10:15, still past the edge;
    ``inside``: at 10:15, back behind it; ``break``: all of them, in the minute after the break."""
    v = np.where(D.top(500) & (D.pre["pc"] > 20), D.rvol(0, 5), np.nan)
    side = np.sign(D.price(5) - D.opening("open", 5))
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero((v >= 10) & np.isfinite(side) & (side != 0))
    k = D.news_count(d, j, None, 5) > 0
    d, j = d[k], j[k]
    s = side[d, j]
    edge = np.where(
        s > 0, np.asarray(D.b.high[:, 0])[d, j], np.asarray(D.b.low[:, 0])[d, j]
    ).astype(float)
    hi, lo = np.asarray(D.m.high[d, j, 5:45]), np.asarray(D.m.low[d, j, 5:45])
    with np.errstate(invalid="ignore"):
        hit = np.where(s[:, None] > 0, hi > edge[:, None], lo < edge[:, None])
    q = hit.any(axis=1)
    t = 6 + hit.argmax(axis=1)
    if when != "break":
        past = s * (D.price(45)[d, j] - edge)
        with np.errstate(invalid="ignore"):
            q &= (past > 0) if when == "beyond" else (past <= 0)
        t = np.full(d.size, 45)
    return D.frame(d[q], j[q], t[q], s[q])


MOO = Spec(entry="moo")


def out(t):
    return Spec(entry="moo", exit="minute", at=t)


held, gone = partial(stayed, held=True), partial(stayed, held=False)
HALF = Spec(delay=1)
PRICED = [
    Variant("BG-03", "main: silent giants beside an overnight event, to 10:30", giants, out(60)),
    Variant("BG-03", "second main: to the closing auction", giants, MOO),
    Variant("BG-03", "control: giants of the sector without a link, to 10:30", partial(giants, linked=False), out(60)),
    Variant("BG-03", "control: without a link, to the closing auction", partial(giants, linked=False), MOO),
    Variant("FH-05", "main: volume held, event and gap agree", sector(held), HALF),
    Variant("FH-05", "control: volume gone, event and gap agree", sector(gone), HALF),
    Variant("FH-05", "volume held, event against the gap", sector(partial(held, agree=-1)), HALF),
    Variant("FH-05", "volume gone, event against the gap", sector(partial(gone, agree=-1)), HALF),
    Variant("FH-05", "volume held, event without a direction", sector(partial(held, agree=0)), HALF),
    Variant("FH-05", "control: volume held, no news", sector(partial(held, news=False)), HALF),
    Variant("OF-09", "main: losers without a buyer, short, open to 10:15", sector(losers), out(45)),
    Variant("OF-09", "control: losers with an active issuer", sector(partial(losers, who=("active",))), out(45)),
    Variant("OF-09", "mirror: winners without a buyer, bought", sector(partial(losers, winners=True)), out(45)),
    Variant("OF-09", "any issuer, 2.5 days down on heavy volume", sector(partial(losers, who=None, z=2.5, volume=1.5)), out(45)),
    Variant("FH-08", "main: gap against the day, to the closing auction", sector(back), Spec(entry="loo")),
    Variant("FH-08", "gap against the day, to 10:15", sector(back), Spec(entry="loo", exit="minute", at=45)),
    Variant("FH-08", "control: gap with the day, to the closing auction", sector(partial(back, against=False)), Spec(entry="loo")),
    Variant("FH-08", "control: gap with the day, to 10:15", sector(partial(back, against=False)), Spec(entry="loo", exit="minute", at=45)),
    Variant("FH-09", "main: still beyond the edge at 10:15", sector(broke), HALF, minutes=True),
    Variant("FH-09", "control: back inside the range at 10:15", sector(partial(broke, when="inside")), HALF, minutes=True),
    Variant("FH-09", "control: all of them at the break", sector(partial(broke, when="break")), Spec(width=1), minutes=True),
]  # fmt: skip
VARIANTS = [v for v in PRICED if v.thesis == "BG-03"]
DIFFS = [
    ("BG-03 main: silent giants beside an overnight event, to 10:30", "BG-03 control: giants of the sector without a link, to 10:30"),
    ("BG-03 second main: to the closing auction", "BG-03 control: without a link, to the closing auction"),
    ("FH-05 main: volume held, event and gap agree", "FH-05 control: volume gone, event and gap agree"),
    ("OF-09 main: losers without a buyer, short, open to 10:15", "OF-09 control: losers with an active issuer"),
    ("FH-08 main: gap against the day, to the closing auction", "FH-08 control: gap with the day, to the closing auction"),
    ("FH-08 gap against the day, to 10:15", "FH-08 control: gap with the day, to 10:15"),
    ("FH-09 main: still beyond the edge at 10:15", "FH-09 control: back inside the range at 10:15"),
]  # fmt: skip
