# The 200 largest stocks (BG)

*Round 6, 2026-12-22. Written by A, checked by B. **[m]** measured in the 2012-2017 table or cut from the trade store, **[c]** counted without any return
after the decision, **[g]** guessed. The pair used about 23 of its 25 looks.*

## What the talk settled

1. **In giants there is no schedule between 10:15 and 15:45.** The half-hour habit (FL7) pays 0.2-0.3 at noon and at 15:00 [m]. What is left at midday: dents, and the odd story.
2. **Two families, and they want opposite stocks.** *Schedules* are constant in bp: the last half hour's habit makes 2.4 / 2.2 / 1.6 / 1.7 / 2.4 / 3.3 from the calmest to the wildest
   giants [m], while the cost more than doubles. Trade them in **calm** giants. *Dents* should grow with volatility, and there the ticket hardly grows (half-spread 1.35-1.5 bp in the wildest fifth, 1.33 in all)
   [c]. Trade them in **wild** ones. The second half is an assumption until BG-07 is run.
3. **Both habits live in a few minutes.** Last half hour: nothing until 15:45, all of it in the last 15 minutes. First half hour: all of it between the opening print and 09:35. The tested rules paid for speed they
   did not need [m].
4. **Index money leaves no dent in the wrong giant.** A Dow member moves with the Dow's own move only 0.0-0.5 times beyond its twin outside; Apple's own move doesn't reach Nasdaq-100 members beyond their
   twins (2013: -0.04 to +0.07); thinly traded giants don't overshoot on index hours (under 1 bp) [c]. All "wrong index" stories are out.
5. **Reversal is worth about twice as much when SPY has moved** (PF6's control 7.6 against PF23's 3.9 [m]). It isn't wider dispersion (0-15% more [c]) and not a hidden beta bet (tail betas -0.04 to +0.03 [c]).

**Correction to the talk (A).** In turns 3 and 5 I wrote that the tested habit cost (3.6-3.8) contains a fund hedge. It doesn't: PF13's trades have no hedge at all, FL7's only SPY, and the figure is half a spread, about 0.9 of
impact at the engine's trade size, fees and the auction. In calm giants above $20 the model charges **2.9**. So the ticket of BG-04 is 1.6-2.0, not 1.3, and BG-08's about 2.5, not 2.2.

## Terms used by all ideas

- **Giants:** ranks 1-200 on the day. Leave out names where one tick is over 5 bp of the price for every order that crosses the spread. One share class per company; pairs of classes are never each other's partners.
- **Calm / wild:** daily volatility `sigma` under 1.5% / in the top fifth of the 200 that day.
- **Fair move of a stock (the jury):** its two most correlated giants (hourly returns less beta x SPY, last 63 sessions, renewed every 21), both correlations over 0.5 and over 0.35 between the two. Fair = the partners' residual
  moves times their joint regression weights from the same 63 sessions. **Gap** = own residual move less fair, over its conditional deviation. (Weights are betas between returns of the same hour, not forecasts.)
- **Silent:** no story or 8-K on the stock since the previous close, no results within one session.
- **Rest, then cross:** a limit at the near side, renewed every minute, counted as filled only if a bar trades through it; what is left is bought or sold at the market at the stated minute. Always report filled, crossed
  and unfilled names separately.
- **Exit 15:55:** at the market, 15:55-15:56. Half a spread is 0.75-0.85 in ranks 1-100 and 1.1 in 101-200 [c]: no dearer than the auction (1.2).
- **Hedge:** the net of the open book in SPY every half hour, about 0.5 bp a trade. No fund per trade. (Our SIC map hedges Visa and Mastercard with industrials and gives GE and Google no sector.)
- $25,000 a trade; capacity is never the limit here ($1m a trade would still be under 0.5% of a day).

---

## BG-01 · The odd one of three

- **Story:** with two related stocks out of line you never know which is wrong. With three you do. One moved and two stood still: somebody had to trade the one. Two moved and one stood still: its holders haven't noticed. In
  both cases the odd one goes towards the others. The payer is the impatient seller of a single giant (often), or the owner of a stale limit order (rarely). It lasts because the prize is a few bp and needs hours.
- **Rule:** every half hour from 11:30 to 14:30, all silent giants with a jury. Residual moves of the last 60 minutes. |gap| over 2: trade the stock towards its fair move. First signal per name and day. Rest 5 minutes, then cross. Exit 15:55.
- **Control (decides everything):** the same names ranked by LL77's ruler (residual to the sector fund), matched on gap in bp and on volatility. **Dead if** the jury earns less than 2 bp more than that ruler, or under 4.5 in all.
- **Variants:** (a) main; (b) both correlations over 0.6; (c) only if the stock's volume in that hour is over 1.5 times normal (LK64: only the leg with abnormal volume 13.4, both legs 10.5 [m]).
- **Report:** *loud* (own move over twice the fair one), *quiet* (the reverse), *mixed*, and by group: if banks alone earn it, it isn't a jury.
- **Arithmetic:** 5-7 [g] at 2.5-3 (LL43 3.8, LL57 10.3 to the same close with both legs [m]). Median gap 67-78 bp at a correlation of 0.4 [c]; about one tenth has to come back. 370 in 189 sessions of 2013, 852 in 2016 [c]: 500-1,100 a year, on 150-172 of 189 days. Quiet cases are only a tenth of them: too few to be judged alone.
- **Data:** have. **Nearest:** LK65 ("3 of 4 gaps agree", 5.0), LL43, LL57, LK64. The lead-lag pair rejected "the odd one of three" as LL43 and LK65 in other words. The difference: those count agreeing *rulers* for a
  fade; here the gap is conditional, so the same score fades the loud and follows the quiet. **B's check: only half convincing.** Nine cases in ten are loud, and there it is a fade against correlated peers. LL43 has the
  comparison already: against the most correlated names 3.8 (t 3.5), against the sector fund 2.9, so the better ruler added 0.9, not 2 [m]. It must earn its place through the threshold (2 conditional deviations) and variant (c).

## BG-02 · The odd print

- **Story:** an opening auction sets one price without seeing the others. Market-on-open orders don't look at the price. In calm giants the error is corrected within five minutes (BG-08). More than half of these
  stocks don't trade at all before the bell: nobody has an opinion, so the print can be wrong. Where the morning was busy the print is right and we must not stand there.
- **Rule:** at 09:25, silent giants with under 0.05% of a normal day traded since 04:00. Fair open = previous close (`pc`) x (1 + beta x SPY's move to 09:25 + the jury's part from partners that have traded; zero if none has). Limit-on-open orders
  to buy at fair less k and to sell at fair plus k; k = one standard deviation of the stock's own (print less fair) over 60 sessions, about 27 bp [c]. Filled: rest from 09:40, cross at 10:15.
- **Control:** the same orders in giants with a busy morning (over 0.5% of a day). They must lose, as NE44's did (-14.7, t -4.0 [m]). **Dead if** they earn as well, or if the main earns under 4.
- **Variants:** (a) main; (b) 1.5 deviations; (c) k smaller on the side of BG-08's habit and larger on the other, by the habit's size.
- **Arithmetic:** 5-7 [g] at 2.5 (auction 1.2, exit about 1.3). TS27 with a quiet pre-market made 10.7 two units away over all names, at 6.5 of cost [m]. 10-15 fills a morning [g from the distribution of errors]: 2,500-3,500 a year. SPY moves over
  15 bp between 09:25 and its open on 0.4-2.8% of mornings [c], so stale orders are rare; report those days apart.
- **Data:** have. **Nearest:** FL28, TS27 (all names, units of the gap, out at 10:30 or the close). New: silence demanded, giants only, the exit after the correction is over.

## BG-03 · The neighbour's evening at the giant's price

- **Story:** peers of last night's reporters open too close to yesterday's price. That is known and true; it died of late spreads and one fund hedge per trade. In giants both are small.
- **Rule:** LL25's signal (`f67_earnings_peers.carry`, `when="post"`: peers of evening reporters, side of the reporter's after-hours reaction) and LK62's overnight events (`f210_*`), thresholds as coded there, together, once a name; peers in ranks 1-200, silent. Market-on-open. Rest from 09:45, cross at 10:30. Net in SPY.
- **Control:** giants of the same sector without a link, same mornings. **Dead if** under 4.5 gross in ranks 1-200, or not 3 above the control.
- **Variants:** (a) main; (b) reporter larger than the peer (LL25: 23.3 against 14.8 to the close [m]); (c) out at 15:55.
- **Arithmetic:** 5-7 [g] at 2.4-3.1. LL25 to 10:30: 12.5 at 8.9 over all ranks; LK62 in ranks 1-500 to the close: 8.7 at 4.9 (t 4.0) [m]. 500-1,000 a year [g].
- **Data:** have. **Nearest:** LL25, LK62 (its control). Not a new effect: a true one with a new bill. Don't add it to L-08 or NE60, which trade the same mornings.

## BG-04 · Fifteen free minutes

- **Story:** clients whose benchmark is the close trade the part that doesn't go into the auction in the last quarter of an hour, every day in the same direction for weeks. Before 15:45 nothing happens, so a resting order gives nothing away. That is
  rare: usually patience costs a momentum trade its gain.
- **Rule:** calm giants, mean return of 15:30-16:00 over the last 20 sessions, relative to the sector as FL7 codes it (`f157`, `h=12, w=20`). The 10 highest bought, the 10 lowest sold, equal dollars; double size where PF13's auction signal agrees. No trade if today's volume to 15:30 is over 1.5 times normal
  (1.0, t 1.3 [m]). Rest from 15:30, cross at 15:44. Exit at 15:59 at the market.
- **Control:** (1) the old order: cross at 15:30, exit in the auction; (2) filled against crossed names. Forecast: in ranks 1-200 the filled ones do no worse, in 500-1000 they do. **Dead if** filled names earn less than half of the crossed ones.
- **Clock test, written down now:** NYSE's cut-off for closing orders moved from 15:45 to 15:50 at the end of March 2019. If this is the part that no longer fits into the auction, the first drift must move five minutes later in NYSE names from April 2019. If it stays, the story is wrong even if the trade pays.
- **Variants:** (a) main; (b) only where habit and auctions agree; (c) exit in the auction.
- **Arithmetic:** 2.2-2.4 (t 8-10 under 1.5% volatility), 2.6-3.0 where both agree [m]; of 3.0 only 0.1 falls before 15:45 [m]. Ticket 1.6-2.0. **Net 0.4-0.8**: thin. *Checked by B:* the measured 2.2-2.4 belong to
  FL7's extreme tenths, which hold about 16 giants a day under 2% volatility; there are only 82-140 calm giants [c]. Twenty a side would be a third of them and earn less, so ten a side: 5,000 a year. Leaving at 15:59 gives up the last
  minute, whose share isn't known; report 15:57 and 15:59. Its true value is BG-09.
- **Data:** have; the fills deserve quotes: NBBO of ranks 1-200, 15:30-15:50, one session a month (to build from the quote files). **Nearest:** FL7, PF13. New: the minute, the kind of stock, the order.

## BG-05 · Giants against each other on index days

- **Story:** when the index has moved, books are full and nobody wants another single name. The share of a move that comes back doubles, while the spread doesn't move.
- **Rule:** 13:00, SPY since 10:00 beyond 1.5 units, either way (PF6's state as coded; the counts below use 09:35). PF23's score within the silent giants, neutralised to beta. 10 against 10, equal dollars. Rest 10 minutes, then cross. Out in the next opening auction.
- **Control:** the same on days with SPY under 0.5 units; and the score's gain divided by the day's dispersion. **Dead if** index days earn less than 1.5 times calm days, or under 6 in all.
- **Variants:** (a) main; (b) out at 15:55; (c) at 11:30 and 14:00 as well.
- **Arithmetic:** PF6's control over all cheap names: 7.6 to the close, without a hedge 6.5, to the next open 11.7 (t 6.2) [m]. In giants 7-9 to the next open [g] at 2.6. 23-40 days a year, up and down about equally [c], so 460-800 trades and few independent days: judge by days, not by trades.
- **Data:** have. **Nearest:** PF6, PF23, FA-08 (only the crowded side, all cheap names), FH-12 (at 10:30); RG-06 (twins in a moved market) and RG-02 are neighbours, share the days. As a setting, the same state doubles the size of BG-01.

## BG-06 · The bid below the jury

- **Story:** BG-01 as a resting order. The order is only reached if the stock leaves everything it belongs to; who reaches it pays for haste.
- **Rule:** 10:00-15:15, silent giants with a jury. Fair price = own average price of the last 30 minutes x (1 + beta x SPY's move + fair residual move since). Buy and sell limits at 3 conditional deviations, renewed every 5 minutes; all off for 30 minutes after a SPY bar over 3 units. Exit by
  limit at fair, else 15:55. **Run only if BG-01 beats its control.**
- **Control:** LL77 with its sector fund, distance set so that it fills *equally often*. Deeper always paid more (2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5 [m]); only the surplus at equal fills belongs to the jury. **Dead if** that surplus is under 1.5.
- **Variants:** (a) main; (b) outermost of the bands of jury, sector fund and SPY; (c) exit only at 15:55.
- **Arithmetic:** LL77 in ranks 1-200 7.1 at 2.2 (t 6.4, 15,000 fills a year [m]); expected 8-9 [g] at 2.2, 3,000-5,000 a year [g].
- **Data:** have. **Nearest:** LL77, LD-01 (well-explained names, five neighbours, all ranks), RG-05, PX-15 (the standard order). If LD-01 runs first, this is its cut on ranks 1-200.

## BG-07 · Volatility is free here

- **Story:** in giants the ticket is set by the tick and competition, not by risk. The same returned share of a dent pays 1.8 times as much in the wildest fifth.
- **Rule:** LL77 (2.5 units, its cancels) and PF23 at 13:00, giants only, in fifths of `sigma` over (midday half-spread + 1.2). Main: top fifth. Exit 15:55.
- **Control, fixed:** the calmest fifth. **Dead if** gain over *own volatility* falls from calm to wild by more than a half (then wild giants move on information), or if the top fifth nets no more than the average giant.
- **Variants:** (a) LL77; (b) PF23; (c) without the third with the highest retail share.
- **Arithmetic:** LL77 9-11 [g] at 2.5; PF23 6-7 [g] at 3. Volatility 245-290 against 140-163 bp a day [c]. News is not the obstacle: 0.9-1.1 stories to 13:00 in the wild fifth, 0.6-0.8 in the calm one [c]. 3,000 a year.
- **Data:** have. Any quant's idea, listed because every other dent idea inherits its answer. **Nearest:** PF58, PF23 ("cheap list"), FA-02.

## BG-08 · Wrong on the same side every morning

- **Story:** the same people send market-on-open orders for weeks: households, savings plans, a fund abroad that starts with its own morning. The print of a calm giant is a few bp too high or too low, and continuous trading repairs it by 09:35. Five bp on one auction a
  day is too little for a professional with a gap open.
- **Rule:** giants with volatility under 2%. Mean of (print to 09:35 less beta x SPY) over 20 sessions over its standard error, and the same sign in at least 14 of the 20. 8 highest bought, 8 lowest sold, market-on-open. Rest from 09:40, cross at 10:15.
- **Control:** the same with the mean of 09:35-10:00: must be worth nothing. **Dead if** it predicts as well, or if 2017 alone doesn't pay its ticket.
- **Variants:** (a) main; (b) limit-on-open at BG-02's fair price; (c) 40 sessions.
- **Arithmetic:** FL7's first slot in these stocks made 5.0 / 4.4 / 5.0 (t 4.8 / 6.6 / 5.8), all twelve cells of side and year positive, after 09:35 only 0.4 [m]. **But 2017: 1.8 and 1.5.** Honest forecast 1.5-3 at about 2.5: a coin toss as a trade. 99.7% of the stored
  openings are true auction prints [c]. 4,000 a year (the measured trades were 17 a day; more names mean weaker habits).
- **Free form:** any rule of ours that must buy or sell a calm giant in the morning chooses between the auction and 09:40-10:15 by this sign.
- **Data:** have. **Nearest:** FL7 (first half hour), CO-13 (last and first habit together), P5-05 (who visits an opening: the natural test of the story).

## BG-09 · Leave before the client, or with him

- **Story:** every dent we buy has to be sold. The closing habit owns the last 15 minutes. Against us: be out by 15:45. With us: stay to 15:59. No ticket, because the exit is paid anyway.
- **Rule:** all positions of BG-01, 05(b), 06, 07 and 10 open at 15:30, in *all* giants: dents sit mostly in wild names, and the habit is as large there (2.4-3.3 [m]). |t-value of the habit| over 1.5 and against the position: rest from 15:30, cross at 15:44. With it: 15:59. Else 15:55.
- **Control:** paired: the *same* position out at 15:45 against out at 15:59, by the sign of the habit. **Dead if** the difference between the signs is under 2 bp.
- **Variants:** (a) main; (b) the same for the reversal books of the other areas in ranks 1-500.
- **Arithmetic:** 2-3 [m, from BG-04] at zero. The noise of a pair is that of a quarter of an hour, about 15 bp (more in wild names). Perhaps a quarter of 1,500 dents a year has a habit that strong: 400 pairs, an error near 1 bp after one year, 0.5 after four.
- **Data:** have. **Nearest:** CF37, LK67 (time trades by small edges; neither says which minutes).

## BG-10 · The second rung

- **Story:** a violent five-minute bar makes a new ten-session extreme. Stops and breakout buyers fire. Fading it at the market earned 7.0 in ranks 1-300 at 6.5 (t 6.3, six years of six) [m]. LL77 sells inside the bar; what is missing is an order for those who still chase afterwards.
- **Rule:** PF33's bar (over 3 units, 3 times its volume, new ten-session extreme, silent), giants, 10:00-14:30. Rest one bar's height *beyond* the extreme for 45 minutes. Filled: exit 15:55, or by limit at the bar's middle.
- **Control:** LL77's fills of equal depth without a ten-session extreme; and filled against unfilled bars. **Dead if** the filled ones earn less than half of what a market order at the bar's end earned.
- **Variants:** (a) main; (b) half a bar beyond; (c) wild fifth only.
- **Arithmetic:** 8-10 [g] at 1.7-2.3. PF33 had 1,540 a year in ranks 1-300 [m], perhaps 1,000 in 1-200 [g]; perhaps a quarter reaches the rung: 250-300 a year [g]. Few: it is a rung of BG-06's ladder, not a book.
- **Data:** have. **Nearest:** PF33, LL77, RG-05 (second order one unit deeper), LD-07.

## BG-11 · Friday's dying calls

- **Story:** weekly options exist mainly on the largest names. The public buys short calls in its favourites; dealers are short them and hold stock against them. Calls just above the price lose their delta during Friday, and that stock is sold whatever the news.
- **Rule:** Fridays 12:00, ranks 1-200, top fifth by volatility and top third by retail share of 20 sessions (`retail_ok`). Residual move since Monday's open between -1 and 0 *daily* units (a call with delta left on Friday noon sits at most about one daily unit above the price; the draft said weekly units). Short, against equal dollars of wild giants with a low retail share. Rest 10 minutes, cross, exit 15:55.
- **Control:** the same names and band on Thursday. **Dead if** Friday less Thursday is under 3 bp.
- **Variants:** (a) main; (b) retail buying Monday to Wednesday above its own normal: must be *better*, otherwise the story is wrong even if the trade is right; (c) the same in ranks 300-600, which mostly had no weeklies: must be nothing.
- **Arithmetic:** 4-6 [g] at 3; counted 187-247 a year on some 40 full weeks, five or six names a Friday [c]; standard error about 4 bp after six years [g], so 2012-2017 can hint, not prove. The public's net position is a guess: **one chance in five.** Costs one test.
- **Data:** have; the list of names with weekly options would sharpen it (public list, not held). **Nearest:** FL76, TS63 (levels, not decay), OP10, OP14 (need option data).

## BG-12 · Overwritten giants

- **Story:** funds sell monthly calls on old, calm, high-dividend giants. Dealers are then long gamma, sell rallies and buy dips, most in the last days before expiry. On the Monday after, that brake is gone.
- **Rule:** a split of BG-01 and LL77, no trade of its own: calm giants with a dividend yield over 2%. Wednesday to Friday of monthly expiry week against Monday to Wednesday of the week after.
- **Control:** the same two windows in wild giants without a dividend: no difference, or the reverse. **Dead if** the difference is under 3 bp.
- **Variants:** (a) main; (b) share of option-linked stock prints (`contingent trades`) above the median.
- **Arithmetic:** dents 6-8 [g], 3 more in the window [g], at 2.6. 36 days a year, about 150 trades: too few for a trade, enough for a hint.
- **Data:** have. **Nearest:** FL5, FL76, PF60, OP13. All gamma guesses from calendars failed so far; the sign here comes from *who writes*, and that is also a guess.

## BG-13 · Did we need the speed?

- **Story:** BG-04 was found because a tested rule crossed the spread and then waited 15 minutes for nothing. In giants half a spread is a third of the ticket, so the order type moves more rules over the line than a new signal.
- **Rule:** three mechanisms only (schedules, dents, news), ranks 1-200, store path `p15` over `pc`. First 15 minutes under a tenth of the gain and t under 1: **wait** (rest 15 minutes, cross). Negative: **come later** (enter at +15). Over a tenth: **hurry**.
  Classes fixed on 2012-2014, saving measured on 2015-2017.
- **Control:** filled against crossed names. **Dead if** the filled ones lose more than the half spread saved.
- **Variants:** (a) wait 15; (b) wait 5; (c) come later for dents.
- **Arithmetic:** saves 0.7-1.0 a trade [g] on everything above; no trades of its own.
- **Data:** the trade store. **Nearest:** PF53, FT33, S-12, CO-08(c). Note: three rows, not two hundred cells.

## BG-14 · Whose expiry afternoon is it?

- **Story:** FL46's afternoon (long the quarter's losers, short its winners, S&P 500, 14:00 to the close of the quarterly expiry) made 11.1 (t 5.1) [m]. The equal-weight fund is too small for it (about 1% of a day per name [g]), and real share changes at the same close, 20-100% of a
  day [g], made -2.3 (t -0.7) from 14:00 [m]. The afternoon pair found no extra volume in winners on ordinary third Fridays, so (b) is expected to be weak. So somebody else trades losers against winners that afternoon.
- **Rule:** FL46's lists within ranks 1-200, 20 against 20, 14:00 (rest 10 minutes, cross) to 15:55. (a) Quarterly expiries.
- **Control and variants, one run:** (b) the other eight monthly expiries; (c) the last Friday of the month. Only (a) pays: a four-day calendar trade. (b) too: twelve days. (c) too: plain reversal on Fridays, and the idea is dead.
- **Arithmetic:** 8-11 [g] at 2.6; 160 trades a year in (a), 480 with (b). 24 afternoons in six years: judge by afternoons.
- **Data:** have. **Nearest:** FL46, FL78, FL45. The placebo on other expiries was never run for the afternoon.

---

## Order of testing

BG-01 with its control decides BG-06 and the jury inside BG-02. BG-07 decides which giants every dent idea uses. BG-04 and BG-09 share one signal; BG-02 and BG-08 share one auction; don't add their gains. BG-01, 05, 06, 07, 10 fish in one pond of dents: expect one book of them, not five. B's order: BG-07 first (cheapest, sets the names for all), then BG-01 against its control, BG-02, BG-04 with BG-09, BG-03, BG-05; the rest as time allows; BG-11, 12 and 14 are
single tests with few independent days.
Enter or leave inside the session: all but the order rules by nature (13 of 14). Both: 01, 06, 07, 10, 11, 12, 14, and 05 in its variant (b).

## Rejected

- *The wrong index* (Dow weights, Nasdaq-100): measured push 2-4 bp on a large hour, or none.
- *Passengers* (Berkshire, AT&T, Exxon carried by their funds) and *thinly traded giants on index days*: extra move under 1 bp.
- *The habit's best stretch of the day:* no habit between 10:15 and 15:30.
- *Participation robots behind schedule after a block:* they leave blocks out; and the direction "who was working already" loses (TS67 -1.2).
- *Follow before evening results:* a contract with the jump inside has little gamma before the report.
- *Expiry the morning after results:* 60 trades a year, 90 bp of noise, sign open.
- *The issuer's bid until 15:50:* FL62 earns 3.0 in buyback windows, 4.4 in the blackout.
- *The report is out, the fund hedge comes off:* about 100 a year; EV67 made 2.8 there.
- *Selling what can be sold* (giants fall when credit can't be sold): too few days.
- *Stuck on the tick* (Bank of America at $8): a queue in which we stand last.
- *Twins that answer a story late:* fewer than 150 real cases a year; lives inside BG-01 as the quiet half.
- *The good small neighbour presses the giant:* contagion has the opposite sign and is measured (LL23).
- *Sell at the close, buy at the open by two habits:* CO-13 has it.
- *Heavy opening auctions in giants:* 7.2, t 0.8 in ranks 1-200 (15.5 in 201-500).
