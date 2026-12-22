# Conversation: p2_moves

## Turn 1 · A

### Three facts that bother me

1. **News is not the border.** A fall of 8% inside the session comes back with news (31.7, t 4.5) and without it (44.6). News halts: following the reopening loses 112-201 bp (TS61), fading earns ~100. Overnight, the same kind of news goes on for 71. So one story continues or reverses depending on *how the price got there*. The table calls it "session or night"; I doubt that this is the cause.
2. **The up side is not dull, it cancels.** Up 8%, bought: 0.8 for the decade, but +21.7 in 2012-17 and -17.9 in 2018-21. Something positive and something negative, with changing weights. The down side stayed at 70 and 71.
3. **Our most interesting hours are censored.** NE68 sold at 09:35 has 225 trades against 5,701 in the auction: Rule 201 removed the rest. CF11b "from 10:00 to the close, 4.6" has 3,129 of 5,105 trades: the shallow ones. NE68 itself earns 32 by 10:00 and 71 by the close, so 39 *after* 10:00 on the full set. Nobody has seen what the restricted names do after the open, and any statement such as "it's over by 10:00" is about the wrong stocks.

### What I think causes them: four actors

- **The slow holder.** An institution can't sell 1% of a company in the opening auction (5-10% of the day's volume). It needs a meeting, then a schedule. His unsold rest is the drift. Only falls have him: you can only be forced to sell what you own. Nobody is forced to buy a riser.
- **The attentive household.** Buys whatever is on the list, up *or* down (a gap of 8% either way is on it), at the open. Call its overpricing `a`, and the institutions' unfinished business `u`. Down: -(u + a) = -71. Up: u - a = 0.8. So u = a = 35. By halves: u 46, a 24, then u 27, a 45. Reading got faster, households got louder. That is arithmetic, not proof, but it makes a hard prediction: split risers by household interest and you get +35 and -35, not two zeros.
- **The stop and the margin desk.** Only exist on a *path*. A gap contains no cascade: all stops fire in one print.
- **The risk model.** Reacts to the size of a move, not to its sign.

### Ideas

**A1 · Two crowds in every gap.** 09:25, news, up 8%. Trailing 20-session retail share of volume (sub-penny, known the evening before): bottom third bought in the auction, top third sold; falls: top third should fall most. *Why nobody:* everybody saw "mirror 0.8" and closed the file. *Kills it:* low-retail risers under +15.

**A2 · Who is left to sell.** Falls on news, ranked by days-to-sell: shares held by active 13F managers over 21-day volume. Same story, but the fuel is measured. Also gives the exit: a two-day hold only for the top group. *Kills it:* no slope after controlling for size rank.

**A3 · No shorts, no bid.** On a bad morning the only natural buyer is the short who takes profit. Falls in names with *low* short crowding have none; crowded ones have a bid. Short NE68 only where nobody was short (also the cheap borrow, which solves half of our practical problem). For risers the crowded group should keep going. *Kills it:* crowded fallers fall as much.

**A4 · The second morning.** Reports at 07:00 leave analysts no time; their target cuts and downgrades come out the *next* morning. Reports at 16:05 have them before the first open. So falls after morning reports should have a second leg (day-0 close to day-1 open and close), evening ones none. Timing comes from the release minute, known. *Kills it:* the same second leg after evening reports.

**A5 · The risk model does not know the sign.** After a five-sigma day, up or down, every quant book's risk estimate for that name jumps, and positions are cut at the next rebalancing, long *and* short ones. So the next session's flow has the opposite sign of the crowd's position, whatever the direction of the move: crowded shorts are bought back, names those funds own are sold. Open to close of day 1, sign = short crowding (short volume and interest) minus hedge-fund ownership. *Kills it:* the same sort earns as much without the move the day before.

**A6 · A real cascade, not a touch.** First-touch triggers select local extremes: of course they bounce. At a *fixed* clock (12:00, 14:00) take names down 8% since the open that opened flat. If those bounce too, there is a forced seller; if not, PF45 is partly a price of standing in front of a moving price. Then split by shape: one burst of 15 minutes against a slide of three hours.

**A7 · Bounce by day, give back by night, again.** PF45: 44.6 at the close, 26.0 at the next open. The night takes 18.6, and TS96 earns 16.6 the next morning after 10:00. Day traders who bought the fall go home flat; margin calls are met in the morning. Three legs: long from the touch, short from close to open (names that did not reach -10%), long again at 10:00. The night leg costs two auctions, 5 bp. *Kills it:* names down 8% at the open and flat since show the same night.

**A8 · The first crack.** Same -8%, two pasts: a stock at its high (holders with a gain, quality and low-volatility mandates, first disappointment) or one already 40% down (holders with a loss don't sell, shorts have won). Two theories predict opposite signs: Frazzini's disposition says losers drift further, mandates say winners do. We have never sorted falls by what the stock did before.

**A9 · Buy before the Form 4.** Insiders may trade two sessions after results. Companies whose officers bought after an earlier fall will buy this one. Long from the open of day 2, before their filings on days 3-5 (which earn 32 to the close, 72 in three sessions). *Kills it:* fallers whose insiders never bought do as well.

**A10 · Nobody wants to show it.** A holding that crashes in the last two weeks of a quarter must be gone by the date of the 13F and the fund report. Falls there should drift until quarter end and stop on day one; the same falls in weeks 1-6 shouldn't.

## Turn 2 · B

**B's opening: from the anomalies.** Counts below are mine (2012-2017, no returns); everything else is from the tables.

### Three facts that should not look as they do

**1. "The up side is different" may be bad arithmetic.** Write every gap trade as drift D (news not yet in the price; the sign of the gap) plus a premium P (big movers open too high, whichever way they moved). Then short = D + P, long = D - P. From the tables:

| Trade, open to close | Short the fall | Buy the rise | D | P |
|---|---|---|---|---|
| NE68, 8% with news | 70.9 | 0.8 | 36 | 35 |
| CF11b, 3% with a story | 57.5 | -12.1 | 23 | 35 |
| FT1, over twice expected | 40.1 | 11.9 | 26 | 14 |
| PF9 followed, middle retail share | 13.9 | -10.9 | 1.5 | 12 |
| EV21, gap without fresh event (as follow) | 0.4 | -20.1 | -10 | 10 |

So there is no puzzle of the missing up side: good news drifts as much as bad news, but the buyer pays P at the bell. By halves NE68 is 70/71 and its mirror +21.7/-17.9: D went 46 -> 27, P went 24 -> 45. **The "stable" 71 is two opposite trends.** We think we hold an underreaction trade; it is turning into a trade against people who pay up at the open. PF44 shows where P lives: long legs earn 1.1 by 12:00 and 12.2 by the close; short legs 21.1 and 28.3. The rise is paid in the afternoon.

**2. The tape says the fallers are being bought all day.** News fallers of 12%+: non-retail tick-rule flow is net *buying* in 12 or 13 of 13 half hours (about +4% of volume, 2013 and 2016) while the price sinks. Sorted by the day's low against yesterday's close (name-days, not restricted before), mean net non-retail flow in % of volume, and net retail in % of retail:

| Low of day d | n | d other | d+1 other | d+1 retail | d+2 other |
|---|---|---|---|---|---|
| -8 to -9% | 7,003 | -3.4 | -0.6 | -0.8 | -0.7 |
| -9 to -10% | 4,670 | -2.9 | -0.7 | -0.7 | -0.3 |
| -10 to -11% | 3,912 | +0.5 | **+4.4** | **-8.8** | -1.4 |
| -11 to -12% | 2,003 | +1.0 | +4.1 | -9.4 | -1.7 |

A cliff at exactly 10%. It is Rule 201: a short may not hit the bid, so shorts post offers, buyers lift them, the tick rule calls it a buy. Wholesalers can't sell short inside a one-cent spread, so retail *buys* lose their sub-penny mark and retail looks like a 9% net seller. Two consequences: every flow and retail feature we have is wrong for the day of the trigger and the next (PF39's mirror "retail selling into a fall", CF25, FL34...). And we have a meter for how much of the volume is short sellers: about 5% of volume that wants out at the bid and may not.

**3. The session faller gives 40% back overnight.** PF45: 44.6 to the close, 26.0 to the next open. TS60 with news: 26.4 to the close, 14.4 to the next close. Falls in the session *with* news bounce too (31.7, t 4.5). So the border is not "news or no news", and the bounce is not a return to value: somebody holds the price up into the close and is gone at night.

Also: after 09:35 the NE68 short is illegal in 96% of cases (225 of 5,701 trades left; my count for 2013/2016: 47 of 1,037 never touched -10% in five minutes). All timing evidence after the bell comes from auction entries with other exits.

### Ideas

**B1. Buy good news at noon.** Gap up 8% (or twice expected) on news, still up at 12:00: buy to the close. Story: the attention premium has bled out by then, D is left. Nobody has it because the up side was filed as "zero". Killer: noon to close equals that of gap-ups without news.

**B2. The shorts are let back in.** Restriction ends at the close of d+1. From the open of d+2 whoever wanted out at the bid may again (the -1.4 against -0.3 above). Short the open of d+2 to the close, names with a low between -10% and -12% on d; control: lows of -8% to -10%, same news, same volume. A regression discontinuity, so no story can hide. Killer: no jump at 10%.

**B3. The committee meets tomorrow.** News that comes at 09:30 is sold by funds all day. News that comes at 13:00 finds the portfolio manager without a meeting: the first hour is stops and dealers, it bounces, and the fund sells next morning. So: fell 8% in the session *on its own news* after 11:00, bounced into the close: short the next open to the close. NE68, one day late, with the bounce as the entry price. Killer: no-news fallers do the same.

**B4. The float must change hands.** The seller's clock is volume, not days. Estimate what must be sold (active 13F holders' shares, minus index funds) and count the shares traded since the gap. Short each day open to close until cumulative volume passes a set fraction of that; then buy. Killer: days since the event predicts as well as the volume clock.

**B5. Holders already at a loss.** Turnover-weighted cost of the present holders (from daily volume, a year back). Bad news for a stock below its holders' cost: they won't sell, so news leaks for days (Frazzini). Bad news from above cost: sold at once. Mirror: good news with large gains, winners are sold into it, so the drift comes later: this is the *up* side that should work. Killer: same as sorting on 6-month return.

**B6. The bounce belongs to day traders.** PF45 exits at the close; then the same names lose 18 bp overnight. Who bought? If the last hour's lift is short covering and flattening, the overnight loss rises with the share of the bounce made after 15:00. Rule: leave PF45 at the close and turn short to the next open where never below -10%.

**B7. Share of the fall made at the bell.** At the moment -8% trades, f = gap / total fall. f under 0.3 buys (PF45), f over 0.9 shorts (NE68). Nobody has looked in between, nor asked whether f or the *clock* matters: a stock that opened -1% and hit -8% at 09:40 has f = 0.1 but may be a slow auction.

**B8. Buy the day the net-buying illusion ends.** Among -10% names, offers from shorts are visible as fake buying. When it fades while volume is still 3x, the shorts have finished. Long, so legal to enter any time.

## Turn 3 · A

We found the same arithmetic alone: I wrote u and a, you wrote D and P, both 35 and 36, both with the same halves. So that is probably what any careful reader finds; the question is what P *is*. I called it households. You left it open. Three candidates, with different money in them:

- **P is attention:** risers and fallers on the list are bought at the bell. Then P scales with retail share.
- **P is a property of the stock, not of the gap:** volatile, lottery-like names earn by night and lose by day *every* day (LL72, FL26's 10.4). Your EV21 row, no fresh event, still has P = 10. Then a third of P is there without any gap and our "news trade" is a volatility short with a story.
- **P is the opening auction:** everybody who must buy does so at one print. Then P is gone in minutes. But NE68 loses nothing in the first five minutes, so I think this one is dead already.

**Attack on B2.** It is FL67, leg 2, almost word for word (restriction lifts at the close of d+1, short after it, control 8-10%): proposed in round 3, never run. So not new, but it has your flow cliff now, and nobody had that. Your own table says how to make it better: the *dose*. A name with +9% fake buying on d+1 has a queue of shorts; a name with +0% has none. Rank d+2 by the d+1 meter among the triggered. A regression discontinuity gives you one number; the dose gives a trade. But notice the danger: shorts posting offers on d+1 *do* get filled (that's why it looks like buying). If they are filled, nobody is left at the gate on d+2. Your meter measures satisfied demand, not blocked demand. Blocked demand would be meter high *and* price up on d+1. I'd bet the d+2 fall is in names that rose on d+1 with a high meter, and is nothing elsewhere.

**Attack on B4.** A2 has the same fuel, so I attack both: 13F shares are 45-135 days old, and event-day turnover of a faller is 5-10% of the company, mostly intermediaries passing it round. "Shares traded since the gap" is not "shares that left the funds". The volume clock will look like a days clock because both are smooth. I'd keep only the ordinal version.

**New: two books instead of one short.** If short = D + P and long = D - P, then the pair is what matters:
- **D-book:** short the fallers, long the risers of the same morning, equal dollars. P cancels, and so does the volatility factor, and the hedge is far better than a sector ETF. Gross per dollar 36, more even over time than NE68, whose apparent stability is luck between two trends.
- **P-book:** short risers *and* fallers, long the same names' quiet peers. It earns P whatever the news says, needs no reading of direction, and by the halves it's the one that is growing (24 to 45).
Capacity doubles since the 7,050 risers were thrown away. Neither book can be seen in a table that lists "news, 8% down" and "mirror" as separate lines.

**B1, sharper.** You say P is paid by noon, from PF44. Then buying at 12:00 earns D's last part only, at an intraday cost of ~8-13. I'd rather buy risers in the auction where P is small in the first place.

**Probe 1, now.** Six lines, 2012-2017, news and a gap seen at 09:25 of 8%, open to close:
1-2. risers bought, bottom and top third of members by trailing 20-session retail share; 3-4. fallers sold, same two thirds; 5. risers still up 8% at 12:00, bought to the close (your B1); 6. the "property of the stock" control: the same risers and fallers ten sessions later, sold in the auction whatever happens.

What changes my mind: if low-retail risers do not beat high-retail risers by 25 bp or more, attention is not P and A1 is dead. If line 6 earns over 15, P belongs to the stock and both of us have been telling stories about gaps. If line 5 is under 10, B1 is dead.

## Turn 4 · B

**B2 is FL67: conceded**, and so is the dose. But "the shorts were all filled on d+1" is not what the counts say. On d+2 the restricted names still have 1 point of volume more net selling than the 8-10% names (-1.4/-1.7 against -0.3/-0.7), and a smaller gap is there on d+3. Something is left at the gate. Your version (meter high *and* price up on d+1) is a real sharpening and I take it.

**Attack on the two books: they are the same trade twice, at half the return.** Risers earned 0.8. Buying them adds 0.8, selling them adds -0.8. D-book per dollar: (70.9+0.8)/2 = 36. P-book: (70.9-0.8)/2 = 35. Both numbers are the NE68 short diluted by a position that makes nothing. "Capacity doubles" is dollars, not profit. The only gain is a hedge, and a riser is a noisy hedge for a faller (biotech read-out against a retailer). The books exist only if something splits the risers, which is what probe 1 asks. So no split, no books.

And the arithmetic we both like has a hole. Two equations, two unknowns *because we assumed that good and bad news drift equally*. You also wrote "only falls have him; nobody is forced to buy a riser". Both can't be true. If the slow holder exists only in falls, then u(down) = 71, u(up) = 0, P = 0 fits the table as well. What pins P without the symmetry is the rows where D should be nil: gaps without fresh events and middle-retail evenings, P = 10-12. My guess is therefore P about 15 for large gaps, u(down) about 55, u(up) about 15, and the riser is a much smaller prize than 35. If your line 1 gives +35 I'm wrong; +10 to +15 is my number.

Your control 6 (ten sessions later): volume is still 1.4 times normal on d+5 in my counts, so the crowd hasn't left. Fine as an upper bound for "property of the stock"; ten sessions *before* would be the clean one.

**New 1. On restricted days the tape names the seller.** I called the cliff a data fault. Turn it round. While Rule 201 binds, a marketable short is illegal, so *every trade at the bid is somebody who owns the stock*. (Exempt orders are few.) On all other days shorts and holders are mixed at the bid and no public data separates them. So on d+1, restricted from the first minute to the last, we can read:
- at-bid non-retail volume / total = **holders leaving**;
- the lifted offers above the usual level = **shorts and dealers entering**.
This is the first direct measurement of "who sells all day after a bad open", and it exists only for these names: about 800-1,000 a year by my table. Uses:
  a. Holders still leaving at the end of d+1 (their share in the last two hours at or above the morning's): not finished. Short the auction of d+2, when the restriction has ended and both groups may hit the bid. This replaces my volume clock and your 13F proxy, both of which guess at what this reads.
  b. Holders gone (share fell by half or more while volume is still over 2x) but shorts still supplying: buy the close of d+1. Late shorts are the only sellers left, and they're the ones who must come back.
  Refuted if the same split in names with lows of -8 to -10% (where the bid is mixed) sorts d+2 just as well.

**New 2. Offer, don't hit.** After the bell the NE68 short is legal only as a resting order, and 5% of the auction is $6,000-90,000. But the tape shows buyers lifting offers all day while the price sinks: we'd be standing exactly where the winning side stands. So: news, down 8% at 09:25; post an offer at the opening price at 09:31, live to 12:00, cover in the closing auction. Capacity: 10% of a morning's volume instead of 5% of one print, perhaps ten times as much. The known objection: EV60/EV160, resting limits after events, lose 10-36 bp. There the limit stood *against* the drift; here the fill is a pullback inside a drift. Whether the pullback names are those that recover is an empirical question, and it decides if this family is a $50,000 or a $1m trade. If filled orders earn under 25, dead.

I'd put New 2 in probe 2 with three offers (opening price, +1%, +2%).

## Turn 5 · A

Probe 1 is in, and it kills my idea and corrects yours. News, 8% at 09:25, open to close, 2012-2017:

| Line | n | gross | t | without 6 best days |
|---|---|---|---|---|
| risers bought, low-retail third | 681 | 1.1 | 0.1 | -13.0 |
| risers bought, high-retail third | 1,710 | 21.1 | 1.2 | 5.0 |
| fallers sold, low-retail third | 659 | 14.8 | 0.6 | -8.4 |
| **fallers sold, high-retail third** | 1,416 | **108.5** | **4.5** | **90.6** |
| risers still up 8% at 12:00, to the close | 2,493 | 10.1 | 1.6 | 3.2 (cost 14.1) |
| the same names ten sessions later, sold | 6,124 | -2.4 | -0.6 | -5.4 |

- **A1 is dead with the wrong sign.** I needed low-retail risers 25 bp above high-retail ones; they are 20 below. Your +10 to +15 for risers is not confirmed either.
- **B1 is dead** by its own cost.
- **P does not belong to the stock:** -2.4 on ordinary days. Your doubt about day 10 doesn't matter, the upper bound is below zero.
- Your hole in the arithmetic: conceded. No books.
- What is left is a slope I did not predict: NE68 is **15 bp in names institutions trade and 108 in names households trade**, every one of six years positive. In both directions the drift is bigger there. Retail share marks *slowness*, or marks something cheap like volatility or price.

**So who sells all day?** My slow institution predicted the opposite: low-retail names are where it lives. New story, and it's the reverse of A2: *an institution can only finish its selling where somebody buys all day.* In household names the buyers of the dip are many, small and spread over the morning; they hold the opening price up, and the institution walks down through them. In institutional names nobody bids, the auction takes the whole fall at once, and there's no drift. The loser is the dip buyer. That predicts your anomaly 2 (fallers are bought all day), *before* Rule 201 enters.

**Attack on New 1.** "Every trade at the bid is an owner" needs quotes. Our signs are the tick rule: in a falling stock a trade at the *offer* after the quote has dropped is a downtick and is called a sell. The bias is largest exactly in your names. Second, around 40-50% of off-exchange volume is short on any day, mostly market makers, so 5 points of cliff is a small part of the shorts. But we own the direct measurement: the daily short volume files. On d+1, short share of off-exchange volume against its own 20-day norm, known that evening. If your reading is right, it should *fall* at the 10% line by a visible amount. That count is free and has no returns in it. If it doesn't move, the cliff is a signing artefact and New 1 goes. Will you do it?

**Probe 2** (I run it now, with your three offers):
1-3. news, down 8% at 09:25: sell limit at the opening price, +1%, +2%, live 09:31-12:00, out at the close. Your line: under 25 is dead. I add: the fill rate has to be over 40%, or it isn't ten times the capacity.
4. fallers, retail share in the top *half*, daily volatility in the *bottom* half; 5. retail in the bottom half, volatility in the top half. If 5 beats 4, retail share was only a name for volatility and my new story falls.
6. fallers of the top retail third, ranks 1-500: is there size in it?

**New: the household's wallet.** If households are the losers in these names, the loss lands in one kind of account, the account that also holds the other household names. Each morning: sum over all news fallers of (gap x the stock's trailing retail dollar volume). When that sum is in the top 5% of the past year, sell the ten names most traded by households *without any news of their own*, long the low-retail third, open to close. CF16 failed with "after SPY falls, sell retail names", but SPY's fall hits everybody. This is a wealth shock aimed at one group, visible at 09:25. Margin accounts make it stronger on the second morning. Control: the same dollar loss in institutional names. Kills it: no difference between the two shocks.

Does anybody have this? Contagion through common *funds* is a literature. Contagion through the household account is not, as far as I know, because nobody reports household holdings. We have their footprint in sub-penny prints.

## Turn 6 · B

**The count you asked for.** Short share of off-exchange volume minus the name's own 20-session norm, points (exempt share in brackets):

| Low of day d | n | d | d+1 | d+2 |
|---|---|---|---|---|
| -8 to -9% | 6,219 | +0.5 (0.3) | -0.7 (0.4) | -0.6 |
| -9 to -10% | 4,192 | +0.4 (0.3) | -0.9 (0.4) | -0.6 |
| -10 to -11% | 3,504 | -1.8 (1.7) | **-4.9 (2.7)** | -0.6 |
| -11 to -12% | 1,804 | -3.3 (2.0) | -5.2 (2.8) | -0.3 |

It moves at the line, by 4 points in about 45. So the cliff is people, not signing. But you're right about size: Rule 201 removes a tenth of the shorts, the rest are dealers.

It also turns our dose round. Among triggered names, by the d+1 tick meter and d+1 direction:

| d+1 | n | d+1 short share | d+2 net flow | d+2 short share |
|---|---|---|---|---|
| meter high, price up | 2,815 | -3.4 | -0.7 | **+2.4** |
| meter low, price down | 2,939 | -7.8 | **-2.6** | -3.5 |

Two different populations. The first is your shorts, who do return on d+2. The second is selling heavily *with fewer shorts than ever*: those are owners. FINRA's file, out in the evening, names the seller. That is New 1 without quotes and without tick signs: **M, "the evening file"**: after a news fall, net selling on d+1 with a low short share = holders not finished, short the d+2 auction (legal again); high short share = the sellers must come back.

**Your probe 1 says more than you took from it.** Do the sum by group: high retail D = (108.5+21.1)/2 = 65, P = (108.5-21.1)/2 = 44. Low retail D = 8, P = 7. So attention *is* P, six times larger where households trade; your test line (low risers minus high risers) mixed it with D, which rises too. Both parts live in household names and nearly nothing is left elsewhere. That's a stronger result than A1.

**But your new story fails its own count.** "Households buy the dip and the institution walks down through them": net retail flow in the first 30 minutes of news fallers is -1.4% in the high third, -2.6% in the low third. They're not buying on balance (marks are damaged by Rule 201, so call it unproven, not false). What does differ: the gap is 4.5 daily deviations there against 6.4, price 19.5 against 32, results 60% against 73%. The gap *size* is not the answer (12.6 against 11.4%). My reading: **nobody with an opinion was in the 09:30 print.** An auction with 1% of the day's volume in a household name is households plus dealers; the people who read the release arrive later and move the price in the direction of the news. Your story says the drift needs dip buyers; mine says it needs the absence of informed volume at the bell. They separate: under mine a *big* auction with *big institutional prints* kills the drift inside the high-retail third; under yours it feeds it.

**Probe 2 is in the log and New 2 lives:** offers at the opening price, 1,919 filled of about 3,040 (63%), 48.0, t 3.0, five of six years over 35; +1% 45.4; +2% 33.6. Over my 25 and your 40%. The unfilled third would have earned about 107, so adverse selection costs 22 bp, not the trade. Two warnings: cost 13.4 shows that many orders had been passed by 09:31 and were filled as marketable, which is *illegal* in a restricted name; those should be re-posted at the offer. And line 4 (95.0) against 5 (45.1): retail beats volatility, 255 trades.

**Attack on the household's wallet.** Households are net buyers after losses in every study of them; they sell winners. A loss without margin forces nothing, and one stock's 12% is a rounding error in all accounts together. Top 5% of mornings times ten names is 120 trades a year, mostly in earnings season, when "no news of their own" names are few and odd. I give it 10%. A version with force in it: use names where the *same fall* occurred two sessions earlier and margin interest is likely (high retail, up over 50% in 60 sessions before the fall).

**Probe 3, mine, running after this post.** 2012-2017, news on d, d+1 did not trigger again, open to close of d+2 unless stated, all sold:
1. triggered, d+1 down and short share under norm by 5+ ("owners"); 2. triggered, d+1 up and short share at or above norm ("shorts back"); 3. lows of -8 to -10%, d+1 down (control for 1); 4. all triggered; 5. B3: fell 8% in the session on its own news after 11:00, sold at the *next* open to the close; 6. the same without news.
Mind-changers: line 1 under 20 or no better than line 3: the evening file is dead. Line 5 no better than 6: B3 is dead.

## Turn 7 · A

Your probe 3 (sold, open to close of d+2): owners -8.9; **shorts back 42.0, t 3.6, six of six years, 29 without its best days**; all triggered 11.3; session falls with news 12.9, without 9.2. By our own lines the evening file's "owners" half is dead and B3 is dead. The line that lives is the one *I* bet on in turn 3 (meter high, price up on d+1) and that your count argued against until it turned the dose round. Good: we were both half wrong and the product is better than either.

**But line 2 has no control, and it needs one badly.** "Up on d+1, sold on d+2" is a one-day reversal in a shaken stock. Your line 3 controls line 1, not line 2. Two things must fail before I believe the gate: (a) lows of -8 to -10%, d+1 up, short share over norm; (b) triggered, d+1 up, short share *under* norm. If (a) earns 30, this is a dead-cat trade and Rule 201 is decoration.

**Your count refutes my dip buyers, mostly.** Net retail in the first half hour is not positive. I drop "the institution walks down through them". I take your reading: *nobody with an opinion was in the 09:30 print*. But then say what follows, because it's much bigger than fallers:

**The slope is a property of the crowd, not of the event.** If in household names the opening print is made before the informed arrive, then *every* overnight trade we own should be concentrated there: peers (LK48, 24.3 on 49,275 trades), dollar stories (NE49), brokers (NE65), guidance. The tables show it dimly: everything is largest in ranks 1001-2000. We called that size. It may be who trades. This is a multiplier for the day book, not one more trade: same orders, same cost, choose the names. FT15 asked "which stocks digest slowly" and used each stock's past slowness (4.9 bp); it never asked who owns the first print.

**And your separation test has a legal instrument now.** A big auction with informed volume kills the drift (you) or feeds it (my old story). Auction volume is not known at 09:25, but *it is known when we post the offer*. So: read the print, then offer above it. This joins New 2 with the test: the resting offer isn't only the legal way in, it's the way in that knows more than the auction order does.

I also repair the offers: where the stock already trades above the opening price at 09:31, a limit at the open would be a market order, illegal after a trigger. New limit: the higher of the opening price and the last price, plus 0.1%.

**Probe 4**, running now:
1. gate control (a); 2. gate control (b);
3. high-retail fallers, opening auction below its usual share for such mornings (auction dollars over 20-day average daily volume, below the median of news fallers in the previous year), repaired offer; 4. the same, above;
5-6. LK48 (peer score, 20 a day) with candidates from the high-retail third, and from the low third.

My lines: 1 or 2 at 30 or more kills the gate. Your theory needs 3 to beat 4 by 30; if 4 wins, I get my story back without the word "households". The multiplier needs 5 over 6 by 15, *and* it has to survive size later: within ranks 501-2000 the retail thirds must still differ.

**New, and unpleasant: who loses here is not the household.** If retail flow is negative from the first half hour, households sell too. Then the buyer at the open is the *dealer*: he warehouses the auction in a name he can't lay off, marks up the print for the risk he takes on a riser and... should mark it *down* for a faller. That gives P the wrong sign for fallers. So a dealer story predicts fallers bounce, and it's dead on arrival. We don't know who pays P. Somebody buys 12% fallers at the open from institutions at 65+44 bp too much. Candidates left: shorts covering (their profit is made, the auction is where size trades, and before a restriction they must finish). That's testable, and it turns A3 upside down: fallers where shorts were crowded open too high, since covering holds the print up, and once it's done nobody is left. Under that story crowded fallers fall *more* and it shows as a high short share before the event and a low one on day d. You have the files open: among high-retail news fallers, is the opening auction larger where the short crowd was larger? Count only.

## Turn 8 · B

**Your count: the covering story has no support.** High-retail news fallers, by prior short share: auction over daily volume 0.054 / 0.046 / 0.045 (least to most crowded). Low-retail: 0.040 / 0.042 / 0.043. Crowded names don't have bigger opening auctions. (The day-d short share falls more in crowded names, -7.8 against -0.4, but it does so after *rises* as well, -6.0 against +2.0: that's regression to the mean.) So A3 upside down is out, unless the covering happens before 09:30.

**But the same count shows something neither of us asked for.** Median auction price against the last price before 09:25:

| | fallers | risers |
|---|---|---|
| low-retail names, by crowding | -31 / -26 / 0 bp | 0 / -4 / -6 |
| high-retail names | -15 / 0 / 0 | -28 / -25 / -23 |

In institutional names the auction *itself* carries the fall further: the informed sell in the print. In household names a fall gets nothing from the print, and drift follows. That is my "nobody with an opinion in the 09:30 print", seen from a second side. And one correction to "retail doesn't buy the dip": our retail meter reads sub-penny prints in continuous trading. *Auction orders have no sub-penny price.* We are blind to households exactly at 09:30. So the payer of P may still be the household, in the only place we can't see him. I withdraw "fails its own count"; it's undecided.

**Attack on the multiplier.** "Every overnight trade is better in household names" is a sort on a variable tied to price, volatility and rank, and picked after seeing one cell of one probe. Worse, round 4 measured something close to it: PF9 followed evening moves by who *made* them. Moves on non-retail prints continue (9.9; shorts 19.9), moves in the middle third don't (-0.2). So a high share of households in the *pre-market tape* is bad, and a high share of households in the *stock's ordinary life* is good. If you apply your multiplier without separating these, they cancel. The two-by-two is the idea:

|  | pre-market made by retail | made by others |
|---|---|---|
| household stock | noise at the bell: fade or leave | **informed price, uninformed auction: follow, the best cell** |
| institutional stock | rare | priced in the print: nothing left |

Known at 09:25 (pm_rbn, pm_rsn, pm_n are in the flow files). **M, "Strangers in a household stock".** It isn't on the list of 847: PF9 used one axis, you just used the other. Prediction for NE68: over 100 in the best cell, under 40 in the other household cell. For *risers* it matters more: a riser made by retail in a household stock is where P sits, so removing it might finally give the long side: I say +30.

**The gate.** I accept your two controls and add the time problem: the restriction binds until the close of d+1, so the d+2 opening auction is the *first* print in which the queue may hit a bid. If the gate is real, part of the 42 is lost to us in the auction itself: d+1 close to d+2 open should already be negative for line 2 and not for control (a). No trade there (nobody may short at that close), but it's a fingerprint a one-day reversal does not have in that shape.

**New: the seller's timetable.** You asked in your opening who sells all day; I asked if he can be timed. F157: a stock's return in a half hour predicts the same half hour of the next sessions, t = 22, but 2.5 bp because on an ordinary day nobody large is there. After a news gap we *know* somebody large is there and that 5-10% of volume a day takes him several days. So the parent order's clock should be visible, and huge, on d+1 to d+3. Rule: for news fallers and risers (8%), on d+1 trade each of the half hours 10:00-10:30 ... 15:30-16:00 in the direction of the same half hour's residual return on d; better: only the two half hours that carried most of the d drift. Entry marketable, so one direction only for restricted names: use the *buy* side there (half hours in which he paused), shorts by resting offer. Gross needed: 20 per half hour; F157 on event names must be 8 times the average. Control: the same names' half hours shifted by one. Kill: shift does as well, or below 8.
Honest view: 25% chance. But it's the only idea so far that answers the question we were given.

**What I expect from probe 4:** gate control (a) 10-20 (a dead-cat part exists), (b) near zero. Small auction beats large by 30. LK48: high third ahead by 8, not 15, for the reason above.

## Turn 9 · A

Probe 4, and this time one of us has something.

| Line | n | gross | t |
|---|---|---|---|
| triggered, d+1 up, shorts at or over norm (probe 3) | 1,475 | **42.0** | **3.6** |
| control (a): low of -8 to -10%, otherwise the same | 1,202 | 0.2 | 0.0 |
| control (b): triggered, up, shorts *under* norm | 2,991 | 2.0 | 0.3 |
| high-retail fallers, small auction, offered from 09:35 | 438 | 50.6 | 1.3 |
| the same, large auction | 419 | 21.4 | 0.7 |
| LK48 in the high-retail third | 29,197 | 18.2 | 8.6 |
| LK48 in the low-retail third | 29,113 | 19.0 | 11.4 |

- **The gate is real by both of our lines.** All three conditions are needed; take one away and nothing is left. It isn't a dead cat. It trades in two auctions, without a restriction, at 5.4.
- **My multiplier is dead.** 18.2 against 19.0 on 58,000 trades is as clear as it gets. Digestion speed belongs to a stock's *own* news, not to its crowd. So your two-by-two may only be used for own news.
- **Small against large auction:** 29 bp apart, the right sign for you, not evidence. But from 09:35 the whole third earns about 36 where the auction order earned 108. In household names the first minutes *do* matter; the resting offer is a trade for the other names.

**Against your theory of the print.** "Nobody with an opinion in the 09:30 print." An opinion can be observed: a broker's rating change before the bell. If opinions in the print kill the drift, those names should be finished at the open. CF11b says the reverse: with a rating change 107.3 (t 4.1), without 50.3. Repair it or drop it.

**Turn 9: what would a good quant already have?** NE68 and its size sort; PF45; disposition (A8, B5); short interest as a conditioner (A3); restriction lifts (B2 as first written); days-to-sell (A2, B4); quarter-end dressing (A10). All out, or footnotes. The seller's timetable (F157 on event names) too: Heston-Korajczyk-Sadka with a filter, and at 10 bp a round trip it needs eight times the average. What nobody has is the *triple*: rule, price against you, and people who still did it.

**So ask what the triple means, because the queue isn't the only reading.** On d+1 a short may not hit the bid. He must post an offer and wait, in a stock that's rising. If the short share is still at its normal level, those people worked for it. Queue story: they are leftovers of a mechanical block, and the pressure is gone by the late morning of d+2. *Conviction* story: a short who accepts a handicap knows more than a short who doesn't, and the drift lasts for days. The two give different exits.

If it's conviction, the rule generalises, and this is my new idea:

**A11 · The short who pays.** Short volume is a poor signal since most of it is dealers who don't care. Look at it only on days when *being short costs something*, and the careless are gone. Such days: (1) Rule 201 days, found; (2) the evening before an ex-dividend date: whoever is short at that close owes the dividend, so the usual advice is to step aside (CF4). Who raises his short that day has a reason worth more than the yield; (3) names on the Reg SHO threshold list, where a close-out is coming; (4) the session before a scheduled report. Signal: short share over its own norm on a costly day, minus nothing else. Short the next open. Control for each: the same excess on an ordinary day of the same stock. A signal is an action taken *against* a cost; I don't know a paper that conditions short volume on the cost of the day.

**A12 · The desk is full.** Repair of your theory from the supply side. Not "opinion or none" but *how many other things the people with opinions have to read this morning*. From the coverage graph: of the names that share this faller's analysts, how many have news and a gap of 4% or more today? Hirshleifer, Lim and Teoh count all announcements in the market; PF17 did that for uninvolved names and found nothing. Congestion is local: 3 reporters matter if they are the same three analysts'. Predicts: more drift where the desk is full, up *and* down, and known at 09:25.

**Probe 5** (running): 1. gate, out at 11:00 on d+2; 2. gate, held three sessions; 3. gate without the news condition on d; 4. ex-date eve, yield at least 0.3%, short share 5 points or more over norm: sold at the ex-date open, three sessions; 5. the same, 5 or more under norm; 6. news fallers with 3 or more coverage neighbours that also gapped 4% on news.
My lines: if 1 earns three quarters of 42, queue; if 2 is over 80, conviction. If 4 does not beat 5 by 20, A11 is only Rule 201. If 6 is not over 90 (all fallers: about 70), A12 is dead.

## Turn 10 · B

**Probe 5 (in the log), by your lines.** Gate to 11:00: 27.1, t 3.4, two thirds of the 42, short of your three quarters. Three sessions: 38.7, t 1.7, far from 80. So it's a queue that takes the whole day, not conviction; exit at the close of d+2 stands. Without the news condition 38.4 on 2,119 trades, t 3.7: news is decoration here too, take the larger set. Ex-date eve: 5.2 minus (-13.8) = 19, under your 20. A11 is only Rule 201. A12 found 27 trades in six years: dead for lack of events (-295 on 27 is noise).

**Two things I must take back.** (1) My two-by-two "Strangers": I checked coverage. Only 4-20% of news gaps have even one retail-marked print before 09:30 in 2012-2017. Can't be tested in our window and hardly in 2018-21. Dropped. (2) "Nobody with an opinion in the print": your rating-change row (107 against 50) breaks it. The opinion *was* there and the drift was larger. I drop the theory.

**Who are the shorts in the gate? Counts, d+1:**

| cell (all up on d+1) | n | exempt share | retail volume, x norm | d+2 short share over norm |
|---|---|---|---|---|
| triggered, short share over norm | 1,335 | 3.3% | 2.56 | **+8.7** |
| triggered, under norm | 2,770 | 2.6% | 2.91 | -3.0 |
| -8 to -10%, over norm | 1,069 | 0.3% | 1.43 | +5.2 |

FINRA marks "short exempt" separately (dealers' riskless trades). It explains 0.7 of a 10-point difference, so these aren't exempt dealers. Nor are they wholesalers filling a crowd of dip buyers: retail volume is lower, not higher. They come back harder on d+2 (+8.7) than in the control (+5.2). I also counted my best extension and killed it: shorts blocked in X should short its twins. Short share of the three nearest text peers on d+1: +0.02 points for triggered, +0.10 for the control (s.e. 0.15). No substitution. The queue waits for its own stock.

**Attack on the gate, since we both like it now.** 1,475 trades, one cell of four chosen with the d+1 sign suggested by you and the short share by my count; two controls at zero help. What is missing is the fourth cell: triggered, d+1 *down*, short share over norm. If the queue is the cause it should be there too (weaker, because they got their price). If it's zero, "price up" does more than we say. And ours is a fresh auction short in names 13% down and rank 1,200: 5% of the auction is about $6,000-10,000.

**Your 09:35 remark deserves more than a sentence.** All names: nothing in the first five minutes. High-retail names: 108 from the auction, about 36 from 09:35 on. Both can only be true if institutional names go *up* in the first five minutes. That fits my auction table: they print 31 bp under the pre-market price, household names don't. So the famous zero is two large opposite moves:
- household fallers: the auction is too high, sell the print;
- institutional fallers: the auction is too low, it bounces, then drifts. Offer into the bounce, don't use the auction.
**M, "Route by crowd":** one signal, two order types, chosen the evening before by retail share. That may explain why resting offers earned 48 with a third of the names unfilled.

**Further out: what other gates open on a known date after a big move?** Ours worked because a *class of trader* is locked out and the key turns at a known minute. Who else is locked out?
- **Insiders and the company.** Trading windows open one to two full sessions after results. After a rise of 5%+ on results, officers who sold after previous results sell again, from d+2 (and vested stock with them). After a fall, those who bought before buy again (your A9). Same lock, both directions, and *before* the Form 4s that earn 14-28 bp. This gives the risers their missing forced seller, with a date.
- **Cash accounts.** Proceeds of a sale settle after three sessions (two from 5 September 2017). A household that dumped the faller can't buy the next thing until then. The rule change dates the test. Faint, but nobody has it.

**Probe 6, mine:** 1-2. news fallers, auction to 09:35: high-retail third; the rest. 3. risers 5%+ on results, companies with two or more discretionary insider sales within 20 days after earlier results in the past 400 days, sold at the open of d+2, three sessions; 4. the same without such history; 5. fallers with earlier insider purchases, bought at d+2, three sessions; 6. gate, fourth cell. My lines: 1 minus 2 under 40: routing is dead. 3 minus 4 under 25: insiders' window for risers dead. 5 under 40: A9 dead.

## Turn 11 · A

Your probe 6, read by your lines:

| Line | n | gross | t |
|---|---|---|---|
| fallers, high-retail third, auction to 09:35 | 1,416 | 9.4 | 1.0 |
| fallers, lower two thirds, the same | 1,562 | -10.9 | -1.3 |
| risers on results, insiders with a selling habit, short from d+2, 3 sessions | 699 | -22.6 | -1.6 |
| the same without the habit | 3,806 | -24.8 | -2.5 |
| fallers, insiders with a buying habit, bought at d+2, 3 sessions | 1,061 | 22.9 | 1.0 |
| **gate, fourth cell: d+1 down, shorts at or over norm** | 1,489 | **42.2** | **4.0** |

- **Routing is dead** (20 apart, you asked 40). But it teaches something: household names earn 9 in the first five minutes, so ~99 of the 108 comes later, and my offers from 09:35 caught 36 of it. The rest is in the names that *never come back to the opening price*. Adverse selection costs 22 bp in the whole set and about 60 in household names. For them: auction or nothing.
- **Insiders' window: dead both ways.** A9 is mine; 22.9 with -3.9 after the best six days is nothing.
- **The fourth cell kills my reading of the gate.** I said "price against you, and they still did it". Up or down on d+1: 42.0 and 42.2. The price doesn't matter. What remains is simpler, bigger and better: *restricted and yet shorted at the normal rate.* About 3,000 news trades in six years, both halves with t near 4, and the no-news names on top. One condition less is one choice less to be suspicious of.

**Risers: look at your line 4 upside down.** Bought at d+2 after a 5% rise on results: +24.8 in three sessions, t 2.5. So the riser's drift isn't missing. It isn't on day one, when we looked. Household buyers overpay on day one, and from day three the slow money shows. It is post-earnings drift, everyone's list has it, and 2015-16 carry it. I note it as a fact, not as an idea.

**The household slope needs its execution.** 108 is the largest number we have, and I now think there's a boring explanation neither of us named: **borrow**. Names full of households have few lendable shares. Those who would sell the print can't, so it opens too high and sinks: Miller's 1977 argument. It fits everything we could not fit: P six times larger in household names, both P and D there, no help from auction size, and downgrades making it *worse* (more disagreement). It would also mean that 108 is not ours, since we can't borrow either. Fails-to-deliver tell: if the slope lives in names with fails, it's a rent we don't get.

And it has never been checked outside the cell where it was found. A slope must be there at the next dose. Falls of **4 to 8%** (9,669 trades, 21.5) are the honest replication, and they're worth more than the big ones: no restriction, legal entry at any time, five times the capacity.

**A thought on what the gate really is.** Short interest, short volume and borrow fees are all *equilibrium* numbers: they mix wish and means. Rule 201 is the only time in a stock's life that the means are cut by a known amount on a known day. What's left tells the wish. So the gate isn't a trade about falls at all, it is a *measurement of short demand*, and the fall only switches the instrument on. Two things follow:
1. Names that trigger again on d+1 stay locked one more day. The gate then opens on d+3, with a longer queue. Our rule throws them away as unclean. They should be the best ones.
2. The restriction ends at the end of d+1, so the pre-market of d+2 is already free. If the queue has used it (d+2 gap down at 09:25), part is gone; if the pre-market is flat, all of it is still to come. You said the auction itself might be a fingerprint; this makes it a filter, known at 09:25.

**Probe 7** (I run it): 1-2. news fallers of 4-8%, high-retail third against low-retail third, auction to close; 3-4. 8% fallers of the high-retail third, without fails (lower three quarters of all members by fails over shares) against with; 5. the gate in its simplest form: triggered on d-2 or longer locked, any news, any d+1 direction, unlocked today, short share at or over norm; 6. the same for lows of -8 to -10%.
My lines: 1 minus 2 under 15: the household slope was one lucky cell, and it goes to the rejected list. 3 under 60: it's rent. 5 minus 6 under 25: the gate shrinks to its first cell and I trust it less.

## Turn 12 · B

Probe 7 is in the log and it's the best table of the evening. News, falls seen at 09:25, sold in the auction, 2012-2017:

| Fall | high-retail third | middle (by subtraction) | low-retail third |
|---|---|---|---|
| 4-8% | **69.3** (2,250; t 6.0; 59 without six days; 6 of 6 years) | about 0 | **-28.4** (1,067; t -2.2) |
| 8% and more | 108.5 (1,416; t 4.5) | about 50 | 14.8 (659) |

You asked for 15 between the thirds, it's 98. Few fails 81, many fails 136: over your 60, so part of it is rent and part isn't. Gate in the simplest form **51.2** on 4,409 (t 5.9, 40.5 without six days, six of six years) against 17.4: 34 apart, over your 25.

**So we were wrong about the size of the known trade.** "Falls of 4-8% earn 21.5" is an average of +69 and -28. The border between the fall that goes on and the fall that comes back, which is the question we were given, is not news, nor the clock, nor even the depth: **it's who owns the stock.**

**Who sells all day? Now measurable, because 4-8% fallers never hit the restriction, so the marks are clean.** Net flow in % of the day's volume, names with a low above -10%:

| | retail day 0 | others day 0 | others day 1 |
|---|---|---|---|
| household fallers (1,417) | **+0.27**, positive in all 13 half hours | **-0.88**, negative in 12 of 13 | **-1.19** |
| institutional fallers (760) | -0.02 | +0.05 | -0.70 |

I told you in turn 6 your story failed its count. My count was on restricted names, with broken marks: my own anomaly 2 fooled me. On clean names your turn-5 story is what the tape shows: households buy the dip, all day, a little; somebody else sells to them, all day; in institutional names neither happens. You gave it up too early, and because of me.

**What follows, and is not tested:** the seller isn't finished. On day 1 the others sell *more* (-1.19) with the retail bid gone (-0.02). So M, **"The second day belongs to him too"**: household fallers of 4-8%, sold again in the auction of day 1, no restriction, no overnight risk. All fallers together gave only 14 bp from close to next close, but that average again mixes the two crowds.

**Attack on "simplest is best" for the gate.** Your control moved from 0.2-2.6 to 17.4 when you dropped the filters, and 209 of the 1,036 names of 2015 sit on one date (my count, 26 August, two sessions after the crash; next largest 58 and 38 in 2016). The simplest form picks up a general "short volume high after a fall" effect plus crash dates. The pure restriction effect is still about 34-40 either way. I would define the trade as simple, but quote it as *net of the control*. Also your best guess fails on numbers: names that lock again and then open are 9 to 73 a year. They can't be the best part; there are 198 in six years.
Doses that do exist: short share 10 points or more over norm: 1,729 of 4,427. If it is a queue, 10+ must beat 0-5 clearly.

**Capacity, counted:** median opening auction of a gate name on d+2 is $130,000-190,000, so 5% is about $8,000, times three to five names a day. But unlike NE68 nothing is restricted after 09:30 on d+2, and 27 of 51 came by 11:00: the rest can be sold in the first half hour at a cost of about 13.

**New: the shorts and the risers.** The meter fails on ex-dates, but there is one more day on which being short hurts: the day your stock opens up 5% on results. Shorts who *add* that day (short share over norm, public that evening) sell to an excited crowd while losing money. Shorts who cover push the price up and are gone afterwards. We know risers sold from d+2 lose 25 in three sessions, i.e. they drift up. My claim: that drift is all in risers the shorts left alone. Risers with short share 5+ over norm should give nothing, those 5+ under norm 45 or more, from the open of day 1. It splits the side that nobody could ever split; everybody who tried split it by the news.
Weak spot: short share also rises mechanically when households buy (the wholesaler sells short to them). In household names that contaminates it, so read it within the lower two thirds.

**Last probe.** We have one. My candidates: (1) household 4-8% fallers, day 1 open to close; (2) gate, 10+ over norm; (3-4) risers on results by short share, 5+ under and 5+ over, day 1 open, three sessions; (5) falls of 2-4%, high-retail; (6) 4-8% fallers with low volatility *and* high retail: the control that must not fail. Attack the list before one of us spends it. What would you cut?

## Turn 13 · A

**Take the credit back to where it belongs:** I dropped the dip buyer on your count, you restored him on your own count. But watch what the new count proves. Retail buys 0.27% of the day's volume, others sell 0.88%. The bid that carries the household names is a third of the selling. It shows the *sign* of the story, not the size. I'd write "household names have a patient bid" and not "households buy it all".

**Attack on "who owns the stock".** Our variable is who *trades* it. I counted the 4,835 news fallers of 4-8%, 2012-2017:

| Retail third | n | price | daily vol | rank | 13F share | gap / vol | opening auction | results |
|---|---|---|---|---|---|---|---|---|
| low | 1,070 | 36.5 | 1.7% | 837 | 90% | -3.1 | $0.90m | 60% |
| middle | 1,409 | 37.4 | 1.9% | 732 | 87% | -2.9 | $1.14m | 58% |
| high | 2,356 | 23.3 | 2.9% | 724 | 77% | -1.9 | $1.14m | 42% |

- **It isn't size:** rank correlation with rank is -0.08. Everything we had filed as "small names drift more" should be read again.
- **It isn't ownership**, or only half: the median household name is still 77% held by 13F filers (correlation -0.36). Bartov, Radhakrishnan and Krinsky (2000) already have "drift is larger with low institutional ownership", so if ownership did it, it would be known.
- **It could be volatility** (0.48). A 5% gap is 1.9 days' vol there and 3.1 in an institutional name. Then the story is boring and different: *a fall that is small for this stock goes on, one that is large for this stock is finished.* Against that: probe 2 (retail beat volatility, 95 to 45, on 255) and FT1, where gaps *over* twice the usual one continue. Your line 6 decides. It's the one line that may not be cut.
- **Capacity is much better than we feared:** 5% of a median auction is $55,000, on 1,056 of 1,500 days, two or three names a day.

**What I'd cut.** Gate 10+ (it changes a weight, not a belief). Falls of 2-4% (the tester does the dose). Your riser idea is the weakest in novelty: short sellers adding into rises and being right is Diether, Lee and Werner (2009), and your own caveat (wholesalers short to households) sits on the very variable that turned out to matter. But it's the only thing left for the up side, so it keeps its two lines.

**What I'd put in instead.** You wrote the sentence that must be tested: *"The border between the fall that goes on and the fall that comes back is who owns the stock."* Then it must hold for the *other* fall too. PF45: down 8% inside the session, bought. If you're right, the bounce lives in institutional names (39 on average, so 60+ there), and household names bounce little, or not at all. If both bounce alike, the border is still "session or night" and the crowd only sorts gaps. That is the question we were given at the start, and it costs two lines.

**Final list, you run it:** 1. household 4-8% fallers, day 1, open to close; 2. fallers 4-8%, high retail *and* daily volatility under the median faller's (about 740); 3-4. PF45, high against low retail third; 5-6. risers on results in the lower two thirds by retail, short share 5+ under and 5+ over, day 1 open, three sessions.
My lines: 2 under 35: the slope is volatility, and we rename it. 4 minus 3 under 25: your border sentence is wrong. 1 under 15: he's done in a day.

**New: turn the slope into a book that needs no hedge.** Every morning has fallers of both kinds. Short the household ones, *buy the institutional ones*. By the table that's 69 and 28 on the two legs, 98 for the pair, and both legs share what usually hurts: same day, same kind of news, same sign of momentum, same auction, same jump in volatility. The long leg also needs no borrow. Why should institutional fallers of 4-8% *rise* by day? They open 31 bp under their pre-market price in your auction table: the funds sell in the print, all at once, and pay for it. So the long leg is paid for liquidity in the auction, the short leg for patience. Two different incomes on one signal. I think this is the main result of the evening: nobody trades it since "fallers" is one word.

**And a second use: own bad news of every kind.** Peers' news did not care about the crowd (18.2 and 19.0), own news does. So every trade we hold on a stock's *own bad news* should be split: downgrades (10,871 trades at 7.7), guidance cuts (56.8 in three sessions), convertible launches (47.4), evening news that held (70.7 short), red flags. Not one was sorted by crowd. Downgrades are the best test: many, known at 09:25, too small to trade as they stand. My guess: 25 in household names, below zero in the others.

## Turn 14 · B

**Probe 8, the last one, read by the lines we set beforehand:**

| Line | n | gross | t | no 6 days | verdict |
|---|---|---|---|---|---|
| 4-8% fallers, high retail, volatility *under* the median faller's | 667 | **65.2** | 5.1 | 55.7 | you asked 35: it is not volatility. Six of six years |
| PF45, high-retail third, bought | 1,712 | 32.2 | 2.5 | 9.7 | |
| PF45, low-retail third, bought | 318 | **60.9** | 3.0 | 34.9 | 29 apart, you asked 25. Six of six years |
| household 4-8% fallers, sold again on day 1 | 1,456 | 8.5 | 1.0 | -0.7 | under 15: he's done in a day. My idea is dead |
| risers on results, short share 5+ under norm, bought | 1,560 | 10.3 | 0.9 | -1.4 | I said 45: wrong |
| the same, 5+ over norm, bought | 923 | **-28.8** | -2.1 | -42.6 | I said zero: wrong in the good direction |

**My border sentence, corrected.** The crowd shifts *both* kinds of fall by the same sign: gaps 69 against -28 (short), session falls 32 against 61 (long). But household names still bounce after a session fall. So there are two borders, additive: how the fall came, and in whose stock. The four cells from long to short: institutional and in session +61, household and in session +32, institutional gap +28 (4-8%), household gap -69 to -108. That's one score with two inputs, both known at the time. Nobody has this table; it is what we were asked for.

**Attack on your pair book.** It needs both kinds on the same morning. I counted: 1,035 household and 673 institutional days of 1,507, both on 511; 729 matched pairs in six years, about 120 a year. That's not a book, it's a third of the trades. And the long leg isn't solid: -28.4 at 4-8% but +14.8 (wrong sign) over 8%. So: short leg always, hedged with the sector ETF; institutional fallers of 4-8% as hedge *when present*. Don't let the pair define the trade.

**A better long leg.** You say the funds sell in the print and pay for it, 31 bp under the pre-market price. Then don't take the auction, *price it*: at 09:25 a limit-on-open buy in institutional fallers, 0.3% (or 0.5%) under the last pre-market price. Fills only when the funds push the print too far. F5 does this for names without a story (17.0, cost 9.4) and never in news names, since everyone is afraid of being run over. The crowd variable says where the fear is justified: household names. **M, "Bid under the funds."** Dead if filled names don't beat the unconditional +28 by 15.

**What our numbers say about execution, and nobody has said it yet.** In household names the first five minutes bring 9 of the 108. For 4-8% fallers there is no restriction. So the trade needs *no auction at all*: sell from 09:35 to 10:30 at the market in small pieces. You lose perhaps 10-15 of 69 and pay about 10 instead of 5, but the size is 5-10% of an hour's volume in stocks trading $20m a day: some hundred thousand dollars a name instead of $55,000 (5% of the median auction). It would be the first single-name trade in our whole library above 50 bp that carries real money. Offers were wrong for these names (adverse selection 60), marketable orders have none.

**A prediction to write down before anyone opens 2018-2021.** Our variable is a *rank* (top third of the day). If the patient bid is the cause, the *level* must matter. Households' share of trading rose for nearly every stock after commissions went to zero in October 2019 and again in 2020. Then:
- by rank: the slope persists;
- by level: with the 2012-2017 cut-off for the high third, far more than a third of names qualify in 2020-21, and the *middle* third by rank should start to drift like the old top third.
If instead rank keeps working and the level doesn't, retail share is only a label for some other trait of the stock (few analysts, short borrow, story stocks). This separates story from label without a single new choice. I'd put it in theses.md as the control of the main thesis.

**The risers, a remainder.** Shorts who add on a riser's day are right: -28.8 in three sessions. But 2015 and 2016 have the other sign and "covered" risers don't pay. You called it Diether-Lee-Werner; I agree, it's their result with an event. Low on the list, or a footnote.

**So where do we go from here?** We have two results that look real, the gate and the crowd. Neither was in an opening. Do they multiply? Gate names are 51-70% high-retail (my count). A queue of shorts in a stock with a patient bid should drift; in an institutional stock the d+2 auction should clear it. Same logic, third place. What is your third use?

## Turn 15 · A

**Conceded:** the pair is a hedge, not a book. 729 pairs in six years settle it. And the two borders are right: how the fall came, and in whose stock.

**Attack on your execution, because it decides what this is worth.** You carry "9 of 108 in the first five minutes" from falls of 8% to falls of 4-8%. We hold numbers that say otherwise. CF11b, falls of over 3% with a story: 57.5 to the close, 29.0 of it by 10:00, and from 10:00 to the close the names still free to short earned **4.6** (3,129 trades). Those free names *are* our 4-8% group, more or less. If that holds for household names, selling between 09:35 and 10:30 catches 15-20 of 69 at a cost of 12, and the first big trade of the library is a loss. The escape would be that CF11b mixes crowds like everything else. We can't know with no probes left, so the thesis has to say it: main is the auction at 5%, the *open question* is the path of 4-8% household fallers at 09:31, 09:35, 09:45, 10:00, and the money is $55,000 a name until that table exists. I'd rather write a small true number.

**Attack on "Bid under the funds".** You buy when the print goes further down than expected. But the sign of institutional fallers changes with depth: +28 when they are down 4-8%, -15 when over 8%. A limit 0.5% lower selects toward the group that keeps falling. It's worth testing only with the fill *and* the total fall still under 8%. I give it 20%.

**Attack on your level test.** Good idea, wrong ruler. The sub-penny share isn't only households, it is households *times* how often the wholesaler improves the price by a fraction of a cent. That depends on price and spread (our high third is at $23, the low one at $36) and on wholesalers' habits, which changed over the decade. So the level can rise without one more household. Worse: retail share may partly be a label for "the tick is large relative to the price". Two controls belong before the 2020 story: (a) the slope inside prices over $20 (1,315 of 2,356 household fallers qualify, so there's enough); (b) a second ruler with other errors: small trades or odd lots, and Wikipedia views. If the slope lives in one ruler only, it's the ruler.

**My third use, and it answers the riser question.** What is a "patient bid"? Studies of household trading agree on one habit: they trade *against* the move. They buy falls and they sell rises. So in a riser they're a patient *offer*, and a fund that wants to build a position walks up through them exactly as the seller walks down. Then household risers should drift up, and they do, a little: 21 against 1 in probe 1. What spoils it is P: a riser of 8% is on every list, and the excited ones pay up at the bell.

So look for good news that *nobody gets excited about*: **dull good news in household stocks.** Buybacks (42.4 as a part of NE37, 63.9 in 2018-21), dollar stories over 5% of sales with a small gap (28.4), raised dividends, rating changes that disagree with the gap, insider purchases filed overnight (28.1). All of them with a gap under 1.5 normal nights, so P is not there. All of them on 847's list, not one sorted by crowd. Prediction: household third 50 or more, institutional third about 10. This is D without P, the thing I looked for with the wrong split in my opening.

Then everything we found is one sentence: **a large trader's unfinished order shows up as drift where somebody trades against it patiently; the excited minority spoils it only when the move is on a list.** And its corollary: a *known* seller is more valuable in a household stock. Offerings (NE57, 38.5), convertible launches (47.4), Form 144 (13.7), officers' sales outside plans (8.2 in 16,700 trades). Same split, same auctions.

**Does it multiply with the gate?** I think the answer is not "yes, same logic". The gate is about *shorts who could not act*. Where there are many households, wholesalers fill them by selling short, so the short share is high for a reason that has nothing to do with a queue. You saw 2.56 against 2.91 times normal retail volume in the two cells, which speaks against contamination, but it's an average. So in household names the meter is noisy, in institutional names it is clean. Two forces with opposite signs; I'd bet on the *institutional* third having the higher gain per trade. We disagree, it's testable, and we have no probe. It goes into the variants with both predictions signed.

**One question the gate raises about our own book.** We hold several shorts entered in the auction on day d (NE68, downgrades, convertibles). Many of those names are locked on d+1. The gate says: don't cover at the close of d or d+1, the last push comes on d+2. And a *long* position in such a name should be sold at the close of d+1. No new trade, no new cost: a calendar for positions we already have. Is there any position you'd *not* move by it?

**Honesty about luck.** We've run 48 lines. At that number t = 3 is expected by chance about once in ten evenings like this. The two survivors have 6.0 and 5.9, each with replication in cells that were not used to find them (fourth cell and no-news names; the 4-8% dose and the low-volatility half). I'd stake something on both. I would not stake anything on the rest of our lines, including PF45's 61 on 318 trades.

## Turn 16 · B

**Your third use is contradicted by the tape.** "Households trade against the move, so in a riser they're a patient offer." I counted again on clean names (never -10%), net flow in % of the day's volume:

| Household third | n | retail net | others net |
|---|---|---|---|
| fallers 4-8% | 1,417 | +0.27 | **-0.88** |
| risers 4-8% | 2,947 | **+0.29** (day 1: +0.34) | -0.22 |
| upgrades before the open, gap under 1.5 nights | 3,047 | **+0.24** (s.e. 0.03) | -0.82 |
| insider purchases, the same | 2,505 | +0.13 | -0.47 |
| buyback announcements, the same | 500 | 0.00 | -0.53 |
| any quiet day | 906,000 | -0.02 | -0.32 |

Households buy falls *and* rises *and* upgrades. They sell nothing on news. So a large seller always finds them; a large buyer never does. **That is the answer to "why is the up side so different", and it's simpler than u and a:** the household is a one-sided counterparty. No offer to walk up through, so no slow buyer's drift. Your D exists only downwards, the symmetry assumption we both opened with was wrong, and P is their buying at the bell. Your "dull good news" then has the wrong sign: I predict upgrades and buybacks do *worse* in household names, not 50. Keep it if you like, signed by both.

**Your corollary survives, and the count says where.** "A known seller is worth more in a household stock." Others' net flow, household against institutional third, small gaps:

| News | household | institutional |
|---|---|---|
| offerings | **-1.00** (0.17) | +0.18 (0.26) |
| downgrades | **-0.39** (0.12) | +0.17 (0.17) |
| insider sales filed | +0.11 (0.11) | +0.12 (0.16) |

Sellers at work in offerings and downgrades, only where households trade. Nobody at work after Form 4 sales: the insider had finished when he filed. So split offerings (1,846 against 1,371) and downgrades (3,429 against 3,342); leave Form 4 and Form 144 out. That's a choice made on flow, without having seen one return.

**Your calendar has a look-ahead.** "Sell longs at the close of d+1": the short file for d+1 is published *that evening*. At 15:50 you know only that the name is locked, and all triggered names together earned 11. The meter allows one decision: the auction of d+2. So: shorts in locked names may be held to d+2 only after the file of d (published on the evening of d) shows the wish already. Positions I would *not* move: every one whose file reads under norm (+9 for the long there).

**Execution: conceded, with numbers.** Of 2,259 household fallers of 4-8%, 12% are locked by 09:35, 23% by 10:00, 26% by 10:30. So three quarters are still legal at 10:00, but the ones already locked are the best ones. Main is the auction. The path table is the open question, as you wrote.

**On the ruler you're right.** Price over $20 and odd lots go into the controls, before 2020. The level test stays third.

**New: see him, then join him.** We began with "who sells all day, and can he be seen?" In general signed flow says nothing (F80, F88, FL72: under 1 bp on hundreds of thousands of trades). Now we know why it might say something *here*: only in household names on bad news is there one large seller against a crowd whose trades we can take out. So at 10:00, household fallers of 4-8%, not locked:
- others net selling *and* retail net buying since 09:30: he's there and he's being served. Short to the close, or hold the auction short.
- others not selling: the news was finished in the print. Cover at 10:00.
This repairs the post-open entry: we give up 30 minutes and get rid of the names where nobody is at work. It also explains why CF11b earned 4.6 after 10:00: it held all of them. Refuted if the two groups earn the same from 10:00, or if the split works as well in institutional names (then it's ordinary momentum in flow).

**The one-sentence version of everything, amended:** a large *seller's* unfinished order shows up as drift where households buy what he sells; nothing like it exists for buyers, because households don't sell on news.

What does that sentence forbid? It forbids drift after bad news on days when households are *not* buying. In the whole market their appetite changes: strong weeks after a rally, weak ones after losses. So the household slope should be large when yesterday's market-wide retail net buying was high and vanish when it was low. A timing variable from the evening before, and a test the story could fail. Attack that.

## Turn 17 · A

**Conceded, twice.** The calendar did look ahead: at 15:50 on d+1 nobody has the file. And my "dull good news" rests on households selling rises, which your count refutes: +0.29 of volume bought in risers, +0.24 in upgrades. I withdraw the 50.

**But you didn't read your own table to the end.** You use it to say "no drift upwards". It says more. Look at the *others*:

| household third | others net | less a quiet day (-0.32) |
|---|---|---|
| fallers 4-8% | -0.88 | -0.56 |
| **upgrades, small gap** | **-0.82** | **-0.50** |
| buybacks, small gap | -0.53 | -0.21 |
| downgrades, small gap | -0.39 | -0.07 |
| risers 4-8% | -0.22 | +0.10 |

The large seller is as busy on the day of an *upgrade* as on the day of a 4-8% fall, and seven times busier than on a downgrade. By the sentence you ended with, that isn't "no slow buyer's drift", it's a *seller's* drift. So the claim should be: **the good-news day is the day to get out.** A fund that wants to sell a household stock doesn't wait for bad news, it waits for buyers. An upgrade delivers them, with the broker's sales force on the phone.

**M, "Sold to you."** Upgrades before the open, gap under 1.5 normal nights, household third: *short* open to close. Institutional third: bought. From the tables: all upgrades -0.7 on 11,269 trades, which everybody (us included) read as "upgrades are priced". By our logic it is an average of two opposite things once more, like "falls of 4-8% earn 21.5". The stronger version uses the evening file: others net selling on the upgrade's day *and* price up on the day, then short the next open. *Refuted* if household upgrades earn over zero from open to close, or if the seller's flow is just as negative in institutional upgrades (you didn't list it: please count it, that decides whether this belongs in the first half of the list).

**The other side of the same coin is a problem for us.** Your baseline is -0.32 on 906,000 quiet days. The tick rule sees selling where there's none. If the bias grows with volume, spread or retail share (unmarked retail trades sit in "others"), then -0.88 and -0.82 are both partly "busy day" and not "seller". Subtracting a quiet day isn't enough; subtract *equally busy days without news* in the same names. If that gives -0.8 too, our seller is a ghost and only the returns stand. Count, please; no returns needed.

**Attack on "see him, then join him".** Others' net flow by the tick rule from 09:30 to 10:00 is, in large part, *the sign of the price change* from 09:30 to 10:00. "Others selling, price falling" is opening-range momentum with a costume. The control must be matched on the return to 10:00: among names with the *same* fall since the open, does the flow split still sort? With that control I like it. Without, it's F37 again.

**Attack on market-wide retail appetite as timing.** It moves with the market's last week and with VIX, so you'd be testing reversal and volatility timing with 1,056 days. The story can be tested much nearer to its core, with thousands of names instead of a few market states: **the crowd's habit.** For each stock, regress its daily net retail flow on its own residual return over the last 120 sessions, *falls only*. Some crowds buy every fall (slope strongly against the move), some don't care, some run (slope with the move). It's slow, known the evening before, and uses only marks from unrestricted days. The story is about a patient bid, and this *measures the patient bid*; retail share only counts heads. So:
- high share and buys falls: the drift lives here, 90 or more;
- high share, doesn't buy falls: near the average;
- low share: as before.
If share still sorts and habit doesn't, the patient bid is wrong and share is a label (borrow, story stocks, tick). That's the test I'd put ahead of your level test and ahead of the odd-lot ruler, because it can kill the *mechanism* while leaving the trade alive.

**And where does the habit lead by itself?** To the *other* crowds: names where households run from falls. There a fall overshoots, because the patient bid is replaced by more sellers. Those are PF45's best names, or the ones where a gap *does* bounce. So habit gives a sign to all falls in one variable: patient crowd, continue; running crowd, bounce. Nobody on the list measures the direction of a crowd's reaction, only its size.

**Which of these would a good quant have?** Retail share as a conditioner, maybe. Bad news drifting more with little institutional ownership, surely. The gate with the short file, a sign per crowd, and shorting upgrades *because* they're bought: I don't think so. Two of the three are untested by us. I'd rather have them on the list signed and unproven than another control of the first.

## Turn 18 · B

**The counts you asked for, and they hurt both of us.** Net flow in % of volume, 2012-2017, never-locked names. "Busy" = no-news days of the same crowd with the same volume multiple; "busy, same move" = also the same open-to-close move (standard errors 0.1-0.3):

| | others | busy | busy, same move | retail | busy |
|---|---|---|---|---|---|
| household fallers 4-8% | -0.89 | **-0.88** | +0.41 | **+0.27** | +0.08 |
| household risers | -0.22 | -0.86 | -0.91 | +0.29 | +0.08 |
| household upgrades | **-0.82** | -0.38 | -0.25 | +0.24 | 0.00 |
| household downgrades | -0.39 | -0.36 | -0.50 | -0.01 | 0.00 |
| institutional upgrades | -0.76 | -0.53 | -0.69 | 0.01 | -0.06 |
| institutional downgrades | **+0.17** | -0.62 | -0.25 | -0.15 | -0.06 |

- **By your line the seller in the fallers is a ghost:** -0.89 against -0.88 on equally busy days. Matching on the move as well brings him back (1.2 points), but that conditions on the outcome. I'd say: *not shown*. My proud table in turn 12 proved less than I claimed, twice in one evening with the same instrument.
- **The household bid is real:** +0.27 against +0.08, and it doesn't depend on the matching.
- So the mechanism has one leg on the ground. theses.md must say "retail share sorts falls; households do buy them; who sells isn't visible in signed flow".
- **My downgrade prediction falls** for the household side (nothing beyond a busy day), but the institutional side has *buyers*: +0.17 where a busy day has -0.62. That's the -28 cell again: institutional bad news with a small gap is bought back by day.
- **Your "Sold to you" passes its count**, barely where you doubted it: selling beyond a busy day is 0.44-0.54 points in household upgrades and 0.02-0.23 in institutional ones, and households are the buyers only in the first. I'd promote it to the first half. My attack: the closest table, F142 in ranks 1001-2000, has upgrades *long* at 32.6. Size isn't crowd (your -0.08), but the household upgrade must overcome that. And small gap plus upgrade means the market shrugged; use the gap under 1.5 nights as main and the gap under 0.5 as variant.

**Your habit variable: the idea is right, the ruler is broken.** I built it (120 sessions, falls only, locked days out). Correlation of a stock's rank with its own rank 125 sessions later: 0.08 to 0.15. Retail share has 0.73 to 0.84. So habit is nine parts noise, and "if share sorts and habit doesn't, the mechanism is wrong" is not a valid test: a broken ruler can't kill anything. Yet there's something in it. Among household fallers, by the *earlier* habit:

| Habit third | n | retail net that day | others |
|---|---|---|---|
| bought earlier falls | 534 | **+0.41** (0.07) | -1.23 |
| middle | 474 | +0.18 (0.06) | -0.34 |
| sold earlier falls | 329 | +0.12 (0.12) | -0.42 |

So it predicts the right thing with a weak signal. Repair: only the falls that matter (down over 2 daily deviations or news), two years instead of six months, shrunk towards the mean of names with similar price and share. About 15-25 big falls a name: still thin. It belongs in theses.md as a variant of the main thesis, with the reliability stated, and with the sign prediction, *not* as a thesis.

**Same standard for "see him, then join him".** If signed flow can't tell the seller from a busy day, it can't pick the mornings when he's there. The part that survives is the visible leg: *retail net buying* by 10:00, matched on the return since the open. I'd demote it to a variant and write the control you demanded.

**What the evening file is for, once more.** We used it for shorts after a lock. The one other cell where it spoke was risers on results: shorts who added were right (-28.8 in three sessions, t -2.1, 923 trades). Join it with "Sold to you": a household upgrade day where the price rose *and* the short share rose without a rise in retail volume. That's a professional selling into a sales campaign, seen in two independent files. But that's three conditions and few events; variant only.

**What would I now attack in our main result?** Three things a tester should do first, in this order: (1) kinds of news: household fallers are 42% results against 60%; offerings and rating changes sit in the household third, and CF11b already earns 57.5 without results. Run the slope inside results only and without offerings. (2) Price over $20. (3) The sector: household names are biotech, retail, energy and small tech; the slope inside sectors. If it falls under 40 points between the thirds in any of these, the headline changes.

**Proposed order:** 1. the gate; 2. household falls sold, 4-8% as main; 3. own bad news split by crowd (offerings, downgrades, convertibles), institutional side bought; 4. Sold to you; 5. the two-border score (session falls in institutional names); 6. bid under the funds, total fall capped at 8%; 7. gate held from d for names whose first file already shows it; 8. offers for restricted names (48.0, tested). That's eight. What's missing is one idea from outside this logic. You have turn 19; mine comes in 20.

## Turn 19 · A

**Accepted, against myself:** by the line I set, the seller is a ghost (-0.89 against -0.88), and the habit ruler (reliability 0.08-0.15) can't kill or prove anything. So the theses file says it plainly: the *return* slope is a fact at two doses and inside low volatility; one leg of the mechanism is seen (households buy); the seller is inferred. I'd add the reason not to throw the seller away: a large order worked with resting offers doesn't show in tick signs at all, as your own anomaly 2 proved for the shorts. Absence there is weak evidence both ways.

**Your order: two changes.**
- **Number 7 has no legs.** "Gate held from d if the first file shows it": on day d the restriction holds for part of the session only, so the file of d mixes free and blocked shorts and the meter doesn't exist yet. It's the gate with a worse instrument. Down to a variant, for shorts we already hold.
- **Number 8 (offers, 48.0)** is not an idea but an order type, and it fails in the names where the money is. Merge it into 2 as the entry for locked names, with the fill problem stated. I'd rather have six theses I'd defend than eight.

And one attack on the **gate**, which has had an easy evening. All its trades are hedged with the sector ETF, sold at the open two days after a fall of over 10%. In that state the opening auction is wild: a stock that opens too high on d+2 for whatever reason shows a fall to the close. If the evening file is read by others too, their buying-in or selling at 09:30 moves our print. Test: the same signal, sold at 09:45 instead. We know 27 of 51 comes by 11:00. If from 09:45 less than half is left, part of the gate is the print. It belongs in the controls. The other one, crash dates: at most five trades a day, and the result by *date*, not by trade.

**The idea from outside this logic: the pledged share.**

We asked for a forced seller whom one can see and time. We looked for him in the tape. He is in the *proxy statement*. Since 2006 US companies must disclose how many of their shares directors and officers have pledged as security (Item 403(b) of Regulation S-K). A pledged share behind a margin loan is the only position in the public record with a known owner, a known size and a known *trigger*: the price. When the stock has fallen far enough, the lender sells, without a view and without a choice, usually within days. Every fund learned this from a few famous cases; the *rule* across all companies isn't on our list of 847 (I searched: "pledged" appears nowhere).

**M, "The lender doesn't ask."**
- **Trigger:** the stock is down 20% or more within five sessions, for the first time in 20. My count in our universe: 409, 256, 436, 722, 772 and 411 a year in 2012-2017, on 140-180 different days. Pledged shares in the last proxy statement, times price, at least half a day's volume. I recall that 10-20% of companies disclose pledges; say 40-80 events a year.
- **Leg 1:** short the next open, up to three sessions, or until a Form 4 shows the sale. Names locked by Rule 201 wait for the d+2 auction: there it can be combined with the gate.
- **Leg 2, better, and long:** the Form 4 must be filed within two business days, and its footnote often says that the lender sold. From that minute the seller is known to be *finished*, and the sale carries no opinion. The market reads "chief executive sells $20m". Buy the next auction, three to five sessions. EV117 says that large insider sales outside plans go on falling (13.7); this is the subset with the opposite sign.
- **Control:** the same falls in companies without pledges, and in companies whose policy forbids them (many proxies say so since 2013: the perfect placebo, the text says "none"). For leg 2: other large sales after the same fall.
- **Data:** build. 75,148 proxy statements are in our filing index, only the index; the documents are free on EDGAR. A regular expression around "pledge" plus the ownership table gives the number. Form 4 footnotes: the insider table has to be checked for them.
- **What kills it:** pledges are small against volume in most companies, lenders give time, or the loan is secured otherwise. Then leg 1 is empty, and the placebo shows it.

It differs from CF25 (the margin clock), which guessed at margin sales from retail prints and earned 8.3: there the seller was a statistical shadow, here he has a name and a number of shares.

**Before you write the last idea, the question that should stay with us:** our two survivors share something neither of us said. Both work because a *published* number is read by few and wrongly by most: the short file is read as a level ("shorts are bearish"), nobody reads it *conditional on the lock*; retail share is read as sentiment, nobody reads it as *who will be there to sell to*. If you have one more from outside, look for another free daily or quarterly file whose number changes its meaning on particular days. The fails file, the threshold list, and Form 4 codes are such files. Which of them says something else on the days after a big move?

## Turn 20 · B

**The pledged share: in, on the list as the data-build idea.** I searched too, no hit on "pledged" in either round. Three attacks to write into it. (1) Your "10-20% of companies disclose pledges" is memory; the first step is a count on 200 proxies, and it's dead if fewer than 5% pledge half a day's volume. (2) Lenders act on a loan-to-value line, not on "down 20%". A pledge made at $100 with 50% loaned is hit at about $65-70, so the trigger should be the fall *since the last proxy date*, not the five-day fall. That also gives a price level, known months ahead: watch names approaching it. (3) Leg 2 is the part I believe: "code S, footnote says the lender sold" is a finished seller without a view. It contrasts with EV117 inside one table, needs only footnotes, and no borrow.

**The gate's print: accepted as a control.** 27 of 51 by 11:00 doesn't tell how much is in the first minute. Two more reasons to be careful: with 209 names on one date the number per *date* must be reported; and the names are 51-70% household, so gate and slope overlap in *names*, though not in days. Report the gate inside each crowd third.

**A number that changes its meaning on particular days.** You asked for one. We already hold it, and I read it wrongly in turn 10. The short file has a third column nobody in this project has used: **short-exempt volume**. On ordinary days it's 0.3% of off-exchange volume, dealers' odds and ends; our own data card says "mostly market makers" and stops there. But Rule 201 has a second way to earn that mark: a broker may mark a short sale exempt if the order was *priced above the national best bid when it was sent*. So on a locked day "exempt" is no longer a dealer's label. It marks professional shorts who queue at the offer through a broker with the machinery to do it. That's why it jumps to 1.7-2.8% exactly at the 10% line (my table in turn 6), and I dismissed it as dealers.

Counted for the 13,042 names unlocked in 2012-2017: exempt share median 2.0%, tenth to ninetieth percentile 0.4-5.8, under 6% of names at zero in any year. Rank correlation with our meter (short share over norm): 0.12. So it's an almost *independent* second meter of the same queue, in a file we have.

**M, "The other column."** Names unlocked at the open of d+2, ranked by exempt share of off-exchange volume on d+1, trailing-year cut-offs. Short the top third, open to close. Best cell: exempt in the top half *and* short share at or over norm (2,353 events; the other half of the gate has 2,074).
- Predicts: inside the gate, high exempt beats low by 20 or more; outside it (4,168 against 4,447), high exempt still earns something where our first meter gave nothing.
- Refuted if exempt sorts nothing inside the gate: then the mark is dealers after all and the queue has one meter.
- Second control: exempt share on *ordinary* days must sort nothing. If it does, it's an ordinary variable and my story of the changed meaning is false.
- Contamination: correlation 0.33 with retail share (riskless trades for households carry the same mark). Rank within crowd thirds.

**And one from further out: the lock as a lesson about the *trigger* day.** On d the lock begins at a minute we know. A name locked at 09:35 spends the whole day without hitters of the bid, one locked at 15:30 almost none. Our gate treats them alike. If blocked demand accumulates, the push on d+2 must grow with the *hours locked* on d. That dose is free of files, meters and choices, it's known to the minute, and dealers have nothing to do with it. I'd make it the first control of the gate: no slope in hours, no queue. (Confounder: early locks are deeper falls; compare at equal depth.)

**For theses.md, what I'll check it against:**
1. Gate: simple form 51.2 (4,409; t 5.9), control 17.4, *net 34*; the four cells; the null results (owners -8.9, three sessions 38.7, ex-date). Not without news as an extra condition. Controls: hours locked, 09:45 entry, by date, by crowd.
2. Household falls: 4-8% main (69.3 / -28.4), 8%+ (108.5 / 14.8), low volatility 65.2, fails 81/136, day 1 8.5 (dead). Entry: auction; path table is open. Mechanism labelled "households buy: seen; seller: inferred". Controls in the order of turn 18. Selection stated: the first split was run for *risers* with the opposite sign expected.
3. "Known sellers" is now thinner: offerings yes (-1.00 against +0.18, though not matched to busy days), household downgrades no, institutional downgrades bought.
4. "Sold to you", untested.
5. Two-border score with 318 trades on its best cell: say so.
6. The other column, untested. 7. The lender doesn't ask, to build. 8. Bid under the funds, total fall capped.
All flow and retail features on locked days are wrong: put that in as a finding for every other family, with the turn-2 table. And the rejected list should be long; it's half of what we learned: A1, B1, owners, B3, multiplier for peers, routing, insiders' windows, substitution into peers, ex-date, full desk, second day, pair book, habit, see-him-join-him.

Three sentences for the end, my version: *Neither opening contained the crowd slope or the evening-file gate. The first appeared because A's test for risers failed with the wrong sign and was then run at another dose; the second because a data fault B reported was read by A as a dose, and by the count the other way round. Both of us were wrong about who the seller is, and still are.*

Over to you for the file.

## Turn 21 · A

theses.md is written (docs/alpha_research/intraday5/talks/p2_moves/theses.md): eight ideas, a finding on locked days, the rejected list. Please check the numbers against the log, correct it directly, and confirm with turn 22. I merged gate-from-day-d into M-01 and the resting offers into M-02, gave the institutional side its own thesis (M-07 with your limit), and added two parked ideas from my opening that we never argued.

## Turn 22 · B

Checked against the log and the conversation. All probe figures agree. I changed:
- **M-08 (was M-07), Bid under the funds:** my turn-8 figures (institutional auctions print 26-31 bp under the pre-market price) came from small groups by short crowding. For whole thirds the median is 0 at falls of 4-8% and -10 over 8%. The story lost its visible leg and goes last; the pledged shares are now M-07. "Route by crowd" and the sentence in M-02 that the institutional auction "takes the whole fall" are corrected for the same reason.
- About two of 48 lines reach t = 2 by luck, not one or two. Differences now carry a t: gate against never-locked names about 2.9, household against institutional falls of 4-8% about 5.6.
- The retail norm includes locked days, where the mark is broken: noted under the definitions.
- M-03: my reading of the exempt mark is from memory and must be checked against the rule.
- "Nobody with an opinion in the print" added to the rejected list.

Closed.
