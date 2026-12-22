# Intraday round 4 · ideas: price, order flow and execution (PF)

*Written 2026-12-22 from the 2012-2021 results, the ledger tables and field checks on 2012-2021. No new return statistics.*

**What I already knew about 2022-2023.** The session's background text and commit titles told me that nine of 13 checked trades held
there, then two of five, and that a combined book did well. A folder listing also showed the file names of twelve trades kept for that book.
I opened none of those files and picked nothing because of it. The brief's own list of checked trades is respected: where one is
a parent, only its mechanism is used, in other names, legs or auctions.

## What the tests taught me

1. **There is one intraday reversal, seen through a dozen windows.** LL63, FL82, LL55, LL54, LL43, LL51, LL107, TS58, TS66, TS44, LL83 and FL85 all fade a
   residual move and all make 1-5 bp, in 9 or 10 of 10 years. Testing a thirteenth window is pointless. What changes the size:
   how extreme the move is (LL51 at 3.5 units 4.7 bp, at 5 units 14.3), how good the yardstick is (LL43 against the sector ETF 4.1, text peers 4.8, the most
   correlated names 6.6; the single best partner in LL57 12.8), and leaving in the auction. Volume, news and
   round-the-clock details hardly matter, against most stories.
2. **It stops at the bell and then turns round.** The same kind of no-news extreme that fades until 16:00 *continues* after it: TS90, bought and sold the
   wrong way round, lost 3.1 to the next open, 8.9 to 10:00 and 7.1 to the next close (cost 3.4). LL51 falls from 4.7 at the close to 1.0 a day later,
   LL54 from 1.0 to -0.9. So day traders supply liquidity by day and leave at the close; the night belongs to someone else. The exit of the
   fade and the entry of the follow are the *same* closing order.
3. **The bounce between bid and ask does not explain it.** I checked the quote sample (one session a month): when a stock is in the extreme 5% by its move *since
   the open*, its last trade sits only 0.3 bp from the mid on the side of the move. For moves of the *last five minutes* it sits 1.5-1.6 bp off. Our fills are later VWAPs, so
   profits are clean either way, but signals built on one bar (TS44, LL83, TS46) are partly picking bounce, and TS46 indeed falls from 1.1 to 0.3 when entered five
   minutes later. Build scores on moves since the open or longer.
4. **Resting limits lose because of who fills them.** EV160's fills at 1.5, 2 and 3 sigma lost 10, 14 and 26 bp within minutes, in every year; FL80, TS102 and FL81 the same. The auctions are the
   exception: there a limit gets the common price, better than the limit, together with everybody else.
5. **Some of the best numbers sit on the wrong side of a thesis**, so nobody listed them: dividend payers lose 18-19 bp between open and close on the ex-date and the pay date
   when the yield is over 1% (FL61, FL59, cost 4.8, t -5); retail frenzies *rise* 21 bp overnight (TS76); breaks on three times the volume reverse 11-12 bp at real and at fake levels (FL80); pre-market index moves
   fade (TS14, 4.7 at cost 1.9).
6. **Costs are lumpy.** In the quote sample (2018-2021, midday) the effective half-spread is 0.8-1.6 bp for ranks 1-600 priced $50-100, but 3 bp at $10-20 and over 5 below $10, *whatever the rank*. Rank is
   the wrong filter for a small edge; price band and rank together are the right one.
7. **Arithmetic.** Crossing at midday and leaving in the auction costs about 3 bp in cheap names; in and out through auctions 2.4-2.9. A 2 bp edge never pays alone. Five of them with low correlation,
   netted into one order, share one cost.

## Conventions used below

- **Cheap list:** ranks 1-600 by 21-day dollar volume, price $20-300, expected half-spread at most 1.5 bp from last month's cost model. Fixed by cost, not by results.
- **Residual:** return less beta times SPY and the sector ETF. **Unit:** the 60-session standard deviation of the residual over the same clock window, ending yesterday.
- **No news:** no story and no filing public between yesterday 16:00 and one minute before the decision, and not the session after an earnings release.
- **Decisions** for the close at 15:40, for the open at 09:25. "Close" and "open" mean the auctions. Midday entries are the usual 3-minute VWAP after the decision.
- **Judging.** Thresholds are fixed here. Where a choice or a weight has to be fitted it is fitted on 2012-2017 and judged on 2018-2021. Those years are already in the results table for every parent, so
  for part B the real test is the untouched window. Gross figures quoted for parents are facts from the table; those under "Expected" are my guesses.
- **Every reversal test** should also report the entry delayed by 5 minutes and the result without its best 10 days.

## A. New theses

#### PF1 · Whose book is being sold?
- **Story:** When one fund must liquidate, its holdings fall together with no news of their own. Holders see "a bad day in my stocks"; nobody sees that one 13F explains them all. The pressure ends when the fund is done, and the names come back.
- **From:** new; LL71 (style unwinds: 154 bp once over) says forced selling pays, LL39 (one crashed stock's co-holders) says guessing from a single name does not.
- **Rule:** Ranks 1-1500. At 15:40 regress no-news residuals since the open on each manager's active weights (13F as `known`, managers with 20-400 positions, hedge funds and concentrated advisers by the ADV class), one manager at a time. Trigger: a manager's t below -5, at least 15 of its names down more than 1 unit, and he beats every style and industry portfolio as an explanation. Buy his 20 most affected names at the close, hold 3 sessions; hedge SPY and sector.
- **Variants and control:** (1) buy the same day; (2) wait for the first session his names stop underperforming; (3) short with it, same close to next close; (4) mirror for buying. Control: a random manager with equal style exposure.
- **Expected:** 20-60 / 5; a few dozen days a decade, clustered. Refuted if the style-matched random manager does as well.
- **Data:** have; 13F from 2012, class of filer from ADV.
- **Priority:** A; it joins two data sets nobody has joined here and the parent effect is the largest in the digest.

#### PF2 · The client's average price is printed when the order is done
- **Story:** A broker working a client's order prints it at the end as an "average price trade". That print says the buyer who pushed the stock all day has finished. The pressure then leaves.
- **From:** new; FL84 found no edge guessing when parent orders stop from the clock (0.1-0.2 bp). Here the tape says so.
- **Rule:** Prints with the average-price condition (codes 2, W/B on the tape), at least 2% of daily volume. Direction: the average price against the day's VWAP path tells the order's window and side (a buyer's average is below the last price after a rise). Before 15:30 trade against the order to the close; prints after 15:30 or after the close: against it from the next open to the next close.
- **Variants and control:** same day; next day; size over 5%; only when the residual move is over 1.5 units. Control: equally large ordinary block prints.
- **Expected:** 4-10 / 3-5; perhaps 20-60 a day. Refuted if ordinary blocks give the same (FL72: about 1).
- **Data:** to build; one more pass over the trade files keeping conditions 2, 9, 10 and 22 per 5 minutes with price against the last trade (same size as the present bucket table or less). How often brokers use the code by year must be counted first.
- **Priority:** A; a direct sight of what every footprint thesis tried to infer.

#### PF3 · Guaranteed closes leave a hedge to unwind
- **Story:** Large institutions buy the closing price from a broker instead of using the auction. The trade prints after 16:00 at exactly the official close. The broker built the position during the day, moving the price; next morning that pressure is gone.
- **From:** new; TS89 looked at the auction print only.
- **Rule:** From 16:00-16:30 bars: volume within 1 bp of the official close, over 5 times its 60-session norm and over 3% of the day's volume. Side: sign of the residual move 14:00-15:55. Fade from the next opening auction to the next close; ranks 1-1000.
- **Variants and control:** to the next close; to 10:30; only if the auction print moved the same way; follow instead for quarter-ends. Control: same residual move, normal after-close volume.
- **Expected:** 5-10 / 2.5-4; 10-20 a day. Refuted if the control reverts as much.
- **Data:** have; after-hours bars from 2012. In 2018 98% of names in ranks 500-1000 trade between 16:00 and 16:30, a median $0.5M; in 2014 only two thirds, so test from 2015 too.
- **Priority:** B; good story, but the side is inferred.

#### PF4 · Nasdaq still takes orders after NYSE has shown its hand
- **Story:** NYSE publishes imbalances at its cut-off (15:45, later 15:50) and its stocks jump. Nasdaq names of the same industry, driven by the same baskets, can still be traded in their own auction for five more minutes. Those who absorb their side get paid overnight.
- **From:** new; FL9 showed jumps at publication last only 0.4 bp to 15:57; TS88/FL12 rested limits in the auction.
- **Rule:** One and a half minutes before Nasdaq's cut-off (`calendar.moc_cutoff`), average residual move since the NYSE publication of the NYSE names of a 2-digit industry; if beyond 2.5 units, send limit-on-close orders in that industry's Nasdaq names against it, limit at the last price moved 0.5 unit further. Out at the next open.
- **Variants and control:** limit at the last price; market-on-close instead; whole-market jump instead of industry; exit at the next close. Control: NYSE names' move in the five minutes *before* publication.
- **Expected:** 5-10 / 2.5; some 10 names on one day in three. Refuted if the pre-publication control does as well.
- **Data:** have; auction prices, minute bars, cut-off calendar.
- **Priority:** B; uses a real institutional detail.

#### PF5 · Everybody bought at once: baskets, not news
- **Story:** When a basket program runs, most members of an industry get buy orders in the same minutes, although nothing happened to any of them. Baskets carry no stock information. Names pushed most by it fall back.
- **From:** new; LL106 (ETF flow, laggards 1.9 bp) and LL80 (price breadth) never looked at synchrony of single-stock flow.
- **Rule:** Each 30 minutes to 14:30, per 2-digit industry (10+ names, ranks 1-1000): share of members with signed flow beyond +1 of its own norm. Program: share over 60% (norm 16%) while the sector ETF moved under 0.5 unit. Sell the quarter of members whose residual rose most in the window, buy those that did not move, to the close.
- **Variants and control:** buys and sells apart; market-wide instead of industry; hold to the next open; only non-retail flow. Control: same residual moves with synchrony under 25%.
- **Expected:** 3-5 / 3; daily, 20-50 names. Refuted if synchrony does not separate.
- **Data:** have; 5-minute flow 2011-2021.
- **Priority:** B; if it separates, its main use is as a weight in PF23.

#### PF6 · When the faders are losing, wait; when they stop, double
- **Story:** Reversal traders share one book. When it loses fast, risk limits force them out and stretched names stretch further. Once the losing stops, prices snap back and little capital is left to compete.
- **From:** new; LL71 showed 154 bp after a good day ends an unwind; LL63 gives the paper book.
- **Rule:** Keep a paper book of PF23 from 10:00, equal weights, marked every 5 minutes. State at 13:00: its return since 10:00 in units of its own 250-session spread. Below -2: no new fades until 30 minutes pass without a new low, then enter at twice the size, out at the close. Above -2: normal.
- **Variants and control:** daily version: yesterday's book return below -2, enter today at 10:30 at twice the size; five-session version; stay out all day; hold the doubled book to the next close. Control: same state measured on the market's return, not the book's.
- **Expected:** 6-15 / 3 on 3-5% of days; elsewhere it only avoids losses. Refuted if returns after bad mornings are ordinary.
- **Data:** have.
- **Priority:** A; decides sizing of the whole reversal book, and it costs nothing to compute.

#### PF7 · Ten unrelated stocks jump in the same five minutes
- **Story:** Fast market makers absorb one stock's shock, but pull back when many jump together (Brogaard and others, 2018). Then a common seller meets no buyers, and the overshoot is larger and slower to heal.
- **From:** new; LL83 faded lone jumps (1.1-2.3 bp) and bought laggards of co-jumps, never faded the jumpers of a cluster.
- **Rule:** 5-minute residual moves over 5 units, no news. Cluster: at least 8 names in one direction in a bucket, from at least 5 industries, SPY itself under 1.5 units. Fade the jumpers 5 minutes later, to the close; ranks 1-1000.
- **Variants and control:** 60 minutes; 15+ names; falls only; hold to the next open. Control: jumps of equal size alone in their bucket.
- **Expected:** 5-12 / 4-6; perhaps 100 clusters a year. Refuted if lone jumps revert as much.
- **Data:** have.
- **Priority:** B; clear prediction, cheap test. Extends naturally to PF1 (one owner behind the cluster?).

#### PF8 · Retail orders before the open
- **Story:** Retail brokers open at 07:00 or 08:00. Buyers who cannot wait push thin pre-market prices; the wholesalers who sold to them are short at 09:30 and hold the price up until they are flat. Then it sags.
- **From:** new; FL26 and EV21 used regular-hours attention of the day before. Pre-market retail prints were never read.
- **Rule:** `trade_buckets` bucket -1 (known at 09:30): retail buys less sells over the 20-session norm of total pre-market volume, top 2%, and price up from yesterday's close by over 1 unit. Short at 09:35 to the close; ranks 1-1000 and price over $10.
- **Variants and control:** out at 10:30; retail *selling* into a gap down, bought; no-news names only; entry at 10:00. Control: equal gap and volume, retail balanced.
- **Expected:** 12-20 / 6-8; 5-10 a day, mostly after 2017. Refuted if the balanced control falls as much.
- **Data:** have; check that the sub-penny rule works before 09:30 (it should: same wholesalers).
- **Priority:** B; new input, crowded story.

#### PF9 · Evening traders get the wrong price
- **Story:** After 16:00 mostly retail and news algorithms trade. Where the evening move was made on retail prints, the next opening auction, with institutions back, corrects it.
- **From:** new; FL91 (thin after-hours moves without news: 0.1) did not know who traded.
- **Rule:** Bucket 78 and after-hours bars: move from the official close to 20:00 over 1.5 units, retail share of evening volume in its top fifth and signed with the move. Trade against it at the next opening auction (limit-on-open at the evening's last price), out at 10:30 or the close.
- **Variants and control:** earnings evenings only; no-news evenings only; follow when retail share is in the bottom fifth; out at the close. Control: same moves with median retail share.
- **Expected:** 8-15 / 3-7; 5-10 a day. Refuted if the bottom fifth fades too.
- **Data:** have; 2015 on for most names (evening volume is thin earlier). The bucket is stamped next session; its prints are public by 20:00, so 09:25 use is clean.
- **Priority:** B; splits a null result by who made it.

#### PF10 · All auctions closed too high together
- **Story:** On some days most closing auctions print on the same side of the last quotes: an index-wide order. Single-name faders are hedged against exactly this, so nobody is paid to take it. It returns through the index overnight.
- **From:** new; FL99 looked at SPY's move after the cut-off (-10, t -1.0), FL20 at weak last hours.
- **Rule:** At 16:01, value-weighted auction price over the 15:59 price of the S&P 500 members, less SPY's own move of that minute. Beyond 2 units of its 250-session spread: trade SPY against it in the 16:01-16:10 bars, out at the next open.
- **Variants and control:** QQQ and IWM with their own members; the 30 names with the largest auction shares against SPY; quarter- and month-ends only; to 10:00. Control: the same measure from 15:54 to 15:59.
- **Expected:** 4-8 / 2-3; about 100 a year. Refuted if the control works.
- **Data:** have; SPY trades heavily until 20:00.
- **Priority:** B; few trades, but the index leg is cheap.

#### PF11 · The auction's price concession, taken back in the first after-hours half hour
- **Story:** An auction that prints away from the last quotes paid somebody to absorb an imbalance. A third to a half of that comes back within half an hour (Bogousslavsky and Muravyev). We only ever tried from the next morning.
- **From:** TS89, FL12; next open to 10:30 made 6.6 at cost 7.5, limit-on-close fills 18 (mostly a few days).
- **Rule:** Ranks 1-300. Auction price against the 15:55-15:59 VWAP beyond 2.5 units with auction volume over 1.5 times normal. At 16:02 buy or sell in the after-hours market only if the price is still within a quarter of the gap of the auction price; out at the next open.
- **Variants and control:** out at 16:30; ranks 301-1000; quarter-ends apart; hedge at once or at the open. Control: gaps made in the last minute, not in the auction.
- **Expected:** 8-12 / 6-9; 3-6 a day. The after-hours spread decides; measure it on the quote sample or a small extract first.
- **Data:** have; after-hours cost to build (quotes 16:00-16:30 for the 144 sample days).
- **Priority:** C; the cost is unknown and probably high.

#### PF12 · The order that needs more than one day
- **Story:** Big institutions take several days. A side that persists on the exchanges, without retail and without a story, on three days in a row is one buyer who is not finished. The next day begins with more of the same.
- **From:** new; TS67 and FL84 looked for parents inside one day and lost 0.9-1.4; TS43's smooth days gained 2.0 to the next open.
- **Rule:** Daily signed flow without retail and odd lots, scaled by volume; same sign and in the outer third on each of the last three sessions, price moved with it by less than flow normally implies. Enter at the opening auction with the flow, out at the close; ranks 1-1000.
- **Variants and control:** two days; five days; only when the closing-auction share is high too; enter at the previous close. Control: three days of retail flow of one sign.
- **Expected:** 3-6 / 2.5; 20-40 a day. Refuted if the flow does not itself continue on day four (check that first; it is not a return).
- **Data:** have.
- **Priority:** B; first step is a pure flow-persistence count.

#### PF13 · The same buyer comes to every closing auction
- **Story:** FL7 found that a stock's last half hour repeats itself day after day (t 22) but nobody asked why. Orders split across days and sent to the close would do it. They leave a trace: auction volume over normal and auction prints on one side.
- **From:** FL7; 2.5 bp in the last half hour, 0.3-0.4 in other half hours, cost 6.1.
- **Rule:** Ten-session average of the sign of (auction price less 15:50 price) times relative auction volume. Top and bottom 5% among ranks 1-1000, no index event within 10 sessions. Buy or sell at 15:30 in the cheap list, out in the auction.
- **Variants and control:** FL7's own signal alone; both agree; enter at 15:00; ranks by auction share. Control: the same average for the 12:00-12:30 window.
- **Expected:** 4-6 / 2.7; 20-60 a day. Refuted if FL7 is as strong in names with small auctions.
- **Data:** have.
- **Priority:** A; it explains the most significant number of the round and needs only 1 bp more to pay.

#### PF14 · Retail attention has peaked
- **Story:** Retail buying of a running stock dies when the crowd moves on, not when the price is high. The number of small orders tells when. Without new buyers the price has only sellers left.
- **From:** new; FL18 and TS86 sorted on the *level* of retail share and found nothing by day.
- **Rule:** Stock up over 2 daily units, retail trades per 5 minutes reached 8 times normal. Trigger: the 15-minute rate has fallen under 30% of its peak while the price is still within a quarter of the day's range from the high; first time only, 10:30-15:00. Short to the close.
- **Variants and control:** out after 60 minutes; no-news only; ranks 1-500; mirror after panics. Control: total trade count instead of retail count.
- **Expected:** 10-20 / 8-12; 3-8 a day, mostly 2018-2021. Refuted if the total count does the same.
- **Data:** have; retail trade counts per 5 minutes.
- **Priority:** B; timing by arrival rate is new here. Rule 201 names out.

#### PF15 · A block at a discount: the dealer is long
- **Story:** A dealer who buys a block from a client prints it below the market and must sell it on. The stock stays heavy for a day, then recovers. A block printed at the market had two natural sides and means nothing.
- **From:** new; FL72 and TS71 signed blocks by the tick rule and found about 1 bp.
- **Rule:** Off-exchange prints over 2% of a day's volume, priced over 0.5 sigma of a 5-minute move (and over 5 bp) away from the last exchange price. Follow the dealer's exit: short after a discount, from the next minute to the close; reverse at the next close for 3 sessions.
- **Variants and control:** same day; next session open to close; recovery leg only; premium prints. Control: equally large prints within 1 bp of the market.
- **Expected:** 5-10 / 4-5; 10-30 a day. Refuted if the control behaves the same.
- **Data:** to build; price of each block against the prevailing trade, in the same pass as PF2.
- **Priority:** B; it separates the two kinds of block that FL72 mixed.

#### PF16 · Buy the stocks, sell the ETF
- **Story:** A fund that knows something about one stock buys it and sells the sector ETF against it. ETF selling together with buying of a few members marks informed, hedged buying. In those members the flow should last.
- **From:** new; LL106 treated ETF flow as a common signal; TS78 found single-name flow worth 0.2-1.0.
- **Rule:** To 14:00: sector ETF's signed flow below -1.5 of its norm while the value-weighted flow of members is positive. Follow the three members with the strongest non-retail buy flow and a residual under 1 unit, to the next close; hedge with the ETF.
- **Variants and control:** to the close; mirror; only members under 3% of the ETF; to the next open. Control: same member flow on days when the ETF is bought too.
- **Expected:** 5-10 / 4; 2-6 a day. Refuted if member flow on ordinary days does as well.
- **Data:** have.
- **Priority:** B; a distinct reading of two flows we own.

#### PF17 · Busy earnings mornings leave the others unattended
- **Story:** On days when hundreds of companies report, analysts and market makers look elsewhere. A no-news push in a stock that does not report meets fewer hands and overshoots more.
- **From:** new; LL63, LL51 as the effect to condition.
- **Rule:** Reports due and released between yesterday 16:00 and today 09:25, among ranks 1-1000, known at 09:25. Busy day: top fifth of the trailing year. Run PF23 only in non-reporters whose industry has no reporter; compare busy and quiet days.
- **Variants and control:** count of stories instead; same industry busy (should be weaker: that is information); 12:00 entry; next open. Control: days with many *scheduled macro* releases.
- **Expected:** 1.3-1.6 times the usual reversal. Refuted if equal.
- **Data:** have.
- **Priority:** B; a mask with its reason written first. Not a trade alone, but a sizing input.

#### PF18 · Convertible arbitrageurs lean against every move
- **Story:** Funds that own a convertible are short the stock and must sell when it rises and buy when it falls, every day. In companies with a large convertible outstanding, no-news moves should be damped and come back faster: dealer gamma without option data.
- **From:** new; F22 tried gamma from expiry calendars and VIX, for the index only.
- **Rule:** Convertible debt from the last filed quarter over market value above 5% (`known` filing date), stock price within 30% of the conversion price where it can be read. In those names fade no-news residuals since the open beyond 1.5 units at 13:00, to the close.
- **Variants and control:** 14:30; share over 10%; far-from-conversion bonds (little gamma: the control); follow news moves (should be weaker here).
- **Expected:** 4-8 / 4-6; 5-15 names a day. Refuted if far-from-conversion names revert as much.
- **Data:** to build; convertible-debt tags are in the raw company facts (88 of 500 sampled companies have at least one), conversion prices in the filings' text. A day's work, no purchase.
- **Priority:** B; the cheapest gamma test we can run, and a dress rehearsal for PF60.

#### PF19 · The company itself sells into strength
- **Story:** A firm with an at-the-market programme tells its broker to sell when the stock is strong. Rallies without news meet an extra seller who is not short and never covers.
- **From:** F135, FL62; F135 traded the filing, FL62 the mirror case (issuers buying on weakness, 2.3 bp).
- **Rule:** An at-the-market prospectus supplement (424B5 read by keyword: "at the market", "sales agent") accepted in the last 12 months, last 10-Q shows shares sold. At 11:00 or 13:00 the stock is up over 1.5 units with no news: short to the close.
- **Variants and control:** cash under four quarters of burn; first 60 days after the filing; falls bought (should fail: no seller there). Control: firms with a shelf but no programme.
- **Expected:** 10-20 / 8-14; 3-6 a day, small and biotech names, borrow to check. Refuted if shelf-only firms do the same.
- **Data:** to build; keyword flag over offering filings already indexed.
- **Priority:** C; plausible, costs are high where it lives.

#### PF20 · Cash from a closed takeover is put back to work
- **Story:** When a cash deal closes, holders receive cash on one known day. Sector funds and merger arbitrageurs put it back into what else they hold. For a $10B deal that is a large buy order in few names.
- **From:** new; FL49 (new shares after stock deals: 73 bp) shows such mechanical flows are visible.
- **Rule:** Completion known (8-K 2.01 or the delisting notice), cash value over $1B. Rank the target holders' other positions by (cash received by active holders times their weight) over dollar volume. Buy the top 20 at the first opening auction after completion is public, hold 3 sessions; hedge sector.
- **Variants and control:** industry peers of the target only; deals over $5B; arbitrage funds' pending deals instead (spreads tighten); from two sessions before. Control: stock-for-stock completions.
- **Expected:** 15-40 / 4; 20-40 deals a year. Refuted if stock deals look the same.
- **Data:** have; merger terms, 13F, 8-K times.
- **Priority:** B; clean flow with a natural control.

#### PF21 · After a wild auction, nobody trusts the price until 10:00
- **Story:** The opening auction sets a price on orders collected blind. When it prints far from the pre-market price, the first half hour is a search. Volume that arrives *at the auction price* says it was right; volume that arrives away from it says it was not.
- **From:** TS28, EV13; following a 4-times auction lost 7.4 by 10:30 in 10 of 10 years, fading no-news gaps made 11.0.
- **Rule:** Auction print over 1.5 units from the 09:20-09:28 price, auction volume over 3 times normal. At 09:45 compute the share of the first 15 minutes' volume traded within 0.25 unit of the auction price. Under 20%: fade back to the pre-market price, to 11:00. Over 50%: do nothing.
- **Variants and control:** ranks 1-500; to the close; no-news only; follow when over 50%. Control: same gap, share between 20 and 50%.
- **Expected:** 12-20 / 9-11; 10-15 a day. Refuted if the share does not separate.
- **Data:** have; bars at one minute.
- **Priority:** B; close to a measured edge that sits at its cost.

#### PF22 · The tape goes quiet before it breaks
- **Story:** Dealers who suspect news cut their size; volume falls well under the hour's normal while the price drifts one way. The drift on no volume is not liquidity noise: nobody wants to stand against it.
- **From:** new; the surprise that volume does not separate reversals (TS58, FL82, FL85) may hide two cases that cancel.
- **Rule:** 60-minute residual drift over 2 units made in 9 or more of 12 bars, volume under 50% of normal, no news, 11:00-14:30. Follow to the next open. The jumpy counterpart (move made in one or two bars, same volume) is faded.
- **Variants and control:** both to the close; ranks 1-500; within 10 days before earnings; both sides as a pair. Control: smooth drift on normal volume.
- **Expected:** 3-6 / 4; 10-20 a day. Refuted if smooth and jumpy quiet moves behave alike.
- **Data:** have.
- **Priority:** C; TS43 was not kind to smooth moves by day (-1.3), kinder overnight (+2.0).

## B. Better trades from edges that are real but too small or too costly

Four groups: the netted reversal score and its cheapest expressions (PF23-PF35), the overnight and day books (PF36-PF40), edges found on the wrong side of a thesis or left
in a corner of the table (PF41-PF51), and signals that only time or veto trades we make anyway (PF52-PF59).

### B1. One reversal score, paid for once

#### PF23 · The net reversal score, traded once at 13:00
- **Story:** Many thin windows on one effect: impatient trading in single names without news. Averaging them removes noise in the signal; one order pays one spread; the auction exit saves the other half.
- **From:** LL63, FL82, LL55, LL54, LL43, TS58, LL107; 1.5-6.6 bp each, t 4-12, costs 5.5-7.7 because half of it was traded in dear names.
- **Rule:** At 13:00, five parts, each in units and winsorised at 4: residual since the open against (a) the 20 most correlated names, (b) text peers, (c) 15 principal components; (d) distance from the VWAP against the 3-digit industry; (e) 10-session s-score. Score: equal weights. Multiply by 0 with news. Cheap list only. Trade the top and bottom 5% (about 30 a side) against the score, out in the closing auction; hedge SPY plus sector.
- **Variants and control:** (1) equal weights; (2) ridge weights fitted 2012-2017; (3) at 14:00; (4) beyond 2.5 units instead of a fixed count. Control: the same score in names that miss the cheap list only because of price under $20 (gross alike, net worse).
- **Expected:** 5-8 / 3; 60 a day. The lever is netting plus price band. Refuted as a trade if gross stays at the best part's level (then the parts are the same number five times: report their correlation first).
- **Data:** have.
- **Priority:** A; the base for ten other ideas here.

#### PF24 · Fade by day, follow by night, with one order
- **Story:** The day's faders go home flat. What still has not come back by the close was not noise, and it goes on overnight when the next holders arrive. The order that closes the fade is doubled and becomes the follow.
- **From:** LL51, TS90; LL51 faded to the close 4.7-14.3; TS90 turned round makes 3.1 from close to open, 8.9 to 10:00 (10 of 10 years) and 7.1 to the next close (t 3.0, 9 of 10 years, cost 3.4).
- **Rule:** Fade no-news extremes beyond 3.5 units at 13:00 (ranks 1-1000). At 15:40 send twice the size at the close *if the residual since the open is still beyond TS90's threshold (2.5 median-based units, about 3.7 standard deviations)*; the second half is held with the move to the next close. Otherwise once the size, flat.
- **Variants and control:** follow leg alone (enter only at the close); follow to the next open; to 10:00; flip only if the last hour did not retrace. Control: names that reached 3.5 units at 13:00 and are back under 1 at 15:40 (no follow expected).
- **Expected:** follow leg 6-9 / 3; 40 a day before the persistence test, perhaps 25 after. Refuted if the "came back" control moves the same way.
- **Data:** have.
- **Priority:** A; TS90 read the right way is above its cost already, and nobody has listed it.

#### PF25 · Limit-on-close at the score's fair value
- **Story:** The auction is the only place where our limit is not picked off: we get the common price. A fair value from peers says how far the auction must stray before we want it.
- **From:** LL63, TS88, FL12; limit-on-close at 2.5 units from the *last price*: 10.6 to the open but t 2.1; the anchor ignored that the stock might be stretched already.
- **Rule:** At 15:40 fair value = last price less the part of the residual that PF23 expects to come back overnight (coefficient from 2012-2017). Rest limit-on-close orders 1.5 units beyond fair value on both sides in the cheap list. A stock stretched up gets its sell limit near the market and its buy limit far away. Out at the next open.
- **Variants and control:** 1 unit; next close; only the side of the stretch; ranks 1-300. Control: same distances around the last price.
- **Expected:** 8-15 / 2.5; 20-50 fills a day. Refuted if the control earns the same.
- **Data:** have; fills only when the auction is better than the limit.
- **Priority:** A; combines the two execution facts that worked.

#### PF26 · Only five sigmas
- **Story:** Small moves are noise plus information in equal parts; a five-sigma move with no story, no filing and quiet peers is mostly somebody's order. The gain grows faster than cost.
- **From:** LL51; 4.7 at 3.5 units, 14.3 (t 3.4, cost 8.0) at 5 units, ranks 1-1000; without the best days still 5.4.
- **Rule:** Residual of the last 60 minutes beyond 5 units, 10:30-14:30, no news *and* no 8-K in the next minutes (cancel if one is accepted before the entry minute), price over $20, text peers within 1 unit. Enter after 5 minutes, out at the close.
- **Variants and control:** ranks 1-500; half at entry, half 30 minutes later; over 7 units; falls only. Control: 5 units with two or more text peers also beyond 2.
- **Expected:** 12-18 / 5-6; 2-4 a day. Refuted if price over $20 loses the edge (then it was a small-price effect).
- **Data:** have.
- **Priority:** A; already 6 above cost, price filter reasoned from the cost table.

#### PF27 · Best partner, both sides stretched
- **Story:** Against one true twin the residual is cleaner than against any index. If one twin rose and the other fell on no news, two impatient orders are waiting to be undone.
- **From:** LL57, LL46, LL43; pairs to the same close 12.8 (t 3.0) and 15.4, correlated over 0.9 pairs 4.9 (t 5.8), costs 6.4-7.8, all 10 of 10 years.
- **Rule:** Union of the three pair lists (tested pairs, text peers with correlation, correlation over 0.9), both legs in the cheap list. At 11:00, 12:00, 13:00, 14:00: spread beyond 3 units, no news on either, legs on opposite sides of their sector. Equal dollars, out in the closing auction. One stock in at most two pairs; opposite orders netted.
- **Variants and control:** 13:00 only; beyond 4; both legs same side (one-leg move); hold to the next open. Control: random pairs in the same industry with the same spread.
- **Expected:** 10-15 / 5 per pair dollar; 10-20 pairs a day. Refuted if random industry pairs do as well (then use PF23).
- **Data:** have.
- **Priority:** A; largest gross in the family and never tried in cheap names.

#### PF28 · Who made the move decides which way to trade it
- **Story:** Retail, sweeps, blocks, clockwork slices and dark trades each push prices with different lasting power. A move is a mix; the mix tells how much comes back.
- **From:** TS72, TS70, TS77, FL72, FL75; exchange-made moves revert 1.7, dark ones persist slightly, sweeps revert 0.6-0.8, retail buying sags to the close and rises overnight, block purchases persist 1.0. Each useless alone.
- **Rule:** For residual moves over 1.5 units since the open: split signed volume into retail, sweep, block, off-exchange, seconds 0-1, odd lot, rest; regress the residual to the close (and to the next open) on each part and on the move, ridge, 2012-2017. The predicted return replaces PF23's equal weights.
- **Variants and control:** to the close; to the next open; monotone version with signs fixed from the table above; news names included. Control: same regression with shares shuffled across names within the day.
- **Expected:** adds 1-2 bp to PF23, 2 or more overnight. Refuted if shuffled shares fit as well out of sample.
- **Data:** have, 2011-2021 (contingent trades from 2016, odd lots from 2014: leave them out or start later).
- **Priority:** B; the right use for ten small flow results.

#### PF29 · The long side only
- **Story:** Sellers in a hurry (funds with outflows, margin calls, stops) are forced; buyers rarely are. So falls overshoot more than rises. The short side also meets real information and borrow.
- **From:** LL55, EV6, LL43, LL63; long against short 2.7/0.3, 8.9/0.2, 6.1/3.5, 2.4/1.8.
- **Rule:** PF23 and PF26, buys only, hedged with the sector ETF (half-spread under 1 bp). The short leg's cost disappears.
- **Variants and control:** full book; longs doubled and shorts halved; down markets apart; Rule 201 names in or out. Control: rises in names with heavy ETF ownership (forced buyers exist there).
- **Expected:** 6-9 / 2.5-3; 30 a day. The mask is half hindsight: the story could be written before, but I had seen the table.
- **Data:** have.
- **Priority:** B; test together with PF23.

#### PF30 · Small edges, one inventory
- **Story:** We cost each signal as if it opened and closed its own position. A desk carries one position per stock, changes it when the sum of signals pays for the change, and crosses buys with sells.
- **From:** LL63, FL7, LL59, LL106, LL12, TS66, FL9; about 90 variants with t over 4 and gross under cost.
- **Rule:** Every 30 minutes, and at both auctions, sum each signal's expected remaining return (decay curves from 2012-2017). Trade a stock only if the sum exceeds the current position's by more than the cost of that trade at that minute; auctions cost 1.2, midday 1.0-2.0, open 4.5. Cap per name and per sector, hedge the net.
- **Variants and control:** signals 5, 10, all; band at 1.0 and 1.5 times cost; auctions only. Control: the same engine with each signal's sign randomised by day.
- **Expected:** turnover 40-60% below the sum of parts; 3-5 net per dollar traded if five signals have correlation under 0.3. Refuted if the net stays under zero with auctions only.
- **Data:** have; needs a small book engine, one step beyond the per-trade engine.
- **Priority:** A; it is the only general answer to finding (6) of the brief.

#### PF31 · Hours when nobody wants to hold
- **Story:** Providing liquidity pays when volatility is high and capital short (Nagel 2012). Costs rise too, but in large names by less.
- **From:** LL63, TS2; reversal was never split by market state; the index's own late trend doubles with VIX over 20 (4.1 to 8.5), so the split cuts both ways.
- **Rule:** State at the decision: SPY's 5-minute variance since the open over its 60-session norm for that clock time, and yesterday's VIX over its one-year median. Size PF23 at 0, 1 or 2 by none, one or both. No other change.
- **Variants and control:** VIX alone; today's variance alone; average half-spread of the day (Abdi-Ranaldo) instead; size by expected return over cost. Control: size by calendar month.
- **Expected:** 1.5-2 times the usual gross on a third of days; costs up 20-30%. Refuted if costs eat it.
- **Data:** have.
- **Priority:** A; textbook reason, one-line test, needed for sizing.

#### PF32 · Stretched for ten days and again today
- **Story:** A two-week drift against peers has tired its followers; one more no-news push today is the last buyer. Both clocks agree.
- **From:** LL54; 10-session s-scores 2.3, 3 sessions 1.0, 1 session 0.7: the slow part carries the fast trade.
- **Rule:** 10-session s-score beyond 1.5 and today's residual since the open beyond 1.5 units on the same side, no news in 5 sessions, ranks 1-600. Enter at 13:00 against, out at the close; if still beyond 1 unit, hold to the third close.
- **Variants and control:** always same close; always third close; entry at the close; falls only. Control: the two clocks disagree.
- **Expected:** 5-8 / 3-4; 10-15 a day. Refuted if disagreeing clocks earn the same.
- **Data:** have.
- **Priority:** B; an agreeing second signal, cheap to add to PF23.

#### PF33 · Heavy breakouts are the end, not the start
- **Story:** A five-minute break on three times the volume triggers stops and breakout buyers at once. Once they are filled nobody is left. The level itself is irrelevant, as the fake levels showed.
- **From:** FL80, TS52, TS104; followed for 60 minutes -12.1 at round prices, -11.0 at fake ones (t -6.8 and -5.2, 1 of 10 years up), cost 14.2.
- **Rule:** A 5-minute bar over 3 units on 3 times its volume makes a new 10-session high or low, no news. Fade 5 minutes later in the cheap list, out at the close.
- **Variants and control:** out after 60 minutes; ranks 1-300; new high of the day only; falls only. Control: same bar inside the 10-session range.
- **Expected:** 8-12 / 3-4 with the auction exit; 5-10 a day. Lever: cheap names and one auction leg. Refuted if the edge lives only under $20.
- **Data:** have.
- **Priority:** A; a clean reversal of a tested rule with a placebo that already agrees.

#### PF34 · Names without informed neighbours
- **Story:** Where index funds hold most and hedge funds little, a no-news push is an index or basket order. Where hedge funds are active it may be a view.
- **From:** LL63, LL107; ETF-driven days revert 3.9 against 2.5 on ordinary days.
- **Rule:** From 13F and N-PORT as known: passive share minus hedge-fund share of the company, terciles within size groups. Weight PF23 by tercile (0.5, 1, 1.5).
- **Variants and control:** hedge-fund share alone; analyst count instead; news count of the last year. Control: total institutional share.
- **Expected:** 3 bp between outer terciles. Refuted if the spread is under 1.
- **Data:** have; adviser classes from ADV.
- **Priority:** B; one regression, then a weight.

#### PF35 · Do not fade a style that is running
- **Story:** A residual is often a hidden style bet. Styles trend within the day, so fading a name whose residual is momentum or value running is fading a trend.
- **From:** LL70, LL63; style positions followed from 12:30 made 2.6 to the close and 7.6 to the next open, 10 of 10 years.
- **Rule:** At 13:00 split each residual into the part explained by today's returns of six style portfolios and the rest. Fade only the rest; hold the style part *with* its direction to the next open.
- **Variants and control:** fade the rest alone; style part alone, entered at the close; both, netted into one order. Control: split on shuffled exposures.
- **Expected:** PF23 plus 1 bp; style leg 4-6 / 2.6 if entered at the close. Refuted if the style part fades too.
- **Data:** have.
- **Priority:** A; turns two results that fight each other into one trade.

### B2. The night book and the day book

#### PF36 · One order at the close for every overnight edge
- **Story:** Several unrelated things happen between the close and the open: news keeps spreading, small firms catch up, styles run on, retail favourites are bid up, crowded losers sink. Each is worth 2-7 bp, and all can use the same pair of auctions, about 2.6 together.
- **From:** LL59, TS87, FL23, LL70, LL12, LL114, TS77, FL17; gross 4.7, 7.0, 2.4, 7.6 (from 12:30), 3.4 (from noon), 1.6, 2.2 and 2.2, costs 2.6-5.3 paid once each.
- **Rule:** At 15:40, ranks 1-1500, ranks of: today's residual if there was news; 63-session overnight average; today's return of the stock's styles times exposure; its industry's morning move less its own; retail net buying (with); 20-session volatility (with); crowded and down (against). Sum of standardised parts. Top and bottom 5%, market-on-close in, market-on-open out; beta measured on *overnight* returns, hedge SPY.
- **Variants and control:** (1) equal weights; (2) ridge fitted 2012-2017; (3) ranks 1-500; (4) trade only beyond twice the expected cost. Control: same parts, predicting the return from the open to 10:00.
- **Expected:** 7-10 / 2.8; 100-150 a day. Refuted if the best part alone (news) is as good.
- **Data:** have.
- **Priority:** A; first in my list. Small edges, independent stories, one cheap ticket.

#### PF37 · One order at the open for every daytime edge
- **Story:** The opposite list belongs to the day: names that gain by night give back by day, volatile names sag, no-news gaps close, payers of dividends slip.
- **From:** FL23, FL25, EV13, TS92; day leg 2.5 (t 3.4), volatility by day 2.4, no-news gaps faded auction to auction 8.0 at cost 4.2 (t 2.1).
- **Rule:** At 09:25, ranks 1-1500: 63-session day-session average (with), overnight beta and volatility (against), pre-market gap over fair value without news (against, by limit-on-open), dividend days (PF41). Sum; 5% tails; in at the open, out at the close.
- **Variants and control:** without gaps; ranks 1-500; out at 12:00; ridge weights. Control: the same score held from close to open.
- **Expected:** 5-8 / 2.6; 100 a day. Refuted if the gap part carries everything.
- **Data:** have.
- **Priority:** A; twin of PF36.

#### PF38 · Day and night share one position
- **Story:** PF36 sells at the open what PF37 may want to own from the open. Two books pay four auctions where two or three would do.
- **From:** FL23, TS92; persistence of the two legs 2.4-3.1, each just short of its cost.
- **Rule:** Run both scores; at each auction move from the present to the wanted position only if the difference in expected return beats one auction's cost. A stock wanted by both is simply held.
- **Variants and control:** no band; 1 bp band; 2 bp band. Control: the two books separately.
- **Expected:** saves 0.5-1.0 bp per dollar held; nothing if the scores are opposite by construction (check their overlap: a count, not a return).
- **Data:** have.
- **Priority:** B; after PF36 and PF37.

#### PF39 · Retail frenzies are carried overnight, then sold
- **Story:** A stock everybody is talking about at 15:30 gets a fresh wave of market orders at the next open from people who read about it in the evening. Own it for that moment only.
- **From:** TS76, FL18, FL71; shorted from close to open the frenzies lost 20.6 (t -4.1, 9 of 10 years, cost 5.1; ranks 1-500 35.8); FL18's shorts lost 17.5 to the next open and nothing to the close; FL71's runners held to the next open made 41.6 against 13.2 to the close.
- **Rule:** At 15:40 retail buying over 5 times its 60-session median, more bought than sold, up over 2 daily units. Buy at the close, sell in the opening auction. Hedge with the stock's *overnight* beta.
- **Variants and control:** 3 times; no-news only; ranks 1-500; sold half at the open, half at 09:35. Control: same rise with normal retail flow.
- **Expected:** 15-25 / 5; 5 a day, more in 2017-2021. The edge may partly be market premium of high-beta names: the control and the overnight beta settle it.
- **Data:** have.
- **Priority:** A; above cost, on the wrong side of its thesis. Berkman and others (2012) found the pattern on 1996-2008 data.

#### PF40 · Crowded losers through the night, with crowding known before 2018
- **Story:** Shorts add and longs give up in names that fell on the day; the lenders' recall never comes overnight. It needs a crowding measure that exists for every year.
- **From:** TS87; crowded and down, sold close to open 7.0 (t 5.1), uncrowded 2.4, cost 5.3; 2017-2021 10.2.
- **Rule:** Crowding: average rank of 20-session off-exchange short share, fails over shares outstanding (as published), short interest where known, and low lendable supply (13F ownership). Top decile, down over 1 unit at 15:40, no Rule 201 state, borrow not on the threshold list. Short at the close, cover at the open.
- **Variants and control:** hold to 10:00 (TS90 and FL63 say weakness lasts until then, 8-10 bp); ranks 1-500; residual instead of raw fall; news names only. Control: uncrowded names with equal fall and beta.
- **Expected:** 8-12 / 5; 10 a day. Lever: sharper subset, reason written in the thesis before.
- **Data:** have; short interest from 2018, the rest from 2012.
- **Priority:** B; borrow cost for crowded names must be at the 4% rate.

### B3. Found on the wrong side, or left in a corner

#### PF41 · Dividend days: short the payer from open to close
- **Story:** Dividend seekers hold through the ex-date and leave as soon as they may. On the pay date the reinvestment everyone expects is filled early, and those who bought ahead sell. The larger the yield, the more of them.
- **From:** FL61, FL59; bought open to close on the ex-date -17.7 (yield over 1%, t -5.0), under 0.5% -0.9; on the pay date -19.3 (t -5.1) and -4.9 at 0.5-1%; cost 4.8; 9 of 10 years both.
- **Rule:** Yield of the single payment over 0.75% of yesterday's close, declared before. Sell in the opening auction of the ex-date and of the pay date, cover in the closing auction. Hedge: utilities or the stock's sector ETF.
- **Variants and control:** ex-date alone; pay date alone; ranks 1-500; both dates scaled by yield. **Control: the same stocks on the sessions 10 before and 10 after.** If high yielders lose 15 bp by day on ordinary days too, this is a day-and-night effect and belongs in PF37.
- **Expected:** 12-18 / 4.8; 3-4 a day, clustered in mid-March, June, September, December. Refuted by the control.
- **Data:** have; dividends with declaration and pay dates (thin before 2013).
- **Priority:** A; t of 5 twice, grows with yield, untouched since.

#### PF42 · And own it for the night before
- **Story:** The same people buy at the last close that carries the dividend. The price drops at the open by less than the payment.
- **From:** FL61; short from that close to the ex-day open -7.1 (t -8.6, 9 of 10 years), cost 5.0, all sizes.
- **Rule:** Buy at the close before the ex-date, sell in the ex-date's opening auction and turn short there with PF41: one opening order of double size. Total returns.
- **Variants and control:** yields over 1%; from two closes before; ranks 1-500; without the flip. Control: the same nights a month earlier.
- **Expected:** 7-9 / 3-4 when paired with PF41; 6-8 a day. Taxes and borrow recalls around the record date must be noted.
- **Data:** have.
- **Priority:** B; pays only as the first leg of PF41.

#### PF43 · Fade the index's pre-market move from the bell
- **Story:** Between 08:30 and 09:25 thin markets run on the first reading of the night's news. Cash investors arriving at 09:30 take the other side.
- **From:** TS14; SPY, QQQ and IWM bought with the 08:30-09:25 move at the open: -4.7 to 10:00 (t -3.3), -6.1 to 10:30 (t -3.2), wrong in 8 and 9 of 10 years, cost 1.9; days without a release -5.5.
- **Rule:** The three index ETFs, 08:30-09:25 move beyond 0.3 of a normal night (as tested), no release scheduled from 08:00 to 10:00. Trade against it in the opening auction, out at 10:30.
- **Variants and control:** add the nine sector ETFs and SMH, XBI (new instruments, own moves); beyond 1 unit; only if the 04:00-08:30 move had the other sign; all days. Control: the 07:30-08:25 move.
- **Expected:** 5-7 / 1.9; one bet a day on half the days. Refuted if the earlier window fades as much.
- **Data:** have.
- **Priority:** A; above cost already, nothing to fit.

#### PF44 · Opening range breakouts: the threshold must be absolute
- **Story:** A stock trading ten times its normal volume in five minutes has a real event and many investors who need hours to act. Rank 20 on a quiet day has not.
- **From:** TS30; no stop 14.7 (t 5.3, 10 of 10 years, cost 16.8); the ranks 1-500 cell 17.8 at cost 9; yet with the top 20 *drawn from* ranks 1-1000 only 1.4. Large names earned it only when their volume was extreme among all 2,000.
- **Rule:** First 5 minutes' volume over 10 times normal, ranks 1-500, price over $20, with news or earnings since yesterday's close. First break of the 5-minute range in the direction of the first move, by 10:30, no stop, out at the close.
- **Variants and control:** over 5 times; without news; entry at 09:45 whatever the break; out at 12:00. Control: 3 to 5 times normal.
- **Expected:** 15-20 / 8; 2-4 a day. Choose the multiple on 2012-2017. The size cell was seen first; the *absolute volume* reason was not.
- **Data:** have.
- **Priority:** A; one reading of the table, one clean fix.

#### PF45 · Fell eight percent since the open, not at the open
- **Story:** A stock that slides 8-10% *during* the session is being sold by people who must get out, step by step, and margin desks and stops finish the job. A stock that *opens* there was repriced on information. The first bounces, the second goes on.
- **From:** TS60; first touch of -8% in the session bought to the close 37.2 (t 3.8, cost 16.7; ranks 1-500 46.3 at cost 10), no news 47.0, first touch of -10% 42 to 58, but names that opened below -10% lost 56.2 (t -3.6). So the short-sale rule is not the cause.
- **Rule:** First touch of -8% from yesterday's close after 09:45 in a stock that opened above -4%, ranks 1-1000, price over $10. Buy after 5 minutes, out at the close; hedge the sector.
- **Variants and control:** no news only; -6%; before 14:00 only; ranks 1-500. Control: opened between -8% and -10% (should fall further). Mirror as information only: +8% in the session, sold.
- **Expected:** 25-40 / 10-12; 3-6 a day, clumped in bad markets: show it without March 2020 and by day. I read the code of the placebo: it uses lows up to the decision only, so no look-ahead.
- **Data:** have.
- **Priority:** A; about three times its cost, filed as a placebo and so passed over.

#### PF46 · Every benchmark has large names that overshoot it
- **Story:** In a fast market fall, traders sell what is liquid. Large names with extra volume fall more than their beta and come back within the hour. The same must hold for a fast fall of a sector.
- **From:** LL64; ranks 1-300 faded 60 minutes after a 3.5-unit SPY move 8.0 (t 3.7), after falls 12.9 (t 4.2, long leg 16.9), cost 6.5.
- **Rule:** Sector ETF moves over 3.5 units in 30 minutes, SPY under 2. Members in ranks 1-300 that moved over beta times the ETF by 1.5 units on twice the volume, no news. Fade against the ETF, out at the close.
- **Variants and control:** QQQ and IWM shocks; falls only; 60 minutes; two shocks within an hour. Control: members with the same overshoot on normal volume.
- **Expected:** 8-12 / 3-4 with an auction exit; 1-3 a day. Refuted if volume does not matter.
- **Data:** have.
- **Priority:** B; the mechanism in new instruments, more events than the parent.

#### PF47 · Half days: the first hour is all there is
- **Story:** On 13:00 closes most desks are empty. A first-hour push meets nobody and comes back as the few remaining traders lean on it.
- **From:** TS106; residual first-hour moves followed -13.6 (t -3.3, 9 of 10 years), cost 4.6.
- **Rule:** Early-close sessions, plus the sessions before Good Friday, before 4 July and 26-31 December (same thin desks). Residual since the open beyond 1 unit at 10:30, ranks 1-300, no news: fade to the close.
- **Variants and control:** early closes only; beyond 2 units; at 11:00; ranks 301-600. Control: ordinary Fridays.
- **Expected:** 8-12 / 3.5; about 10 days a year. Refuted if the added thin days show nothing.
- **Data:** have.
- **Priority:** C; real but tiny capacity in days. Fold into PF31 as a state.

#### PF48 · First-half-hour flow that the price has not followed
- **Story:** One-sided buying in the first half hour that fails to move the price met a patient seller. When he is done, the rest of the day belongs to the buyer.
- **From:** TS37; price moved little 3.0 (t 2.8, 10 of 10 years), with news 5.2, all others 1.8, cost 7.3.
- **Rule:** Signed flow 09:30-10:00 beyond 2 units on 1.5 times volume, residual under 0.5 unit, *news since yesterday's close*. Enter at 10:00 in the cheap list with the flow, out at the close.
- **Variants and control:** no-news too; at 10:30 (cheaper); without retail flow; ranks 1-300. Control: flow with a move that matches it.
- **Expected:** 5-7 / 3.5; 3-6 a day. Two conditions that each helped are combined; the combination was not seen.
- **Data:** have.
- **Priority:** B; the only flow result that grew under conditioning.

#### PF49 · Retail buying: sell the last half hour, own the night
- **Story:** Wholesalers that sold to retail all day stay short into the close and let the price sag; after the bell the retail bid returns at the open.
- **From:** TS77; -0.8 to the close (t -5.6), then +1.9 to the next open; faded overnight -2.2 (t -4.8, 0 of 10 years), cost 3.0.
- **Rule:** Top 2% net retail buying to 15:30. Buy at the close, not at 15:30: the sag improves the entry. Sell in the opening auction. Bottom 2% sold the same way.
- **Variants and control:** retail over 10% of volume; ranks 1-300; Fridays apart. Control: total net flow.
- **Expected:** 3-4 / 2.6. Not a trade alone; a part of PF36.
- **Data:** have.
- **Priority:** B; sets the weight of one input.

#### PF50 · Go with the sweep in the first minute of news
- **Story:** When fresh news drives a price straight through a band three sigmas away, algorithms have read it and agree. The limit orders resting there are simply wrong.
- **From:** EV160; limits at 3 sigma lost 25.6 within 5 minutes (t -6.0, 0 of 10 years), 26.5 when the first minute was thin.
- **Rule:** From the publication second, band at 3 sigma of one-minute residual moves. First trade beyond the band within 3 minutes: enter with it 2 seconds later at the then prevailing price, out after 5 minutes.
- **Variants and control:** 2 sigma; out after 15 minutes; ranks 1-300; entry 15 seconds later. Control: band crossed with no news.
- **Expected:** 15-25 / 8-12 before slippage; 1-2 a day. Refuted if 15 seconds kill it: then it is a race we lose.
- **Data:** to build; one-second prices for 5 minutes around about 12,000 stories and filings from the trade files.
- **Priority:** B; the size is right, the speed is the question.

#### PF51 · Halts one by one
- **Story:** A reopening auction after a news halt is a blind price made in minutes. A pause for volatility in one stock, on an ordinary day, is where fear peaks. Market-wide halts are neither.
- **From:** EV28, F45, FL69; news halts faded 111 (t 2.6, 196 trades); most "no news" pauses were March 2020 and 24 August 2015 (in the March months sampled, 5,711 of about 6,000 reopening prints fall in 2020).
- **Rule:** True halts with reason and times (see C). News halts: fade the reopening jump beyond 3% after 1 minute, out after 30 minutes. Volatility pauses: only when fewer than 5 names pause that hour; fade.
- **Variants and control:** jump over 6%; follow instead when the news has a deal price; second pause of the day. Control: equal jumps without a halt.
- **Expected:** 60-120 / 20; 100-300 a year with the real list, small names. Refuted if equal jumps revert as much.
- **Data:** to build; Nasdaq publishes halts with codes and times by date, free; quote files carry "news pending" and "volatility pause" flags (coverage to check).
- **Priority:** B; triples the sample of a promising small result.

### B4. Signals that only time, size or veto trades we make anyway

#### PF52 · The reversal score as a clock for event trades
- **Story:** An event trade earns over hours or days; when in the next hour it is entered matters little to the event, but the residual reversal says which minutes are dear. The edge is earned on a spread we pay anyway.
- **From:** LL63, LL55; 1.5-2.4 bp with t 12, useless alone, free here. Mechanism applies to every follow trade in the library.
- **Rule:** When an event trade fires with a planned holding of 2 hours or more: if the stock's PF23 score (news part removed, peers' part kept) is against the trade by over 1 unit, wait until it falls under 0.5 or 60 minutes pass; if it is in favour, enter at once.
- **Variants and control:** wait 30 minutes; split half now, half later; use only the peer and sector part; same logic on exits. Control: random waits of the same length.
- **Expected:** 2-4 bp better per trade, no added cost; must beat the drift lost while waiting. Refuted if fast-decaying events lose more than they save.
- **Data:** have; every stored trade list of round 3 can be re-timed.
- **Priority:** A; improves all trades at once, and random waits are a fair control.

#### PF53 · When should the daily book send its orders?
- **Story:** The daily strategy must trade anyway. For each order it can choose 13:00, 15:00, 15:30 or the auction. LL63 and FL7 say which minute is cheap for that stock and that side.
- **From:** LL63, FL7, TS77, FL17; 2.4, 2.5, 0.8 and 1.2 bp on the last hours.
- **Rule:** For a buy: if the net score says up into the close (stretched down, strong same-half-hour history, retail selling), buy at 13:00-15:00 in the cheap list; if it says down, wait for the auction. Decide only with fields known at 13:00 or 15:30.
- **Variants and control:** auction always (baseline); two choices only; ranks 1-300; use the model's own next-day forecast as a third input. Control: random choice.
- **Expected:** 1-2 bp saved per dollar traded by the daily book, after paying 1-1.5 for crossing. On turnover of 10-20% a day that is real money. Refuted if savings stay under the extra half-spread.
- **Data:** have; needs the daily book's order lists on 2012-2021.
- **Priority:** A; no new risk, no new position.

#### PF54 · Buy at the open or at the close?
- **Story:** Names that gain overnight should be bought at the close and sold at the open; names that gain by day the other way. Trades that are indifferent between two auctions half a day apart can choose.
- **From:** FL23, TS92, FL25; 2.4-3.1 per leg, t 5-5.6.
- **Rule:** Multi-day event trades (3 sessions and longer) and the daily book: with a 63-session night-less-day average in its top fifth, buys go to the close and sells to the next open; bottom fifth the reverse.
- **Variants and control:** 21 or 120 sessions; volatility rank instead; only when the wait is one auction. Control: middle fifths.
- **Expected:** 2-3 bp per trade at no cost. Refuted if the alpha lost by waiting is larger (report both).
- **Data:** have.
- **Priority:** B; same engine as PF53.

#### PF55 · Leave into strength
- **Story:** A fixed exit time ignores that somebody may be desperate for our shares at that moment.
- **From:** FL12, TS88; auctions that stray 2 units pay 10-18 to whoever takes the other side.
- **Rule:** Trades due to leave at the close: send half as market-on-close, half as limit-on-close 1 unit better than fair value (PF25); what does not fill leaves at the next open.
- **Variants and control:** all limit; next close instead of next open; only for longs. Control: limit at the last price.
- **Expected:** 1-2 per trade; the risk is holding losers overnight (TS90 says stretched names run on: for *follow* trades that helps, for fades it hurts, so follow trades only).
- **Data:** have.
- **Priority:** C; small, simple.

#### PF56 · A pullback after news is a warning, not a gift
- **Story:** If the first reaction were right, patient buyers would leave no pullback. When the price returns to where the limit rests, somebody with better information is selling.
- **From:** EV160; fills at 1.5 sigma lost 10.1 within minutes, 15.7 on the short side. FL85 at the market 1.2, by limit -0.7.
- **Rule:** For every event trade that is entered by follow: never wait for a better price; cross. And if within 15 minutes of entry the price passes back through 1.5 sigma of the pre-event price, close at once.
- **Variants and control:** 1 sigma; reverse instead of closing; check at 30 minutes; ignore if SPY explains it. Control: same retreat explained by sector and SPY.
- **Expected:** 2-5 a trade on follow trades; a stop with a reason. Refuted if stopped trades recover on average.
- **Data:** have; stored trade lists.
- **Priority:** B; every follow family can use it.

#### PF57 · Do not enter a follow when the tape is a basket
- **Story:** A peer that "has not reacted" may be held down by an index order. That order passes; the read-across does not.
- **From:** LL12, LL106, LL23; laggards catch up more slowly than their information, 1.9-7.5.
- **Rule:** For lagging-peer trades, compute the part of the peer's lag that its ETFs' signed flow explains (rolling 60-session beta to flow). Trade only laggards whose lag is explained by flow; skip those that lag on their own selling.
- **Variants and control:** weight instead of skip; own signed flow instead; ranks 1001-2000; to the next close. Control: the skipped names.
- **Expected:** doubles 3-7 bp to 6-10 / 8-13 in fewer trades; best with a noon entry. Refuted if skipped names catch up too.
- **Data:** have.
- **Priority:** B; asks why a laggard lags.

#### PF58 · Pay the spread only when it is narrow
- **Story:** A stock's own spread moves by half its size within a day. The reversal signal lasts hours; the wide moment lasts minutes. Waiting for the spread to return costs little signal.
- **From:** TS46, LL83, TS44; edges of 1-3 bp decay slowly after the first five minutes (60 minutes still 1.0), costs 9-11.
- **Rule:** After a PF26 or PF33 trigger, wait until the last 5 minutes' estimated half-spread (one-second quote data or Abdi-Ranaldo as a proxy) is under its median for that hour, at most 30 minutes; else skip.
- **Variants and control:** quote based against proxy; 15 minutes; enter at second 30 of a minute, away from the minute-start burst. Control: fixed 15-minute delay.
- **Expected:** 1-2 bp less cost, a quarter less gross. Refuted if spread and signal shrink together (likely part of the truth).
- **Data:** to build; quotes for trigger windows only: about 5,000 events a year times 40 minutes.
- **Priority:** C; do it when PF26 has proven itself.

#### PF59 · Earnings reaction plus stretch: which gap to join
- **Story:** A stock that ran up without news before its report has buyers waiting to sell the news; one that was pushed down has sellers who are finished.
- **From:** LL54, EV157; the 10-session stretch reverts 2.3 even without a reason to; with a report there is one.
- **Rule:** At the opening auction after a report with a gap over 1 unit: follow only if the 10-session residual stretch points against the gap; at the third close out.
- **Variants and control:** same close; stretch over 2; join at 10:00; ranks 1-500. Control: gap and stretch in the same direction (expected weak or reversing).
- **Expected:** 15-30 / 5-8; 3-6 a day in season. Refuted if both groups drift alike.
- **Data:** have.
- **Priority:** B; an order-flow veto for the earnings desk's trades.

## C. Features and data

### C1. New features from what we hold

| Feature | From | Work | Serves |
|---|---|---|---|
| Net reversal score every 30 minutes, with its news, style, peer and own parts kept apart | bars, links, exposures | small | PF6, PF17, PF23-PF35, PF52-PF57 |
| Decay curves: expected residual return over the next 5 minutes to 3 sessions per signal | round-3 signals | small | PF30, PF38, PF53 |
| Cheap list: expected half-spread per stock and month by price band, rank and clock | quote sample, cost model v2 | trivial | all of B1 |
| Prints with conditions 2 (average price), 9 (cross), 10 (derivatively priced), 22 (prior reference price) per 5 minutes, with their price against the last trade | trade files | one pass; keep as wide as `trade_buckets` | PF2, PF15 |
| Block price against the prevailing trade | same pass | none extra | PF15 |
| Pre-market and evening retail flow (buckets -1 and 78) | `trade_buckets` | trivial | PF8, PF9 |
| After-close volume at exactly the official close | after-hours bars | trivial | PF3 |
| Manager-by-stock weight matrix with adviser class, as known on each day | 13F, ADV | medium | PF1, PF20, PF34 |
| Synchrony: share of an industry's members with one-sided flow | 5-minute flow | trivial | PF5, PF16 |
| Overnight beta, separate from daytime beta | daily bars | trivial | PF36, PF39, PF40 and every overnight hedge |
| Convertible debt over market value, conversion price | raw company facts, note filings | small to medium | PF18 |
| Halt flags with reason | codes in the quote files; Nasdaq's halt list by date | small once coverage is checked | PF51, F45 |
| One-second prices around 12,000 news events | trade files, windows only | one selective pass | PF50 |
| Quotes for signal windows and for 15:30-16:30 on more than one day a month | quote files | large stream, tiny result | PF11, PF58, PF66 |

A free cross-check of every spread story: from October 2016 to October 2018 the SEC's tick-size pilot moved about 1,200 small stocks to a 5-cent tick; FINRA published
the list. If PF23's gross rises in those stocks and not in their control group, reversal is a spread effect.

### C2. Theses that need new data

#### PF60 · Dealer gamma, stock by stock
- **Story:** A dealer long gamma in a stock sells rallies and buys dips; short gamma, the opposite. That decides whether a no-news move is pushed back or pushed on. We faded all of them alike.
- **From:** LL63, FL5, TS24; index gamma guessed from the calendar gave 0.9; single-stock reversal 1.5-2.4 averages two opposite cases.
- **Rule:** From yesterday's open interest and volatilities: net dealer gamma (customers assumed long puts and short calls in single names; second version signed by yesterday's volume) as a share of daily dollar volume. Top fifth: fade residuals over 1 unit at 13:00 to the close. Bottom fifth: follow them from 14:30.
- **Variants and control:** gamma within 5% of the price and 10 days of expiry only; expiry weeks; ranks 1-200. Control: total open interest without sign.
- **Expected:** 5-8 / 3 on each side; 20-40 names a day in ranks 1-300. Refuted if unsigned interest does as well.
- **Data:** to buy; end-of-day open interest and volatility per contract, 300-500 names. No intraday data needed for this one.
- **Priority:** A; papers agree on the sign, and it would split our most significant result.

#### PF61 · The gap against what options had priced
- **Story:** The straddle before a report states the expected move. A gap far beyond it is a true surprise that under-reacts; a gap well inside it, on a stock everyone feared, releases hedges.
- **From:** EV13, EV55, EV59; gap size was measured in past volatility only (gap agreeing with the surprise 26 at cost 8.6).
- **Rule:** Implied move from the nearest expiry's at-the-money straddle at the close before the report. Gap over 1.5 times: follow from the opening auction, 3 sessions. Gap under 0.3 times: buy from open to close (hedges unwound).
- **Variants and control:** out at the close; entry at 10:00; smile slope instead of the straddle; ranks 1-500. Control: same cut by historical earnings moves.
- **Expected:** 25-50 / 5-8; 5-10 a day in season. Refuted if history works as well.
- **Data:** to buy; day aggregates of options are enough (the last trades before the close; quotes better).
- **Priority:** A; smallest extract with a clear use.

#### PF62 · Volatility is bid, the stock is asleep
- **Story:** Someone who knows an event is near buys short-dated options first. Implied volatility and out-of-the-money call or put volume jump while the stock has not moved.
- **From:** TS80, F87; contingent trades as a stand-in for options gave 3.0 (t 1.4) in five years.
- **Rule:** By 11:00, 13:00, 15:00: at-the-money volatility up over 3 units against the sector's, out-of-the-money volume on one side over 5 times normal, stock residual under 1 unit, no news. Follow the side to the next close.
- **Variants and control:** calls only; puts only; to the third close; excluding the two weeks before earnings. Control: volume in the money.
- **Expected:** 8-20 / 4-6; 5-15 a day. Refuted if the residual is already gone within the bar.
- **Data:** to buy; option minute aggregates, reduced to 30-minute rows.
- **Priority:** B; the classic use, crowded since 2015.

#### PF63 · After the pin is pulled
- **Story:** Hedging of a large strike holds a stock still until expiry. On the next session the drift that was held back takes place.
- **From:** FL77; strikes guessed from round numbers: 101 trades, 31.1 in one session (t 2.5, cost 4.7).
- **Rule:** Monthly and weekly expiries: gamma at the strike nearest the price over 5% of daily volume, price within 0.5% of it at the close. From that close follow the residual trend of the ten sessions before, for one session.
- **Variants and control:** two sessions; direction from peers' move while pinned; ranks 1-300. Control: same distance to a strike with little interest.
- **Expected:** 15-30 / 5; 50-200 a year. Refuted if low-interest strikes give the same.
- **Data:** to buy; same extract as PF60.
- **Priority:** B; a tenfold sample for a promising small result.

#### PF64 · Take the other side of the published imbalance
- **Story:** The exchange tells everyone how many shares are missing. Index and closing-price orders in it carry no news. A limit order that offsets it is paid by the auction.
- **From:** TS88, FL12, FL9; blind limits earned 10-18 with t near 2, because half of the dislocations were real.
- **Rule:** At the last minute allowed for offsetting orders: imbalance over 3 times its norm and over 1% of daily volume, no news today, sector imbalance of the same sign (index order). Limit-on-close against it at the indicative price. Out at the next open.
- **Variants and control:** single-stock imbalances (should pay less); with news (should lose); size of the change between first and last message; ranks 1-500. Control: same auction move without a published imbalance.
- **Expected:** 10-15 / 2.5; 20-60 a day. Refuted if sign and size of the imbalance add nothing to the price move.
- **Data:** to buy; closing imbalance messages, NYSE and Nasdaq, from May 2018.
- **Priority:** A; best venue, best mechanism, but only 3.7 years before 2022.

#### PF65 · And the opening one
- **Story:** At 09:28 the opening imbalance shows where blind orders pile up; retail market orders of the night are most of it in small names.
- **From:** FL95, F5; strategies on pre-market prices alone work in names that trade before the open, a quarter to a half of ranks 200-1000.
- **Rule:** Indicative opening price over 1.5 units from the peer-implied fair value with an imbalance pushing that way: limit-on-open against it at half the distance. Out at 10:30. Works also where no pre-market trade exists.
- **Variants and control:** names without pre-market trades only (new ground); to the close; Nasdaq only. Control: same distance without imbalance.
- **Expected:** 12-20 / 6; 20-40 a day. Refuted if the imbalance adds nothing.
- **Data:** to buy; same feed as PF64.
- **Priority:** B; second use of one purchase.

#### PF66 · The size on the bid before the cut-off
- **Story:** Between 15:30 and 15:50 a large order that will go to the auction is first worked in the book. Displayed size leans to its side.
- **From:** new; LL63 at 15:30 and FL12 lack any view of the book.
- **Rule:** Ranks 1-500. Average (bid size less ask size) over their sum, 15:30-15:48, against its 20-session norm; beyond 2 units go with it into the closing auction (market-on-close cannot profit; enter at 15:48, out in the auction), and take the other side overnight.
- **Variants and control:** to the close only; overnight only; NYSE only; large-tick names ($10-30) only. Control: the same measure 13:00-13:18.
- **Expected:** 2-4 / 2.5 into the close, 4-6 / 2.5 overnight. Refuted by the midday control.
- **Data:** to build; our quote files, 20 minutes a day, 500 names: a long stream once, about 20 MB a year kept.
- **Priority:** C; expensive for its size. Do it if PF64's data is not bought.

#### PF67 · One specialist, one risk limit
- **Story:** Each NYSE stock has one designated market maker, a handful of firms run them all. When a firm's other stocks have just hurt it, it quotes less in this one, and pressure there is worse paid and more rewarding to absorb.
- **From:** new; LL63, TS88 as base. Panel evidence exists for the old specialists (Coughenour and Saad 2004; Comerton-Forde and others 2010).
- **Rule:** Firm's inventory pressure: signed flow times residual return over its other stocks, today to 15:40. Worst tenth: PF25's limits at half the distance and PF23 at 1.5 times the size, in that firm's stocks only.
- **Variants and control:** falls only; ranks 301-1500; overnight. Control: Nasdaq stocks of the same industries.
- **Expected:** 1.5 times the base effect. Refuted if stocks of other firms move alike.
- **Data:** to buy or collect; assignments by symbol and date from NYSE (current list is public, the history has to be asked for).
- **Priority:** C; elegant, history uncertain.

#### PF68 · What the lender charges
- **Story:** A rising borrow fee says that shorts are paying more to stay. They sell what falls and cover what jumps. Without fees we guess crowding from volume.
- **From:** TS87, LL50; crowded and down 7.0 overnight, crowded and up by 11:00 24.5 to the close (59 days, t 2.9).
- **Rule:** Fee in the top 5% and up over the week: PF40's overnight short if down today; if instead up over 2 units at 11:00 on volume, buy to the close.
- **Variants and control:** utilisation over 90%; fee level without change; to 10:00. Control: high short interest, low fee.
- **Expected:** 10-15 / 5-7 net of a fee that we would finally charge correctly. Refuted if short interest does as well.
- **Data:** to buy; daily fee and utilisation from 2012, one of the lending-data vendors. A few hundred MB.
- **Priority:** B; it also corrects the cost of every short in the library.

#### PF69 · Creations leave a footprint a day later
- **Story:** ETF shares created today were sold by a market maker who bought the basket. The basket buying is over; members that had to be bought and are thin give it back.
- **From:** LL106, LL107, FL50; tape flow of ETFs moved laggards 1.9 but not the ETF, and nothing at the close.
- **Rule:** Day's change in shares outstanding over 2%, published in the evening. Members with (ETF weight times created value) over 5% of their own daily volume, up on the day: short from the next opening auction to the close; mirror for redemptions.
- **Variants and control:** to the third close; equal-weighted ETFs only; several ETFs summed per stock. Control: heavy ETF *trading* without creations.
- **Expected:** 5-10 / 3-5; 10-30 a day. Refuted if trading volume explains it.
- **Data:** to buy; daily shares outstanding and holdings, all US equity ETFs from 2012. Holdings from N-PORT are quarterly and start in 2019.
- **Priority:** B; replaces a guess (flow) by a fact.

### C3. What I would buy, in order

1. **Options, reduced as they stream.** Our price vendor sells option day and minute aggregates as flat files from 2 June 2014 (options quotes only from March 2022), listed at $199 a month for the plan with all history. Do as with the trade
   files: read a day, keep a summary, delete it. For 500 names, 13 half hours and 30 numbers (at-the-money volatility at 30 days, 25- and 10-delta volatilities on both sides, call and put volume by moneyness and maturity,
   signed premium), 2014-2021 is about 12 million rows, near 1.5 GB. Start with *day* aggregates for PF61, a small job. Weakness: no open interest, no quotes, so volatility comes from trades and is poor in thin names.
2. **Open interest and end-of-day greeks for PF60 and PF63.** Cboe DataShop covers January 2012 onwards, sells by symbol and date, and states its sizes: all symbols with greeks at 1 minute 2,300 GB a year compressed, at 15 minutes 155 GB, at 60 minutes
   40 GB; SPY alone at 1 minute 20 GB. That is the answer to the size question: hourly or daily snapshots for 300-500 names are a few GB a year. Ask for a quote on: end-of-day, 500 names plus SPY, QQQ, IWM, 2012-2021. ORATS sells 2-minute data from 2015 and 1-minute from August 2020,
   but as full archives of 11 and 32 TB: too much for us.
3. **Closing and opening imbalance messages** (PF64, PF65). Databento lists NYSE and Nasdaq with an imbalance schema from 1 May 2018, billed by volume for history. One record a second per stock for ten minutes; take ranks 1-1000 and keep one row per 30 seconds, a few GB. Redistribution and exchange fees to be checked.
4. **Borrow fees and utilisation** (PF68, all shorts). S&P Global from 2006, FIS from 2005; price on request and probably high. Try a two-year sample for ranks 1-1000.
5. **ETF shares outstanding and daily holdings** (PF69). I did not find a public price list; ask the vendors.
6. **Free, do anyway:** Nasdaq's halt history with codes; the tick-pilot lists; the NYSE market-maker list.

Smallest useful step for the owner's question: PF61 on option day aggregates, then PF60 on end-of-day open interest. Neither needs intraday option data. Intraday data earns its place only if PF60 separates.

## Doubts about round-3 results

- **The "long" and "short" columns of TS95 are not hedged** (a dollar-neutral rule run without a hedge). Its +4.4 and -8.0 overnight are mostly the market's 5-6 bp a night. Only the sum of -1.8 means anything.
- **Overnight trades are hedged at beta 1.** The index makes about 5 bp a night (FL20), so a basket with an overnight beta of 1.5 shows 2-3 bp of false edge. Affects TS76, FL18 to the open, LL72, FL17's second leg, less so TS87 (short side, understated). Rerun these with an overnight beta before building on them.
- **Dividend days have no ordinary-day control** (FL59, FL61). PF41 supplies it.
- **F45's "no news" pauses are mostly market-wide halts** of March 2020 and 24 August 2015: about ten independent events, not 191.
- **TS30's size cells mislead:** its top 20 are drawn from 2,000 names, so the ranks 1-500 cell holds only the most extreme large names. Drawn from ranks 1-1000 the rule makes 1.4.
- **One-bar signals** (TS44, LL83, TS46) use the last trade, which sits 1.5 bp off the mid at the extremes. Profits are computed on later VWAPs and are not inflated, but part of the selection is bounce. Signals since the open are clean (0.3 bp).
- **The digest shows one variant per thesis**, chosen by t among all. The best of FL59, FL61, TS90 (next close) and TS76 are visible only in the full table with the sign turned round.

## Summary

| id | title | part | priority | data | expected bp / cost | parent |
|---|---|---|---|---|---|---|
| PF1 | Whose book is being sold? | A | A | have | 20-60 / 5 | new |
| PF2 | The client's average price is printed when the order is done | A | A | to build | 4-10 / 3-5 | new |
| PF3 | Guaranteed closes leave a hedge to unwind | A | B | have | 5-10 / 2.5-4 | new |
| PF4 | Nasdaq still takes orders after NYSE has shown its hand | A | B | have | 5-10 / 2.5 | new |
| PF5 | Everybody bought at once: baskets, not news | A | B | have | 3-5 / 3 | new |
| PF6 | When the faders are losing, wait; when they stop, double | A | A | have | 6-15 / 3 on 3-5% of days | new |
| PF7 | Ten unrelated stocks jump in the same five minutes | A | B | have | 5-12 / 4-6 | new |
| PF8 | Retail orders before the open | A | B | have | 12-20 / 6-8 | new |
| PF9 | Evening traders get the wrong price | A | B | have | 8-15 / 3-7 | new |
| PF10 | All auctions closed too high together | A | B | have | 4-8 / 2-3 | new |
| PF11 | The auction's price concession, taken back in the first after-hours half hour | A | C | have | 8-12 / 6-9 | TS89, FL12 |
| PF12 | The order that needs more than one day | A | B | have | 3-6 / 2.5 | new |
| PF13 | The same buyer comes to every closing auction | A | A | have | 4-6 / 2.7 | FL7 |
| PF14 | Retail attention has peaked | A | B | have | 10-20 / 8-12 | new |
| PF15 | A block at a discount: the dealer is long | A | B | to build | 5-10 / 4-5 | new |
| PF16 | Buy the stocks, sell the ETF | A | B | have | 5-10 / 4 | new |
| PF17 | Busy earnings mornings leave the others unattended | A | B | have | 1.3-1.6 times the usual reversal | new |
| PF18 | Convertible arbitrageurs lean against every move | A | B | to build | 4-8 / 4-6 | new |
| PF19 | The company itself sells into strength | A | C | to build | 10-20 / 8-14 | F135, FL62 |
| PF20 | Cash from a closed takeover is put back to work | A | B | have | 15-40 / 4 | new |
| PF21 | After a wild auction, nobody trusts the price until 10:00 | A | B | have | 12-20 / 9-11 | TS28, EV13 |
| PF22 | The tape goes quiet before it breaks | A | C | have | 3-6 / 4 | new |
| PF23 | The net reversal score, traded once at 13:00 | B | A | have | 5-8 / 3 | LL63, FL82, LL55, LL54, LL43, TS58, LL107 |
| PF24 | Fade by day, follow by night, with one order | B | A | have | follow leg 6-9 / 3 | LL51, TS90 |
| PF25 | Limit-on-close at the score's fair value | B | A | have | 8-15 / 2.5 | LL63, TS88, FL12 |
| PF26 | Only five sigmas | B | A | have | 12-18 / 5-6 | LL51 |
| PF27 | Best partner, both sides stretched | B | A | have | 10-15 / 5 per pair dollar | LL57, LL46, LL43 |
| PF28 | Who made the move decides which way to trade it | B | B | have, 2011-2021 (contingent trades from 2016, odd lots from 2014: leave them out or start later) | adds 1-2 bp to PF23, 2 or more overnight | TS72, TS70, TS77, FL72, FL75 |
| PF29 | The long side only | B | B | have | 6-9 / 2.5-3 | LL55, EV6, LL43, LL63 |
| PF30 | Small edges, one inventory | B | A | have | turnover 40-60% below the sum of parts | LL63, FL7, LL59, LL106, LL12, TS66, FL9 |
| PF31 | Hours when nobody wants to hold | B | A | have | 1.5-2 times the usual gross on a third of days | LL63, TS2 |
| PF32 | Stretched for ten days and again today | B | B | have | 5-8 / 3-4 | LL54 |
| PF33 | Heavy breakouts are the end, not the start | B | A | have | 8-12 / 3-4 with the auction exit | FL80, TS52, TS104 |
| PF34 | Names without informed neighbours | B | B | have | 3 bp between outer terciles | LL63, LL107 |
| PF35 | Do not fade a style that is running | B | A | have | PF23 plus 1 bp | LL70, LL63 |
| PF36 | One order at the close for every overnight edge | B | A | have | 7-10 / 2.8 | LL59, TS87, FL23, LL70, LL12, LL114, TS77, FL17 |
| PF37 | One order at the open for every daytime edge | B | A | have | 5-8 / 2.6 | FL23, FL25, EV13, TS92 |
| PF38 | Day and night share one position | B | B | have | saves 0.5-1.0 bp per dollar held | FL23, TS92 |
| PF39 | Retail frenzies are carried overnight, then sold | B | A | have | 15-25 / 5 | TS76, FL18, FL71 |
| PF40 | Crowded losers through the night, with crowding known before 2018 | B | B | have | 8-12 / 5 | TS87 |
| PF41 | Dividend days: short the payer from open to close | B | A | have | 12-18 / 4.8 | FL61, FL59 |
| PF42 | And own it for the night before | B | B | have | 7-9 / 3-4 when paired with PF41 | FL61 |
| PF43 | Fade the index's pre-market move from the bell | B | A | have | 5-7 / 1.9 | TS14 |
| PF44 | Opening range breakouts: the threshold must be absolute | B | A | have | 15-20 / 8 | TS30 |
| PF45 | Fell eight percent since the open, not at the open | B | A | have | 25-40 / 10-12 | TS60 |
| PF46 | Every benchmark has large names that overshoot it | B | B | have | 8-12 / 3-4 with an auction exit | LL64 |
| PF47 | Half days: the first hour is all there is | B | C | have | 8-12 / 3.5 | TS106 |
| PF48 | First-half-hour flow that the price has not followed | B | B | have | 5-7 / 3.5 | TS37 |
| PF49 | Retail buying: sell the last half hour, own the night | B | B | have | 3-4 / 2.6 | TS77 |
| PF50 | Go with the sweep in the first minute of news | B | B | to build | 15-25 / 8-12 before slippage | EV160 |
| PF51 | Halts one by one | B | B | to build | 60-120 / 20 | EV28, F45, FL69 |
| PF52 | The reversal score as a clock for event trades | B | A | have | 2-4 bp better per trade, no added cost | LL63, LL55 |
| PF53 | When should the daily book send its orders? | B | A | have | 1-2 bp saved per dollar traded by the daily book, after paying 1-1.5 for crossing | LL63, FL7, TS77, FL17 |
| PF54 | Buy at the open or at the close? | B | B | have | 2-3 bp per trade at no cost | FL23, TS92, FL25 |
| PF55 | Leave into strength | B | C | have | 1-2 per trade | FL12, TS88 |
| PF56 | A pullback after news is a warning, not a gift | B | B | have | 2-5 a trade on follow trades | EV160 |
| PF57 | Do not enter a follow when the tape is a basket | B | B | have | doubles 3-7 bp to 6-10 / 8-13 in fewer trades | LL12, LL106, LL23 |
| PF58 | Pay the spread only when it is narrow | B | C | to build | 1-2 bp less cost, a quarter less gross | TS46, LL83, TS44 |
| PF59 | Earnings reaction plus stretch: which gap to join | B | B | have | 15-30 / 5-8 | LL54, EV157 |
| PF60 | Dealer gamma, stock by stock | C | A | to buy | 5-8 / 3 on each side | LL63, FL5, TS24 |
| PF61 | The gap against what options had priced | C | A | to buy | 25-50 / 5-8 | EV13, EV55, EV59 |
| PF62 | Volatility is bid, the stock is asleep | C | B | to buy | 8-20 / 4-6 | TS80, F87 |
| PF63 | After the pin is pulled | C | B | to buy | 15-30 / 5 | FL77 |
| PF64 | Take the other side of the published imbalance | C | A | to buy | 10-15 / 2.5 | TS88, FL12, FL9 |
| PF65 | And the opening one | C | B | to buy | 12-20 / 6 | FL95, F5 |
| PF66 | The size on the bid before the cut-off | C | C | to build | 2-4 / 2.5 into the close, 4-6 / 2.5 overnight | new |
| PF67 | One specialist, one risk limit | C | C | to buy or collect | 1.5 times the base effect | new |
| PF68 | What the lender charges | C | B | to buy | 10-15 / 5-7 net of a fee that we would finally charge correctly | TS87, LL50 |
| PF69 | Creations leave a footprint a day later | C | B | to buy | 5-10 / 3-5 | LL106, LL107, FL50 |

## The ten to test first, in order

1. **PF36** · one order at the close for every overnight edge: independent small edges, cost paid once.
2. **PF41** · dividend days shorted from open to close: 18-19 bp at cost 5; the ordinary-day control settles it in one run.
3. **PF45** · fell 8% in the session, not at the open: 37 bp at cost 17, passed over as a placebo.
4. **PF23** · the net reversal score, once at 13:00 in cheap names: base of ten other ideas.
5. **PF24** · fade by day, follow by night: the follow leg alone is above its cost already.
6. **PF27** · best partner, both sides stretched, cheap names: the largest gross among the reversals.
7. **PF43** · fade the index's pre-market move: above cost, nothing to fit.
8. **PF39** · retail frenzies carried overnight, with overnight betas.
9. **PF1** · whose book is being sold: the most original, and a short job.
10. **PF52** · the reversal score as a clock for the event trades we make anyway.

Next: PF33, PF26, PF37, PF44, PF30, PF13, PF31, PF35, PF53, PF6. First purchase to consider: PF61, then PF60.
