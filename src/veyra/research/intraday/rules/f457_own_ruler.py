"""F457 (round 6, second wave, family "falls"; CH-01, ST-08, CH-02, BL-02): whose move fills our bid, whose move a crowd of
falls is, and two trades that might stay for the night.

All four come out of numbers of 2012-2017 (F404, F403, F449, F450, F434-F436, F429, F454), so those years can't confirm them.
Own fund: XBI for drugs, XOP for oil at the name's own 60-session beta, else the sector ETF. Written before
any pricing:

**CH-01, the resting bid with its own fund as ruler.** Story: PX-06's repair (F404: from the first touch of -8.5% a bid 1.5 units under the fair
value of the last half hour, renewed every minute, to the closing auction) moves its fair value with the *sector* fund. When XBI slides, the
bids in all fallen drug developers stand still and all are hit. With the own fund as ruler only an owner in a hurry hits us.
Rule: ruler (sector, own fund) by hedge (the same two) on the same touches. The unit stays the old one, so only the fair value changes. Read in drugs
and oil; elsewhere nothing changes. Controls: the old ruler moved down (``K_OWN``, found from the *number* of fills alone) until it
fills as often; the names bought at market the minute after their fill; every touch at market, for filled less unfilled (no cap on names).
Column ``part``: the share of the last 15 minutes' fall that the own fund explains.
Forecast: 37 / 7 over all, new less old ruler +4 at an equal fill rate. Alive if the new ruler adds 5 bp a fill at an equal fill rate and
the same hedge, and net per dollar used isn't under the parent's with the same hedge.

**ST-08, crowd falls: the name or the market? A test, no trade.** PF45's 2,546 falls earn 62.9 after five or more earlier fallers, 25.3 before. (a) Full
dealers charge more for each further one, or (b) the market bounces on such days and the hedge is too small. The same trades under three
hedges: sector ETF; own fund; own fund and IWM fitted jointly on 60 sessions (two rows, one per leg: the sum is taken from the saved trades).
Better hedge: the one with the smaller deviation of daily results. Main reading without 2015-10-06, 2016-01-14 and 2016-01-20.
Forecast: crowd -10, lonely -6. It is the market if the better hedge takes 10 or more from crowd days and under 5 from lonely ones.
Known before: the own fund took 27 bp from the drug and oil names together (F403), not how that splits by crowd.

**CH-02, the silent riser's night.** Nobody has a reason to buy in the evening what rose without a word. Pool at 15:40: ranks 1-1500, up 5% and two
daily deviations since the open net of SPY (LD-12's measure), no item since the last close; sold in the closing auction, bought back
in the next opening one, own fund. Control: equal risers with an item. Fridays apart, and borrow at 10% a year.
Forecast: 2 at 4, control -5. LD-12 keeps its shorts over night only if the pool pays 4 or more, and 4 more than the control;
LD-12 itself is priced with the night only then.

**BL-02, one ticket through the first night.** What a call or a form says is bought in the session and sold at 16:00 to the man who fades it, before the
notes come. The trades of EA-01 (30 minutes into the call), EA-07 with TR-04's exit and NW-01 that are open at 15:40 go on to the next opening auction if
the move since the last close is over one daily deviation our way and two thirds of the call's move stand; insider purchases always.
Priced: the added night alone. Controls: the tickets that fail the test; the same tickets on calls that were over by the open.
``lw``: LW-01 holds the name the same way that night. Forecast 9 at 4.5. Dead under 5; read for each entry and without LW-01's names too.

**Seen in 2012-2017** (20 variants priced; no repair of an idea; the three "mirror" rows correct a measurement, see BL-02). Gross / cost in bp.
CH-01 dead. In drugs and oil 38.9 / 6.7 with the own ruler (950 fills), 39.4 / 6.8 with the old one lowered (955): -0.5, t -0.1; under the sector
hedge -4.6. Net per dollar used 32.2 against 33.8 for the parent. Filled less unfilled, at market, gets wider: -119 against -110. Bought at
market after its fill the same names earn as much (37.6 at 17.3 over all): the bid saves the spread and picks nothing. What the own
hedge takes: PX-06's repair is 37.5 / 6.2 (t 3.5) with it, not 47.2 / 5.9.
ST-08, by its line the market, but only just. The joint fit has the smallest deviation (716 against 814 own fund, 1,165 sector). Without the three
days it takes 10.5 (t 1.7) from crowd falls and 1.9 from lonely ones; the own fund alone 7.6 and 1.6, and there its deviation is as small
(595 against 603). Crowd less lonely without them: 15.6 with the sector ETF, 9.5, 7.0 with the joint fit (t 0.6). It comes from drugs
and oil (17.0 of the crowd's gain there, 5.5 elsewhere). So nothing is left that would pay for bigger positions in crowds.
CH-02 dead. Silent risers -1.0 at 5.3 (t -0.2, Fridays -8.4), risers with an item 6.4 (t 2.4), the wrong way round; borrow at 10% would cost 4 more. One
takeover cost 58% of a position. LD-12 leaves in the closing auction; its version with the night was not priced.
BL-02 alive, but little of it is new. The night adds 11.2 at 4.7 (t 5.7, 9.4 without the six best days, worst year 5). The engine takes a short held over the close
for a new one and drops names under Rule 201; with them (``mirror`` rows, sign reversed, their borrow not charged) 12.8 on 2,320 nights
(t 6.2, worst year 9): calls 16.1, EA-01 17.7, EA-07 11.6, insiders 7.2. Tickets that fail the test 10.5 (calls: stands less fails 5.6, t 1.4), so
the test itself is not shown; calls over by the open 0.0. All 1,488 call tickets have LW-01's signal, and the insiders' night is FI-02's (F430).
New are only the 256 shorts that LW-01 may not open under Rule 201: 28.9, t 2.3, 9.5 without the six best days. Worst night: three tickets that lost
9.5% of one position together, worst ticket -9.1%.

**Bar for 2018-2021, set after 2012-2017 had been seen** (BL-02 only): main at least 6 gross and at least 5 above the calls that were over by the open;
the mirror of its shorts at -8 or lower, which means a gain of 8. As a rule for the book: a call ticket that LW-01 would buy tonight isn't sold at the close.
"""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _falls6 as F
from . import _falls6b as B
from . import _jumps6 as J
from . import _levels as L
from .f407_jumps_sold import own_fund

pl, T = F.pl, B.T


def rested(D, ruler, hedge, k_own=None):
    return B.hedged(D, B.bids(D, ruler=ruler, k_own=k_own), hedge)


def chased(D):
    return B.hedged(D, B.chase(D), "fund")


def falls(D, how):
    """PF45's trades with the number of earlier fallers of the session, under one hedge."""
    x = F.touches(D).filter(F.LIQUID & F.QUIET)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    n = F._before(d, x["k"].to_numpy(), np.zeros(d.size, np.int64))
    return B.hedged(D, x.with_columns(pl.Series("so_far", n)), how)


def risers(D, spoke=False, top=1500):
    """CH-02's pool at 15:40: up 5% and two daily deviations since the open net of SPY, as LD-12 measures it."""
    x = D.resid(D.ret(0, T), "SPY")
    with np.errstate(invalid="ignore"):
        q = J.base(D, top) & (x >= 0.05) & (x >= 2 * D.pre["sigma"]) & ~D.locked(T)
    d, j = np.nonzero(q)
    k = L.quiet(D, d, j, T) != spoke
    d, j = d[k], j[k]
    friday = (D.dates[d].astype("datetime64[D]").astype(np.int64) + 3) % 7 == 4
    x = D.frame(d, j, T, np.full(d.size, -1), up=x[d, j], sig=D.pre["sigma"][d, j], friday=friday,
                rk=D.pre["rank"][d, j])  # fmt: skip
    return own_fund(D, x)


def nights(D, who="call", stay=True, mirror=False):
    """``mirror``: the shorts only, priced from the other side (read them with the sign reversed). The engine would
    drop names under Rule 201 (``barred``), which bans a new short but not keeping the one we have."""
    from .f454_last_word import night

    x = B.tickets(D, who)
    none = D.frame([], [], 0, [])
    if x is None or not (x := x.filter(pl.col("stay") == stay)).height:
        return none
    x = x.group_by("security_id", "session", "side", maintain_order=True).agg(
        *[(pl.col("kind") == c).any().alias(f"is_{c}") for c in "abc"], word=pl.col("word").min())  # fmt: skip
    lw = night(D).select("security_id", "session", pl.col("side").cast(pl.Int64), lw=pl.lit(True))
    x = x.join(lw, on=["security_id", "session", "side"], how="left").with_columns(
        pl.col("lw").fill_null(False))  # fmt: skip
    d, j = B.rows(D, x)
    more = {c: x[c].to_numpy() for c in ("is_a", "is_b", "is_c", "word", "lw")}
    barred = D.locked(T)[d, j] | (np.nan_to_num(D.pre["ssr_prev"][d, j]) > 0)
    x = D.frame(d, j, T, x["side"].to_numpy(), rk=D.pre["rank"][d, j], barred=barred, **more)
    if mirror:
        x = x.filter(pl.col("side") < 0).with_columns(side=pl.lit(1, dtype=pl.Int8))
    return x


K_OWN = (
    1.58  # 950 fills in drugs and oil under the own ruler; the old one has 999 at 1.55, 925 at 1.60
)


def R(**kw):
    return partial(rested, **kw)


REST, NIGHT = Spec(entry="limit"), Spec(entry="moc", exit="open", days=1)
MIN = {"minutes": True}
OLD = {"q": ~pl.col("held") & ~pl.col("any_news"), "lvl": 0.915, "above": 0.90, "start": 5, "last": 343, "wait": 2, "price": 0.0}  # fmt: skip
PRICED = [
    Variant("CH-01", "old ruler, sector hedge", R(ruler="sector", hedge="sector"), REST, **MIN),
    Variant("CH-01", "old ruler, own hedge", R(ruler="sector", hedge="fund"), REST, **MIN),
    Variant("CH-01", "own ruler, sector hedge", R(ruler="fund", hedge="sector"), REST, **MIN),
    Variant("CH-01", "main: own ruler, own hedge", R(ruler="fund", hedge="fund"), REST, **MIN),
    Variant("CH-01", "control: old ruler lower, own hedge", R(ruler="sector", hedge="fund", k_own=K_OWN), REST, **MIN),
    Variant("CH-01", "control: old ruler lower, sector hedge", R(ruler="sector", hedge="sector", k_own=K_OWN), REST, **MIN),
    Variant("CH-01", "control: at market after each fill of the main", chased, Spec(), **MIN),
    Variant("CH-01", "control: every touch at market, own hedge", F.P(hedge="fund", **OLD), Spec(), **MIN),
    Variant("ST-08", "sector hedge", partial(falls, how="sector"), Spec(), **MIN),
    Variant("ST-08", "own fund", partial(falls, how="fund"), Spec(), **MIN),
    Variant("ST-08", "joint fit: the leg of the own fund", partial(falls, how="joint"), Spec(), **MIN),
    Variant("ST-08", "joint fit: the leg of IWM", partial(falls, how="iwm"), Spec(), **MIN),
    Variant("CH-02", "main: silent risers, the night, sold", partial(risers, spoke=False), NIGHT),
    Variant("CH-02", "control: risers with an item, the night, sold", partial(risers, spoke=True), NIGHT),
    Variant("BL-02", "main: tickets that stand, the added night", sector(partial(nights, stay=True)), NIGHT, **MIN),
    Variant("BL-02", "control: tickets that don't stand, the night", sector(partial(nights, stay=False)), NIGHT, **MIN),
    Variant("BL-02", "control: the same on calls over by the open", sector(partial(nights, who="early")), NIGHT, **MIN),
    Variant("BL-02", "mirror: the main's shorts, sign reversed", sector(partial(nights, stay=True, mirror=True)), NIGHT, **MIN),
    Variant("BL-02", "mirror: shorts that don't stand, sign reversed", sector(partial(nights, stay=False, mirror=True)), NIGHT, **MIN),
    Variant("BL-02", "mirror: shorts on calls over by the open, sign reversed", sector(partial(nights, who="early", mirror=True)), NIGHT, **MIN),
]  # fmt: skip
VARIANTS = [v for v in PRICED if v.thesis == "BL-02"]  # the others are dead, ST-08 is a test
DIFFS = [
    ("CH-01 main: own ruler, own hedge", "CH-01 control: old ruler lower, own hedge"),
    ("CH-02 main: silent risers, the night, sold", "CH-02 control: risers with an item, the night, sold"),
    ("BL-02 main: tickets that stand, the added night", "BL-02 control: tickets that don't stand, the night"),
    ("BL-02 main: tickets that stand, the added night", "BL-02 control: the same on calls over by the open"),
]  # fmt: skip
