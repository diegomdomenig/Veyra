"""F432 (round 6; FI-04, CO-04): what the forms of insiders and ten-percent owners say about who is in the market today.

**FI-04, legal silence.** Story: sellers with a duty to report have two business days. When no form comes, the seller of
the last two weeks has stopped, and nobody is alerted by a form that doesn't arrive. Rule (``_filings6``): insiders sold on at
least four of eight sessions (4-100% of a normal day each), then no trade of any size on two; known on the first morning after
the form for the second empty day was due, by the SEC's calendar. Bought in that day's closing auction (these are small
names, and the opening fills too little), three sessions, sector hedge. Left out: sellers with under 1% of their shares left
(CF8 has them) and names that reported 52 or more sessions ago (results are near, and officers stop for their
blackout). Sign fixed as long. ``plan``: the sales carried a 10b5-1 mark, for a split: for those the two days may start later.
Controls: the same kind of name while the seller is at work, and twins (rank, return of five sessions) without insider
trades. Forecast: 10-12 at a cost of 5.4, 400 a year. Killed if the main variant is not 8 above both.

**CO-04, the dip that meets a named owner.** Story: a ten-percent owner part way through an order is back the next day with
57-62%, and buys more when the price falls. The other side is a man in a hurry. Rule: such an owner (no officer; days over
half the day's volume don't count) traded on four of the last ten sessions, the last one or two sessions ago; at
11:00 the stock stands 0.6 normal moves (residual to the sector, since the last close) against his side, no news of
its own; with the owner, at the market, out in the closing auction; one trade a name in five sessions. The banks of
CF12 stay out: they would pass the test for the owners. Controls: the same dip when the owner's last trade is 5-10
sessions old, and in names whose owner has been away for over 40. Forecast: 10 at a cost of 8.5, 140 a year. Killed if the main
variant is under 10 or less than 8 above the stale owner.

2012-2017, FI-04: dead. 7.7 (t 0.8) at 5.4, -1.9 without the six best days; sellers at work 8.3, twins 6.0; open to close
0.6. Without a duty to report (75) and silent buyers (107) are too few to say anything.
2012-2017, CO-04: dead. -12.9 (t -1.5) at 10.6; stale owner 10.8, owner long gone 0.4; at one normal move -11.7. If
anything the dip against a man at work goes on, but the opposite sign isn't shown either. Ten variants priced, no
repair, no bar."""

import numpy as np

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from . import _filings6 as F
from . import _supply4 as S

T = 370  # 15:40


def silence(D, code=-1, side=1, state="sil6", twins=False, t=T):
    on = (D.pre[state] == code) & D.top(2000) & ~D.early[:, None]
    on &= S.since(D, S.table("release"), min(t, 0) if t < 0 else t) < 52
    if state == "sil6":
        on &= ~(D.pre["left6"] < 0.01)
    d, j = np.nonzero(on)
    if twins:
        busy = (D.pre["act6"] != 0) | (D.pre["sil6"] != 0)
        d, j = F.twins(D, d, j, t, busy | E.lately(busy, 21) | F.recent(D))
        return D.frame(d, j, t, np.full(d.size, side), plan=np.zeros(d.size, bool))
    return D.frame(d, j, t, np.full(d.size, side), plan=D.pre["plan6"][d, j])


def dip(D, state="own6", z=0.6, t=90, gap=5):
    who = np.where(D.pre["seen6"] == 0, D.pre["was6"], 0) if state == "gone" else D.pre[state]
    u = ratio(D.resid(D.ret(None, t)), D.vol(None, t, resid=True))
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero((who * u < -z) & D.top(2000) & ~D.early[:, None])
    k = ~E.own_news(D, d, j, t)
    d, j = d[k], j[k]
    last, keep = np.full(D.N, -99), np.zeros(d.size, bool)
    for i in np.argsort(d, kind="stable"):  # one trade a name in ``gap`` sessions
        if d[i] - last[j[i]] >= gap:
            keep[i], last[j[i]] = True, d[i]
    d, j = d[keep], j[keep]
    return D.frame(d, j, t, who[d, j], move=u[d, j])


def P(fn, **kw):
    return sector(partial(fn, **kw))


C3 = Spec(entry="moc", days=3)
VARIANTS = [
    Variant("FI-04", "main: the seller is silent, three sessions", P(silence), C3),
    Variant("FI-04", "control: the seller is at work", P(silence, state="act6"), C3),
    Variant("FI-04", "control: twins without insider trades", P(silence, twins=True), C3),
    Variant("FI-04", "silent, open to close", P(silence, t=-5), Spec(entry="moo")),
    Variant("FI-04", "silent without a duty to report", P(silence, code=-2), C3),
    Variant("FI-04", "the buyer is silent, short", P(silence, code=1, side=-1), C3),
    Variant("CO-04", "main: against an owner at work, 11:00", P(dip), Spec()),
    Variant(
        "CO-04", "control: his last trade is 5-10 sessions old", P(dip, state="stale6"), Spec()
    ),
    Variant("CO-04", "control: he has been away for 40 sessions", P(dip, state="gone"), Spec()),
    Variant("CO-04", "one normal move", P(dip, z=1.0), Spec()),
]
M, W = (
    "FI-04 main: the seller is silent, three sessions",
    "CO-04 main: against an owner at work, 11:00",
)
DIFFS = [
    (M, "FI-04 control: the seller is at work"),
    (M, "FI-04 control: twins without insider trades"),
    (W, "CO-04 control: his last trade is 5-10 sessions old"),
    (W, "CO-04 control: he has been away for 40 sessions"),
]
