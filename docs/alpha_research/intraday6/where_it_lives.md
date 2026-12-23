# Where do our trades live?

*2026-12-23. 2012-2017 only; nothing later was opened. Bp per dollar traded, gross unless it says net. Tools: `data/research/intraday/r6/tools/`
(`where_it_lives.py` with the plan and the forecast written first, `where_study.py`, `where_check.py`, `where_f456.py`). Trades: `rules/f456_where_it_lives.py`.*

## In short

1. **Retail share is not a common law.** It fails the first half, and peer trades lean the other way. It shows after rating changes and bad news; the four other news trades looked at do not have it.
2. **No restriction of the universe makes the dear trades worth it.** Cutting on the half-spread lifts none of them above cost either.
3. **One pattern survives and is not eaten by costs: trades on a name's own news, entered in an auction, earn more in small names.** It makes good trades better per
   dollar; it doesn't rescue bad ones, and the small names fill only 15 to 60% of a $25,000 order.

## How it was done

Ten slow traits, known the evening before, ranked within the session among the 2,000 names. From 173 older theses one variant each, the one with the most trades.
31 that lose gross were left out, as was the source of the retail finding, those with under 500 trades and those that repeat a larger one. **61 theses** remain, split by lot into
two halves (32 and 29). A pattern is *found* in half A with |t| of 2.5 and 65% of the theses on its side; it *survives* with |t| of 2 and 60% in half B. Errors are summed by
session over all theses. Of 100 traits drawn by lot none survives over all theses, so the errors are honest. Retail share is missing for 19% of the name-sessions (tick pilot).

## Retail share: top less bottom third

| kind | forecast | half A | half B | both | t |
|---|---|---|---|---|---|
| all | | 2.0 (t 3.6, 62% on its side) | 4.4 (t 7.6, 83%) | 3.1 | 7.7 |
| reversal | +8 | 1.4 | 1.3 | 1.3 | 2.7 |
| continuation | +5 | 1.7 | 2.4 | 2.1 | 2.0 |
| news | +15 | -0.9 | 14.6 | 9.0 | 4.9 |
| peers | +10 | -3.6 | 1.0 | -1.5 | -1.4 |

The forecast was far too high; only "more on shorts" was right (3.5 against 1.4 on longs). The news figure hangs on NE65: without it and NE37 it is 1.9 (t 0.9). Seen
afterwards, by thirds: rating changes EV122 -10 / -1 / 20, NE65 8 / 19 / 57, 3% down with news CF11b -5 / 36 / 94. These share many of the same events: one family, not many confirmations.

## The other traits: top less bottom third, all theses

| trait | half A | half B | both, gross | net | verdict |
|---|---|---|---|---|---|
| half-spread | 4.9 | 6.0 | 5.4 (t 8.7) | 0.8 (t 1.3) | survives, eaten by its cost |
| volatility | 4.0 | 4.4 | 4.2 (t 8.9) | 2.2 (t 4.6) | survives, but only because such names move more: nothing per unit of volatility |
| price | -3.3 | -3.9 | -3.6 (t -7.8) | -2.2 (t -4.7) | survives, small |
| share of volume in the auctions | -2.1 | -2.2 | -2.2 (t -5.3) | -1.2 (t -2.8) | survives, small |
| dollar volume | -2.2 | -4.4 | -3.2 (t -4.5) | 0.3 (t 0.4) | fails half A |
| explained by sector and market | -1.8 | -1.1 | -1.5 (t -3.6) | -0.5 | found, lost |
| short share, news count, distance to results | | | under 1 | | nothing |

By kind, net of cost: reversal trades have no trait that survives. Continuation is worse in wide spreads (-8.1, -6.3), which is only the cost. Peers have none.

## The one that is left: news trades and size

Largest less smallest third by dollar volume: half A -13.6 (t -3.0), half B -15.5 (t -5.6), both **-14.8 (t -5.9)**, net -14.6. Nine of ten theses have the sign. It holds on longs (-16.8) and shorts (-10.8),
in even years (-13.7) and odd years (-16.3), and per unit of volatility. With volatility and spread held fixed half is left (-7.4, t -2.5). Without NE65 and NE37, whose weights were
fitted on 2012-2017, it is -10.9 (t -4.0): the better number to quote. Price does the same with news but is only size again.

## Does a common restriction rescue what costs too much?

32 theses earn gross but less than their cost. The two best restrictions of half A, imposed on the 15 theses of half B:

| restriction | net gain in A | net gain in B | above cost in B |
|---|---|---|---|
| largest third by dollar volume (best in A) | 1.5 | 0.5 | 0 of 15 |
| tightest third by half-spread (the yardstick) | 1.4 | 0.4 | 0 of 15 |
| top third by retail share (fifth best in A, so not chosen) | 0.7 | 0.8 | 4 of 15 |
| a third drawn by lot | 0.0 | 0.0 | 0.7 of 15 |

These trades miss their cost by several bp. A tighter universe lowers cost and edge together.

## The trades that go on (F456)

Existing trades as they stand, restricted, with the rest of the names as control. Six take the smallest third by dollar volume. CF11b and NE68 take the top third by
retail share; they are the kind of trade that finding came from. Costs are 4 to 6 bp. Fill is the part of a $25,000 order that 10% of the auction takes.

| trade | restricted | t | fill | the rest | fill | difference | t |
|---|---|---|---|---|---|---|---|
| EV111 insiders' purchases, 3 sessions | 96 | 5.3 | 0.35 | 44 | 0.82 | 52 | 2.8 |
| EV39 guidance overnight, next close | 117 | 3.5 | 0.54 | 23 | 0.93 | 95 | 2.7 |
| NE49 stories over 5% of sales, close | 63 | 2.3 | 0.29 | 24 | 0.79 | 39 | 1.4 |
| NE18 results with extras, next close | 64 | 2.7 | 0.34 | 14 | 0.84 | 49 | 2.0 |
| EV122 rating changes, close | 78 | 6.8 | 0.61 | 8 | 0.98 | 71 | 6.1 |
| LK14 releases that read alike, close | 14 | 4.4 | 0.15 | 6 | 0.65 | 7 | 2.3 (dropped: under the 10 set beforehand) |
| CF11b 3% down with news, sold, high retail | 94 | 5.1 | 0.83 | 18 | 0.87 | 77 | 3.4 |
| NE68 8% down with news, sold, high retail | 117 | 4.6 | 0.88 | 40 | 0.90 | 77 | 2.6 |

The t values are too kind: for seven of the eight the thirds had been read before the trade was chosen. In 2017 the difference is negative for EV39, NE49 and CF11b.

## What to do with it, and what not to believe

- **Per dollar, not in dollars.** At $25,000 a trade EV111 earns $78 in small names and $79 in the rest, because the small ones fill a third; NE49 is alike.
  EV39 ($153 against $42), NE18 ($49, $20) and EV122 ($113, $9) earn more. The rest still pays its cost, so small names get the first claim on the capital; don't drop the others.
- **The weakest number is the cost.** The model charges an auction 1 bp whatever its size. In small auctions, where we would be 10% of the volume, it is surely more. Paper trading can measure it.
- Ten news theses are few, and the kinds and thresholds were set by hand, though beforehand.
- Next: the differences in 2018-2021, against the bars in the module. The level of these trades there is no fresh evidence, since they were first seen on 2012-2021.
