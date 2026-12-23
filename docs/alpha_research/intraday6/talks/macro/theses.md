# Macro: figures and other markets during the session

*Pair "macro", 2026-12-22. Numbers are 2012-2017, gross bp / t / cost, from the table of tested variants. No trade was priced here. Our own counts describe moves that happen
at the same time (a five-minute bar at the minute itself, slopes by horizon). The slopes by horizon come closest to looking ahead: a slope that differs between five minutes and a day
says that something happens in between, over the same years 2012-2017. They are marked (slope) where an idea leans on them.*

**What the area taught us.** The macro *reaction* is over in five minutes, or it has no price for the stock. On Wednesdays at 10:30 producers have done 105-109% of their whole day's
relation to crude after one bar; that is why every "slow stock follows the fund" rule is empty (LL18, LL85, LL90, LL93, LL94, LL96). What macro leaves behind is an **alibi**:
minutes when we *know* that nobody said anything about the company. A stock that moves alone at such a minute met an order, not news.

**One effect, counted once.** MX-01, MX-03, MX-08 and MX-11 are four doors to that house. MX-01 is the door we would open first; if it fails, the others lose most of their claim.
MX-02 (the wrong line), MX-04 (asleep), MX-05 (insurance for the night) and MX-06/07/10 (yields that walk) are separate.

**Conventions.** **Units, corrected in the final check** (the counts depend on it): *bar unit* = mean absolute five-minute return at the same clock time over the last 60 sessions; for the 10:30 oil bar over the last 60 sessions' Mondays, Tuesdays, Thursdays and Fridays. *Pair unit* = median absolute five-minute difference of the two within a day, averaged over 60 sessions. *Move unit* (since the open, over hours) = root mean square of the same move to the same clock time over 60 sessions. The engine's `D.vol` is a root mean square per half hour and larger: with it a threshold of 5 leaves far fewer events. "Auction" = closing auction, 1.2 bp a side. Decision at the end of the bar, entry at the
next minute's average price. Statement and minutes days from `fomc.parquet`. At a market jump and at scheduled minutes spreads are not midday spreads: the spread part is taken 1.5 times.
$25,000 a trade. Early closes left out.

---

## MX-01 · Twins at a minute that belongs to nobody
- **Story:** The whole market jumps within five minutes, or the Fed speaks. Neither says anything about one company against its twin. If the two part in that bar, somebody's market order met an empty book (or a program sold the one it happened to hold). Who pays: the hurried seller, who pays for speed on purpose. It lasts because at that minute market makers are busy with the index and widen everything at once.
- **Rule:** Ranks 1-700, price over $10. Pair (rebuilt each January; two share classes of one company don't count): each name's closest partner by correlation of residual returns over the last 252 sessions, over .6, same two-digit industry. Minute: SPY's five-minute bar beyond 5 units between 10:00 and 15:10, or the 14:00-14:05 bar on statement and minutes days. Split: difference of the two returns in *that bar*, over 4 of the pair's own units and 20 bp. No story or 8-K on either since the previous close. **Habit filter:** over the pair's earlier splits (earlier sessions only, at least three), mean of sign(split) x sign(SPY's bar); trade only if it is under a third in size or points the other way. Buy the lower, sell the higher, equal dollars, no other hedge, out in the closing auction. One trade per name and day, at most ten pairs a day (largest split in units first).
- **Control / kill:** same minutes, same size of split, *with* the habit: that is an exposure and must earn clearly less. The habit is real: the next split goes its way in 63% of cases (68% before the industry filter), and |net direction| of pairs with five or more splits is .58 against .32 by chance. Dead if the two halves are within 4 bp, if it stays under LK64's 10.5, or if entering five minutes later loses more than half (stale prints).
- **Variants:** main; out when half of the split is back, else 15:50; only the leg that moved more, against its sector fund.
- **Arithmetic:** expect 12 against 6.5 (LK64 was charged 5.3; spread part 1.5 times). *Recounted in the final check with every filter of the rule* (same industry, no share classes, no news, over $10; the talk's 290 a year had none of them): 5,903 splits, 3,293 of them clean, 1,693 clean and against or without habit, **832 after the cap: 140 a year on 35 days** (79, 111, 130, 174, 115, 223 by year); median 33.6 bp. The control (with the habit, or under three earlier splits) has 952 trades at 34.5 bp, so size can't explain a difference. Ten days hold 12%. With 832 trades and a noise near 100 bp a pair the error is 3-4 bp: 12 can be seen, a gap of 4 between the halves can't. Read the gap together with MX-11. Capacity $50-100k a leg.
- **Data:** have.
- **Nearest:** LK64 (10.5 at 5.3, t 5.0; no news in our feed as the only proof of innocence), LL57. New: the minute itself explains why they parted, and the pair's record separates exposure from order.

## MX-02 · Refiners aren't producers for five minutes, and the second line says when
- **Story:** Wednesday 10:30, the government's oil report. The tape reads one line, crude stocks. Energy baskets are bought and refiners go along, though crude is what they *pay* for. Those who trade the basket don't care about the refiner; those who know refiners first read the rest of the table.
- **Rule:** VLO, MPC, PSX, TSO, HFC, WNR, DK, ALJ, PBF, CVI when in ranks 1-1000 (code by SIC 2911 without the integrated companies). 10:35 on report days: USO's 10:30-10:35 bar beyond 2 units and the refiners' mean move in its direction. Identity: change in stocks = 7 x (output + net imports - refinery runs + remainder); each term less its mean of the last four weeks. Trade only if imports plus remainder make over half of the change in the direction of USO's bar (a draw because runs were high *is* good for refiners: no trade). Against the bar, equal weights, hedged with XLE at the day slope (120 sessions). Out in the auction. A remainder that is large by itself is an error in the count, not a flow: it stays on the "says nothing about refiners" side.
- **Control / kill:** (a) runs-driven weeks: must earn less or lose; (b) producers, same bar, against it: about zero; (c) 29 Wednesdays whose report came on Thursday (USO's bar 10 bp instead of 32): nothing. Dead under 8, or if (a) earns as much.
- **Variants:** main; every report week, no second line (the plain drag); out at 12:30 at market.
- **Arithmetic:** (slope) on USO next to SPY .47 in the bar against .14 in the day, larger in each of six years; on XLE next to SPY .92 over any five minutes, 1.39 at the report, .67 over the day. Excess .7 of XLE's bar, 15-20 bp; expect 12-15 against 5.5. The low estimate, with XLE at its five-minute slope, is 10. 133 report days over 3 units, refiners went along on 113; with the second line some 10-12 days, **75 trades a year** (7 names). One bet a day. The runs line must be taken as first printed. Capacity $100k a name.
- **Data:** the weekly history by line (stocks, output, net imports, runs) from the EIA, free, under 10 MB. To be built, with the publication day of holiday weeks. Check that first prints are kept; weekly figures are rarely revised.
- **Nearest:** EV144, LL91 (energy *follows* the report; never run). Opposite sign, other names, a reason week by week.

## MX-03 · The round trip: the cause is gone, the stock is still there
- **Story:** SPY leaves a level and comes back to it. Whatever a stock's sensitivity is, beta times zero is zero. A name that was pushed down in the hole and still sits there was sold by somebody who had to get out; those who bought the recovery bought the index.
- **Rule:** Ranks 1-500, 10:15-15:10. SPY moves at least .7 of its daily sigma within three hours and returns to within a tenth of the leg from where it started. Names without news that went along by at least half of the leg, have recovered under half of their own move and are still over .25 of their sigma away. **Hole only:** the displacement arose on the way out (own move less beta x leg beyond .25 sigma) and not on the way back (own recovery at least beta x SPY's, less .1 sigma). Against the displacement, basket against SPY, out in the auction. One round trip an hour.
- **Control / kill:** same names and displacement on days when SPY has *not* come back; and the displacement that arose on the way back. Dead if either earns as much: then it is the reversal score in a costume.
- **Variants:** main; only names whose twin (MX-01's pair) is back; energy names with USO's round trips (197 of them).
- **Arithmetic:** 6-7 against 4. Counted: 237 round trips on 159 days, 20,990 names behind, 3,944 hole only: **650 a year** on 27 days or fewer. 18% of them are in the reversal score's 5% tail at that minute, so four fifths are new names.
- **Data:** have.
- **Nearest:** LL84 (a leading stock's failed move; never run), PF6 (fades when the market moved, 7.6 at 5.3). New: the move is over, so the beta isn't needed to find the event. It is still needed for "hole only".

## MX-04 · Noon at the Department of Agriculture
- **Story:** Since January 2013 the monthly crop report comes at 12:00:00 New York, the stocks and acreage reports too. Grain and fertiliser jump. Feed is the largest cost of a chicken company, and at noon nobody trades it: at the reports PPC, SAFM and TSN turn over 1.2-1.4 times normal, Deere 6.2 times. Their holders look at the price of chicken, not at a crop table.
- **Rule:** 12:05 on report days: mean 12:00-12:05 bar of MOS, CF, AGU, POT (those listed; at least two) less SPY beyond 2 bar units, unit taken on all days' noon bars. PPC, SAFM, TSN *against* it, equal weights, SPY hedge, out in the auction.
- **Control / kill:** same trigger on other noons; HRL and ethanol makers (day slope on corn zero: deaf, not asleep). Dead if they earn as much, or under 8.
- **Variants:** main; out at 15:00; Deere and AGCO *with* the bar if under half of their slope.
- **Arithmetic:** (slope) of about 2,000 stocks sorted by their day slope on the corn fund, the lowest three are ADM, PPC and SAFM, TSN is eighth: these firms do live on corn. ADM is left out (its noon bar reacts by a tenth, its margin is a crush). In the noon bar they do .4-.5 of the day slope with the right sign (t -3.5 to -5.4). Missing 25, 15 and 9 bp at a 39 bp trigger; expect 10-14 against 4.5. 35 such noons in five years: **20 trades a year**. The fertiliser bar has the same sign for feed at crop reports (chicken on fertiliser -.28, t -5.8) and at acreage reports (-.38, t -3.3). An event note, not a book; four years can't prove it alone. Capacity $50k in SAFM and PPC.
- **Data:** report dates (public, a list of about 70). Rest have.
- **Nearest:** LK58 (users of a commodity, close to close, oil only). Nothing in the list knows this minute.

## MX-05 · The bank scare is handed back overnight
- **Story:** An hour in which bank shares break while bonds rise is when people buy insurance for the night: index puts, short futures. The fear is about tonight. When the night has passed, the insurance is sold. The buyer of SPY is paid for holding the night others don't want.
- **Rule:** LL97's trigger, unchanged (KRE and KBE three deviations below what SPY implies over an hour, TLT up), 10:30-15:15. Buy SPY in the closing auction; out at 10:30 the next morning.
- **Control / kill:** nights after SPY falls of equal size *without* a bank break; same trigger with XRT and XLI. Dead under twice the control: the mirror (strong banks) also made +9.2, so part of this is the market's own drift.
- **Variants:** main; next close (the tested horizon); without the TLT condition.
- **Arithmetic:** LL97 *followed* the break and lost 23.7 (t -2.6, 102 trades) by the next close, 21.0 without TLT, exactly 0.0 by the same close. Expect 10 by 10:30 against 1.7. **17 a year**, in clusters. The 23.7 spans the night *and* the next day; nobody has seen which part comes by 10:30, so report both exits. Capacity large.
- **Data:** have.
- **Nearest:** LL97 with the sign turned *after* seeing it. Only 2018-2021 can prove it.

## MX-06 · The jury on yields: four funds have voted, the bond hasn't moved
- **Story:** (slope) XLU answers TLT with .13 over five minutes, .27 over two hours, .37 over the day; IYR .10 / .25 / .28, KRE -.15 / -.26 / -.32. LQD, the noise check, loses only a fifth. So equities and yields agree over *hours*, and nobody says who waits for whom. When all four rate-sensitive funds have moved one way and TLT stands still, money has already been shifted for a reason.
- **Rule:** 12:00. Moves since the open less SPY's: XLU up, IYR up, KRE down, XLF down, each by at least a third of its own unit = "yields fall"; the reverse = "yields rise". TLT under half a unit since the open. Buy (sell) TLT at 12:01, out at 15:00.
- **Control / kill:** a jury that doesn't know yields (XLI, XLB, XLK, XLY). Dead under 3, or if that jury does as well.
- **Variants:** main; vote at 11:00; three of four.
- **Arithmetic:** 4-6 against 1.0. 56 days in six years: **9 a year**. Too few to stand alone; it's here for the direction of the wait.
- **Data:** have. **Nearest:** LL85 and LL99 (equities follow TLT). This is the other way round and needs no fitted slope.

## MX-07 · Bond day, unless the jury is against it
- **Story:** Mortgage holders must sell duration when yields rise, on the same day (TR-13). If utilities, property shares and banks don't believe the move, it was a print, not a flow.
- **Rule:** 12:00, TLT over 1 unit since the open: follow, out at 15:00. No trade when the four funds of MX-06 unanimously say the opposite.
- **Control / kill:** the vetoed days, followed: must lose. Dead if they earn, or if the rest is under TS17's TLT line.
- **Variants:** main; only with a unanimous jury in favour; out in the auction.
- **Arithmetic:** TS17's control, TLT followed from 11:00 to the close: 5.9 (t 3.0) at 2.0. Expect 5 against 1.0. 418 such days, 91 with a jury in favour, 25 against: **65 a year**.
- **Data:** have. **Nearest:** TS17, TR-13. This is a veto on somebody else's trade: judge it together with TR-13, never as a second one.

## MX-08 · When everything jumps, the difference is noise
- **Story:** MX-01 without a twin. In the 14:00 bar of statement days the 95th percentile of a stock's move against its sector fund is 40 bp, 22 bp on other days, and the statement mentions no company.
- **Rule:** Ranks 1-500, no news. SPY's bar beyond 5 units (10:00-14:55). Own move in the bar less sector fund, less (day slope on TLT x TLT's bar). The 25 largest on each side, against it, balanced, out after 60 minutes. One jump an hour. The names of MX-01's pairs are left out, or the two are one book.
- **Control / kill:** the same tails in ordinary bars (LL83, TS44: 1-2 bp). Statement and minutes days *apart*: there LL18 traded almost this and lost 3.3 (t -1.3, 5,442 trades), with slopes that missed two thirds of the rate exposure. Dead under 6.
- **Variants:** main; after falls only; out in the auction (cost 4.2).
- **Arithmetic:** LL64's large names 4.2, after falls 7.5 (t 2.6), at 6.2. Expect 7 against 6. *Recounted:* 447 jumps at least an hour apart on 313 days in six years: **3,700 trades a year on 52 days**, so the unit of evidence is the day. Marginal; it lives or dies with the auction exit.
- **Data:** have. **Nearest:** LL64, which trades the beta gap; here the beta gap is removed and the rest is traded.

## MX-09 · The index jumps and credit doesn't answer
- **Story:** A jump of SPY that high-yield bonds share is news about the economy. One that HYG ignores was a futures order. Nobody hedges a futures order in credit.
- **Rule:** SPY's five-minute bar beyond 5 units, no scheduled figure in it. HYG's move in the bar under a quarter of (60-session five-minute slope x SPY's bar). Against SPY, out after 60 minutes, no hedge.
- **Control / kill:** jumps that HYG confirms (396), faded: must lose or be zero. Dead if the two differ by under 3.
- **Variants:** main; out after 30 minutes; HYG *and* TLT silent (13 events: report only).
- **Arithmetic:** 3-5 against .5-.8. 84 of 784 jumps: **14 a year**. A dial for index trades more than a trade.
- **Data:** have. **Nearest:** FH-07 (TLT as witness, before the bell), TS12. TLT is no witness here: a jump of 5 units means 1.8 units in TLT and 3.0 in HYG.

## MX-10 · The creep: a yield that walks has no audience
- **Story:** A yield that jumps is on every screen. One that walks a full unit through a morning without a remarkable quarter of an hour isn't, though such walks are larger (72 bp against 55).
- **Rule:** 12:30. TLT over 1 unit since the open, its largest 15 minutes under 40% of the move. XLU's move less SPY's under half of (day slope, 120 sessions, x TLT's move): XLU towards it, against SPY at its day slope, out at 15:00.
- **Control / kill:** the same shortfall on jump days (LL85 traded jumps: 0.1). Dead under 3.
- **Variants:** main; GDX (slope to 12:30 .78 on walks, 1.22 on jumps, 1.00 over the day); IYR.
- **Arithmetic:** slope up to 12:30 on walks against jumps: XLU .26 / .33, IYR .21 / .36, GDX .78 / 1.22, KRE -.26 / -.32, XLF -.10 / -.15, life insurers -.26 / -.33, airlines on USO -.24 / -.29: seven of seven smaller, no single one significant. Missing in XLU: .11 x 72 = 8 bp; expect 4 against 3. **20 a year.** GDX: 16 bp missing at 4, but LL93 and EV145 lost there.
- **Data:** have. **Nearest:** LL85, LL86.

## MX-11 · Twins at the oil minute
- **Story:** At 10:30 on Wednesday the table speaks about crude, not about one producer against its neighbour.
- **Rule:** MX-01 with the minute = the 10:30 bar of report days and pairs whose two names both have a day slope on USO over two standard errors. Same habit filter, same exit.
- **Control / kill:** with the habit; Wednesdays without a report. At the oil minute the habit repeats in **79%** (87% before the filters; gas against oil, hedged against unhedged), so the filter decides everything.
- **Variants:** main; builders' pairs in the 10:00 bar of new home sales.
- **Arithmetic:** 10 against 7. *Recounted with every filter:* 72 trades in six years, **12 a year**, none in 2013 and 2014 (few producers' pairs passed .6 then); median split 60 bp. The talk's 40 a year didn't take out news. A second sample for MX-01's law, not a trade: report it with MX-01, never alone.
- **Data:** report days as in MX-02. **Nearest:** MX-01.

## MX-12 · New homes: a jump on a number that isn't one, sign unknown
- **Story:** At new home sales (10:00) builders move 42 bp against SPY in five minutes, 14 on other days; on 33 of 70 days over 2 units, median 118 bp, 94% of them in the headline's direction. The Census Bureau's own error band (about 16%) contains 65 of the 70 changes. Either builders overreact to noise, or holders are slow. EV143's fund line (+21.2, t 1.7, 48 trades, 25 of its 32 trigger days new homes) says *slow*.
- **Rule:** 10:05, builders (SIC 152, 153) and ITB less SPY beyond 2 bar units. **Both signs are open.** 2005-2011 decides between follow and fade; we ask for that before 2012-2017 is touched. Out in the auction, SPY hedge.
- **Control / kill:** |t| under 2 in 2005-2011: dropped. 25 to 33 events there at most, so only a large effect can pass. Existing home sales (a count, no sampling error) as contrast.
- **Variants:** none but the sign.
- **Arithmetic:** a prize of 20-40 on either side against 4; **6 events, 60 trades a year**, one bet each.
- **Data:** minute bars before 2012 exist but not as a panel: to be built for 15 names on 80 days. Error bands and dates of existing home sales from public releases.
- **Nearest:** EV143.

---

## Rules and findings (no trade)
- **R1 · The four minutes.** Of all weekdays, business days and five-minute buckets, industries move unusually at four clocks only: Wednesday 10:30 (energy, x1.6-2.0), 14:00 on Fed days, 10:00 at new homes (builders), noon at the crop report. Resting orders in those names go 30 seconds before. (LL77 without cancels 3.0, with cancels 3.8.) Gas Thursday 10:30 for gas producers (30 bp against 18) makes a fifth.
- **R2 · Hedge at the slope of your holding time.** XLU on TLT .13 for five minutes, .37 for a day; refiners on XLE .92 and .67. A trade of an hour and one to the close need different hedges.
- **R3 · XLF is no yardstick for minutes.** Bank of America on XLF 1.15 over five minutes, 1.90 over the day; Regions 1.10 / 1.69, Citi 1.10 / 1.57, in all six years. The likely reason is XLF's tick of 4-5 bp. Rules that measure banks against XLF minute by minute see shortfalls that aren't there. Use a basket of its ten largest members. This touches tested ideas (LL83, LL13, LL85).
- **R4 · 10:00 figures don't move the index.** SPY's 10:00 bar is 5.8 bp on figure days, 4.9 otherwise; TLT 6.2 and 5.0 (sentiment, job openings, construction, new homes, orders, inventories; ISM dates are missing). Ideas on "ten o'clock" (FH-11) should know it.
- **R5 · A ruler.** Prize = (day slope less slope in the bar) x the bar. Under three times the cost, no trade, however true.

- **R6 · What survived honest counting.** Session quota: every idea enters or leaves between 09:35 and 15:55; MX-06 to MX-10 do both (five of twelve). By size: MX-01, 03 and 08 have a sample; MX-02 and 07 some; MX-04, 05, 06, 09, 10, 11 and 12 are event notes that four more years can support but not prove. **Test first:** MX-01 with its control, then MX-02 (after the EIA file), MX-03, MX-05.
- **R7 · What we saw that we shouldn't rely on.** Some older idea files (`intraday4/ideas`) quote ten-year averages of their parents. None of them is used here. MX-05 and MX-12 took their sign, or their doubt about it, from 2012-2017 results.

## Rejected, with the reason
- **The refusal** (who stood still at a figure falls behind): LL18's main variant +2.2 on 5,258 trades; EV143 turns by the close; LK58 vanishes at 2.5 deviations.
- **Beta without a business:** the word list was wrong, not the beta (oil lenders, crane rental). 1-148 names a year.
- **Fell with oil** (split of PF45): macro explains over a fifth of the fall in 453 of 7,121 fallers. Changes nothing.
- **Preview against the official oil count** (Tuesday 16:30): 46 contradicting weeks, but producers' first bar is larger there (.68 against .58), so the trapped are out by 10:35.
- **Before the Fed** (orders wait, dealers empty their books): median stock volume 1.00-1.03 of normal until 13:55. Nobody waits.
- **The Fed minute as catch-up:** nobody is asleep; banks -.47 in the bar against -.26 for the day.
- **Households sell utilities after a bond rout:** no footprint in retail marks (-1.4% against -0.9%, error .6).
- **Refiners in the opening auction:** gone next to XLE (.61 night, .62 full day).
- **Livestock reports at 15:00:** Tyson, Dean Foods deaf to cattle; no bar at 15:00.
- **Lines inside CPI, jobs and retail sales:** no measured bar, no slope. **Banks by their own rate number (item 7A):** worth 13 bp on a 100 bp day in TLT, cost 8.
- **Dragged and sleepy names as a trait:** rank correlation from year to year .15-.23. Only refiners have a reason.
- **Macro factors in the reversal score:** changes 3-14% of its names. **Round trip in sector funds:** 34 "hole only" cases in six years.
- **Fed purchase windows, crude after 14:30, press conference:** with the continuation, afternoon and trend pairs. **Rig count, oil lenders, calendar beta, risk parity, HYG momentum, bond auctions:** on every desk's list, or too few.
