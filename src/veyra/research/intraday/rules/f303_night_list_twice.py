"""F303 (round 5; P5-01, P5-02, S-03, P5-03): one stock list, chosen at 15:40 by the seven-part night score of
F201 (5% tails, ranks 1-1500). It is bought in the closing auction and sold in the opening auction, and there
the same names are sold once more and bought back at the close.

Written before any result of this module was seen (2026-12-22). Seen by the pairs on 2012-2017 only; the figures are gross bp.

P5-01, the night by limit-on-close at the 15:40 price, SPY at overnight beta from its close, out at the open.
  Seen 7.9 (t 15.5), cost 3.6. Forecast 6-8. Judged on 2018-2021: the main variant at least 6, the shuffled list under 2.
P5-02, the turn: yesterday's list the other way round, limit-on-open half a usual night better than fair, out at the
  close, SPY at daily beta. The order closes the night's position and opens this one; the day leg stands here as a trade
  of its own. Seen 13.1 (t 7.3), cost 3.2. Forecast 9-12. Judged: at least 9 by limit with the shuffled list at 2 or less; at
  market at least 5 (seen 6.7) with the shuffled list under 2, or the idea goes.
P5-03, repeaters: P5-02 only for names on the same side of the last two lists, at market. Forecast 9. Judged: at least 9, and
  at least 3 more than first-timers (on last evening's list, not on the one before). If first-timers earn as much, the idea
  is wrong. A subset of P5-02's trades. The evening order is P5-01 for names on the list a third time.
S-03: P5-02's sales only, at market, in names that traded between 07:20 and 09:25 and whose short share of off-exchange
  volume, less what retail explains, was in the top third yesterday. Seen 25.6 (t 6.9), cost 6.1, chosen twice.
  Forecast 12-20. Judged: at least 12, more than the same names with the share in the bottom third, and more than names
  outside the list that match them in volatility and expected gap. A subset of P5-02's market orders.

The retail part of the score is used only where its marks and signs hold (``clean``). None of the seven parts reads "all
flow less retail"; ``retail`` alone reads trade signs, retail's own."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _night5 as N5
from . import _r4book as B
from ._r4night import NO

LOC = Spec(entry="loc", exit="open", days=1)
LOO, MOO = Spec(entry="loo"), Spec(entry="moo")
REST = tuple(k for k in B.NIGHT if k != "retail")
THREE = ("retail", "vol", "habit")


def night(D, limit=True, away=0.0, third=False, **kw):
    """The list, close to open. ``third``: names already on the same side of the last two."""
    x = N5.tails(D, **kw)
    if third:
        x = np.where(N5.runs(D, x) == x, x, 0)
    return N5.at_close(D, x, limit, away)


def turn(D, limit=True, away=0.5, **kw):
    """Yesterday's list the other way round, open to close."""
    return N5.at_open(D, -N5.ago(D, N5.tails(D, **kw)), limit, away)


def again(D, kind="again", limit=False, side=0):
    """The turn for names on the list two evenings running (``again``) or for the first evening (``first``);
    ``side``: only our purchases (1) or sales (-1)."""
    x = -N5.runs(D, N5.tails(D), kind)
    return N5.at_open(D, x if side == 0 else np.where(x == side, x, 0), limit)


def bill(D, share=1, traded=True, parts=B.NIGHT, clean=True, pair=None):
    """The turn's sales by yesterday's short share (``share`` 1 top, -1 bottom third) and by whether the name
    traded from 07:20 to 09:25. ``pair``: those with a partner outside the list (``list``), or the partners
    (``outside``): traded before the open, same third, log volatility within 0.2, expected gap within half
    a usual night."""
    x = N5.tails(D, parts, clean=clean)
    use = D.pre["member"] & ~D.early[:, None] & (N5.receipt(D, clean) == share)
    pre = N5.last_pre(D)
    use &= np.isfinite(pre) == traded
    a = use & (N5.ago(D, x) > 0)
    if pair:
        pool = use & N5.was(np.isfinite(N5.part(D, "vol"))) & (N5.ago(D, x) == 0)
        s, g = np.log(D.pre["sigma"]), ratio(D.resid(ratio(pre, D.pre["pc"]) - 1), D.pre["sig_on"])
        a, b = N5.match(a, pool, [(s, s, 0.2), (g, g, 0.5)])
        a = a if pair == "list" else b
    return N5.at_open(D, np.where(a, -1, 0), limit=False)


VARIANTS = [
    Variant("P5-01", "main: night list, limit at the 15:40 price", night, LOC),
    Variant("P5-01", "control: shuffled list, same limit", partial(night, shuffle=True), LOC),
    Variant("P5-01", "all retail marks used", partial(night, clean=False), LOC),
    Variant("P5-01", "without the retail part", partial(night, parts=REST), LOC),
    Variant("P5-01", "half a usual move better", partial(night, away=0.5), LOC),
    Variant("P5-01", "at market", partial(night, limit=False), NO),
    Variant("P5-02", "main: turned at the open, limit half a night from fair", turn, LOO),
    Variant("P5-02", "control: shuffled list, same limit", partial(turn, shuffle=True), LOO),
    Variant("P5-02", "at market", partial(turn, limit=False), MOO),
    Variant("P5-02", "control: shuffled list, at market", partial(turn, limit=False, shuffle=True), MOO),
    Variant("P5-02", "all retail marks used, limit", partial(turn, clean=False), LOO),
    Variant("P5-02", "without the retail part, limit", partial(turn, parts=REST), LOO),
    Variant("P5-02", "without the retail part, at market", partial(turn, parts=REST, limit=False), MOO),
    Variant("P5-02", "retail, volatility and habit only, limit", partial(turn, parts=THREE), LOO),
    Variant("P5-03", "main: repeaters, at market", again, MOO),
    Variant("P5-03", "control: first-timers, at market", partial(again, kind="first"), MOO),
    Variant("P5-03", "repeaters, our sales", partial(again, side=-1), MOO),
    Variant("P5-03", "control: first-timers, our sales", partial(again, kind="first", side=-1), MOO),
    Variant("P5-03", "repeaters, our purchases", partial(again, side=1), MOO),
    Variant("P5-03", "control: first-timers, our purchases", partial(again, kind="first", side=1), MOO),
    Variant("P5-03", "repeaters, limit", partial(again, limit=True), LOO),
    Variant("P5-03", "control: first-timers, limit", partial(again, kind="first", limit=True), LOO),
    Variant("P5-03", "the evening order: on the list a third time, limit", partial(night, third=True), LOC),
    Variant("S-03", "main: traded before the open, short share high", bill, MOO),
    Variant("S-03", "control: short share low", partial(bill, share=-1), MOO),
    Variant("S-03", "control: not traded before the open", partial(bill, traded=False), MOO),
    Variant("S-03", "control: volatility part alone", partial(bill, parts=("vol",)), MOO),
    Variant("S-03", "with a partner outside the list", partial(bill, pair="list"), MOO),
    Variant("S-03", "control: the partners outside the list", partial(bill, pair="outside"), MOO),
    Variant("S-03", "all retail marks used", partial(bill, clean=False), MOO),
]  # fmt: skip

DIFFS = [
    ("P5-01 main: night list, limit at the 15:40 price", "P5-01 control: shuffled list, same limit"),
    ("P5-02 main: turned at the open, limit half a night from fair", "P5-02 control: shuffled list, same limit"),
    ("P5-02 at market", "P5-02 control: shuffled list, at market"),
    ("P5-03 main: repeaters, at market", "P5-03 control: first-timers, at market"),
    ("P5-03 repeaters, our sales", "P5-03 control: first-timers, our sales"),
    ("P5-03 repeaters, our purchases", "P5-03 control: first-timers, our purchases"),
    ("P5-03 repeaters, limit", "P5-03 control: first-timers, limit"),
    ("S-03 main: traded before the open, short share high", "S-03 control: short share low"),
    ("S-03 main: traded before the open, short share high", "S-03 control: not traded before the open"),
    ("S-03 with a partner outside the list", "S-03 control: the partners outside the list"),
]  # fmt: skip
