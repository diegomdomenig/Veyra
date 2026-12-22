# P5: opening and closing auctions, and the night

Ten ideas, best first. Every number marked *seen* comes from 2012-2017. **Eight probes with 48 variants (one of them twice) were spent to get here: the best rows are the best of 47.** Nothing of 2018-2021 was
probed. One exception to the clean slate: the day leg of P5-07 was read off a round-4 table that includes those years. What each idea must reach there is fixed now, in the table and under each idea.

| Id | Idea | Seen 2012-17 | Cost | Must reach 2018-21 | Control must stay |
|---|---|---|---|---|---|
| P5-01 | Night list by limit-on-close | 7.9 (t 15.5) | 3.6 | 6 | shuffled list under 2 (seen 1.2) |
| P5-02 | The turn at the open, limit, all seven parts | 13.1 (t 7.3) | 3.2 | 9 | shuffled list, same limit, 2 (seen 2.0) |
| | the same, market order | 6.7 (t 7.6) | 2.8 | 5, or the idea goes | shuffled under 2 |
| P5-03 | Repeaters: one order, two trades | forecast | 3 | 9 by day, market order (the whole list: 6.7) | first-timers clearly less |
| P5-04 | The auction map | half seen: sales in index names 8.7, purchases outside them 9.8 (about 6 without 2017, both sides) | 4.5 | 6 for the sales | our purchases there under 2 (seen -2.1) |
| P5-05 | Who visits this stock's opening? | forecast | none of its own | top less bottom third 4 | half the list at random: 0 |
| P5-06 | The night that costs three | forecast | 5.5 | 5 more than the neighbouring night | the weekday must switch in Sept 2017 |
| P5-07 | The frenzy's round trip | night 14.5 (t 5.0, at the 3 times bar); day found in an old table | 5.4 + 3 | day leg 5 above the other list names | same rise, little retail: near 0 |
| P5-08 | NYSE names still shut at 09:33 | 35.0 (t 4.3), 21.0 without 6 days | 4.5 | 15 without 6 days | all NYSE names at 09:25 (seen 11.2) |
| P5-09 | Auction size against *expected* size | forecast | 4.5 | 5 above equal size that was expected | equal size, expected |
| P5-10 | The wholesaler's receipt (data to get) | forecast | 3 | better than P5-05 by 3 | prints one cent off the opening price |

**Terms.** All times New York. *Night list*: the 5% tails of `f201_night_book.score` at 15:40 (seven parts, ranks 1-1500), long the top, short the bottom. *Fair opening price*: previous close x (1 + overnight beta x SPY's move from its close to its
last pre-market price before 09:25). *One night*: the stock's usual overnight residual, `sig_on`; "half a unit" = 0.5 x 0.6745 x `sig_on`. *Shuffled*: the score permuted within sectors.
*LOC / LOO*: limit-on-close / limit-on-open; *MOC / MOO*: the same at market. A sale is a short sale unless said otherwise.

**Two warnings for the coder**
1. **The engine leaves LOC fills unhedged until the next opening** (`r3._price_chunk`, `if spec.entry == "loc":`). The "hedged" columns of F11, PF4, PF25 and CF38 are raw nights. With the fund bought or sold at its own close, FL12 falls from 18.4 (2012-21) to
   6.8 (2012-17, sector fund, t 6.1), CF38 to 3.6-4.4. All our LOC rows use the repaired hedge; without it they can't be reproduced.
2. **BlackRock is missing in 2017.** Our 13F copy marks all its rows "suspect" for the four quarters of 2017 and the filter drops them. State Street's September 2016 filing is short too. Nothing usable before June 2013. This touches P5-04, and also F161's passive half and F200's owners.

Our rule files lie in the scratch folder `pairs/p5_auctions/` (`A_p1.py` holds the hedge repair, `A_p3.py`, `A_p5.py`, `AB_p8.py`, `B/p_late2.py`, `B/p_turn.py`, `B/p_eight.py`). That folder is temporary: copy what is needed.

---

## P5-01 The night list by limit-on-close

**Story.** The night list is bought in the closing auction at whatever it costs. Between 15:40 and 16:00 people who read the imbalance feed move the price until the auction has little left to do: the median closing print is only 1.7-3.1 bp from the last price before it. A market
order pays that move, a limit doesn't. The other side is whoever *must* trade at tonight's close. It lasts because he is measured against the closing price and doesn't mind what it is. **Most of the gain sits in the last twenty minutes, not in the auction**: don't "improve" the limit by comparing with 15:59.
(Of the 2.6 the 15:40 limit adds to the market order's 5.3, about 1.7 is still there with the 15:58 price, but only as an upper bound: offset orders stand last in line.)

**Rule.** Night list at 15:40. LOC at the 15:40 price (sent before each exchange's cut-off: NYSE 15:45, from April 2019 15:50; Nasdaq 15:50, for a year from late October 2018 15:55; see `calendar.CUTOFFS`). Hedge: SPY at overnight beta, for the net of the fills, at 16:05-16:10 after hours. Out: MOO next session.

**Control.** Shuffled list, same limit: 1.2 (t 3.0, 99,926 trades).
**Variants.** Limit half a usual 15:40-16:00 move better; 2% tails; order at each venue's last minute instead of 15:40; no hard-to-borrow shorts on the expensive night (P5-06).
**Probe.** 98,574 trades, 7.9, t 15.5, cost 3.6; long 9.8, short 6.1; worst year 6.8; without the six best days 7.5. SPY traded at 16:05-16:10: 8.1 (t 15.7). Half a move better: 53,778 trades, 10.1, t 14.3, cost 4.0, worst year 8.7. At market the same list made 5.3.
**Expect** 6-8 gross, 3.6 cost. **Capacity**: about 65 fills a day; at $25,000 each, 91% of size gets done, $1.5m a day.
**Data**: have. **From**: the talk (A, turn 3; B's hedge objection of turn 6 answered in probe 8).
**Nearest**: PF36 (same list, market orders); PF25 (limit 1.5 units away on a reversal score, unhedged); CF38, FL12 (blind names). Here the alpha picks the name and the limit picks the evening.

## P5-02 The turn at the open

**Story.** The names on the night list are an attention list. Households read about them in the evening and their orders meet at 09:30. The opening print is too high, and by the close it is given back, *whether the print is above or below fair*. We sell to those buyers. It lasts because
they don't compare the print with anything, and because the natural seller, an overnight holder, usually sells once and not twice.

**Rule.** Yesterday's night list, turned round: short its longs, buy its shorts. Main: the seven-part list as probed, so that the number to reach belongs to the rule. First variant: retail, volatility and habit only (news adds nothing). LOO half a unit above fair (purchases: half a unit below), sent before 09:28. Out MOC. Hedge SPY at daily beta. Together with P5-01 this is one
*double* order at the open: one half MOO (the exit is a must), one half LOO (the new trade is a may).

**Control.** Shuffled list with the same limit: 2.0 (t 1.3).
**Variants.** The three parts with the limit; market order; sector fund as hedge (5.7 against 6.7); a resting cover at the 10:30 price, the rest MOC.
**Probe.** *Seven* parts, LOO: 42,335 trades, 13.1, t 7.3, cost 3.2; shorts 19.1, longs 8.9; years 7.2-19.6; without six days 11.5. Market order: 198,262 trades, 6.7, t 7.6, cost 2.8, shorts 11.0, longs 3.1. Three parts at market: 7.5, t 8.0. **Three parts with the limit were never run together.** News alone 0.5, retail alone 4.2, volatility alone 4.3.
**Weak spot.** It leans down: three parts at market made 9.8 a year in 2012-14 and 5.3 in 2015-17. Borrow is not charged by hand here; check hard-to-borrow shorts.
**Expect** 9-12 by limit, 3.2 cost. **Capacity**: about 28 fills a day, 74% of size, $0.5m a day.
**Data**: have. **From**: B's opening (idea 3, sell twice), the limit from A (turn 3), the attention reading and the three parts from B (turns 8, 12).
**Nearest**: PF37 (other signals, 2.5), PF38 (only nets costs), F5 (any name far from fair), LL72 (volatile names by day, 1.6-2.4).
**Dead beside it**: keeping a night long that prints below fair. It loses 8.7 more by the close.

## P5-03 Repeaters: one order, two trades

**Story.** 36-40% of the night longs are on the same side again the next evening (shorts 18-20%). For these some 25 names a day the short of P5-02 needs no exit of its own: tonight's purchase is its cover. A crowd that stays also returns tomorrow morning, so these names should fall *more* by day than names on the list for one evening.

**Rule.** Two separate decisions, each with what is known then; no forecast of tonight's list is needed.
- *Morning, the signal:* the name was on the same side of the list on the last **two** evenings. Then do P5-02's double order. All known the evening before.
- *15:40, the order:* tonight's list is out. A name we are short since the morning and that is on the long list again: **cover by MOC (a must) and buy by LOC at the 15:40 price (a may)**, two orders, not one. Not on the list: cover only.
Mirror for shorts. The 36-40% are the chance of being on the list tonight for *any* name of last night; for names already there twice it wasn't counted and should be higher.

**Control.** First-timers: names on the list yesterday but not the evening before. If they earn as much or more, the crowd is used up by repetition and P5-02 should trade only them.
**Variants.** Two, three, five evenings in a row; retail part alone as the repeater's label; LOC half a move better.
**Must show.** The worst twenty days beside the mean: when the price runs away we only cover, at the crowd's price.
**Expect** 9 by day (forecast), about 3; one auction order saved in repeaters. **Capacity**: not additive to P5-01 and P5-02. In these names we take from the auction twice a day.
**Data**: have. **From**: the talk (B, turn 18; correction A, turn 19).
**Nearest**: PF38 (nets the costs of different books); here being on the list twice is the signal.

## P5-04 The auction map

**Story.** Who pays in an auction depends on who is always there. At the close index money absorbs what sellers dump: in names full of index money a seller's dent is not worth buying, but a buyer has no natural seller, since filling him means carrying a short overnight. In names without index
money nobody stands on either side and dents of sellers pay. At the open the regular visitors are households, who buy. **It is an execution rule for every order of every book**: wait with a limit on the side that pays, cross on the side that doesn't.

**Rule.** Two slow labels, both known the evening before, both in fifths fixed now. *Absorbers*: share held by index managers (13F). *Visitors*: the receipt of P5-05, within size tenths.

| | Pays | Predicted dead |
|---|---|---|
| Close, top fifth of absorbers | we sell by LOC (seen 8.7) | we buy (seen -2.1) |
| Close, bottom fifth | we buy by LOC (seen 9.8), sales 6.4 | none |
| Open, top fifth of visitors | we sell by LOO | we buy |
| Open, bottom fifth | we buy by LOO | we sell |

Test orders: blind LOC two usual last-half-hour moves from the 15:40 price, night only, sector fund or SPY at overnight beta; blind LOO one night from fair, to the close. In use: the holder's version. For a long we already own in a top-fifth name, a LOC *sale* two moves above, bought back next morning by LOO at fair, else at the next close: no borrow, no new short.

**Control.** *Movers*: names that change two fifths or more of index share within a year. Purchases at the close must lose their pay when a name moves up, against its own year before. Leave out 60 sessions around index changes and compare with names that fell as much (active holders leaving also raises the share).
If the cells differ and the movers don't, the label only sorts company types: **into the bin, whatever the cells say.** The same if two of the three dead cells earn over 5.
**Variants.** Thirds; index share relative to the stock's volume; third Fridays of quarter ends apart, when index money demands instead of absorbs.
**Probe.** September 2013 to 2017 (no usable ownership before), blind LOC. The two rows' long and short sides rest on some 4,000 trades each; only the difference on the *purchase* side (-2.1 against 9.8) is large, the sales (8.7, 6.4) don't differ beyond noise. Top fifth 8,652 trades, 2.4 (t 0.9): long -2.1, short 8.7. Bottom fifth 8,281 trades, 8.2 (t 2.9): long 9.8, short 6.4. **From June 2017 the label rests on two managers, and 2017 is the bottom fifth's best year (18.0); without it the row is about 6.** The cells were named after sides had been looked at. The open half is a pure forecast.
**Counts.** The labels are independent (-0.07 to -0.01); 55-96 names in each of 25 cells. Movers 76 in 2014; the 500 of 2016 and 191 of 2017 are partly the broken file.
**Expect** 6-8 on paid sides at 4.5; its worth is in the big books' execution. **Capacity**: that of the books.
**Data**: have, but **repair the 13F filter first** (build). **From**: the talk (B, turns 10, 14, 16; A, turns 11, 15, 17).
**Nearest**: FL12, CF38 (both sides, blind), F161 (index share as a signal for returns, not for the side that pays).

## P5-05 Who visits this stock's opening?

**Story.** Our retail measure reads sub-penny prices. A household's order entered overnight is filled at the official opening price, a full penny, so the measure is blind at the minute households matter most. But the wholesaler reports the fill off exchange, seconds after the auction. Many small off-exchange prints
right after 09:30 say: this stock's opening belongs to households.

**Rule.** *Receipt* = off-exchange prints (number, not shares) in the first five minutes over those from 10:00 on; mean of 20 sessions; ranked **within size tenths and within exchange**. Use as a label, known the evening before: trade P5-02 only in the top third; feed P5-04's open half.

**Control.** Half the list at random; and the label without the size tenths, to see what size does alone.
**Variants.** Change instead of level: the receipt's five-session mean over its 60-day median (households are moving in *now*); the change of the opening auction's usual share against the closing auction's; the label as an eighth part of the night score.
**Counts, no returns.** Median 1.0%; prints there are 0.70-0.92 of the day's usual size. After 20 sessions the label repeats at 0.48 (2013), 0.67 (2015), 0.62 (2017) within size tenths. With the night score 0.06-0.13, with volatility 0.05-0.11: a new fact about a stock. Raw, it correlates 0.2-0.5 with size, hence the tenths.
**Must reach.** P5-02's top third less bottom third: 4 bp. **If not, the household story is wrong**, and P5-02 is only the night's hangover.
**Expect** no trade of its own. **Data**: have (`trade_buckets`, 5 minutes, off-exchange prints). **From**: the talk (B, turns 14, 16; prints instead of shares A, turn 15; size A, turn 17).
**Nearest**: PF36's retail part (sub-penny flow, all day). The *level* of opening against closing auction volume is the known clientele idea; it is not proposed.

## P5-06 The night that costs three

**Story.** Loans of shares run from settlement day to settlement day. Under T+3 a short held from Tuesday's close to Wednesday's open paid three days of fees; from 5 September 2017 (T+2) the expensive night is Wednesday's (under today's T+1, Thursday's). Everybody looks at the weekend. A short in a tight name who can step out for one night does,
and returns in the morning. It lasts because the calendar sits in the back office.

**Rule.** Names in the tightest fifth of borrow (F224's measure), ranks 1-2000. Buy MOC before the expensive night, sell MOO next morning, sector hedge.
*Which night:* let S(t) be the settlement day of a trade made on session t. The night from t to t+1 costs S(t+1) - S(t) calendar days of fees. Trade the nights with 3 or more. Work it out from a settlement calendar, never from weekdays:
Columbus Day and Veterans Day are sessions but not settlement days, so those weeks have other expensive nights (and give extra tests); the first night of T+2, 1 to 5 September 2017, costs nothing at all.

**Control.** The same names on the neighbouring night; the easy half on the same night; and the **switch**: Tuesday's excess must vanish and Wednesday's appear in September 2017. No other story predicts that. Kill: no switch.
**Trap.** `tight` in F224 adds short interest only from 2018 and uses 13F ownership (see warning 2), so its fifth changes at almost the same time as the clock. For this test use fails and short volume alone, the same in all years. Before 2018 only four months lie after the switch.
**Variants.** By LOC at the 15:40 price; only names with a fee estimate above 10% a year; short again at the morning's opening (the return).
**For our own books, whatever the trade does.** The engine charges borrow by calendar day, so Friday's night carries the triple. Right over a full week, wrong for books that choose every evening whom to short. At 20% a year three days cost 16.5 bp, against 6 earned by the night list's shorts: skip hard-to-borrow shorts on that night.
**Expect** 6 against 1 on other nights (forecast), about 5.5 in tight names: **not a business at that price, but a test hard to fake.** **Capacity**: small.
**Data**: have; the borrow is inferred, a broker's fee history would be better. **From**: B's opening (idea 7), sharpened in turn 20.
**Nearest**: FL35 (weekend covering, Fridays, 0.7), CF28 (buy-in clock).

## P5-07 The frenzy's round trip

**Story.** Retail buying many times normal lifts a stock; more buyers read about it in the evening and pay at 09:30. We own it for one night, sell them ours and one more.

**Rule.** PF39's trigger at 15:40 (retail buying over 5 times normal, up two deviations). Evening 1: LOC at the 15:40 price. Morning 2: MOO for the holding, plus LOO half a unit above fair for the short. Evening 2: cover MOC; buy again by LOC if the trigger is on again. SPY hedge. Half size, no hard-to-borrow shorts.

**Control.** The other names of P5-02's list on the same morning: **the day leg must beat them by 5, or this is a variant of P5-02 and no idea.** Second: equally volatile, equally up, retail under 2 times (night 1.4 in round 4).
**Variants.** Trigger at 3 times; night leg only; ranks 1-500.
**Probe.** Night by LOC at 3 times: 6,977 trades, 14.5 (t 5.0, cost 5.4), without six days 11.0; 8.7-22.4 a year except 2012 (3.9).
**Found, not proven.** Round 4's table: to the next open 19.8, to the next close 6.9, so the day gives back 12.9. By half 4.2 and **25.7**: nearly nothing before 2018. 2012-2021 can therefore not prove the day leg, only its controls can. By size it runs against P5-02: 21.5 in ranks 1-500, 7.9 in 1001-2000.
**Expect** night 12-15 at 5.4; day open. **Capacity**: 5 fills a day at the 3 times bar, 88% of size; at 5 times (never run with a limit) about half of that. Squeezes make the losses fat on one side.
**Data**: have. **From**: the talk (A, turns 5, 19; objections B, turn 20). **Nearest**: PF39 (market order, night only).

## P5-08 NYSE names still shut at 09:33

**Story.** Nasdaq opens every name within a second. NYSE names open when the market maker is ready, and orders are accepted until then. At 09:33 we know the auction prices of nearly everybody else. Somebody sent a big order blind before 09:28; the few who can still answer want to be paid.

**Rule.** NYSE, ranks 1-2000, no opening print by 09:33, no own news since the last close. Fair price: previous close moved by beta x the sector fund up to 09:33, plus half the mean residual gap of linked names that have printed. LOO one night from fair, both sides. Out MOC, sector hedge.

**Control.** Every NYSE name, same limit, sent at 09:25: 11.2 (t 5.0).
**Variants.** Fund only; purchases only (49.7 against 19.7); clock partners also late (below); out by a resting order at 10:30.
**Probe.** 09:33, fund's price: 10,989 trades, 35.0, t 4.3, cost 4.5, **21.0 without the six best days**. At 09:31: 30,538 trades, 15.8 (t 3.8), and there linked prints 21.0 on 18,239. A step at about three minutes, not a slope.
**Why eighth, with the highest figure.** Automation: shut at 09:33 were 5.4% of name-days in 2014-15 and 1.3% in 2017 (raw counts, about half are names without any auction print; the trades exclude them). The floor sees the imbalance first; we get what it leaves. The minute at which the order can still arrive is an assumption to check with the broker. An insurance policy for wild mornings, not a business.
**Expect** 15-20. **Capacity**: 7 a day and falling, 74% of size.
**Data**: have. **From**: both openings (A1, B1), written blind. **Nearest**: F6 (after the late print, cost 17), F5, TS27 (all names at 09:25).
**A structure without a trade.** Opening *times* reveal which NYSE names share a market maker: pair correlations of lateness repeat from one half-year to the next (0.55, 0.41, 0.52, 0.22, 0.32 for 2013-17), survive the removal of size, have nothing to do with industry, and fade after mid-2016. As a filter undecided: partners late 45.1 (17.7 without six days, 2,239 trades), alone 31.2 (21.3).

## P5-09 Auction size against expected size

**Story.** A big closing auction that everybody expected draws suppliers; an equally big one that nobody expected leaves a dent, and a dealer who had to look for the other side. **This one survived because nobody attacked it**, not because it was tested.

**Rule.** Expected closing volume: CF38's expectation (index dates, expiries, month ends, the stock's own norm). Surprise = actual over expected, at least 4. Fade the residual move 15:40 to close: MOO next session, out after three sessions at the close, sector hedge. NYSE only: add rank of the closing print's lateness against that day's median (usual median 122 seconds after 16:00).

**Control.** Auctions of the same size over *normal* that were expected. The gap must be 5 bp or size is all there is.
**Variants.** With company news since the last close: follow instead of fade (the institution isn't done); after four one-sided sessions of signed flow against none (a clean-up print ends the pressure); one session; lateness alone.
**Expect** 12-20 over three sessions at 4.5, most of it FL95's own; the new part is the difference to the control. **Capacity**: 5-10 a day, large auctions.
**Data**: have; the time of the closing print has not been used before. **From**: B's opening (idea 5), variants from A's (A5, A6). Never probed.
**Nearest**: FL95 (over 8 times *normal*, 20.7 over three sessions), CF23, CF38.

## P5-10 The wholesaler's receipt from the trade files

**Story.** As P5-05, but measured directly: off-exchange prints in the minutes after the auction at *exactly* the opening price are orders that collected overnight.

**Rule.** Receipt = number of small off-exchange prints at the opening price, 09:30-09:35 (NYSE: five minutes after the name opens), over the auction's volume and the name's 60-day norm. 20-day mean replaces P5-05's label. Same day: top 2% at 09:35, short to the close *at any gap*.
**Control.** Prints one cent off the opening price in the same minutes: same activity, no overnight order.
**Variants.** Same day; label; large prints only (institutions' guaranteed opens; should show nothing).
**Expect** as a label 3 more between thirds than P5-05; same day 10 at 8 (forecast). Do P5-05 first: if that shows nothing, don't fetch the files.
**Data**: **get**. The builder streams the daily trade files and keeps no raw copy, so it needs one more pass over them. **From**: the talk (B, turn 14; A, turn 15).
**Nearest**: sub-penny retail flow at the open, which misses exactly these orders.

---

## Notes, not ideas

- **Offset orders.** Nasdaq takes imbalance-only orders and NYSE closing offset orders until 16:00. Night list at the 15:58 price: 7.0 (t 13.7), an upper bound, since they stand behind all others and are repriced. Execution only. Blind: 2.5 at 4.0.
- **The traded move of 08:30-09:25 goes on** in single stocks: 5.2 (t 3.8) at 3.6, six years of six; falls 8.0, rises 2.1. Only stories since 08:00 were excluded, so it may be the known news drift. In the index the same hour is wrong (PF43).
- **Waiting without an opinion is worth 1.2 bp** per order (shuffled list), not the 2.5 hoped for.
- **A habitual closing buyer** (FL7, 20 sessions) overpays every day: from the close to 15:30 the next day his stock loses about 3.8.

## Rejected

| Idea | Reason |
|---|---|
| Own the stock for twenty of its half hours | close to next close -1.5 (t -2.4); the afternoon gift is returned daily |
| The habitual buyer who did not come | nothing is piled up when he leaves (same probe) |
| Keep a night long that opens below fair | -8.7 by the close |
| LK3 by limit at fair value | 20.2 against 22.3 at market, and three quarters of the trades lost |
| The false close (auction alone changes the day's colour) | 1.1; nobody sees +0.02% |
| Assigned on Saturday | -2.2 (t -0.3); needs option data (OP44) |
| Fade the last hour before the bell | wrong sign: -5.2 |
| Alibi: silent pre-market, linked names flat | 38.0 against 35.0: adds nothing |
| Untraded gaps come back | same result: no silent premium |
| Closing prices marked up by their holders | predicted dearer sales where index money is thin; there they pay 6.4 against 8.7: no support |
| The market maker's bad day at the close | dents in 28.3% against 25.6% of cases: a volatile day |
| The order you did not get | filled and unfilled differ by the last twenty minutes, not by the auction; a variant at most |
| Yesterday's opening buyers sell winners | about 1% of the day's prints; would measure one-day reversal |
| The crowd's entry price as a line | about 200 prints of 250 shares, 1.8-2.0% of the day's volume: can't hold a line |
| VOO against SPY as a household gauge | expected (not measured) to stay within a basis point; share-class twins drift 22-36 bp by themselves |
| Two thousand closing auctions lean together | daily mean moves 1 bp; never over 5 on the NYSE |
| Sealed order against the closing habit | mostly a market order by another name; untested, predicted under 4 |
| Patient ladder through several auctions | worth 1.2; only for signals of 20 sessions and more |
| Habit read at the print; weekend pile; level of opening against closing volume | obvious to any quant, or only a split |
| Sector fund's giant print, then its members | too few dates |
| Autocall days of structured notes | needs data and a size check |

## What the conversation found that neither opening contained

The night list is an attention list: the names we own at night fall by day whatever they print at the open, so one signal gives two trades with opposite signs, and a limit in each auction adds about half to the night and doubles the day. Who pays in an auction is decided by who is always there, which gave two measurable labels per stock (index money at the close, households at the open) and a map with cells that must be empty. And the "auction dent" that both openings built on hardly exists: the median closing print lies 2-3 bp from the last price before it, the gift is paid in the twenty minutes before.
