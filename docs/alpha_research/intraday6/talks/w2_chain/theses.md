# Theses: moves that come in groups (CH)

*Pair "w2_chain", 2026-12-23. From the talk in `conversation.md`. "/" means gross / cost in bp, round trip, hedge included. T: from the tables 2012-2017. S: our looks into the trade store (four, all by A, listed at the end). C: our counts of events,
volumes and prices **up to** the decision. Nothing here was back-tested. Forecasts are judgement.*

## What we learned about finding 3 before any new idea

- **The headline is a hedge.** The fourth and later faller of an industry earns 57.5 against the *sector* fund and 14.8 (t 1.3) against its *own* fund; the first three 34.1 and 31.5 (T, F403). So the later names are not the better stocks; that they are worse isn't shown either (the difference, 16.7, has an error near 15: t 1.1). About 43 of the 57.5 were XBI
  against XLV and XOP against XLE, on 124 days, 59 effective ones (C); the 57.5 is 19.2 without its six best days. The standard error of the 43 is near 21.
- **There is no chain in time.** 41% of the gaps between fallers of one industry are under ten minutes; minutes drawn from the same day's touches give 42% (C). A common factor sinks and the names cross -8% in the order of beta and noise.
- **There is no seller in sight.** At the fourth break XBI has traded 1.15 times its norm, XOP 1.31 (C). Pairs that fall together share top holders 1.24 times as often as chance, pairs that *rise* together 1.30 (C). So nobody pushes; nobody stands in the way. Then
  there is no "done" to wait for, which is why every clock lost.
- **What seems to be paid is variance.** At a fixed 2.5 deviations a fade earns 1.3 / 3.5 / 3.2 / 12.8 / 10.8 / 35.5 as daily sigma goes from under 1% to over 4.5%, cost 4.9 to 12.0 (S). Herd risers have 1.39 times the squared sigma of the others (C); 29.9 x 1.39 = 41.6 against 43.9 measured (T, LD-12; approximate, as LD-12 defines its herd by text peers and we by industry). **Every comparison of groups below must be read at equal sigma.**
- **The buyer by analogy isn't there.** Followers of a leader with news have a retail share of 0.99 of their norm up to the touch, silent risers without a leader 1.02, risers with news 1.06; their volume is 1.27 / 1.45 / 2.43 times normal (C, to September 2016). Four joint stories in 300 followers.
- **A herd is two industries:** of 1,090 herd fallers in ranks 1-1000, 631 are drugs and 299 oil; 2015-16 hold 73% (C).

At least CH-04, 05, 06, 08 and 09 are mostly **tests**: they decide what the rest of the reversal book may believe.

| Id | Idea | Enters / leaves | Gross / cost | Trades a year | Confidence |
|---|---|---|---|---|---|
| CH-01 | The bid with the right ruler | resting bid in session / closing auction | 50 / 6 | 450 | medium |
| CH-02 | Let the silent riser sleep: LD-12 left at the next open | in session / next open | 39 / 13 | 236 | medium |
| CH-03 | Three to a family | in session / closing auction | 32 / 15 | 330 | medium |
| CH-04 | Gross or net? | 13:00 / closing auction | 6 / 5.5 | 3,900 | medium, a test |
| CH-05 | The book's debt, paid in the fund | 12:31 / closing auction | 5 / 5 | 306 | low to medium, a test |
| CH-06 | The ladder | in session / closing auction | 20 / 6 | 47 | low, a measurement |
| CH-07 | Born on 28 May 2015 | 15:30 / closing auction | 8 / 4 | 150 (from June 2015) | medium |
| CH-08 | The faller nobody can see | in session / closing auction | 9 / 14 | 140 | a judge, not a trade |
| CH-09 | Leader and follower, both ways | in session / closing auction | 25 / 14 | 100 | low, a control pair |
| CH-10 | The wild riser at a fixed clock | 13:00 / closing auction | 16 / 12 | 410 | low to medium, a check on LD-12 |

All ten enter inside the session. CH-07 is the wild one. **Order of testing:** CH-01 (pays most, its parent is coded), CH-03 with CH-08 (one table of touches with own part and sigma), CH-02 with CH-10 (LD-12's trades), CH-04 with CH-05 (one table of silent tails), CH-06, CH-07, CH-09.

Definitions. *Item*: any story or 8-K since the last close. *Silent*: none by the decision. *Own fund*: XBI for SIC 2833-2836 and 8731, XOP for 1311, 1381, 1382 and 1389, else the sector fund, at the name's own 60-session beta (`own_fund` of F407). *Touch*: first minute from 09:45 at 8% beyond the last close, opened within 4% on that side.
*Unit*: daily sigma x sqrt(0.6 x share of the session gone).

## CH-01 The bid with the right ruler

**Follows from** 3 and 11. **Contradicts, if it fails:** that the group, not the name, fills the bid.

**Story.** PX-06's repair earns 47.2 / 5.9 with bids that rest from the touch of -8.5%. Its flaw: priced at the market, the filled names earn -23 and the unfilled 82 (T, F404). Its fair value moves with the *sector* fund. For a drug developer that is XLV. When XBI slides 1% in ten minutes the bids stand still in all fifteen fallen names and all are hit. The one who pays then
is us. With the right ruler the bid is only hit by an owner in a hurry, who pays for being quick.

**Rule.** PX-06's repair unchanged (ranks 1-2000, touch of -8.5%, silent, as in F404; from two minutes after it to 15:15 a buy limit good for one minute at fair value less 1.5 units, renewed every minute; first fill only; closing auction), with two changes: fair value moves with the own fund; the hedge is the own fund. Each fill is marked by the 15 minutes before it: *group* if beta x the own
fund's move makes up at least a quarter of the stock's fall from its price 15 minutes earlier to our bid, else *own*. $12,500 a name, at most five per industry and day.

**Control.** (a) Filled less unfilled at the market, in drugs and oil, old ruler against new: on the **same touches**, -105 must shrink by a third. Some gap always remains, as any bid is filled by those that go on falling: only the change counts. (b) The other industries, where nothing changed. (c) Own against group fills. **Kill:** (a) fails, or gross under 30.

**Variants.** Group fills refused: the bid is withdrawn for five minutes when the own fund has moved a quarter of the way.

**Arithmetic.** 50 / 6 (half a spread saved on entry; auction 1.2; XBI or XOP 2). 2,689 fills in six years before (T), about 450 a year. Drugs and oil are 43% of the silent touches in ranks 1-1500 (2,863 of 6,735; C), so the change concerns some 1,100 fills; the gap has an error near 20 per ruler, less for the difference on the same touches. As in F404 the bid earns less per *wanted* dollar than buying every touch at the market (net $28,800 against $38,200 a year) and twice as much per dollar used. Capacity $100,000 a day. **Data.** Have. **Nearest:** PX-06 (47.2 / 5.9): other ruler, and a label for each fill.

## CH-02 Let the silent riser sleep

**Follows from** 1 and 4. **Contradicts, if it fails:** that a move without a word gives back by night.

**Story.** A stock that rose hard without a word has no reason for anybody to buy it in the evening. Speakers go on by night (12.0, T), the silent don't (0.5 for both signs together). The five largest rises of a session since the open (8% or more at 15:40), all reasons mixed, lose 9.3 by night (T, t -2.1); speakers are among them, so the silent ones must lose more. LD-12 sells silent risers and leaves in the closing auction; leaving in the next opening auction costs the same.

**Rule.** LD-12 as tested (F450: ranks 1-1500, silent, at least four text peers with prices, up three daily deviations and 5% net of SPY since the open, opened within 3%, 10:00 to 15:00, sold; own fund; out at the next item of its own). At 15:40: still silent and still over one daily deviation up: keep the position, with its fund, to the next opening auction (market-on-open, in by 09:28). Otherwise the closing auction. An item in the evening: out in the opening auction anyway. Half a ticket
($12,500), at most five a night.

**Control.** The night leg alone, against (a) risers of the same size that spoke today, (b) silent names of the same sigma that stand within one deviation, (c) silent *fallers*, reported apart (PF45: 39.1 at the close, 35.4 at the next open). **Kill:** the night adds under 4, or (b) loses as much by night (then it is a discount for wild stocks, not for silence).

**Variants.** The same extension on PF45's mirror (up 8%, sold; 19.8 / 13.9, T). Kept only where the last half hour did not fall.

**Arithmetic.** 34.2 + two thirds of 8 = 39 / 13. 1,417 trades in six years (T), 236 a year; perhaps two thirds are kept. The night of a name with a 4% sigma is about 250 bp: the standard error of the added leg is 8, so the total decides the trade and the added leg only its exit. **Risk:** a takeover in the evening, one tail a year. Borrow is assumed. **Data.** Have. **Nearest:** LD-12, SH-10 (evening row), WC-02
(falls, dead).

## CH-03 Three to a family

**Follows from** 3. **Contradicts, if it fails:** that only the own part of a fall comes back in the stock.

**Story.** The first names of an industry to fall 8% fell by themselves (own part -6.2% in drugs), the later ones with their fund (own part -3.0%, fund -4.5%; C). Only the own part belongs to somebody who was in a hurry in that stock. A buyer who takes all fallers pays a stock's spread for an industry's move.

**Rule.** PF45 (ranks 1-1000, over $10, opened above -4%, silent, touch of -8% from 09:45 to 15:00, bought five minutes later, closing auction), hedged with the own fund. Skip a name if three names of its 3-digit industry (ranks 1-2000, items allowed) have broken before it in the session. Size by own part: full at 5% or more, half at 3-5%, none under 3%.

**Control.** The skipped names, same hedge (14.8 as tested). Count against own part: they disagree often enough to be told apart. Drugs and oil, silent, ranks 1-1000 (C): first three with own part 5% or more 226, 3-5% 124, under 3% 87; later ones 85, 189, 280. The 85 and the 87 decide: if the 85 earn like the 226, the count is decoration. **Kill:** kept less skipped under 10 at equal sigma, or gross under 25.

**Variants.** Sorted by own part alone, no count.

**Arithmetic.** 32 / 15 (13.4 as tested, own fund included; 1-3 more because spreads of fresh fallers are wider than the model's); 1,977 in six years (T), about a fifth of the drug and oil ones drop out by own part. The own fund cuts the *deviation* of the days by 43% in drugs and oil, and with it more than half of the gain of the later names (T). Seen difference 16.7, t 1.1: it isn't proven. Known in part: 31.5 has been seen, so only the size by own part and later years can prove it. **Data.** Have. **Nearest:** SH-02, FT32, LD-05 (*peers'* median move, 22.8 against 18.7).

## CH-04 Gross or net?

**Follows from** 3 (five or more fallers in the market: 62.9 against 25.3). **Contradicts, if it fails:** that a fade is paid for carrying risk.

**Story.** Whoever buys what falls and sells what rises carries a book. If he is paid for *common* risk, a faller is worth more when his book is one-sided in its industry, and less when risers of the same industry hedge it: **net**. If he is short of *capital*, a two-sided industry uses his margin twice and pays more: **gross**. If readers make errors, neither matters.

**Rule.** 13:00, ranks 1-1000 over $5, silent, move since the open less beta x SPY beyond 2 units: against it, closing auction, own fund. Industry: the fund groups (XBI, XOP, OIH, KRE, SMH, XRT, ITB, GDX), else 3-digit SIC. Four cells, by other silent names beyond 2 units on the same and on the opposite side: *alone* (at most 1 and 1), *one-sided* (3 or more, at most 1), *both full* (3 or more each), *scarce* (at most 1,
3 or more). Names with exactly 2 on a side are left out.

**Control and prediction, at equal sigma.** Net: one-sided > alone > scarce, both full = alone. Gross: both full > one-sided > alone. Error: all four equal. **Kill of the family of ideas:** one-sided less alone under 2 bp.

**Variants.** The market-wide count instead of the industry's. Held to the next open.

**Arithmetic.** 6 / 5.5 in the best cell. C, trades in six years: alone 44,812, one-sided 23,457 (1,226 days), both full 2,959 (269 days), scarce 2,286 (954 days); median sigma 1.44 to 1.58%. Standard error of the small cells about 2-3. As a trade: the best cell in ranks 1-500 only (cost 4.5). **Data.** Have. **Nearest:** FA-08 (what SPY did), PF26 (peers flat 11.0, peers too
2.6: against *net*), PF7, F455's dose.

## CH-05 The book's debt, paid in the fund

**Follows from** 3 (57.5 against 14.8). **Contradicts, if it fails:** that the industry's rebound is the price of common risk.

**Story.** Common risk is not paid in a stock but in what everybody uses to lay it off: the industry fund. When the silent tails of an industry are all on one side, the faders are long the industry. They are paid for it in the fund, on quiet days in 2013 as well as in 2015.

**Rule.** 12:30. Book of a fund = silent members (ranks 1-1500) beyond +2 units less those beyond -2. Fund's distance = its move since the open less its parent's (XBI/XLV, XOP/XLE, KRE/XLF, XRT/XLY), in deviations of that difference at that hour (earlier 250 sessions). Trade when the book is 3 or more on the side of the distance and the distance over 0.5: fund against parent at its 60-session beta, against the
move, two minutes from 12:31, closing auction.

**Control.** Same distance, book at most 1 on that side, compared in bands of distance (0.5-1: 693 against 883 fund-days; 1-1.5: 563 / 291; 1.5-2.5: 455 / 93; C). Book full while the fund stands under 0.5 (602). SMH, OIH, ITB only as a second row: size-weighted funds are far without outliers when one giant moves. **Kill:** full less empty under 3, or full under 4.

**Variants.** Dose: book of six or more (1,119 fund-days beyond 0.5; C). At 14:00.

**Arithmetic.** 5 / 5: XOP and KRE 2-2.6, XBI 3-7, XRT about 3, parent 1-4 (XLF dear: use SPY), half of it saved by the auction. C: 1,834 fund-days beyond 0.5 with a full book in the four funds, 306 a year. Against it: LL67 (industries go on, 1.5), LL82 (2.0, t 0.9). **Data.** Have. **Nearest:** SH-07, ET-09, LL82. New: the silent tails as the reason, every year, both sides.

## CH-06 The ladder

**Follows from** 3. **Contradicts, if it fails:** F403's reading that "what comes back is the industry".

**Story.** From the fallen name to the market there are rungs: name over XBI, XBI over IBB, IBB over XLV, XLV over SPY; name over XOP, XOP over XLE, XLE over USO, USO. If the money is in XBI over IBB, small and wild things lack buyers; if in IBB over XLV, the industry's story was overdone; if in USO, we bought crude at noon.

**Rule.** At the fourth touch of -8% (and, mirrored, +8%) in drugs or oil, five minutes later, each rung to the closing auction, betas from 60 sessions. The gain of each rung is divided by the squared daily deviation of that rung.

**Control.** The same rungs on days when the fund stands as far from its parent with at most one broken member (XBI 517, XOP 413 days; C): these carry the power. **No choosing of the best rung:** the best of eight zeros shows about +25. A rung may be traded only if it differs from zero in the chainless days too. **Kill:** none does; then the chain is closed for good.

**Variants.** None.

**Arithmetic.** 20 / 6 for XBI over IBB or XOP over XLE, error 15-20: 280 fund-days on the fall side in six years (C). The leg weights are fixed (inverse deviation), no fitting. At the fourth break XBI has lost 1.95% since the open, IBB 1.35, XLV 0.44, SPY 0.16; XOP 2.6, XLE 1.25, USO 1.27 (C). **Data.** Have. **Nearest:** SH-07, SH-08's control.

## CH-07 Born on 28 May 2015

**Follows from** 3 and 11 (the closing auction as exit). **Contradicts, if it fails:** AF-03's story of forced trades.

**Story.** On 28 May 2015 three-times funds on the indices of XBI and XOP began trading. From then on somebody *must* sell the industry before the bell after a fall and buy it after a rise. Every chain trade ends in that auction, on a falling day beside the forced seller. A date that nobody here chose beats any threshold.

**Rule.** 15:30, XBI and XOP, move since the last close beyond 2%: with the move, two minutes from 15:30, closing auction, parent at beta. From June 2015 on. For CH-05 and CH-06: on such days their fund legs leave at 15:30 at the market if they stand against the day's move.

**Control.** The same days before the date (2012 to May 2015). IBB and XLE, whose leveraged funds are older: no step. **Kill:** after less before, less the same in IBB and XLE, under 3.

**Variants.** The repayment: against the move from the closing auction to the next open.

**Arithmetic.** 8 / 4. C, days beyond 2% at 15:25: XBI and XOP 378 before the date, 391 after (to 2017), IBB and XLE 164 and 203: about 150 a year after it, fewer in quiet years (82 in 2017). AF-03: 8.2 / 3.5 where the leveraged funds are large for the pond, 3.6 where small (T); XBI is part of it, XOP is not. Turnover 2016: LABD $46m and GUSH $20m a day against XBI $334m, XOP $539m (C). VIX differs between the two periods: compare at equal move in deviations. **Data.** Have; first bars 28/29 May 2015 checked. **Nearest:** AF-03, FL2, CF50.

## CH-08 The faller nobody can see

**Follows from** 3 and 5. **Contradicts, if it fails:** one of two stories: price for risk, or audience.

**Story.** A drug developer down 4.6% while XBI is up 1.5% has fallen 6.5% by itself, and no list of losers shows it. If fades are paid for risk, it comes back like a visible one. If the *screen* brings the buyers, it stays down.

**Rule.** Drugs and oil, ranks 1-1000 over $10, silent, opened above -4%, own part (since the last close, less beta x own fund) beyond -6.5% for the first time between 09:45 and 15:00, the stock itself **not yet** at -8% by that minute (what it does later must not be used): bought five minutes later, closing auction, own fund. Mirror for rises, sold.

**Control.** Visible ones with the same own part and sigma. **Kill of the audience:** hidden at least as good as visible. If hidden falls go on by over 10, that is a short.

**Variants.** None.

**Arithmetic.** 9 / 14, no trade. PF23's wild names that stood within one deviation of their open made 8.8 and 8.3 (S, 290 trades). C: 386 hidden falls (of 583 with such an own part), 450 hidden rises (of 682). **Data.** Have. **Nearest:** AT-04 (hidden by yesterday's close, -16.6), PF23.

## CH-09 Leader and follower, both ways

**Follows from** 4 and 8. **Contradicts, if it fails:** that people buy by analogy.

**Story.** A leader jumps on news, a neighbour follows without any. A: readers buy "the next one", nobody shorts by analogy, so followers' rises come back more and falls don't. B: the follower is marked, not bought (retail share 0.99 of its norm, volume 1.27 against 1.45 for other silent risers; C), so both sides come back alike.

**Rule.** Silent name, ranks 1-1500, touch of 8%; one of its ten closest text peers has a hard item, is 8% beyond its last close the same way and was so earlier. Against the follower five minutes after its touch, closing auction, own fund.

**Control.** Silent touches without a leader, matched on sigma and hour; falls against rises. **Kill:** follower less leaderless under 10 on both sides: then roles don't matter and only sigma is left.

**Variants.** Any leader of the industry (1,109 rises, 1,278 falls; C).

**Arithmetic.** 25 / 14. C: 299 rises on 172 days, 330 falls on 150. Error of each side about 20: the industry version decides. **Data.** Have. **Nearest:** NE48 (-2.4), LL2, LL26, EV79, LL45.

## CH-10 The wild riser at a fixed clock

**Follows from** 4. **Contradicts, if it fails:** LD-12's 34.2, as an artefact of first touches.

**Story.** Rules that fire at the first touch buy and sell local extremes. If a silent rise in a wild stock is overpaid because nobody sells, it must still be so at a minute that has nothing to do with the price.

**Rule.** 13:00, ranks 1-1500 over $5, silent, daily sigma over 3%, opened within 3%, up more than 1.5 daily deviations since the open less beta x SPY: sold two minutes from 13:01, closing auction, own fund; the ten largest a day; not pinned (range of the last 15 minutes at least 0.8%). Next open as in CH-02 if that holds.

**Control.** Fallers of the same kind, bought (2,435); risers of sigma 1.5-3% with the same deviation. LD-12's names of the same day at their touch. **Kill:** under its cost of 12, or under half of LD-12's. It must also lead PF23's own trades of the same minute in names both rules hold; if over half of its trades are PF23's and the rest earns under 12, it is PF23 under another name and goes.

**Variants.** 11:00. Ranks 1-1000 only (1,283; cost 10).

**Arithmetic.** 16 / 12. B's cut of the forecast: at 2.5 deviations both sides of PF23 together make 12.8 and 10.8 in these sigmas, and our threshold is lower. C: 2,471 in six years, 412 a year, half of them in 2015-16, median rise 6.7%. S: PF23's wild risers beyond one deviation, sold, 22.4 (236 trades, t 2.5) and 54.1 (49), fallers 10.9 and -0.7; this cell was **seen**, so 2012-2017 can refute the idea, not prove it. **Data.** Have. **Nearest:** LD-12, PF23, FA-02 (falls, by size), BG-07 (giants).

## Rejected, one line each

- **The redeemed fund, strangers with one owner, the last link's burden:** no volume, no order in time, holders shared as much by risers as by fallers.
- **Wait until no new link comes:** there is no chain in time; an hour's wait cost 43% of the gain (T, TS60).
- **The degrossing pair** (fallers and risers of one industry within two hours): became the cell *both full* of CH-04.
- **The healthy brothers** (buy the unbroken): the fund costs the same, and names that held up are today's relative winners.
- **The split family by night** (leader that spoke against silent follower): 50 pairs a year, error 20, forecast 20.
- **The morning after the industry's jump, sold in the fund:** about 40 gaps a year, error near 10; SH-10 fell from 129 to 94 when repaired (own fund, five a day); TS5 finds nothing in fund gaps.
- **Net crowd over the whole market:** a biotech jumper doesn't hedge an oil faller; repaired as CH-04.
- **The door that wasn't used** (fund volume at the break): no stated horizon, tables split (13.3 against -5.7 for jumps, 2.2 against 1.0 for prints); read it as a column of CH-05.
- **Good news drowned by a falling industry:** 387 names, median own part 1.3%.
- **Resting orders in the unbroken members:** PX-10, peers moving the same way -1.1.
- **The next ward** (oil herd, then HYG and KRE): two episodes.

- **Percent of the own part as the law** (B, turn 4: 5 bp per percent): refuted by A's cut; hidden movers made 8.8, not 33. Variance fits better.
- **Buying the bids that weren't filled** (they make 82 at the touch's market price): a look ahead; OF-01's later entries, once the price has turned, make 13.9.

*Checked by B against the talk, the two result tables, F403, F404, F407, F450, F454 and the cost table.* *Looks into the trade store:* PF26 main by sigma, by hour; PF23 beyond 2.5 deviations by sigma, and by today's move for sigma over 3%. *No number from 2018 on was seen.*
