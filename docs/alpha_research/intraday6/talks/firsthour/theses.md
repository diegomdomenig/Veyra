# Theses: the first hour (FH)

*Pair "firsthour", 2026-12-22. From the talk in `conversation.md`. All numbers are 2012-2017. "/" means gross / cost in bp. "Nights" are overnight sigmas, "sigma" is the daily one.*

## Read this before ranking

- **No idea here was back-tested.** Forecasts are judgement from tested neighbours. Gross is per trade, cost is a round trip including the hedge.
- **One house.** FH-01, FH-06, FH-08 and FH-10 live on the same effect: an opening (or closing) auction without news that went too far. LL58, TS27 and CF39 do too. Their results don't add up. Our ranking inside the house: 01, 06, 08, 10.
- **Order.** Best first, after the final check (B); two rules without a trade of their own at the end. The ids keep the order of the talk. The check cut FH-02 (smaller prize, only one leg pays), FH-04 (fewer events) and FH-12 (far fewer days): their old numbers in `conversation.md` are wrong.
- **Look at the difference first.** For every idea the first number to read is main minus control, not the main rule's own gross.
- **What we saw of prices after 09:30.** Four flow tests also printed price moves to 09:35 or 09:45: the wall table (`A_wall.py`, to 09:35), the stops and losers (`A_stop*.py`, to 09:35), the households (`A_whole.py`, to 09:35) and the two crowds (`A_wall.py`, to 09:45). For entries at 09:40 or later these are trigger windows. For an entry *in the auction* they are returns after entry, and this touches **FH-08 (its sign was seen to 09:45)** and **FH-13 (its sign was seen to 09:35)**. Neither number is used as a forecast; both ideas need their judgement on 2018-2021 more than the others.
- **Facts found on the way** (flows and opening prices, ranks 1-1000):
  - Household sellers queue: after a fall and a gap down, buys less sells by count are -0.17 at 09:30-09:35, -0.04 five minutes later and zero by 09:40. Household buyers of a riser trickle in all hour (+0.10 falling to +0.05).
  - The wholesaler doesn't pass that on: exchange sweeps from 09:35 to 10:00 are the same whatever households did. **No resting order of ours meets a household inside the session; only the auctions mix us with them.**
  - Stops at the 20-day low: no trace. The same selling comes in names that fell below the low the day before.
  - TS102's loss (-4.9, t -30) is about two ticks (4.1 in ranks 1-200, 5.8 in ranks 1-1000), i.e. mostly our fill rule. Real adverse selection is shown after own news (EV160), not in quiet names.
  - Linked names earn some 85% of their day by 10:30 (LL25 12.5 of 14.8), most of it before 09:35. Own news has a truce from about 09:45 to 10:30 and a second leg after it.

| Id | Idea | Enters / leaves | Gross / cost | Trades a year | Confidence |
|---|---|---|---|---|---|
| FH-01 | The lonely print | 09:45 / 10:30 | 12 / 7 | 390 | medium |
| FH-03 | Sell the way the rule demands | 10:00-10:45 / close | 27 / 3 | 115 fills (of 192) | medium |
| FH-05 | The volume that did not go home | 10:30 / close | 9 / 4.7 | 980 | medium |
| FH-06 | The closing auction's debt | auction / 09:45 | 8 / 4.5 | 890, fewer after news | medium |
| FH-02 | Opening beta | auction / 10:30 | 7 / 4.4 | 1,500 (30 days) | low to medium |
| FH-07 | The index moved alone | auction / 10:30 | 9 / 1.9 | 630 | medium |
| FH-08 | The night went too far back | auction by limit / 10:15 | 10 / 4.5 | 400 fills | medium, sign seen |
| FH-09 | Let the spread halve first | 10:15 / close | 11 / 7.5 | 1,000 | low |
| FH-10 | Sold only by households | 09:40 / 11:30 | 12 / 7.6 | 150 | low |
| FH-04 | The lock shuts | 09:36-10:45 / 60 min | 35 / 17 | 50 | low, few |
| FH-11 | Nobody wants to own ten o'clock | 09:40 / 09:59 | 2 / 0.6 | 57 | low |
| FH-12 | SPY did the moving | 10:30 / 13:00 | 5.5 / 4.7 | 800 (27 days) | low, a test |
| FH-13 | No limit just inside a whole dollar | order rule | +1 on others | - | medium |
| FH-14 | Two shifts | capital rule | 0 | - | medium |

Twelve of fourteen enter or leave inside the session, five do both.

## FH-01 The lonely print

**Story.** A heavy opening auction without news moved a stock away from its sector. Either somebody sent a big order blind, and the price comes back, or there is news that nobody labelled. Neighbours know the difference: among heavy no-news prints, pairs of one two-digit industry lean the same way in 62.5% of cases (12,370 pairs), against 50% by chance. A blind order leaves its siblings alone. The loser is the sender of a market-on-open order; few undo it because news filters say "no news" for both kinds.

**Rule.** Ranks 1-1000, at 09:36. Opening print by 09:33; auction over 1.5x its 20-day norm; residual gap (beta x sector ETF taken off) over 1 sigma; no own news or filing since the last close; not an expiry Friday. *Witness:* if one name has a residual correlation over 0.6 (60 sessions), that twin's residual gap in the same direction; else the median residual gap of the five closest siblings (correlation and text peers), all already open. Lonely = witness under a quarter of the gap. Fade at 09:45, marketable, only where the stock's normal 09:45 spread is under 8 bp. Out at 10:30. Hedge: sector ETF. Equal size, at most 10 a day, largest gaps first.

**Control.** (a) Shared prints: witness over half of the gap. (b) Stocks and witnesses that opened together and parted by the same amount from 09:40 to 10:00: is the *auction* special? **Kill:** lonely less shared under 6, or gross under 9.

**Variants.** Out MOC; five siblings only, no twin; gap over 2.5 sigmas (LL58's own cell).

**Arithmetic.** 12 / 7 (half of 7.4 and of 5.3 in ranks 201-500, 0.6 hedge). LL58 made 52.5 to 10:30 from 09:35, but only beyond 2.5 sigmas and 134 times a year; EV13 made 10.0 at two nights without a witness. Counted with the full rule: 1,245 prints a year without own news, 838 lonely, 244 shared (enough for the control), 390 lonely with a spread under 8 bp in the cost model's first half hour (548, 514, 414, 337, 268, 294 by year). Entering at 09:45 instead of 09:35 gives up part of the fastest ten minutes: LL58 had 44.5 of its 51 by 10:00. Capacity $50,000 a name.

**Data.** Have. **Nearest:** LL58 (no witness, needs extreme gaps), L-10 (late openers priced by siblings), LL83 (lone jumps inside the day, 1.2). New: the witness separates blind orders from unlabelled news among names that opened on time.

## FH-03 Sell the way the rule demands

**Story.** A stock that opens 10% or more below its last close is locked by Rule 201: until the next evening shorts may only be offered above the bid. Everybody who wants to sell without owning must wait to be lifted. So bad news arrives in the price slowly, and the drift lasts all day: Rule 201 names that opened below the level lost 43.7 to the close (TS60, 2,692 trades, cost 20.5), openers at -8 to -10% lost 34.2 from 09:35 (PF45). Both are losses of *buyers* at the market; the mirror trade, a marketable short, is what the law forbids on a locked name.

**Rule.** Ranks 1-1000, own news or filing since the last close, open at or under -10% against the last close (`ref`). From 10:00 to 10:45 a short offer at the midpoint, at least one cent above the bid, re-priced every five minutes. Engine: a sell limit at the last trade plus half the normal spread, filled only when a later bar trades through it. Never chased. Out MOC. Hedge: sector ETF once filled.

**Control.** Opens 7-10% down with news, not locked (179 a year), same offers; compare per sigma. **Kill:** under 15 on fills, or no better than the control per sigma. **Report:** the share filled, and a second line in which unfilled names count as zero.

**Variants.** Offers from 10:30 to 11:15 (after the truce); ranks 1001-2000 (255 a year).

**Arithmetic.** 27 / 3 (closing auction 1.2, hedge 1, borrow 0.8): we assume that being lifted costs a third of the 40. 192 events a year (79 in ranks 1-500), about 115 fills. Capacity $50,000. Weak spot: fills select the names that bounce; hard-to-borrow names must be left out.

**Data.** Have. **Nearest:** S-09 (the last free order, in the opening auction), NE68 (market-on-open), M-01 (when the lock ends). New: a legal, spread-free entry after the lock.

## FH-05 The volume that did not go home

**Story.** After news before the bell, households and day traders trade the first half hour and leave: relative volume falls to 0.78 of the first half hour's (0.95 without news). Institutions decide in the morning meeting and are told to stay out of the opening. When a story's volume *holds* at 10:00-10:30 while the price stands still, somebody has begun an order that needs the day.

**Rule.** Ranks 1-1000, own event before the open, gap over 1 night. At 10:30: relative volume of 10:00-10:30 (against the slot's own 20-day norm) at least that of 09:30-10:00, *and* price within 0.3 sigma of its 09:45 price. Follow the *gap*, marketable at 10:30, out MOC. Hedge: sector ETF.

**Control.** (a) Same gap, price equally flat, volume decaying (about 2,500 a year). (b) No-news gaps with both conditions (3,000 a year even with both sorts met): must earn nothing. **Kill:** main less (a) under 4.

**Variants.** *Sorts inside the main rule, not filters:* average ticket against its norm; retail share against the first half hour (345-483 a year have both). Out 15:30.

**Arithmetic.** 9 / 4.7 (half of 5-7 at 10:30, 1.2, 0.5). Support: EV12 -0.8 to 10:30 and 16.1 to the close; FT1 keeps 8 of 21 after 11:00. Against: EV54 6.3 at t 1.7, TS37 1.4. 980 a year (830-1,060). Capacity $100,000.

**Data.** Have. **Nearest:** EV54, TS37, TS48 (direction of price or flow). New: a hand-over of the tape, read from volume alone while the price is still.

## FH-06 The closing auction's debt

**Story.** A closing auction over 4x normal that pushed the price is an index or fund order without an opinion. It comes back, but the night repays only 18% at the median in ranks 1-500, and 62% of the names have repaid less than half at the next opening. The rest is paid in the opening auction's own liquidity and the first minutes: TS89 earned 4.2 from the open to 10:30 and -0.2 from 09:35.

**Rule.** Ranks 1-500. Yesterday: closing auction over 4x its norm and a move of over 0.15 sigmas from 15:50 to the print. At 09:27: residual move since the close (last pre-market price; beta x sector ETF where the stock has not traded) has repaid less than half; no own news. Market-on-open against the displacement. Out at 09:45 in names with a 09:45 spread under 6 bp, else MOC. Hedge: sector ETF.

**Control.** Same auctions, already repaid. **Kill:** paid and unpaid earn alike, or gross under 6. Report the 43% that went further the wrong way apart: some closes were informed.

**Variants.** All out at 10:30; only names between 0 and half repaid.

**Arithmetic.** 8 / 4.5. CF23 faded all of them: 6.7 to 10:30 (t 5.6, six years of six) at 8.6. 890 a year before names with own news are taken out, bunched on index dates: judge by days. Names whose 09:45 spread is over 6 bp (about 40% of ranks 1-500) leave at the close, where TS89 has 3.5 at t 0.8. Capacity $100,000.

**Data.** Have. **Nearest:** CF23, TS89, FL13 (never run). New: the unpaid part as selector, and leaving at 09:45.

## FH-02 Opening beta

**Story.** Some stocks habitually open having taken only part of the index's overnight move, because nobody quotes them against the index at 09:30. The habit repeats. Sorted on the last half year, the lowest fifth opens with a beta of 1.02 and realises 1.19 over the next half year; the highest fifth 1.21 and 1.20. A third of the raw deficit was error in the trailing beta, two thirds are real. Those who sell the laggards at the open on an up morning look at the stock's own last price.

**Rule.** Ranks 1-500. Trait at the end of each half year: slope of the overnight return on SPY's over the last 126 sessions, less realised daily beta over the same sessions. On mornings when SPY's 09:27 price is over 1.5 normal nights (60 sessions) from the last close, about 30 days a year: market-on-open, buy the 50 names with the largest deficit (sell them when SPY gaps down). Leave out names with own news. Hedge: SPY for the basket's realised beta, in the same auction. Out at 10:30.

**Control.** The same long-short on mornings after an SPY gap under a quarter night: must be zero. If it earns there, it is only the day's co-movement. **Kill:** gross under 6, or main less control under 3.

**Variants.** Out MOC (cost 3.5); gaps over 1 night (64 days, 3,200 trades, prize 11.8); hedged by the 50 names with the smallest deficit instead of SPY.

**Arithmetic.** 7 / 4.4 (auction 1.2, half a spread at 10:30 2.2, SPY 1). *Corrected in the final check:* the talk's 15 bp was measured against the trailing beta. Against the beta that is realised afterwards the print misses, by tenths of the trait: 11.8, 5.7, 4.5, 3.8, 2.4, 3.5, 1.8, 0.0, 0.7, -3.2 bp at SPY gaps over 1 night; 15.4 in the lowest tenth over 1.5 nights; 19.2 over 2 (16 days a year). So only the lowest tenth has something to win, the other leg of a long-short earns nothing and would halve the gross. Half of 15.4 must arrive by 10:30, or the idea is under water: that is the open question. LL8 found 5.7 from 09:35 and paid 14.2. Capacity $100,000 a name.

**Data.** Have. **Nearest:** LL8 (each morning's shortfall, marketable at 09:35). New: a slow trait, known the day before, both legs in the auction. In ETFs the deficit doesn't exist (HYG 0.37 to 0.39, KRE 1.07 to 1.01), so there is no ETF version.

## FH-07 The index moved alone

**Story.** Between 08:30 and 09:25 many people trade the index and few trade anything else; the move is partly given back after the bell (PF43: 8.0 / 1.9, 5.9 on every day). A move that bonds confirm is news about growth. A move that bonds don't share is index traders among themselves.

**Rule.** SPY, QQQ, IWM. At 09:27: move from 08:30 to 09:25; take off the part explained by TLT's move in the same window at their 60-session beta. Fade the rest: market-on-open, size = unexplained move over its 60-session norm, capped at 2, zero under 0.25. Out at 10:30. No hedge.

**Control.** The *explained* part traded the same way; the 07:30-08:25 move (PF43: 1.0). **Kill:** weighted by the unexplained part it earns no more per unit of risk than PF43 unweighted.

**Variants.** USO as second witness; XLE less USO's part and GDX less GLD's, both faded.

**Arithmetic.** 9 / 1.9 per unit weight, about 210 days x 3 funds, but one bet a day. Noise is 45 bp a day: a difference of 3 can't be proven in four years. So this is a *weight on PF43*, not a new trade. Capacity large.

**Data.** Have (TLT trades before the open on 97% of days; HYG and KRE don't, which rules them out as witnesses). **Nearest:** PF43, TS14, LL100. New: the witness.

## FH-08 The night went too far back

**Story.** A stock rose yesterday and opens clearly lower without news (or fell and opens higher). The tape after the bell shows no crowd behind such a gap: after a rise and a gap down, households sell little (-0.013 by count, against -0.094 after a fall) and everybody else is balanced. The night's few orders undid the day; the people of the day resume.

**Rule.** Ranks 1-1000, no own news. Yesterday's residual return over 1 sigma; indicated residual gap at 09:25 against it by over 1 night. Limit-on-open against the gap, 0.3 nights beyond the 09:25 fair price (last close, beta x sector ETF, own pre-market trades where there are any). Out at 10:15 in names under 8 bp, else MOC. Hedge: sector ETF once filled. FH-13 applies to the limit.

**Control.** The same gap and limit after a day in the *same* direction. **Kill:** difference under 4; without it this is TS27 with a sort.

**Variants.** Market-on-open; all out MOC; yesterday's move without news only.

**Arithmetic.** 10 / 4.5. TS27: 10.6 at two units over all gaps (t 3.4); TS26, entered late: 0.6. 1,067 gaps a year (592 down after a rise, 475 up after a fall), about 400 fills. Capacity $50,000.

**Data.** Have. **Nearest:** TS27, FL28, TS5's variant in ETFs (0.6), CF23. New: yesterday's direction decides. **Sign seen to 09:45, see the top.**

## FH-09 Let the spread halve first

**Story.** Opening-range breakouts in names in play earn 17.7 to the close and pay 15.3 (TS30, no stop). Nearly all of the cost is the spread of the first half hour, while most of the gain comes later (5.2 by noon with a tight stop, 8.0 by the close) and an entry one minute later loses nothing. Who pays: those who fade a stock with an unusual morning.

**Rule.** TS30's list: price over $10, the 20 names a day with the highest relative volume in 09:30-09:35, over 3x, first break of the five-minute range by 10:15. No order then. At 10:15: if the price is still beyond the broken edge and the stock's normal 10:15 spread is under 14 bp, enter with the break, marketable. Out MOC. No stop. Hedge: SPY.

**Control.** The same names entered at 09:45 at the same assumed cost: how much gross does waiting lose? And names back inside the range at 10:15: must earn less. **Kill:** gross under 9.

**Variants.** Ranks 1001-2000 only; without news only (with its tight stop TS30 made 11.2 without news, 6.8 with); entry 10:30.

**Arithmetic.** 11 / 7.5 (half of 12-13 in ranks 1001-1500, 1.2, 0.5). Ranks 1-1000 alone made 1.9, so it needs the smaller names. About 1,000 a year. Capacity $25,000.

**Data.** Have. **Nearest:** TS30, PF44, FT33 and PF58 (wait for the spread; not run). New: only the clock, so this is a rescue, not a discovery.

## FH-10 Sold only by households

**Story.** Owners of yesterday's loser decide overnight and sell at the bell. The queue is empty after five to ten minutes. If nobody else is selling in those minutes, the fall had no other author.

**Rule.** Ranks 1-1000. Yesterday under -1.5 sigmas, gap down over 0.7 nights, no own news since the close. At 09:35: retail buys less sells by count under -0.15 (at least 10 prints, `retail_ok`), non-retail signed volume not negative; siblings not down with it (FH-01's witness). Buy at 09:40, marketable, spread under 10 bp. Out at 11:30. Hedge: sector ETF.

**Control.** Same names and gap where the others sell too. **Kill:** difference under 5.

**Variants.** Out MOC; bought by limit-on-open from the evening's list without the flow condition.

**Arithmetic.** 12 / 7.6. Thin: 152 a year before the witness (87-226), 103 of them in ranks 1-500. Against it: non-households go on selling yesterday's worst tenth until 10:30, and households explain only about 4 bp of the first five minutes. Capacity $50,000.

**Data.** Have; the tick pilot disturbs late 2016 to 2018. **Nearest:** TS96 (22.8 / 18.2, waits until 10:00, falls of 3 sigmas), PF28, F-07. New: the queue's clock and the condition that households sell alone.

## FH-04 The lock shuts

**Story.** The other door of the same law. A stock that opened above the level and *falls through* -10% loses, at that second, every seller who doesn't own it. Buyers of the bounce are paid by the last short sellers and by holders in a hurry.

**Rule.** Ranks 1-1000, opened above -10%, no own news, not locked from yesterday. First minute between 09:36 and 10:45 with a trade at or under -10% against `ref`. Buy at the start of the next minute, marketable. Out after 60 minutes. Hedge: sector ETF. The witness (five siblings' median move since the open under a third of the stock's) is a sort inside the rule, not a filter: there are too few events.

**Control.** (a) Names already locked from yesterday that touch -10% again: the law changes nothing there. (b) First touch of -8.5% without -10% within the next five minutes. **Kill:** gross under 25, or no better than (a).

**Variants.** Out MOC; ranks 1-2000 at their own cost.

**Arithmetic.** 35 / 17. TS60: 41.5 after 60 minutes (t 5.1) at 28.3 over all ranks; to the close 72.7 against 37.3 for its placebo. Counted with the full rule: 50 events a year (29, 23, 50, 79, 96, 20), 30 of them with the witness. (72 in the talk still held names locked since yesterday.) At some 250 bp of noise a trade, 300 events have an error of 14: it can confirm TS60 in cheaper names, not prove the law by itself. Clustered in 2015-16: judge by days. Capacity $25,000.

**Data.** Have. **Nearest:** TS60, FL66. New: the witness, the hour, and the already-locked control that isolates the law. FH-03 and FH-04 are two ids for one mechanism.

## FH-11 Nobody wants to own ten o'clock

**Story.** Buyers step back until a 10:00 figure is out; whoever holds through the wait is paid as uncertainty resolves. Published: the S&P earns about 9 bp from the previous close to 09:55 before ISM reports (Hu, Pan, Wang and Zhu, "Premium for heightened uncertainty").

**Rule.** SPY. Days with a 10:00 figure known in advance: ISM manufacturing with construction spending (first business day), ISM services (third), consumer sentiment, job openings, new home sales. Buy 09:40, sell 09:59, always.

**Control.** (a) The first business day's neighbours (-1, +1, +2) in the same minutes, because ISM day is also the turn of the month; (b) the same days from 10:30 to 10:49; (c) days without a figure. **Kill:** under 1.5, or (a) equal.

**Variants.** From the previous closing auction to 09:58 (the paper's window; noisy); ISM days only.

**Arithmetic.** 2 / 0.6. 57 days a year (45 in our release table, the rest by calendar rule). 19 minutes have about 18 bp of noise, so 340 days give an error of 1: a weak test by construction. Capacity large.

**Data.** Have; ISM services dates must be built from the calendar. **Nearest:** EV141, EV143, LL18 (after the figure or all day). New: only the wait is owned.

## FH-12 SPY did the moving

**Story.** When baskets push the index, stocks are hit by their weight and not by their depth; what differs between them is impact, not opinion.

**Rule.** At 10:30: SPY's move from 09:45 over 1 normal 45-minute move (60 sessions), *and* no new extreme in its last ten minutes (the baskets are done). Ranks 1-600, normal spread under 6, no own news. Residual since 09:45 against the sector ETF and the closest peers; the 5% at each end, against the move. Out at 13:00. Hedge: SPY for the net.

**Control.** Same ends on days when SPY stood still; residuals measured since the open. **Kill:** under 5, or no gap to the quiet days.

**Variants.** Out MOC; SPY over 1.5 normal moves without waiting (32 days a year, PF6's own state).

**Arithmetic.** 5.5 / 4.7. PF6's *control* made 7.6 (t 7.4) at 13:00 on days when the market had moved, read afterwards. The nearest direct tests are weaker: LL64 4.2 (t 1.6), after falls 7.5 (t 2.6); LL78 2.0. A test more than a trade. *Corrected in the final check:* the talk's 170 days a year were a slip. SPY moves over 1.5 normal ones on 32 days, over 1 on 68; with no new extreme in the last ten minutes 9 and 27 remain. 27 days x 30 names. Few days, so four years can't settle it alone. Capacity $100,000.

**Data.** Have. **Nearest:** PF6, LL64. New: the hour, the residual without the open, waiting for the push to end.

## FH-13 No limit just inside a whole dollar (order rule)

**Story.** Heavy auctions stop at whole dollars: gaps with an auction over 3x print at exactly .00 in 10.4% of cases (chance 1%, neighbouring cents 1.0%), 13.5% at 8-16x. Walls of old limit orders stand there. A print that stops *short* of the dollar tends to fall back; one *at* it does not. A sell limit at .98 is filled by exactly the prints at .00.

**Rule.** Every limit-on-open order of ours (TS27, FL28, L-04, FH-08) whose price lies from ten cents inside a whole dollar up to the dollar itself moves to two cents past it (sales: from .90-.00 to .02; purchases mirrored). Price over $10. FH-01 leaves out prints at .00.

**Control.** TS27's fills at .00 against its fills .02-.09 past the dollar; the same shift at $x.37. **Kill:** no difference of 5 between the two kinds of fill, or $x.37 does as well.

**Arithmetic.** Touches one heavy print in ten; +1 bp on the parent at best, no cost. **Data.** Have. **Nearest:** FL80, TS52 (touches inside the session, failed). New: the auction proves the wall by clearing on it. **Sign seen to 09:35, see the top.**

## FH-14 Two shifts (capital rule)

**Story.** Linked names have earned 85% of their day by 10:30, own news earns its second leg afterwards. From 10:30 to the close the peers use risk for some 2 bp.

**Rule.** First shift: peers (NE60, LK48, LL25) from the opening auction to 10:30, ranks 1-500. Second shift: own news (FH-05, FH-09) from 10:30 to MOC on the freed risk. Net both at 10:30.

**Control.** A random half of the first shift held to MOC. **Kill:** gross per unit of risk rises by less than 15%.

**Arithmetic.** No new gross. Leaving costs about 2.5, what the remaining hours paid (LL25 2.3, NE46 2.5); the gain is risk. **Data.** Have. **Nearest:** L-09, PF38.

## Rejected, one line each

- **Stops wake at the bell** (both openings): the same household selling in names whose stops were gone since yesterday; no stop effect at the 20-day low.
- **Stand where the queue arrives** (bid at 09:31-09:37): half the queue is filled in the auction, the rest goes to wholesalers and never reaches an exchange bid. Rest of it: FH-10.
- **Sell to the trickle** (offer to household buyers of risers): same reason, no counterparty.
- **Cover when the crowd goes home:** buyers of risers don't go home in the hour, and the price falls while they buy.
- **Same gap, two crowds:** the tape shows no sellers behind gaps down after a rise; the story was wrong, its opposite became FH-08.
- **Follow at the wall:** prints at .00 carry larger gaps; matched, no net move.
- **The print's address as a trade:** the stop lies inside the noise; survives as FH-13.
- **Common household imbalance to SPY:** correlation with SPY's later flow -0.07, 0.01, 0.05.
- **The textbook's shopping list** (trades quant books owe this morning): no footprint in the tape at decile crossings.
- **Opening receipts as a sort of the opening deficit:** no slope in any size group.
- **ETFs asleep at the bell, HYG's lag:** ETFs open fully priced. **Limit-on-open in ETFs, plain gap fades:** on every desk's list.
- **The rotation before breakfast** (QQQ and IWM against SPY): the pre-market difference is 5-7 bp a day; its fade can't pay four legs.
- **The peer's bid that knows the leader:** large linked names lose 1.9 after 09:35, small ones cost 33-57.
- **Twins that open apart** as a pair: the second leg costs 7 and hedges 20%; the twin became FH-01's witness.
- **Opening stop orders in ETFs:** TS102's mirror is a fill-rule artefact.
- **The truce ends at 10:30** (gap survived the hour): follows a first-hour move, which loses (LL78 -2.4). What was left is FH-05.
- **Count of reasons for a rich open, the transition list, the auctions' common error, the shut door's neighbour:** covered by S-01, P5-02, FH-01, or too small.
- **Evening moves taken back by the morning** (NE42's control, 25-42 bp the other way): real enough to look at, auction to close, 50-200 a year; belongs to the overnight areas.
- **The gap into empty air** (cost basis), **shorts are the buyers at the bell:** not argued through; the second needs short interest, which starts in 2018.
