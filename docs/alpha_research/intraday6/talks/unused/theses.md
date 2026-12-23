# Area unused: data we hold but never used inside the day

*Pair A and B, 2026-12-22. Ideas UD-01 to UD-14, best first. All counts are 2012-2017 and contain no return after an event. Returns quoted (gross / t / cost)
are from `results_2012_2017.tsv`. "Forecast" is our own guess. T7 means turn 7 of the talk. The counts of pinned targets (UD-01, 03, 07, 09, 11) were redone in the final check: the talk's
version let a day's own return into the ten-day volatility and so left out the very days on which a deal broke. Where this file and the talk differ, this file is right.*

## What the talk found

1. **One kind of stock has somebody crossing the spread all day, every day: the target of a cash deal.** Signed share of volume to 15:30 (tick rule), less
   the median of names of the same size that day, 20 sessions after each label (T9, T11):

   | label | after | before | |
   |---|---|---|---|
   | target, paid in cash (113 deals) | **-.063** (.005) | -.002 | from the first session, -.058 still in sessions 21-60 |
   | target, paid in shares (33) / mixed (73) | -.001 / +.001 | | the holder keeps a stock, so he isn't in a hurry |
   | tender offers, by days since the 14D-9 | -.062 (0-14), **-.072** (15-29), -.051 (30-44) | | |
   | calm stocks (10-day volatility under 45 bp) without a deal | -.004 | | 32,816 name-days; with a deal -.052 on 23,195 |
   | new 13D, day 0 / 1-5 / 21-60 | +.015 / +.004 / -.005 | -.001 | deals excluded |
   | acquirers with a share ratio (151), sessions 1-3 / 4-10 / 11-30 | +.004 / +.003 / +.006 | | the arbitrageurs' short sales can't be seen |
   | delisting notice, day 0 only | -.027 (.009) | -.007 | |
   | proxy fights without a deal, offerings, 13G, Form 144, shelves, most 8-K items | within .008 | | |
   | buyback paid in the quarter, none to over 3% of the company | +.001 to .000 | | not visible |
   | published fails, ten classes | -.001 to .000 | | not visible |

   This table should be read before anybody writes another "forced buyer" story.
2. **The unread columns of the trade buckets say nothing about later flow** (T10, 622,921 name-days). Correlation of flow to 11:00 with flow 11:00-15:30: .117 for all;
   contingent trades .125, blocks .121, clock seconds .078, midpoint prints .032, dark share .046, no large print yet .189. Whoever knows flow at .19 knows
   prices at a basis point.
3. **5,020 single prints of over 5% of a day's volume appear before 09:30 at exactly last night's close**, with no story, up to 385 names on one morning.
   Nobody works anything off afterwards: first-hour flow continues with .120 against .107 elsewhere (T7).
4. **The macro folder holds no unread hour** (T11). Volume of twelve funds in the bucket after a release: new homes (ITB +1.74 log units), Fed minutes (SPY +1.27),
   construction/ISM (+.51) move; reverse repo 13:15, loan officers 14:00, Dallas 10:30, median CPI 11:00, inventories, vacancies, and consumer sentiment at 10:00
   don't. *Trap:* the table gives 12:00 for the mortgage survey; in 2012-2017 ITB reacts at 10:00 (+.15), not at 12:00 (-.18).
5. **Two readings of the option market are in the house.** The Cboe file has true *opening* values for VIX, VIX3M and RVX (OVX, GVZ, SKEW and VVIX only repeat the
   close; VXN and VXD are often stale). And option makers report stock, calls and puts in 13F.

## Definitions

- **Pinned target:** (a) *by the tape:* opening at least 10% above the last close, price over $5, high to low 10:00-10:30 under 60 bp; live from the next session until the first
  daily range over 250 bp; or (b) *by paper:* merger proxy, 14D-9 or third-party tender (subject) public in the last 200 days **and** ten-day volatility under 50 bp up to
  yesterday. Not: consideration other than cash in `merger_terms`, where known. Out for good at a story of a broken or changed deal. Together 26,047 target-days in 567 names, 17 a
  day; 3,322 of the tape's 9,610 are not on the paper list. The tape rule needs no parsing and works live. **For the code:** volatility and range must end with yesterday, and the day that ends the life of a target
  belongs to the sample. Otherwise the broken deals vanish and every idea here looks safe.
- **Session VWAP:** all trades since 09:30, moved every five minutes. **Lone:** at the fill, the equal-weighted other live targets (at least five) stand above -4 bp since the open.
- **Tail, measured (all target-days, no trade behind it):** 15 of 23,416 sessions with a fall of over 5% from the open, 45 over 3%. Of the openings, 25 were worse than -150 bp (mean -344), 3 worse than -500, one at -22%;
  40 were better than +150. Bad nights cost .33 bp a target-night, good ones gave .76. 2012-2017 was a kind time for deals: 2018-2021 may not be.
- **Deal-book hedge: none.** The basket has a beta of .075 to SPY.
- Resting orders fill only when a bar trades *through* the limit. $25,000 an order; at most a tenth of the median auction for auction orders.
- **Exits:** closing auction 1.2 bp. A second exit, 15:50 at the market, is named where it is an honest variant (half a spread, about 1.5 bp in pinned targets).

---

## UD-01 · The lone dip in a pinned target

- **Story:** A pension fund or a private holder has its 30% premium. The rest of the gain isn't worth his time, so he sells at 11:20 at any price near the bid. He pays for *leaving*, not for
  an opinion, and he does so every day in every hour (-5.6% to -7.8% of volume). Merger funds take the other side but want a margin and have limited money.
  The value is signed, so the dip can't be news about the business.
- **Rule:** every pinned target, 10:00-15:30: rest a buy limit 12 bp below the session VWAP while the book is not falling (lone) and there is no story or 8-K since the last close.
  One fill a name a day. Out in the closing auction. No sell limit: offers stand on the side where the holders sell. If the bar that fills us closes 100 bp below the limit, leave at the market.
- **Control:** the same bid in calm stocks without a deal (volatility under 45 bp); fills when the whole book is down. **Killed if** under 3 bp gross *with the broken deals in*, or if the calm stocks earn the same.
- **Variants:** main; 8 bp; 20 bp; out at 15:50 at the market.
- **Arithmetic:** forecast 5-6 at a cost of 1.2-1.5. Fills a year: 1,338 at 12 bp (749 in 2012, 1,889 in 2017), 1,920 at 8, 701 at 20. Tail: 14 of 8,031 fills happened on a day with a fall of over 5%
  (5 in a bar that closed 100 bp under the limit); at -800 each that is 1.4 bp a fill and is inside the forecast. Noise about 25 bp a fill, 35-40 with those days, error .4. Capacity is the limit: the bid shows about 1,700 shares.
- **Data:** have.
- **Nearest:** LL77 (resting around a guess of fair value, 7.1 at 2.2 in ranks 1-200), EV105 (level against the terms on day one). Different: signed value, a measured one-sided seller, no hedge.
  FI-06 (targets after *another* deal breaks) uses nearly the same list: build it once, and take FI-06's days out here to see that the two aren't one.

## UD-02 · Deal morning

- **Story:** On the first day almost every holder's job is done at once: a median of $372M changes hands after 10:30, 6.4% of it net to the bid, about 18 times the dollars of a later day.
  The buyers are the same few merger funds, who haven't read the agreement and are paid for taking it before they have.
- **Rule:** the detector (gap of 10%, range 10:00-10:30 under 60 bp). At 10:30 bid at the midpoint, at 11:00 at the market. Out in the closing auction of the third session (day 0 counts as the first).
- **Control:** gaps of 10% with a range over 300 bp; the same names from session 20 on, three sessions: this is the drift that belongs to everybody and must be subtracted.
  **Killed if** the median, or the mean without the three best trades, is under 5 bp after the drift.
- **Variants:** main; same close (bar: 4 bp); range under 100 bp *and* a story (283 mornings, 79% real targets).
- **Arithmetic:** forecast 10-15 over three sessions, 4-6 to the same close; cost 2 + 1.2. 189 mornings in six years (26-40 a year), 90% filed as a target within 150 days. Error 3-5. The one hint, EV105's
  control at 0-2% (25.4, t 2.8, 75 trades, five sessions), was seen before the rule was written, so it proves nothing.
- **Data:** have.
- **Nearest:** EV105 (parsed terms, wide spreads, -25). Different: the tape tells the deal by its silence; quiet names instead of wide spreads.

## UD-03 · The signed price in the opening auction

- **Story:** The most hurried order is the market-on-open order of somebody who read about the deal in the evening. It meets an auction with a median of $150,000 in a stock whose worth is fixed.
- **Rule:** limit-on-open buy for every pinned target 12 bp below the fair start, in by 09:25. Fair start: mean of the last close and yesterday's last-half-hour VWAP (so a high last print isn't
  mistaken for a dip), less a dividend. No order after an overnight story, or when the last pre-market print is already below the limit. Out at 11:00 at the market.
- **Control:** calm stocks without a deal, same dip; the mirror (openings 12 bp *above*, sold on paper only). **Killed if** under 4 bp gross or if the calm stocks earn half of it.
- **Variants:** main; out in the closing auction; 20 bp.
- **Arithmetic:** forecast 7, 5 after the tail, at 2.4 (closing auction) or 2.7 (11:00). 4,003 openings 12 bp or more below the last close in six years, 667 a year, before the two filters and against the plain close, so the
  fair start leaves fewer. In the talk's smaller list about half stood alone in the book (an explanation, not a filter: unknown before the auctions) and as many opened 12 bp above, so part is bounce.
  25 openings were worse than -150: at a mean of -344 they cost 2.1 bp a fill if every one of them fills us. The forecast is before that.
- **Data:** have.
- **Nearest:** TS27 (10.6 at 6.5 at two units, unknown value), FL28. Different: the value is signed.

## UD-04 · The customer falls during the session

- **Story:** A supplier sells a tenth or more of its goods to one firm. When that firm moves hard at noon, the supplier's holders don't look: the link stands in a 10-K footnote. LL29 took 09:45, 12:00
  and the close, whatever the hour of the shock, and made 55-75 in three sessions (t 3.1-3.4); 59.0 at 9.7 still at 12:00.
- **Rule:** at each half hour 10:30-15:00: the customer's move since the open beyond beta times SPY exceeds 2.5 of its daily residual deviations for the first time today; the supplier has moved less
  than a quarter of (share of sales x customer's move). Enter in the customer's direction at the market, sector ETF as hedge, out in the third closing auction.
- **Control:** thresholds 2.0 and 3.0, with the order predicted (2.0 pays least, 3.0 most) in *both* graphs: the reported customers (10% of sales or more) and LK60's enlarged one. Links that ended two
  years ago. **Killed if** the order fails in the reported graph or the main earns under 12.
- **Variants:** main; threshold 2.0; 3.0; enlarged graph; out the same day at 15:50.
- **Arithmetic:** forecast 25 at a cost of 5 (median supplier $34M a day; half a spread at midday, auction, hedge). 1,394 supplier events at 2.5 on 593 customer-days, 2,916 at 2.0 (385-615 a year);
  about 900 a year with the enlarged graph (estimate). Average per customer-day before the t: error near 10.
- **Data:** have.
- **Nearest:** LL29, LK60 (6.2 at 4.6: same links, small shocks, one trade at the close). Different: the shock starts in the session and is large.

## UD-05 · The makers' delta, and the Friday it dies

- **Story:** Option makers who are long options sell every rise and buy every fall, and want to be flat by 16:00. That holds a stock back. The hedge dies when the front strikes expire. 13F shows,
  name by name, how large the makers' books are: they file for 2,100-2,350 of our names.
- **Rule:** nine makers (Susquehanna, Group One, Peak6, Walleye, Spot, Timber Hill, Integral, Simplex, HAP), last 13F that is `known`. Book = (calls + puts) / 20-day dollar volume. *Clean* names only: published
  fails under 5% of a day's volume (this takes out 22% of ranks 1-1000 in May 2015; 20% would take out 4%: variant if too few names remain), no special dividend in the filing's quarter (large books are often conversions in hard-to-borrow stocks: HLF had the largest). Ranks 1-1000, top third of
  the book within the clean names. **Monday to Thursday of the week of the third Friday:** residual move since the open beyond 1.5 units at 14:00, no news: against it, market, out at 15:50.
- **Control:** a double difference: (big less small book) x (expiry week less the four sessions from the Monday after). Match the thirds by rank and volatility within the week. A trait of size can't know the
  calendar. **Killed if** the double difference is under 2 bp or the traded cell under 5.
- **Variants:** main; closing auction; beyond 1 unit; all four weeks (shows the trait alone).
- **Arithmetic:** a book of 2.5 days and one daily deviation turn into some 3-4% of a day's volume to be traded against the move (T3). Forecast 6-7; cost 4.5-5.5 in ranks 1-1000, 3-3.5 in 1-500. About 2,000
  triggers a year beyond 1.5 units, 4,200 beyond 1, for all residual moves (from December 2013: in the older text filings only Susquehanna, Peak6 and Walleye show
  options). That leaves four years and 48 expiries before 2018, so the error of the double difference is about 2, not the 1.6 of the talk: a kill at 2 bp is one error wide. The verdict comes from 2018-2021 with it.
- **Data:** have (table by name and quarter must be built from `holdings_13f`, an hour's work).
- **Nearest:** PF60 and OP38-OP40 (wait for bought option data), PF23 (the fade without a reason), FL79 (index). Different: free book sizes by name, and the calendar as proof.

## UD-06 · The fund's own receipts

- **Story:** When customers buy a sector fund off exchange, the market maker sells it to them short and creates new units later. FINRA publishes those short sales at 18:00. A high share means yesterday's customers
  bought, and they have finished. Creation data (PF69, CF51) would have to be bought; this is the free shadow.
- **Rule:** the 19 sector and industry funds without XLF and XBI (dear), as they exist. Short share of off-exchange volume, z against its own previous 60 sessions, less the day's mean over the funds.
  Next session: short the three highest, long the three lowest, 09:35 at the market, out at 15:50 at the market.
- **Second arm, same clock:** FT21's residual (shorting that retail buying doesn't explain) averaged over each sector's members, same trade. Together they answer an open question. If FT21 (5.2, t 7.3) is
  *informed* shorting, the members' sum pays and the fund's receipts don't. If it is the *finished buyer* (T7: no covering in the first half hour, signed flow -.0008), both pay with the same sign.
- **Control:** the same z two sessions old; days on which the fund's own tick flow was opposite to the receipts. **Killed if** under 2.5 bp.
- **Variants:** main; only beyond 1.5 deviations (50-140 days a fund on the high side); to the next open.
- **Arithmetic:** forecast 2.5-3.5 at a cost near 2. About 1,500 trades a year, error .6-.8. The label is checked: the z goes with same-day retail buying (.16), tick flow (.16) and relative return (.07);
  day-to-day correlation only .2-.3.
- **Data:** have.
- **Nearest:** PF69, CF51 (to be bought), FT21 (stocks, auctions). Different: the fund as the customer's ledger.

## UD-07 · The last two weeks of a tender offer

- **Story:** A tender runs at least 20 business days, so its end is known on the day it is filed. Whoever sells in the last ten sessions gives up what is left for having cash a few days earlier. Selling pressure is highest there
  (-.072, days 15-29).
- **Rule:** UD-01's bid, but 5 bp below VWAP, for targets between the 8th and the 18th session after the 14D-9. Out at 15:50 the same day.
- **Control:** UD-01's fills at 5 bp in merger-proxy targets on the same days. The prediction is sharp: tenders must earn at least 2 bp more. **Killed if** they don't.
- **Variants:** main; 12 bp; held to the next close (a break this late is rare, but it comes overnight).
- **Arithmetic:** forecast 3-4 at 1.5. 526 lone fills at 5 bp in six years (97 names), 193 at 12: under 90 a year, noise 25-30, so the difference to the control has an error of 1.5. A gap of 2 is a hint, no proof. A cut of UD-01, not a book of its own.
- **Data:** have.
- **Nearest:** UD-01, CF30 (the day after an *issuer's* tender).

## UD-08 · No dip where a finished buyer stood yesterday

- **Story:** An unusual amount sold short off exchange, beyond what retail purchases explain, mostly means that a dealer filled one large buyer. Today that buyer is gone. A stock that falls today has lost its support;
  one that rises where nobody of the kind stood is a better fade.
- **Rule:** PF23 as it stands (13:00, five parts, cheap list), but drop buys in the top third of yesterday's FT21 residual and sales in its bottom third. Out at 15:50 or in the auction.
- **Control:** the dropped trades (must earn at least 2.5 bp less than the kept ones); the same cut with the residual five sessions old. **Killed if** the difference is under 2.
- **Variants:** main; fifths instead of thirds; ranks 1-500.
- **Arithmetic:** PF23 3.9 (t 11.5) at 5.4. Forecast kept 5, dropped 2. 56,332 trades: the difference has an error of .8, so this is decided at once. In ranks 1-500 the cost is 3.5-4. Not for fallers (PF45, TS60): the error
  between thirds would be 41.
- **Data:** have.
- **Nearest:** FT21, PF34, S-11. Different: a statement about today's move, not about the stock.

## UD-09 · The wrong side crosses

- **Story:** In pinned targets the seller always crosses. A half hour in which *buyers* cross on triple volume is an exception: somebody pays the spread for a thing of fixed worth, so he thinks the sum or the
  date will change. The price can't warn anybody, because holders fill every offer: it has moved 2.4 bp.
- **Rule:** pinned target, half hour with a signed share over +.4, volume over 3 times normal for that half hour, no single print over 40% of it, no story or filing in the last 60 minutes. Buy at the market at its end, out in the
  third closing auction.
- **Control:** the same names at other half hours; the mirror (sellers under -.4 on triple volume, 1,631). **The test is a count, not a mean:** the share of trades more than 200 bp up at the third close. **Killed if** it isn't at
  least double both controls.
- **Variants:** main; five sessions.
- **Arithmetic:** between 834 half hours (each measured against the name's usual volume in that half hour) and 1,652 (against a thirteenth of its median day) in six years, 140-280 a year. The story filter takes out only 5% (1,652 to 1,562). Forecast median 3, mean 8-12 at 2.7. All of it in perhaps ten names in six years: a clue rather than a book.
- **Data:** have.
- **Nearest:** OP19, OP24 (options). Different: needs no options.

## UD-10 · Small-cap fear in the first minute

- **Story:** RVX opens too high for what VIX and both gaps say: somebody bought protection on small caps in the first minute. The dealer hedges by selling IWM, not SPY, and is done by 09:45.
- **Rule:** RVX's opening log change against VIX's, SPY's gap and IWM's gap, regression over the previous 60 sessions (a hedge ratio, not a fit to returns). Surprise over 1.5 deviations: long IWM, short SPY at equal beta; under -1.5
  the reverse. In at 09:45, out at 12:00, all at the market. No trade if either gap exceeds 1.5%.
- **Control:** the same rule with *yesterday's closing* surprise. **Killed if** under 4 bp.
- **Variants:** main; out at 15:50.
- **Arithmetic:** 240 days in six years (31-53 a year). Forecast 3-5 at 1.5. Error 2, so it is only just decidable. The surprise has a correlation of -.06 with VIX's own.
- **Data:** have, with one gap: the file has no time stamp for the first value, which came late on wild days (24 August 2015). Hence 09:45 and the gap limit.
- **Nearest:** FL5, LL16. Different: a same-day option reading.

## UD-11 · The seller's last hour

- **Story:** The last hour is the most one-sided in pinned targets (-7.8% against -5.6 to -7.1). The seller must be done by 16:00; merger funds are full for the day.
- **Rule:** UD-01's bid (12 bp) between 15:00 and 15:50, held to the next opening auction.
- **Control:** UD-01's fills at 10:00-12:00 held to the same opening. **Killed if** the late fills don't beat the early ones by 2 bp.
- **Variants:** main; out in the closing auction.
- **Arithmetic:** forecast 5 at 1.2, 587 fills a year (counted, 15:00-15:50, 284 at 20 bp). *The risk is the night, and it is now measured:* bad openings cost .33 bp a target-night on average, good ones gave .76, so on 26,047 target-days
  the night was no reason to stay out. Fills after a late dip may be worse than the average night. One break at -20% on 587 fills costs 3.4 bp for that year: cap the number of names held.
- **Data:** have.
- **Nearest:** UD-01, FL20.

## UD-12 · The day a stock is shut (event note)

- **Story:** On the day an FDA committee sits in public, the sponsor's stock doesn't trade while rivals and partners do. The discussion is broadcast; the neighbours' holders don't listen.
- **Rule:** a drug or device maker of ranks 1-2000 that traded yesterday and has no trade by 10:00. When a story on it appears during the session (the vote), take its five closest text peers and the firms with a registered trial in
  the same indication that have moved under half a unit. Partner (named in its 10-K): with the verdict; rival: against it. Read by a person or a model. In at once, out at 15:50.
- **Control:** the same peers on the same day before the story. **Killed if** the sign rule is right in under 60% of cases.
- **Variants:** main only.
- **Arithmetic:** 31 one-day closures in six years, 29 of them drug and device makers (T9). Five days a year, perhaps 15 trades, cost 12-20 in biotech. Not decidable in a back-test: an alert for the trading desk.
- **Data:** have; committee dates would be a free download.
- **Nearest:** EV155 (8.2, t .9, every drug headline), LL115 (peers price a paused stock). Different: the reverse direction and a state known at 10:00.

## UD-13 · Two standing rules from dead ideas

- **Never buy a hard-to-deliver stock in the buy-in's opening auction; sell there.** Fails plus a short burst: +13.6 from the close to the open, -9.7 to 10:30 (CF28, 915 trades); about half of it such names do on every night. About 150
  cases a year in ranks 1-1000 (fails over a fifth of a day's volume, short burst over four times normal). As a trade it needs shares one can't borrow; as a rule for exits and entries of other books it costs nothing.
- **Keep pinned targets out of every other book** (fades, breakouts, peers), and never rest a *sell* order for profit in one.
- **Killed if** the openings of such names, bought by other books, do no worse than their other openings.
- **Data:** have. **Nearest:** CF28, FL70, TS99-type filters.

## UD-14 · Words that move together (last place, and why it is kept)

- **Story:** A theme the industry list doesn't know (users of one drug wholesaler, suppliers to one phone maker) moves some of its members by 11:00; the others follow.
- **Rule:** residual to the 3-digit industry, open to 11:00, in units of 20 sessions; every word in the last 10-K used by 8-60 companies; mean over its users beyond 5 errors, and the users don't sit in one text-peer group. Follow with
  the users under a quarter unit, in at 11:05, out at 15:50.
- **Control:** words shuffled within the industry. **Killed if** under 12 bp.
- **Variants:** main only.
- **Arithmetic:** 2014, 938 names: 165 word-days beyond 5 against 57 after shuffling; four laggards a hit; about 160 trades a year, a third of them noise. Forecast 12 at 7, error 9 in one year, 4 in six. B voted to strike it. It is here
  because the table is done and nobody should build it twice.
- **Data:** have (`links/tenk_words`). **Nearest:** FT12 (2.5; needs the word in a headline), W-03.

---

## Rejected, with the reason

- **Cash from closed deals goes into the other targets** (139 closings over $2bn): their volume is .00 log units above normal that day and .03 the next; signed flow unchanged (T8). Its mirror, a new deal drains the old ones: same story, not traded.
- **The arbitrageur's meter in the buyer's stock:** no selling to be seen in 151 acquirers (T9).
- **Merger book on a bad afternoon:** -7.2 bp on 71 days with SPY down over 80 bp (T4).
- **Share deals with a resting bid at ratio times the buyer:** no hurried seller there (T11).
- **Shorts under water cover in the first hour:** signed flow -.0008 after fresh shorts, +.0039 after ordinary days (T7).
- **Baskets printed before the bell are worked off during the day:** .120 against .107 (T7).
- **Word veto for fades:** 3% of stretched names are really explained (T6). **Words in headlines and on the tape at once:** 6 cases against 8 by chance (T8).
- **Makers provably short options (stock above puts):** 4 names of 160 with a large book in ranks 1-500 (T3).
- **VIX's first value against SPY's gap:** 191 days, error 5 on a forecast of 3. Its small-cap twin is UD-10.
- **Fallers split by yesterday's shorts:** error 41 between thirds (T3). **Suppliers that fall too much:** 183 in six years (T8).
- **Cash deals announced during the session, found by the tape** (10% in 30 minutes, then 30 quiet ones): 4 in six years (counted for this file).
- **Implied against realised range (RVX, OVX, GVZ, VXN), pins only where the makers' book is large, sector sums of FT21 alone:** on everybody's list; the last lives on as an arm of UD-06.
- **Quotes per trade as a sign that no machine watches:** a stable trait (.56 from month to month) but it names nobody who must act; a selector at best. Not developed.
- **Peers from registries (device codes, trial conditions) as further votes in the session:** never got past a sentence.
- **Mute about today's session:** trials, 510(k) and PMA, adverse events, patents and their values, USAspending, lobbying, Congress, ADV, margin debt, threshold list (9-22 names a year). **No history before 2018:** short interest, N-PORT (2019), ATS volumes (December 2021).
