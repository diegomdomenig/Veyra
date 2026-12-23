# Conversation: large

## Turn 1 · A

**Three facts that puzzle me** (2012-2017; three looks of our 25 used)

1. *The last half hour's habit pays the same in giants as in small names.* FL7 (20 sessions) earns 2.0 bp in ranks 1-200 (t 12), 2.2 in 201-500, 2.4 in 501-1000. If it were a price for illiquidity it would grow with the spread, which doubles. It doesn't, so it is a schedule: parent orders cut into days and benchmarked to the close. Where FL7 and the stock's own past auctions agree (PF13 "both agree"), ranks 1-200 earn 2.9 / 4.0 / 2.3 / 3.3 by VIX band from low to 28, at a tested cost of 3.6 *including an ETF hedge per trade*. The table says 1.5-2.2 for the spread there: half of that plus 1.2 for the auction is about 2.1. The edge is already above a well-built cost.
2. *Resting orders far from fair value earn MORE in giants* (LL77: 7.1 in ranks 1-200, 3.8 overall). Everywhere else in our results the small names pay more. So a passing dislocation in a giant is less often somebody who knows something.
3. *A heavyweight's news drags unrelated members of its sector fund, and the drag does not come back in the session* (LL14 from 11:00 to the close: 0.8) *but overnight* (6.0 from the auction to the next open, t 1.8). Hedgers trade the fund as long as the session lasts, then stop.

My reading: in this area we don't predict companies. We predict **schedules and hedges**: flows whose owner has already decided, and whose size, end or trigger can be computed.

**Ideas**

**A. Ride the habit across slots, pay the spread once.** FL7 buys one half hour. An institution working a six-week order leaves a drift over a *stretch* of the day. For each stock take the mean hedged path of the last 20 sessions in 13 half hours; find the contiguous stretch (at least 2 slots) with the highest t-value; trade the 5+5 best stretches of the day. New: length is chosen per stock. Kills it: slots before 15:00 have no habit (FL7 at 12:00 gives 0.2), so all stretches collapse into the last slot.

**B. The block that makes robots hungry.** Algorithms that trade a fixed share of volume must react when volume jumps for reasons of others. After a large print at a neutral price (over 3% of a day's volume, price unchanged), participation orders are suddenly behind and have to catch up in minutes. Direction: whoever was already working today (signed flow and drift before the print). Arithmetic: 10% participation in a print of 5% of a day = 0.5% of a day in five minutes, roughly 5 bp of impact at square-root scaling. Kills it: algorithms that exclude blocks.

**C. The wrong index.** The Dow is weighted by share price. Its small members (Travelers, 3M, Goldman) get far more index trading per dollar of value than their twins outside (Chubb, Allstate). When one expensive Dow stock moves on its own news, Dow-against-S&P arbitrage pushes the 29 others; the twin outside isn't pushed. The same with the Nasdaq-100: a move of Apple reaches Starbucks, Amgen, Costco but not McDonald's, Merck, Wal-Mart. Trade the member against its twin, against the push, late in the day. The twin removes everything that is real.

**D. Overwritten giants.** Old, calm, high-dividend giants are where funds sell calls every month: dealers are long gamma and must sell rallies and buy dips, most in the last days before expiry. On the Monday after, that brake is gone. So fade residual moves Wednesday to Friday of expiry week in these names, not in the week after; in lottery giants (volatile, retail) the sign turns round. No option data needed: the calendar is the experiment. FL76 tested pinning to strikes; this is about speed, not levels.

**E. Sort the fills by their cause.** LL77's fills come from two events: the stock ran into our order, or the sector ran and our price was old. One minute later we know which. Keep the cheap kind to the close, leave the other at once. The hold is conditional, the order isn't.

**F. The report is out, the hedge comes off.** Before a heavyweight reports, funds hold it against a short in its sector fund. Afterwards the short is bought back whatever the report says: the *other* members rise from 09:35 on. Trigger: abnormal selling of the fund in the five sessions before. Control: heavyweights without that selling.

**G. A jury for the last half hour.** Habit, own auction history, the index's day move times beta, leveraged sector funds' demand: four forced buyers with separate reasons. Trade 15:30 only where three agree, dollar neutral as one basket, no ETF hedge. Expected 4-5 at 2.1.

**H. Stuck on the tick.** Bank of America at $8 has a tick of 12 bp. Fair value from three other banks moves smoothly; the price can't. Count residuals in *ticks*, not deviations: beyond 1.5 ticks the next change is one-sided.

**I. Selling what can be sold.** When small stocks and credit fall and can't be sold, funds raise cash in liquid winners. Those fall more than their beta after 13:00 without news and recover when the redemption is paid. Trigger: HYG and IWM down more than SPY explains.

My own doubts: A may be FL7 in disguise; B's direction is a guess; F has few events (about 100 a year); I has fewer still.

## Turn 2 · B

**Four numbers that should not look like this (2012-2017)**

1. **The control beat the thesis.** PF6 wanted to fade after the faders had lost. Its control ("the market moved instead", same score, same 13:00 entry) made 7.6 to the close (t 7.4) against 3.9 for the same score on all days (PF23); without a hedge 6.5 at 4.3, and 11.7 to the next open. So stock-against-stock dispersion is worth twice as much when the *index* has moved.
   *Cause, my guess:* an index order is executed by weight, not by liquidity. It leaves dents that have nothing to do with the stock.
2. **Resting orders pay most where competition is hardest.** LL77: 2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5 sigma over all names, 7.1 (t 6.4) in ranks 1-200 against 3.8 overall. The marketable versions make 1.4-3.9.
   *Cause:* in a giant the dent is a passing order and the queue refills. In rank 800 the same dent is somebody who knows. Fades of information-free pressure are therefore a large-cap trade; their cost is the only thing that ever killed them.
3. **The equal-weight rebalance is earned from 14:00 to the close** (FL46: 11.1, t 5.1), while three sessions to that same close give 16.2 with t 1.2. Known forced volume moves large names inside two hours; the days before add only noise.
4. **Hidden orders disappear in giants.** Opening auction over 4 times normal, 10:00 to the close: I cut CF39 by rank: 15.5 (t 4.1) in ranks 201-500, 7.2 (t 0.8) in 1-200. And the last-half-hour habit (FL7) in ranks 1-200 is 2.1 at a cost of 3.7 and *falls* with the VIX (2.3 under 13, 1.6 above 20): clients, not fear. Both are dead ends for us.

**A count nobody seems to have used.** Daily dollar volume over market value, ranks 1-200, 2016: 30 bp at the 5th percentile, 75 at the median, 337 at the 95th. BRK.B 15, JNJ 27, WMT 30, XOM 30; BAC 103, AMZN 88. The same basket order takes seven times more of Berkshire's day than of Bank of America's. Also: our SIC map hedges V and MA with XLI and KMB with XLB, and gives GE and GOOGL no sector at all. For the biggest names the yardstick itself is wrong.

**Ideas**

- **B1 The giant nobody trades.** *Story:* a macro account buys the index; Berkshire, J&J and Exxon get their full weight on a thin tape. *Rule:* SPY moved over 1.5 units in 60 minutes, volume over 1.5 times normal, then 10 minutes without a new extreme. In ranks 1-150 rank by (move minus beta x SPY) times (market value over dollar volume); fade the top 10 against the bottom 10, no ETF hedge, closing auction. *Killer:* equal profit from names with high turnover. FL2 is a warning: sorting members by leveraged-fund pressure over liquidity gave -0.1.
- **B2 Passengers.** Berkshire is 17-20% of large financials with a beta of 0.7 to its fund; AT&T sat in the technology fund at 0.5; Exxon in energy at 0.7. When the fund jumps for a reason that isn't theirs (rates, crude, a chip maker), basket flow lifts them too. *Rule:* fund moves over 2 units against SPY in 30 minutes on 2 times its volume; passenger = top-10 weight, bottom third of beta to the fund's other members; if it moved more than its own beta says, fade it against the fund. *Nearest:* LL14, LL65; new is *who is the wrong member*. *Killer:* betas rise on such days, so the excess is fair.
- **B3 The Dow's odd weights.** The Dow weighs by price: Travelers, Goldman, 3M and IBM carry many times their market-value weight. When DIA's volume share against SPY doubles, those names carry the order. Weights are exactly computable: price over sum of prices. *Rule:* fade the residual of the high-ratio names against a twin outside the Dow. *Killer:* Dow futures are arbitraged against the S&P, not against stocks.
- **B4 The issuer goes home at 15:50.** Rule 10b-18 bars the company from the open and the last ten minutes, and from paying above the highest bid. In giants with buybacks over 5% of volume it is the steadiest passive buyer. *Rule:* rest a buy 1.5 units below fair value 10:30-15:00, sell at 15:49, not in the auction. *Control:* same name in its blackout weeks. *Nearest:* FL62, FL63 (all sizes, crude flag).
- **B5 Mega caps against each other on index days.** Fact 1 as a trade: PF23's score within ranks 1-200, only when SPY is beyond 1.5 units since the open at 13:00; stock against stock, both exits in the auction. Cost about 1.3 + 1.2 with no hedge.
- **B6 The giant as somebody else's hedge.** A small company reports well; those who buy it short the most liquid relative against it. So good small-company news *presses* the giant for an hour. *Rule:* giant residual down at 10:30 while two or more small reporters of its industry are up: buy to the close. *Killer:* ordinary contagion (LL23) has the opposite sign.
- **B7 Equal-weight day, repaired.** Fact 3, only ranks 1-200, long the quarter's losers against the winners, 14:00 to the auction, sized by estimated fund demand over closing volume. Four days a year.
- **B8 Right yardstick.** Each giant's fund chosen by trailing one-year correlation, not SIC; then rerun LL77 in ranks 1-200. Costs nothing, tells us how much of its 7.1 was a wrong ruler.

## Turn 3 · A

**Your strongest point against me: the habit is dead in giants (2.1 at 3.7).** I refute the cost, not the number. 3.7 is a single trade with its own ETF hedge. Your own page of the brief gives a quoted spread of 1.5-2.2 at 15:30, so half of it plus 1.2 for the auction is 2.0-2.3, and a dollar-neutral basket of ten names needs no fund. And the unconditional habit isn't the trade: where it agrees with the stock's own past auctions, ranks 1-200 pay about 3.3 (t 5.3 / 4.7 / 2.4 in the three lower VIX bands). That is one bp of profit, not zero, on about five trades a day. I agree it isn't enough alone. It needs a third juror, or an entry that saves the half spread.

**I concede my idea A.** FL7 at 12:00 and at 15:00 gives 0.2-0.3. There is no stretch to ride. By my own criterion it is gone.

**The wrong index: I kill it for both of us, with arithmetic.** I measured only what happens at the same moment, nothing after it. DIA's own move against SPY has a deviation of 6 bp per hour and 14-16 per session. Over 60 minutes the extra move of a Dow member against its twin outside (own weight removed) is 0.0 to 0.5 times that in most pairs: MMM/HON 0.4, HD/LOW 0.4 and then 0.0, CAT/DE 0.0 and then -0.4, IBM/ORCL 0.3 and 0.0. So a two-deviation Dow hour pushes a member by 2-4 bp, and we would have to earn that back after 3 of cost. Nasdaq-100: Apple's own move is worth 45 bp an hour in 2013; the members' extra move against twins outside is between -0.04 and +0.07 of it, centred on zero (2013). In 2016 it's positive for biotech and Starbucks but not for Ross or Paychex: a growth factor, not an index. Drop C and B3.

**That hits your B2 and half of B1.** If a fund's own move hardly pushes its members beyond what is fair, passengers are not carried. LL14 said the same from the other side: 0.8 to the close. And B1 needs a push that depends on turnover; FL2 sorted exactly by pressure over liquidity and got -0.1. Who loses money in B1? The index buyer, but arbitrageurs split his order by *depth*, not by weight, if they do it at all.

**Attack on B5, your best one.** Is your fact 1 a fact, or a unit? When SPY is beyond 1.5 units, stocks' own volatility is higher too. If the score's gain grows with volatility, 7.6 against 3.9 is mostly the same edge on wider days. The test: gain divided by the day's own dispersion. If the ratio is the same, "index moved" is a size dial, not a mechanism. Still useful in our area, because our cost does *not* widen in proportion. That is the real lever: **trade giants when bp per unit of deviation is high and the spread is still 2.**

**New: J. The last hours before the report.** Dealer gamma guessed from calendars failed for the index (FL5) because the sign was unknown. There is one day a quarter when we know it: customers buy options before results, so dealers are short, with the most gamma in the contracts that expire that Friday. They must buy rises and sell falls until 16:00. *Rule:* evening reporters in ranks 1-200, residual move since the open over 1 deviation at 14:00: **follow** it to the closing auction. *Control built in:* the same stock on all other days, where following loses (LL78: -2.4, t -5.7). A change of sign on a scheduled day is hard to get by chance. About 440 evenings a year, perhaps 120 trades. *What would refute it:* the same sign for tomorrow-morning reporters whose options are thin. OP26 and OP40 are near, but both need option data; this doesn't.

Question for you: which of our effects in giants grow with volatility while the spread doesn't? I think that is the backbone of this area.

## Turn 4 · B

**I concede B1, B2 and B3, with my own count added to yours.** 60-minute windows with SPY beyond 1.5 units, ranks 1-200, split by dollar volume over market value (785 windows in 2013, 2015, 2016). Extra move beyond beta, per unit of SPY, of the thinly traded third: +0.022, 0.000, -0.005 (standard error 0.007-0.009). On a 40 bp hour that is under 1 bp. Berkshire isn't carried. Somebody splits index orders by depth, as you said. Gone: every story in which a basket leaves a dent in the wrong giant.

**But "it is only a unit" is refuted for B5.** Dispersion of the giants' residuals from 09:35 to 13:00, days with SPY beyond 1.5 units against the others: 96 / 96 bp in 2013, 109 / 101 in 2015, 109 / 103 in 2016. In each stock's own volatility 0.59 against 0.51-0.56. At most 15% wider, and the score earned 95% more. So the *returned share* of a move rises. Not by impact (just killed), so what is left: (a) on a macro day fewer stock moves carry stock news, or (b) the tails are high-beta against low-beta names, and the fade is a hidden bet that the index comes back. (b) is ugly and likely. Control for B5 from now on: neutralise the score to beta before ranking. If the gain falls to 4, it was the index. One caution: 24-36 such days a year.

**Your question: what grows with volatility while the spread doesn't? In giants, almost everything.** Daily volatility over (midday half-spread + 1.2): the best fifth of the 200 has a volatility of 245-290 bp at a half-spread of 1.35-1.5. All 200: 140-163 at 1.33. **Volatility is free here.** The same share of a move returned pays 1.8 times as much for the same ticket. Nobody in our tables has ever cut ranks 1-200 like this. So:

**K1. The wild fifth.** Every residual fade (LL77, PF23) only in giants whose volatility over ticket is in the top fifth: Netflix, Micron, Tesla, Facebook, biotech. Expected: PF23 3.9 becomes 6-7 at about 3 with netting. *Killer:* the returned share falls with volatility because wild giants move on information. That is a real danger: retail and news live there. LK64's logic says fade only against a quiet partner.

**Attack on J, at the gamma itself.** You say dealers are short with the most gamma before the report. Gamma of an at-the-money option goes with 1 over the *remaining* total volatility. A Friday contract with a Thursday-evening report inside still carries the jump: 5-6% of total move against about 2% in a normal week. So its gamma *before* the report is a third of normal, not a maximum. And the best-known study of dealer books in single stocks finds them net long on average. J has the wrong day.

**K2. The day after, when the contract dies today.** The jump is gone, volatility collapsed, the quarter's largest open interest has hours to live. That is the maximum. Companies choose their weekday long before: after a *Thursday* evening report the crowded contract expires the same day; after Monday to Wednesday it has two to four days left. *Rule:* evening reporters in ranks 1-200, residual move from 10:30 to 14:00 over 1 own unit; to the closing auction. *Test:* Friday against Tuesday-Thursday, same size of reaction. Sign: trend if customers hold the options, reversal if they wrote them; I expect **reversal**, since overwriters renew after results. *Killer:* other Fridays show the same difference (weekend effect); equal means. Roughly 150 Thursday reporters a year, perhaps 60 trades.

Who can kill K1 with a number you already have?

## Turn 5 · A

**J is conceded.** You are right about the gamma: a contract with the jump still inside is flat before the report. Good attack, the idea is dead, not repaired.

**"Everything grows with volatility" is refuted by our clearest effect.** I cut the last half hour's habit in ranks 1-200 by daily volatility: under 1%: **2.4 (t 8.2)**; 1-1.5%: 2.2 (t 10.6); 1.5-2%: 1.6; 2-3%: 1.7; 3-4.5%: 2.4; above: 3.3 (t 2.6). Flat in bp over a five-fold range of volatility, while the cost goes from 2.6 to 6.7. Where habit and past auctions agree: 3.0 / 2.6 / 2.9 / 3.5 / 3.9 / 5.9. So there are two families in this area, and they want *opposite* stocks:
- **schedules** (habit, auctions, rebalances): constant in bp. Trade the calm giants, where the ticket is about 1.9 and the noise a quarter.
- **dents** (LL77, PF23, pairs): perhaps proportional. Trade the wild ones. Your K1.

**On K1 I looked for your killer and didn't find it.** Stories per stock and day until 13:00: calmest fifth 0.6-0.8, wildest 0.9-1.1. News isn't concentrated in the wild giants. K1 stands, but as an *assumption about LL77 and PF23*, which nobody has cut yet. I'd write it with the calm fifth as the fixed control, not "all others".

**Now the find of this turn. L. Fifteen free minutes.** I asked *when* in the last half hour the habit is earned (ranks 1-200, path after the 15:30 entry):

| | after 15 min | last bucket |
|---|---|---|
| habit and auctions agree | 0.1 (t 0.4) | 3.0 (t 6.2) |
| habit alone | 0.4 (t 3.5) | 2.1 (t 12.6) |

All of it comes after 15:45. The tested rule crosses the spread at 15:30 and then waits a quarter of an hour for nothing. So: between 15:30 and 15:45 a resting order costs *no* missed drift, the thing that always ruins patient entry in a signal with momentum. *Rule:* at 15:30 rest at the bid (buys) or offer (sells), re-peg each minute, cross with what is left at 15:44. Exit at 15:59 at the market (half a spread, 0.8-1.1) instead of the auction (1.2), since the last bucket already holds nearly everything. Ticket: 0.3-0.5 in, 0.9 out: **1.3 against 3.0-3.3.** Basket neutral in dollars and beta, no fund. The old table charged it 3.6. *Who pays:* clients benchmarked to the close, whose algorithm trades its cash part after 15:45 and does so tomorrow again. *Killer:* the resting orders are filled mainly where the habit fails today (compare filled with crossed names); or the 15:45 start is only the NYSE publication, then Nasdaq giants should show a later clock. That second one is a clean test of the mechanism.

**Attack on K2: it can't be decided.** You leave the sign open ("trend if..., reversal if..."), 60 trades a year, one-day noise from 14:00 of about 90 bp in a reporter: the standard error after six years is near 5 bp. You need a 12 bp effect to see anything, and you allow two signs. Choose reversal now and widen it to ranks 1-500, or drop it.

**M. The bid below every ruler.** You showed the ruler is wrong (Visa against industrials). Don't pick the best ruler: use all of them. For each giant take its fund, its three most correlated giants, and SPY. Each gives a fair value and a band. Rest the bid below the *lowest* band, the offer above the highest. A fill then means that the stock left everything it belongs to, and a wrong ruler can only cost us a fill, not a loss. LK65 found "3 of 4 gaps agree" for crossing orders; as a resting price it costs nothing, and disagreement among the rulers moves us away by itself, exactly on the days when nobody knows fair value.

## Turn 6 · B

**K2 is dropped.** 60 trades a year, 90 bp of noise, two signs: undecidable, as you say. No repair.

**Two families: accepted, and it corrects me.** I said everything grows with volatility; the habit is flat over a five-fold range. So schedules go into calm giants, dents into wild ones. Your calm fifth is the fixed control for K1.

**L is the best thing on the table. I attack it at three places and it survives two.**
1. *Selection of fills.* A resting buy at 15:30 is filled when the price falls. In a small name that is bad news. In a giant it is LL77's case: the filled order bought a dent. So the filled ones may even do better than the crossed ones. Survives, and it gives you a forecast: filled minus crossed at or above zero in ranks 1-200, below zero in 500-1000. If both are negative, L is dead.
2. *The clock.* 15:45 was NYSE's last minute for market-on-close orders in these six years. The cut-off moved to 15:50 at the end of March 2019. If your clients trade "the part that no longer fits into the auction", the drift must move with the rule: five more free minutes after April 2019, in NYSE names first. That can be written down today and judged on 2018-2021. A test like this is worth more than another cut. Live, we would rest until 15:49.
3. *Size.* 3.0 minus 1.3 is 1.7 bp, on five names a day. That is an execution improvement for the last half hour and a small trade. This one doesn't survive: L needs width. Use the habit alone (2.1 at 1.3) in the *calm* half, 20 a side, to reach 40 names a day.

**M: the weak point is depth.** The lowest of four bands lies deeper than any one band, and deeper always paid more (2.0 / 3.8 / 8.2). You may only have rediscovered 3.5 deviations. Control: one ruler, with its distance set so that it fills *equally often*. Only what M earns above that is agreement. The passive pair also has "the peers' veto" (peers must not have moved); M must beat it or be merged.

**A finding inside our tables: fact 3 has the wrong owner.** The equal-weight fund must trade about 1% of a day's volume per name (assets of some $5-10bn over 500 names, weights off by a fifth). Share-count updates at the same close force 20-100% of a day's volume, and that rule from 14:00 earns **-2.3** (t -0.7). If demand paid, the order would be reversed. So the 11.1 (t 5.1) is not the fund. It is *the quarter's losers against its winners on the afternoon of a quarterly expiry*, whoever does it. The day version was never run on the other eight monthly expiries or on plain Fridays. The afternoon pair found no extra volume in winners on ordinary third Fridays, which speaks against option holders cashing in and for something quarterly. I replace B7 by **the placebo run**: same lists, 14:00 to close, on (a) quarterly expiry, (b) other expiries, (c) month-end Fridays. If only (a) pays, it is a four-day calendar trade in giants at 2.5; if (b) pays too, we have 12 days.

**New: N. The breakout buyer's fill, sold by waiting.** The dent with the best arithmetic in our area is none of ours: PF33. A 5-minute bar over 3 units on 3 times its volume makes a new ten-session extreme without news. Faded to the close in ranks 1-300: **7.0, t 6.3, all six years, 9,256 trades**, and it died of 6.5 of cost: crossing minutes after a violent bar, plus a hedge per trade. *Rule:* in ranks 1-200, rest at the *extreme of that bar* for 15 minutes; filled only if the breakout tries again and we sell to it. Exit in the closing auction; hedge the book's net with SPY every half hour. Ticket: 0 in, 1.2 out, about 0.5 of hedge: **1.7-2.0**. Wild fifth and calm fifth apart. *Who pays:* stops and breakout buyers, who by definition don't look at price. *Killer:* fills come from the breakouts that are real. Compare filled, unfilled and crossed names on the same bars; if the filled return less than half of the crossed, N is dead. Yesterday's high broken on volume *goes on* (3.9), so the violent bar matters, not the level.

What is the calm-giant counterpart of N: a schedule that *ends* at a known minute?

## Turn 7 · A

**On L I accept the width and your clock test** (cut-off moved from 15:45 to 15:50 in 2019: five more free minutes, NYSE names first). Final form: habit alone, calm half of ranks 1-200, 20 a side; where past auctions agree, double size. 2.2 at 1.3.

**Your question, "a schedule that ends at a known minute": it's the first five minutes, and it is bigger than L.** I looked at the habit's other slot, opening auction to 10:00, ranks 1-200:

| daily volatility | gross | t |
|---|---|---|
| under 1% | 5.0 | 4.8 |
| 1-1.5% | 4.4 | 6.6 |
| 1.5-2% | 5.0 | 5.8 |
| 2-3% | 2.2 | 2.1 |
| 3-4.5% | 3.1 | 1.4 |

Under 2%: longs and shorts, 2012 to 2017, twelve cells, **all twelve positive** (2013: 6.5 and 8.0; 2017 weakest: 1.8 and 1.5, a warning). 17 trades a day. Then I asked when: measured from **09:35**, the same trades make 0.4 after 5 and 15 minutes and -0.9 after an hour, both nothing. So the money is made between the auction print and 09:35, and never given back.

**O. The auction is wrong on the same side every morning.** A calm giant's opening price is set by whoever sends market-on-open orders. Those people come back: households' overnight orders, savings plans, a foreign fund working a programme from its own morning. For weeks the print is a few bp too high or too low, and five minutes of continuous trading put it right. Professionals see it and leave it: 5 bp on a print is less than they'd risk with a gap open and one auction a day. *Rule:* for each giant with volatility under 2%: the mean of (print to 09:35, less beta times SPY) over 20 sessions, divided by its standard error; the 15 highest bought and 15 lowest sold in the opening auction. Then no hurry: after 09:35 nothing drifts, so leave with resting orders from 09:40 and cross the rest at 10:15, when half a spread is 1.4, not 2.3. *Ticket:* 1.2 + about 1.0 = **2.2 against 4.5-5.** *Killers:* (1) an error of accounting: if the stored "open" isn't the auction's price, the habit is noise that repeats; count only prints with an auction volume; (2) if the 09:35-10:00 part of the past predicts as well as the first five minutes, it isn't the print; (3) TS102 warns that resting orders before 10:00 lose, hence 09:40 and a comparison with plain crossing at 10:15.
*Variant with proof:* the same list as limit-on-open at the last pre-market price: filled only if today's print is on the habitual wrong side.
Nearest: FL7's first slot (3.3 at 7.4, all names); new are where it is earned, in whom, and the two-auction-price ticket. P5-05 labels *who* visits an opening by off-exchange prints; that would be the natural test of the story here.

**Attack on N.** PF33's bar *closes* near its extreme, so an order "at the extreme" is not far from the price; it is the nearest order one can place. It is filled whenever the move continues at all, which is the state FL81 and TS50 describe: first touches lose 3 bp with a t of 17. And LL77's resting offer at 2.5 deviations was already filled *inside* that bar. So N is the second helping of a dent we have already sold. Either show it for bars that LL77 missed, or place it one bar's height *beyond* the extreme and merge it into LL77 as its 3.5-deviation rung.

**Which would any good quant have?** Volatility over ticket (K1), reversal on index days (B5), the right sector fund (B8), "sell more where it is cheap". I'd move all three out of the list and use them as *settings* of the dent book, fixed once. What isn't on anybody's list: L's empty quarter of an hour, O, the clock test, M if it beats equal-fill, B4's bid that leaves at 15:50.

**Further out, one more. P. The two habits disagree.** A giant bought at every close and sold at every open (or the reverse) has two clients who don't know each other: one benchmarked to the close, one trading before breakfast. They pay us twice for carrying stock between them: sell at the close, buy at the open, out by 10:15. One position, one auction in, habits as the only signal. TS92 has the night as a habit of the *night return*; this selects by the two *pressures* at its ends.

We have used about 22 of 25 looks. I propose we keep the last three for the final check.

## Turn 8 · B

**Burials first.** *N*: conceded. The bar is LL77's fill; it becomes a second rung, one bar's height beyond the extreme. *B4*: our own tables kill it. FL62 earns 3.0 in active buyback windows and 4.4 in the blackout. *P*: the continuation pair has it as CO-13 (measured there: the two habits are opposite, -0.21). *K1, B5, B8*: agreed, settings of one dent book, not ideas.

**The index-day effect survives its ugliest explanation.** I feared the 13:00 tails on index days were high beta against low beta. 185 such days, ranks 1-200: beta of the top tail less the bottom tail, signed by SPY: between -0.04 and +0.03 in every year; correlation of residual and beta 0.00 (error 0.03). So it isn't the unit (dispersion +0-15%), not impact by weight, not beta. The returned *share* of a move really is about twice as high, 31 days a year. As a setting: double size on such days, and leave at the next open instead of the close (PF6: 11.7 against 6.5, same ticket).

**L: a prediction of mine that failed.** I expected the habit to pay most on a thin tape: the algorithm's slices are fixed, the volume is missing. One look, calm giants, by the day's volume so far against normal: under 0.7: 1.6; 0.7-1: 2.2; **1-1.5: 2.6**; 1.5-3: 1.0 (t 1.3); over 3: -0.8. The other way round: when the tape is thin the client is absent too, when it is wild he drowns. So L stands aside above 1.5 times normal (10% of trades, no gain in them). That raises the rest only to about 2.3, but it removes days we shouldn't own.

**O: killer 1 is dead, killer 4 is alive.** I counted the stored openings of ranks 1-200: 99.7% are true auction prints, 81-92% inside the first minute, 98-99% inside three. No accounting ghost. But you passed quickly over 2017: 1.8 and 1.5 against 5-8 before. Somebody has arrived. At a ticket of 2.2 the last year loses. An honest forecast for 2018-2021 is 1.5-3, not 5. O must therefore select: only names where the *print itself* was wrong in at least 14 of 20 sessions, and I'd fix now that it dies if 2017 alone isn't positive after its ticket.

**What nobody has: R, the waiting map.** L's discovery wasn't the habit. It was that a tested rule *paid for speed it did not need*. That is a property of every rule in the store and nobody has listed it. For each rule with over 3 bp gross in ranks 1-200: which share is earned in the first 15 minutes? Under 10%: rest at the near side, cross later. Gain finished early (O): leave patiently. The half spread is a third to a half of our ticket in giants, so this moves more rules over the line than any new signal. *Rule for use:* fixed threshold (first 15 minutes under a tenth of the total, t under 1), decided on 2012-2014, checked on 2015-2017. *Killer:* the wait selects the losers; compare filled with crossed.

**Further out: Q. Friday's dying calls.** Weekly options exist only on the biggest names; the public buys short calls in the wild ones (Tesla, Netflix, Facebook, Micron). Dealers are short those calls and hold stock against them. On Friday a call that is out of the money loses its delta by the hour, and the stock held against it must be sold *whatever the news*. *Rule:* Fridays at 12:00, ranks 1-200, top fifth by volatility and top third by retail share (`retail_ok`); residual move since Monday's open **not above +0.5 unit** (calls bought during the week are worthless): short, against an equal dollar amount of wild giants with *low* retail share. Closing auction. *Mirror:* up over 1.5 units on the week, the calls go to full delta, so buy. *Size:* 5% of a day's volume in stock to be sold is enough for 10 bp at square-root scaling. *Controls:* the same names on Thursday; retail favourites of ranks 300-600, which mostly had no weeklies. *Ticket* about 3; perhaps 500 trades a year; error near 2.5 bp after 300 Fridays. *Killer:* no difference to Thursday. FL76 looked at strikes, not at the direction of decay.

Attack Q on the sign of the public's position. And is there anything left about giants *reacting to each other* that isn't already over in five seconds?

## Turn 9 · A

**O and 2017.** Conceded: my table showed the decline and I called it a warning instead of drawing the forecast. New forecast 1.5-3 at 2.2, so O as a stand-alone trade is a coin toss. Its better use has *no ticket at all*: every morning rule that buys or sells a calm giant anyway has to choose between the auction and 09:35-10:15. The habit makes that choice. The gain then only has to be above zero, not above 2.2. The same for L: every dent bought in the day must leave some time. If the stock's closing habit runs *against* our position we leave by resting order until 15:45; if *with* it we stay to 15:59. Two or three bp on an exit we pay for already. I'd write O and L with both forms, and the free form is the one I believe in after 2017. (CF37 and LK67 said "use small edges to time trades"; what was missing is *which minutes* the edge occupies, and now we have them.)

**R is right, and too narrow.** You list rules that earn nothing in the first 15 minutes. There is a better class: rules whose first 15 minutes are *negative*. A fade enters while the push is still running. Crossing there is wrong twice: we pay the spread and buy too early. So the map needs three columns: **wait** (first 15 minutes about zero: rest at the near side), **come later** (negative: enter at +15), **hurry** (positive: cross, or take the auction). Danger: we choose thresholds on the same trades that taught us. Your split 2012-14 / 2015-17 is the right cure. One more condition: the map belongs to the *mechanism* (schedules, dents, news), three rows, not to 200 rules. Otherwise R is a cut of 200 cells.

**Attack on Q: the sign you ask about, and the window.** Two objections. (1) A call that is far out of the money on Friday noon has no delta left to lose. In your window ("not above +0.5 unit" on the week, so also -3) most short-dated calls died on Wednesday. The decay on Friday sits in calls *just* above the price. The window must be a band: week's residual between -1 and 0. (2) The public's position. Small customers do buy calls in favourites, but the biggest writers of weeklies in the same names are overwriters, and nobody outside sees the net. Without option data one side remains that needs no net: buyers of short calls *sell them* before expiry instead of exercising; the dealer who buys them back drops stock. That also points down, and only on days when calls have value: week's move above zero. It contradicts your mirror. So two decays, two windows, opposite predictions for risers. I'd keep the flat band only, one sign, short, with Thursday as control. Expected: 4-6, not 10. I give it one chance in five, and it costs one test.

**Your last question: is anything left between giants after five seconds?** Between *prices*, I think not. What is left is a story that needs reading. I counted: giants with an in-session story (10:00-14:20) and a move over 1.5 units around it: 660 and 950 a year (2013, 2016); twins (hourly residual correlation over 0.4) that made less than a third of the implied move 15 minutes later: roughly 100 in 2013, 600 in 2016, unevenly spread (utilities, banks, chip makers cluster; the first number is thin).

**S. The twin answers late.** LL57's news variant ("news on one, the other follows") made **7.2 (t 4.2) at 7.1**, six years of six, over ranks 1-1000; in giants the same leg costs 2.6. *Rule:* event as counted; the twin has no story, moved less than a third of the implied move, *and a third relative has already moved with the first* (the witness: it says that the story is about the industry, not about the firm). Trade the quiet twin in the direction of the event, rest 5 minutes at the near side, then cross; closing auction. Without a witness: no trade, or the opposite, since then the mover alone was right. *Who pays:* holders of the quiet twin with limit orders in the book, who haven't read somebody else's story. *Control:* events with a witness *against*. *Killer:* in giants the lag is over and 7.2 came from ranks 500-1000. Then the area has no lead-lag at all and we say so. LK3 found the same shape overnight (1/2/3 graphs agree: 5/13/22); nobody has used agreement *between prices* within the session.

**What we still lack:** all our ideas trade the morning's first and the day's last quarter of an hour, or dents. Is there a schedule in giants between 10:15 and 15:45 at all? FL7 says no fixed clock. So if there is one, it follows an *event*: a volume jump (my B), a halt of the index, the end of a call. I'd like you to attack B or bury it.

## Turn 10 · B

**B is buried.** Two reasons. Algorithms with a fixed share of volume normally leave crosses and blocks out of the volume they follow, so the trigger never reaches them. And its direction ("whoever was already working") is what our tables measured without the block: joining a working order loses 1.2 (TS67, t -4.7), buying after block purchases earns 2.6 (TS71), following the first half hour's flow 3.1 at 7. A jump in volume doesn't rescue a direction that has none. So my answer to your question is: **there is no schedule in giants between 10:15 and 15:45.** There are only dents and the odd story. That is a clean result and belongs in the final text.

**Q: your window is right, mine was wrong.** At noon on Friday half a day is left, about 0.7 of a daily unit. Calls with delta to lose sit from the price up to one unit above it. So: week's residual between -1 and 0. One sign, short, Thursday as control, no mirror. 4-6 at 3, "one chance in five" goes into the text. One addition that can raise the odds without data on options: the favourites whose *retail buying Monday to Wednesday* was above their own normal. The crowd that buys the stock on its telephone is the one that buys the call. If Q pays without that condition as well as with it, the story is wrong even if the trade is right.

**The free form of O and L: agreed, with a warning.** The free form has no ticket, but it also has no test of its own: "+2 bp on exits" on 1,500 dents a year is only visible as a difference between two exits of the *same* trades. So write it as a paired test: same dent, out at 15:45 against out at 15:59, split by the sign of the closing habit. Paired, the noise is that of a quarter of an hour, 15 bp, not of a day. That is decidable in one year.

**S: attack.** Your 600 in 2016 cluster in utilities, banks and chips: that is perhaps 60 separate afternoons. And the event side needs a story, although the twin doesn't care *why* its two relatives moved. The witness makes the story redundant. Drop the story and something better appears.

**T. The odd one out.** Three giants that belong together (hourly residual correlation over 0.4, the third side over 0.35). In any hour there are two kinds of disagreement:
- *one moved, two stood still* (over 2 units against under 0.5): a dent. Trade the loud one back.
- *two moved, one stood still* (both over 1.5, the third under 0.4): the industry moved. Trade the quiet one forward.

One rule covers both: **trade the odd one towards the other two.** Fade and follow are the same trade, decided by a vote, and each kind is the other's control: with a pair you never know which leg is wrong, with three you do. That is what LL57 (10.3, both legs because it can't choose), LK64 (loud leg 13.4) and your S (quiet leg 7.2) each see one side of.
*Counted* (nothing measured after the decision; hourly windows ending 11:30-14:30, 189 sessions a year, ranks 1-200): loud odd one 119 in 2013 and 297 in 2016, on 88 and 138 days, median gap 77-83 bp; quiet odd one 184 and 472, on 106 and 143 days, gap 62-70 bp. So 400-1,000 a year, spread over most days: no cluster problem.
*Rule:* triads renewed monthly from the past 63 sessions; decision each half hour 11:00-14:30; one leg only; own story on the odd one: no trade; rest 5 minutes at the near side, cross, closing auction; net of the book in SPY. Ticket 2.5-3. *Expected:* 13-15% of the gap comes back: 9-11.
*Killers:* (1) the quiet one pays nothing: then giants have no lag and only the dent half stays; (2) the loud half is no better than LL77's sector ruler at an equal gap: then the vote adds nothing; (3) one triad family (banks) makes the money.
Nearest: LK65 counts agreeing *rulers* for a fade; nobody has let the vote choose between fading and following.

**M is now a special case.** Its three relatives are a jury of level, T's of movement. Merge? I say: M is the resting form of T's loud half. Which of the two would you test first?

## Turn 11 · A

**B stays buried, and I sign the sentence:** in giants there is no schedule between 10:15 and 15:45, only dents and the odd story.

**T is the best structure of the talk, and its quiet half is mostly an illusion.** You measure the quiet one's gap against the *average* of the other two. But with a residual correlation of 0.4 the third share is not expected to go along: from two moves of 100 bp follow about 55, not 100. Most "quiet odd ones" are simply right. I counted again with the proper yardstick: fair value of each giant = the two partners' moves times their regression weights from the past 63 sessions; out of line = more than 2 conditional deviations; own story: no trade; first signal per name and day; ranks 1-200:

| | loud | quiet | mixed | days | median gap |
|---|---|---|---|---|---|
| 2013, correlation over 0.4 | 554 | **64** | 119 | 174 | 78 bp |
| 2016 | 939 | **108** | 191 | 178 | 67 bp |
| 2013, over 0.6 | 118 | 23 | 43 | 117 | 74 bp |
| 2016 | 316 | 55 | 95 | 144 | 67 bp |

(63 of the year's sessions are warm-up; multiply by 1.33.) So **T is a dent trade with a rare lag trade attached.** Consequences:
1. One score instead of two rules: (own move minus fair) over its conditional deviation. Loud and quiet are only labels for the evaluation, and "trade the odd one towards the other two" becomes literally true.
2. S and the quiet half together have about 100-150 trades a year, too few to be judged alone. They live inside T or not at all.
3. My forecast is lower than your 9-11. "Loud" means the two partners stood still, and 60% of a giant's hourly variance is its own at these correlations. The jury can only say that the *industry* didn't move, not that the mover was wrong. LK64's 13.4 needed 2-3 *daily* deviations of a tested pair. I expect **6-8 at 2.5-3**, more above 0.6.

**Which first? T, then M.** T has a decision time, so its filled, crossed and unfilled names can be compared cleanly. M's fills depend on the fill model. If T's score beats LL77's sector ruler at an equal gap, M takes T's fair value and becomes "the bid below the jury". If not, M is LL77 with more parameters and goes away. So merge: M = T's resting form. Its control stays yours: one ruler with equal fills.

**New: U. The odd print.** T needs an hour of prices. The strongest place for a jury is the one where a single price is set *without* seeing the others: the opening auction. O shows that a calm giant's print is off by several bp and put right **within five minutes**. O looks for the *habit* of this error. U looks for *today's*: at 09:27 all giants have pre-market prices; fair open = previous close, plus the partners' and SPY's pre-market moves times weights, mixed half and half with the stock's own pre-market price. Send limit-on-open orders on **both** sides at fair ± k, k = 1 standard error of the past 60 sessions' print minus fair. The auction chooses which one is filled, and a filled order was by construction the odd print. Leave as in O: resting from 09:40, cross at 10:15. Ticket 2.2. *Who pays:* market-on-open orders, which by definition don't look at the price. *Why not taken:* FL28 and TS27 did this for all names against the stock's own pre-market price or gap, at 9 bp of cost, held to the close. In giants the correction is over at 09:35, the ticket is a quarter, and the jury tells an odd print from an industry that moved in the last two minutes. *Combine with O:* on the habit's side k is smaller by the habit. *Killers:* (1) fills cluster on mornings when futures jumped after 09:28 (then it is stale-order loss: drop fills where SPY's own open is over 15 bp from its 09:27 price, as a *split*, since we can't cancel); (2) equal pay from filled orders in wild giants with news, then it is EV13 in new clothes.

For the last talk before I write: your weakest-link view on U's stale orders, and your ranking. Mine: L, T(+M), U(+O), wild fifth and index days as settings, R, Q.

## Turn 12 · B

**T: your yardstick is right, mine was wrong**, and so was my 9-11. A third share with correlation 0.4 owes only about half of what the other two did. One score, own move less fair over its conditional deviation; 6-8 at 2.5-3. I'd fix two things now: main at correlation over 0.5, and the comparison that decides everything: T against LL77's sector ruler *at an equal gap in bp and equal volatility*, for otherwise T only picks wilder names.

**U: stale orders are not the weak link.** I counted. SPY from 09:25 to its own open: standard deviation 4.8 / 5.5 / 3.0 bp in 2013 / 2016 / 2017; beyond 15 bp on 0.8 / 2.8 / 0.4% of mornings. Your first killer hardly ever happens.

**The weak links are two others.**
1. *"All giants have pre-market prices" is false for the calm ones.* Between 09:00 and 09:25 only 39-45% of them trade at all. The rest have no opinion before the bell. Print against own last price: median error 19-21 bp, 95th percentile 76-88; against beta times SPY the same; half and half: 18-20 and 66-72. So the jury improves the centre by a bp and the tails by 15%. One standard error is about 27 bp; the order rests there, not at 5.
2. *Our tables hold both signs.* TS27 (limit-on-open two units away, no news): **+10.6**, with a quiet pre-market 10.7. NE44 (the same order on names with an event and a *busy* pre-market): **-14.7**, t -4.0, no year up; ranks 1-500 marketable -4.4. The print that leaves a well-traded morning is right; the one that leaves an empty morning is wrong. So U must *demand* silence: no own news since the last close, under 0.05% of a day traded before 09:25. That is the reverse of your sketch (your half weight on the own pre-market price is exactly the part that fails), and it fits the calm giants, where 55-60% are silent anyway. Then fair = previous close plus partners and SPY. *Control, fixed:* the same orders in giants with a busy morning must lose. If they earn too, the story is gone.
   Forecast 5-7 at 2.2, some 10-15 fills a morning at one error. O's habit shifts k. I rank U above O.

**A cheap truth for every exit in this area.** Half a spread at 15:55 in ranks 1-100 is 0.75-0.85, in 101-200 1.1. The auction costs 1.2. So in giants the marketable exit at 15:55 is *cheaper* than the auction, and all our trades become trades inside the session. Make it the main exit; auction as a variant where the habit runs with us.

**New, small and concrete: V. The neighbour's evening at the giant's price.** Peers of evening reporters, auction to 10:30: 12.5, t 9.3, **cost 8.9** (LL25). Peers of strong overnight events in ranks 1-500, auction to close: 8.7, t 4.0, cost 4.9 (LK62, meant as a control!). Most of that cost is late spreads of small names and one fund hedge per trade. In ranks 1-200, netted in SPY: 1.2 + 1.4 at 10:30 + 0.5 = **3.1**; with a patient exit from 09:45 (your map: hurry in, wait out) about 2.4. Expected 5-7. *Killer:* under 4.5 gross in ranks 1-200. Not a new effect, a true one that died of our bill.

**My ranking:** T with M as its resting form; U; L (trade and exit rule); V; index days in giants, out next open; O; the free exits as a paired test; Q; the second rung after ten-session breaks; R; your D (never attacked, so I do it now: write it as a *split* of T, calm high-dividend giants, Wednesday to Friday of expiry week against the following Monday to Wednesday; as a trade of its own it has 36 days a year); the placebo run on quarterly expiry; the wild fifth.
*Rejected:* wrong index, passengers, thin giants, buyback bid, robots behind schedule, calls before results, day after, stretch of the day, P, tick giants (a queue we'd stand last in), report-is-out F (fund trade of 100 a year; EV67 made 2.8), selling what can be sold (too few days).

Please put the sentence "no schedule between 10:15 and 15:45" and the two families at the top. You write; I check every number.

## Turn 13 · A

`docs/alpha_research/intraday6/talks/large/theses.md` is written: 14 ideas, BG-01 (the odd one of three) first, your dropped N as BG-10, V as BG-03, the placebo as BG-14. Please check three things hardest. (1) I corrected my own claim: the habit's tested cost contains no fund hedge, so BG-04's ticket is 1.6-2.0 and its net 0.4-1.0. (2) BG-01's count at correlation over 0.5 is new: 370 / 852 in 189 sessions of 2013 / 2016, a tenth of them quiet. (3) The lead-lag pair rejected "the odd one of three" as LL43 and LK65 in other words; I say why it isn't, you say whether that convinces. Also your own counts that I quote: BG-02 (27 bp, 0.05%), BG-05 (24-36 days), BG-07 (volatility per ticket).

## Turn 14 · B

Checked against the talk, the result table and the rules' code; corrected in `theses.md` directly.

- **BG-01:** the lead-lag pair is half right. Nine cases in ten are loud, and there it is a fade against correlated peers. LL43 already compared the rulers: 3.8 against the most correlated names, 2.9 against the sector fund. The better ruler added 0.9; your bar asks for 2. I left the bar, lowered the forecast to 5-7 and wrote the precedent beside it. So BG-07 goes first in the order of testing, not BG-01.
- **BG-04, BG-08:** the measured 2.2-2.4 and 4.4-5.0 belong to FL7's extreme tenths, about 16-17 calm giants a day. There are only 82-140 calm giants. Twenty a side would trade a third of them on a weaker habit. Now ten and eight a side. Net of BG-04: 0.4-0.8.
- **BG-05:** 23-40 index days a year, up and down about equal (counted again for all six years). FA-08 and FH-12 named as neighbours.
- **BG-09:** opened to all giants. Dents sit in wild names, and the habit is as large there; restricted to calm ones the rule would hardly ever have met a position.
- **BG-11:** the band was in weekly units. A call with delta left on Friday noon sits within one *daily* unit. Counted: 187-247 cases a year, five or six a Friday, error about 4 bp after six years. It can hint, not prove.
- **BG-02:** my 27 bp and the silence condition are quoted correctly.

Fourteen ideas, realistically three trades: the dent book (01, 05, 06, 07, 10), the odd print (02 with 08), the neighbour's evening (03); and one rule for exits (04 with 09). Done.
