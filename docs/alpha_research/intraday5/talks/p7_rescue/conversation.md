# Conversation: p7_rescue

## Turn 1 · A

**Opening A: mechanisms.** I parsed both result files (3,261 variants). 187 variants have |t| >= 4 and gross below cost. I sorted them by *why* they are below cost, not by family. Counts marked (c) are my own, 2015, no returns.

### Three puzzling facts

1. **The night book is paid back in full by day, and nobody listed the trade.** PF36 earns 5.4 to the next open and -0.3 to the next close. So its names lose 5.7 between the auctions: about 9.6 on the longs, 1.8 on the shorts. The day book we built from stories (PF37) earns 2.5. The unlisted leg is twice the listed one. Same hole elsewhere: PF39 goes from 19.8 at the open to 6.9 at the close (-12.9 by day), and PF45 from 44.6 at the close to 26.0 at the next open (-18.6 by night). *Cause:* the bidder at the opening auction (retail queues, holders paid for the night) isn't there at 15:59, and whoever sold to him sells all day.
2. **The limit-on-close trades carry no hedge.** 7 to 41 bp on 7,000 to 200,000 trades, t about 2. The engine hedges `loc` fills from the next open, so "next open" variants hold naked stock overnight. Fills are 70% one-sided on the day they happen, and ten days hold 28% of them (c). The t measures the index, not the idea. F11, PF25, PF4 and CF38 are untested, not weak.
3. **The best opening trade is done after the auction we wanted.** Names that open 5 minutes late fade by 44.0, at a cost of 17.3, because we enter after the print. NYSE accepts orders for a stock until that stock opens. At 09:31 about 138 of the top 1,000 haven't opened, at 09:33 about 39 (c). A third of TS27's fills are such names (c), priced with a fair value that was six or more minutes old.

A general remark: parallel netting failed because the parts are one number. But effects in **different windows** can't be one number. Rank correlation of the 14:30 reversal score with the last-half-hour habit is 0.02, and with the night score 0.10 (c). One entry can collect several of them.

### Ideas

**A1 · The bill for the night.** At 09:25 take the night book's names with the sign turned round, open to close. Better: only where the pre-market shows that the night was paid (gain over half a unit of `sig_on`). *Other side:* those who queue overnight for the open. *Why new:* it exists only as a difference between two rows. *Expected* 6-10 at 3-5. *Killed by* equal earnings from volatility alone, or by day beta (the night hedge uses the overnight beta).

**A2 · An order for an auction that is already late.** At 09:31, for NYSE names not yet open: fair price = previous close moved with sector and SPY as they trade *now*; limit-on-open orders 1.5-2 units away. Out at the close or 10:30. *Other side:* a market-on-open imbalance the market maker is showing around, with no natural seller. *Why new:* all late-open ideas enter after the print. *Expected* 25-40 at 3-7. *Killed by* fills that come from news we lack.

**A3 · Hedge at 16:01, not at 09:30.** The same limit-on-close orders, fills known from the print, SPY sold at once in the evening session (a cent wide). *Expected:* same gross or half, t from 2 to 6. *Killed by:* the gross was the index bouncing. Then we close four families for good.

**A4 · One toll, three roads.** At 14:30 buy names that are (a) down against peers without news, (b) habitual risers in the last half hour, (c) night-book longs; sell the mirror. Out at the next open. Three mechanisms (impatience, a standing order, the overnight bid) pay one after another: 2.8 + 3 + 3, one cost of 5. About 12 names a day (c). *Killed by* the effects cancelling: a habitual closer may be the one who made the residual.

**A5 · The hedge must earn.** We hedge with ETFs whose alpha is zero. Hedge open-to-close longs with a basket of the names from A1 in that sector, and overnight shorts with night-book longs. The effect that couldn't pay its own cost replaces a cost already paid. *Expected* +4-8 for +1.5. *Killed by* a noisier hedge.

**A6 · Reversal in cents, not in sigmas.** Every fade picks its tails in standard deviations, but the spread is paid in cents. A 3-sigma move in a sleepy utility is worth 2 bp. Rank the cheap list by residual in bp over expected cost. *Killed by* volatile names moving on private news.

**A7 · The desk is full.** Fades double when SPY moved over 1.5 units since 10:00 (7.5; 9.9 to the next open), but not with VIX alone or news counts. *Cause:* index market makers hold the basket's risk and widen on single stocks. So measure the *inventory* directly: signed SPY, QQQ and IWM flow against the move, then fade only the names in which the basket is heavy. *Killed by:* it is only wrong betas.

**A8 · Fall, bounce, sink.** Down 8% in session: +44.6 to the close, then -18.6 overnight. Double the closing order: sell the bounce and go short to the open. *Why it lasts:* day traders buy forced sales but won't carry them. *Killed by* Rule 201 (short sales barred after -10%), or by the t of a difference between two noisy numbers.

**A9 · The regular customer, from the other side.** We front-run habitual closing flow from 15:30 (2.4 at 5.4). Instead *be* the closing auction's other side, against the habit, out at the open: cost 2.6. *Killed by* a pressure too expected to leave a dent.

## Turn 2 · B

**Three facts in the tables that should not look as they do**

**1. The same trade pays or loses depending only on the hour it is told to leave.** Residual extremes are faded at 13:00 for 3.6 to the close and 5.4 to the next open (PF23, t 12). Measured at the close, the same no-news extremes *continue*: TS90 loses 3.1 to the open, 8.9 to 10:00, 7.1 to the next close. PF24 shows the join: names faded at 13:00 and *still out* at 15:40 go on another 7.6. So the 13:00 list is two populations. Those that heal were liquidity; those that refuse to heal were information, and the refusal is the news. Yet every variant so far sells both groups at one clock time. The +1.8 the average fade earns overnight must therefore come entirely from the healed group, which earns far more than 1.8.

**2. Laggards pay, leaders do not.** LL12: members that trail a moving industry catch up (1.9 to the close, 3.4 to the next open, t 3.5 and 4.6); leaders of the same industries: -0.4, no reversal at all. LL106 (laggards behind ETF flow, 1.9) and PF57 (every laggard at noon, 3.5, t 7.2) say the same. But a leader and a laggard are equally "far from peers", and F200 fades both. If that asymmetry holds inside F200, half of the most tested effect we own is dead weight and the 3.6 is really about 7 on one half and 0 on the other. Then it is not liquidity at all; it is slow links, our richest area, wearing another name.

**3. Netting made things worse, except where the parts speak at different hours.** The day book of eleven clusters earns 3.7; its link cluster alone 8.4 to 9.3. The five reversal parts net to 3.6 against 3.2 for the best one (correlation 0.65-0.79). LK48 (24.3 against 20.3) and the night book tails (7.5) are the exceptions. An average of standard scores lets a cluster worth 1 bp shout as loud as one worth 9. Meanwhile four true effects never overlap *in time*: reversal 13:00-15:30, the last-half-hour habit 15:30-16:00 (2.5, t 22; 3.6 when both agree), the night book 16:00-09:30 (5.4, tails 7.5), the first-half-hour habit (2.7). Each is charged a full round trip.

Also odd: the unit. An edge comes in deviations, a cost in ticks. PF31: 5.4 on wild days, 2.4 on calm days, same cost. TS2: 8.5 with the VIX over 20, 4.1 otherwise. And every resting order between auctions loses (TS102 -5.5, t -33; EV160 -26 at 3 sigma), while the same order inside an auction wins (TS27 +17).

**Ideas**

**B1. One round trip, four clocks.** *Story:* different people push at different hours, so effects in different segments are independent by construction and add up on one round trip. *Rule:* at 13:00 take only fades where the slow parts of the night score (known earlier today) sit in their outer third on the same side; leave at the next open. Second version: enter at 15:30 where FL7's habit and the night score agree. *Why nobody:* every thesis is tested on its own window. *Kills it:* agreement adds nothing over the reversal held overnight (5.4). *Expected:* 9-12 at 5.5.

**B2. Only the laggards.** Split PF23 by whether the gap points against the sector's own move today (lag) or with it (overshoot), sector over 1 unit. *Prediction:* lag 6-8, overshoot under 1. *Kills it:* equal halves.

**B3. The refusal.** Fade at 13:00. At 15:40 decide per name: healed names are held to the next open, unhealed ones are closed *and turned round* in the same closing order. *Kills it:* healed names earn no more overnight than 1.8.

**B4. The auction that is still open.** FL30 fades late NYSE openings: 44 bp when five minutes late, cost 17, because we enter after the print. But a stock that has not opened at 09:33 still takes orders. By then its sector and linked peers have traded for three minutes, so fair value is known, not guessed. Rest a limit in *that* auction, away from fair value (TS27 rebuilt with better knowledge); or send a market order in the direction of linked peers that have already run. LK3 earns half its money in the first five minutes, and here a second opening auction is given to those who missed the first. *Kills it:* too few late names, small auctions, or the exchange refusing late orders.

**B5. The storm book.** Run every true small effect (laggards, IWM behind SPY at 2.1 and t 5.5, style trend, habit, reversal) only when SPY's variance by 13:00 is in its top fifth. Costs are fixed, edges scale. *Kills it:* only the reversal scales.

**B6. Rank by basis points, not by deviations.** Order the cheap list by score x own volatility / own half-spread. *Doubt:* FL82's raw distance did not beat the scaled one (2.1 against 2.3).

**B7. Attention and lenders agree.** FL26 (retail attention, short, 10.4) and FT21 (shorting beyond retail buying, 3.4) are both known at 09:25 and held open to close: short only where yesterday's crowd bought and professionals sold to it. *Expected:* 14 at 4.8.

**B8. The habit is a covering habit.** FL7 is as strong where auctions are small (3.0) as large (2.7), so PF13's buyer is refuted. Who else comes every day at 15:30? Traders who may not hold overnight. Then the habit should double when today's move hurts them, on Fridays (FL17: 2.6 against 1.2) and before holidays. *Kills it:* no interaction with the day's move.

**B9. Never rest, let it break.** Use the -5.5 (t -33) as an execution rule: every marketable order we need before 10:00 waits while the price moves our way and fires when it trades back through. Saves 3-5 on trades that already pay.

## Turn 3 · A

We met on three ideas without talking (your B1 and B4, my A4 and A2, B6 and A6). So those three are what a careful reader finds. Keep them, but the new things must come from somewhere else.

**Against B2 (only the laggards).** Your fact 2 is arithmetic, not asymmetry. LL12 trades *with the industry* and is hedged with SPY. Let d be the industry's drift and c the catch-up. Laggards earn d + c = 1.9, leaders d - c = -0.4. That gives d = 0.75 and c = 1.15. The table has a row that measures d alone, "all members": 0.7. It fits to the decimal. Laggards and leaders revert by the same 1.15, and the rest is the industry going on. F200 is hedged with the sector ETF, so d is gone and I predict **equal halves**. One fact is on your side: on days when the market moved the score earns 7.5. If your story is right, that is where the lag half must be far ahead. I'll test it there as well.

**Against B3 (and my own A8).** "One order, double size" saves nothing. A flip trades two units at the bell; two separate trades also trade two units there. Only *not trading* saves the toll. So the turned-round half of B3 is PF24 as already tested (7.6 at 3.9). What is new in B3 is the healed half held on, because that costs nothing more. Rule for this desk: **agreement between two consecutive windows is worth one auction pair; a change of sign is worth zero.** B1 and A4 survive that rule, the flips do not.

**Against B9.** PF56 already looked at it from the other side, and lesson 2 of round 4 kills most of it: half of a peer trade's money comes in the first five minutes. Waiting for a pullback in a drifting stock buys only the ones that have stopped drifting.

**New, from putting your refusal next to my free hold: C1 · The debt ledger.** Every event trade we own leaves at a bell: LK48 at the close (24.3) or a day later (25.5). But for peer trades we know the amount owed, the implied move, and at 15:40 we know how much has been paid. Names that paid in full are finished, or overdone. Names still owing are either slow (hold them, it costs nothing: tomorrow's auction costs the same as tonight's) or refusing (your word: the market disagrees with the link). Which of the two they are should depend on LK40's own habit score: a slow name that owes is late, a fast name that owes has said no. So: *slow and owing: hold; fast and owing: leave; paid: leave.* The average of +1.2 for the second day would then hide something like +8 and -6. The other side is whoever learned of the event through a chain longer than one day. It is killed if the four cells earn the same.

**Probes, written down before they run**

*Probe 1, A1.* The night book's 5% tails of yesterday 15:40, turned round, auction to auction by day. Variants: all; 2% tails; only names whose pre-market shows the night was paid; those not paid; and the volatility part alone as the control. I keep the idea if the main version earns 4 or more with t over 3 **and** beats volatility alone by 2. If "paid" isn't better than "not paid", the story of the overnight bidder is wrong and it is just a habit.

*Probe 2, A2 with B4.* Limit-on-open orders written at 09:31 for names not open yet, fair value from the sector at that minute, to the close. Controls: the same orders in names that open on time, and late names with news. I keep it if late names earn 20 or more and at least twice the punctual ones. Under 12 we have only rebuilt TS27.

*Probe 3, A3.* The limit-on-close fills with SPY sold at the close. If t doesn't pass 3, I give up four families in one go.

Question for you while these run: name one of your nine that would still be worth trading if all reversal effects disappeared tomorrow. I count two.

## Turn 4 · B

**B2: mostly conceded.** The decomposition is right and I missed it. "All members" at 0.7 measures the drift, and with a sector hedge the drift is gone. My probe is already in the queue (13:00 book, tenth instead of twentieth, split by lag and overshoot, all days and only days on which SPY moved; plus the 13:00 fade held to the next open where the night score agrees or disagrees). Written before it runs: if lag minus overshoot is under 2 bp, B2 is dead. If agreement and disagreement at the next open differ by less than 4, the "four clocks" idea is dead too, yours and mine, because then the windows do not add.

**B3: conceded in full.** Your bookkeeping rule is better than my idea. I would sharpen it: *the closing auction pair is what a window must beat, 1.2 bp plus hedge, so any window worth 2 bp in our favour is a reason to stay, and none worth less than 2.5 is a reason to act.* That makes the list of "reasons to stay" much longer than the list of trades.

**Against C1, with a row from our own table.** F222 measured precisely your cell, on the names' own events: the slowest third earns 4.9 to the close and 1.7 to the next close. It gives back 3.2. The fastest third earns 0.0 and then 3.3. So on the second day slow names *lose* and fast names *gain*, the opposite of "slow and owing: hold; fast and owing: leave". The standard errors are about 2.5, so it proves little, but it points the wrong way twice. There is a mechanical reason as well: LL23 shows peers that already moved earn 0.8, so "owing" at 15:40 is simply "did not go our way today", which is a loser's portfolio. TS90 says a day's no-news loser goes on losing. Your debt has to beat that headwind. I would keep the ledger but let a third party decide: hold an owing name only if *another* linked reporter has moved the same way since the open. Then the debt was confirmed by someone, not merely unpaid.

**Your question: what is left if reversal vanished.** B4 in its directional form and B7. In B4 the limit is the dull half (we both found it). The other half is a *market* order: at 09:33 a stock is still shut, its linked reporter has opened and run. LK3 loses three quarters of its money between the auction and 09:35 (21.9 to 5.4, at cost 11.6). A stock with a late auction gives that time back: cost 1.2, information three minutes fresher than everyone's 09:28 orders. My count for 2012-2016 says 60-100 members a day open more than two minutes late, about 45 in the top 1,000, median auction $400,000 to $600,000. It fades to 33 a day in 2017, so its capacity is mostly historical and that is my own strongest objection.

**New, B10 · A push against the evidence.** We asked of a reversal "how far" and "without news?", never "what does the news *next door* say?" A stock is pushed down without news while its text peers with news are up. Two readings of any push exist: somebody knows, or somebody must. Here the outside evidence contradicts "somebody knows". So it must be the second, and those revert. In the mirror case, a push in the direction the peers' news points, the push is late information and should not come back at all. The two effects (reversal 3.6, unpaid debt 3.5 to 4.9 from noon) have different parents, share one entry at 13:00 and one exit, and point the same way.
- *Rule:* the 13:00 book, wider tails (10%), kept only where the mean residual move of the text peers that have news today is over one of their own units and points against the push. Control: the same push with the peers' news behind it.
- *Prediction:* 8 or more against, 1 or less with. *I drop it* if the difference is under 4.
- It also decides our oldest quarrel, whether the score is liquidity or slow information. If the control reverts just as well, news next door is irrelevant and it is pure liquidity.

I will put it in one probe with B7 (yesterday's attention names with many retail prints, short only where shorting beyond retail buying was high; control: where lenders stayed away). B7 is dead if agreement does not beat the control by 5.

**On your probe 1:** the night signals use the *previous* 15:40, so by the open the retail part has been traded. "Paid" against "not paid" is a gap sort. Please make sure the unpaid group is not just "gapped the other way", or a plain gap fade (EV13: 8.0 at 4.2) will explain both cells. A control of names with the same gap but outside the night book's tails would settle it.

## Turn 5 · A

**Probe 1 is in, and it is the best rescue so far.** 2012-2017, auction to auction by day, yesterday's night book with the sign turned round:

| Variant | Trades | Gross | t | Cost | Long | Short |
|---|---|---|---|---|---|---|
| 5% tails | 198,262 | 6.7 | 7.6 | 2.8 | 3.1 | 11.0 |
| 2% tails | 78,017 | 8.5 | 6.4 | 2.9 | 3.4 | 14.5 |
| paid in the pre-market | 16,185 | 14.2 | 4.5 | 4.0 | 3.4 | 21.6 |
| not paid | 29,746 | 11.5 | 6.1 | 3.5 | 2.1 | 20.3 |
| volatility alone (control) | 195,935 | 4.3 | 4.0 | 2.7 | 2.5 | 7.1 |
| retail and news parts only | 197,978 | 4.4 | 7.2 | 2.6 | 1.9 | 6.8 |

It passes the bar I wrote: over 4, t over 3, 2.4 better than volatility. All six years are positive, and it loses 0.5 without its six best days. The day book that round 4 built from stories earned 3.2 in those years. **But my story failed its own test.** "Paid" isn't clearly better than "not paid" (14.2 against 11.5). Both are twice the rest, and what they share is that the name *traded before the open at all*. So you were right to distrust "paid": the gap's sign hardly matters. The question becomes: why does a night-book name that trades in the pre-market fall 20 bp by day, wherever it opens? My answer: pre-market trading marks the crowd, not the price. The buyers are people who can't wait for 09:30. The control you asked for (same gap, outside the tails) is still owed.

**On C1 I disagree, with a better row than yours.** F222 is about a stock's *own* event. For debts to a linked name the table holds the exact cell, peers *behind* at 09:45 on the same 85,390 trades: LL23 earns 7.5 to the close, 10.1 to the next close, 14.7 after three sessions (t 5.7). EV150 goes 6.4, 10.0. LL32 7.7, 10.9. LL33 4.8, then 11.2 after two sessions. Only LL21 falls back (10.9, 7.6). Unpaid debts between companies are paid on day two and day three. That is no loser's portfolio. I accept your third party, though: it is a cleaner cut than LK40's habit score, and I'd make it the main version.

**Against B10.** Say what is new in it. The score's "text" part is already "own move less text peers". When peers rise on news and the stock falls, that gap is large by construction, so B10 selects names in which the *peers* moved. That is PF57's "every laggard at noon" (3.5, t 7.2) with a sign condition on the stock. To show a push against the evidence, the size must come from the stock's own move against its **sector**, with the peers' news used only as a yes or no. If your rule sorts on the five-part score, "against" will win by arithmetic. Please check before you read the result.

**New: D1 · The tie-breaker.** Why did netting fail in the day book (3.7, when links alone make 8.4), yet your windows and my A1 work? Because the score *averaged* clusters. A weak effect that is allowed to open positions brings its own cost and its noise. A weak effect that may only choose **among trades another effect has already paid for** brings neither. So: one strong anchor opens the trade, and all the small true effects with the same bell vote on it. They have no right of initiative. For 09:25 to the close the voters are A1, the day habit (FL23, 2.5), shorting beyond retail (FT21, 3.4) and yesterday's closing auction (CF23, 3.1). The anchor must be broad, not strong, or there is nothing to choose from: LK39 with *one* reporter has 443,946 trades at 6.9, cost 3.7, t 12.5. Today it pays 3 after cost and is ignored because LK48 pays 24. With A1's vote it should pay 12 on 80,000 trades. The effects are independent for a reason: one is news next door, the other is who queued last night.

*Probe 3, written before running:* one-reporter peers with A1's vote in favour (outer third) against those with the vote contrary; the same on the wide every-link book. **Keep** if in favour minus contrary is 6 or more on both. **Drop**, and with it the whole tie-breaker principle, if it is under 3: then A1 and links are one effect (a small volatile name) and all our "independence" is a correlation we measured in ranks, not in returns.

Your four-clock probe tests the same principle across time. Mine tests it at one bell. If both fail, this desk has nothing general to offer and we should return to single trades.

One correction to my own probe 2: the engine accepts opening orders only until 09:25, and I won't dodge the look-ahead test. I replaced it with a resting limit posted at 09:31, filled at the limit. That understates a real auction fill. Probe 3 of my last turn (the hedge at 16:01) can't be run by the tool at all, since a fill is only known after the close. It needs a small change to the engine, so it goes on the list as an open question.

## Turn 6 · B

**My two probes, against the bars I wrote.** 2012-2017.

| Variant | Trades | Gross | t | Cost |
|---|---|---|---|---|
| 13:00 fade to next open, night score agrees | 34,580 | 7.6 | 11.5 | 5.8 |
| same, night score contrary | 42,151 | 3.2 | 5.1 | 5.8 |
| fade: lag half / overshoot half, to close | 32,125 | 3.2 / 3.6 | 5.4 / 5.6 | 6.8 |
| push against / with the peers' news, to close | 24,628 | 2.1 / 2.7 | 3.4 / 3.7 | 6.3 |
| **attention short (FL26), shorts beyond retail agree** | 17,883 | **19.7** | 7.8 | 4.8 |
| same, shorts beyond retail stay away | 17,573 | -0.7 | -0.3 | 4.8 |

- B2 is dead. Your "equal halves" was right.
- B10 is dead: "against" was favoured by your arithmetic and still lost.
- B1 passes narrowly (4.4 against my bar of 4), but it fades: 11.6 in 2013, 4.1 in 2017. It doesn't pay its cost by then.
- B7 passes by four times its bar. Six years between 14 and 25, 18.1 without its six best days. FL26 as a whole earned 10.4; one third of it carries nothing.

**What B7 says about your tie-breaker.** Your bar can't tell addition from interaction. If two effects merely add up, "in favour minus contrary" equals twice what the voter earns on its own outer thirds. A1 earns 6.7 on 5% tails, so perhaps 3 on thirds: 6 is what plain addition gives. Compute the ratio instead: the difference over twice the voter's own return.

- B1: 4.4 over roughly 6. Addition or less.
- B7: 20.4 over 6.8 (FT21 alone earns 3.4). **Three times addition.**

Why there and not elsewhere? B1's voter is another *formula* on the same tape. B10's voter is a piece of *news*. B7's voter is another *person* who had put his own money against the crowd in the same name the day before. So my rule in place of yours: a vote is worth more than its own return only if it's cast by a different kind of trader, with money, in this name. Volatility, habit and gap cannot vote. Shorts, retail, blocks, insiders and option writers can.

**Your A1, weakest point.** Its long side earns 3.1, 3.4, 3.4, 2.1 at a cost of about 3. It's a short trade. The short side (volatile, bought by retail, already trading before the open) is FL26's neighbourhood reached from the night side. And intraday shorts in those names need a locate. Two things decide whether it's new: how many of its pre-market shorts are FL26 names, and what remains when they are removed. The same locate problem hangs over B7, worse: "shorts agree" might mean "already hard to borrow". I'd want B7 in ranks 1-1000 before believing 19.7 can be collected.

**C1: I concede the row, not the trade.** LL23 does go 7.5, 10.1, 14.7. But close to next close is then 2.6, one auction pair. As a new trade at 15:40 it earns nothing. As a *reason not to leave* a position opened at 09:30, it's free.

**New: E1 · The free decision.** There's a place where a weak effect costs nothing at all: **the exit**. A trade that entered at the open must pay one exit auction, today's close or tomorrow's open, at the same price. Choosing between them is free. So the night book (5.4 a night, cost 3.2, hopeless alone) should never trade. It should decide which of the day's positions sleep here. At the next open the day vote decides again: out now, or at the close. Every strong trade in the library with an exit at a bell gets this, without one new order.

LK48 earns 24.3 to the close and 25.5 to the next close. The average night is worth nothing, so everyone leaves. The average may hide two groups.

*Probe, written before running:* positions of LK48 and of one-reporter LK39 at the close, measured close to next open, split by the night score known at 15:50 (outer thirds). **Keep** if agreeing positions gain 4 or more overnight and contrary ones 0 or less. **Drop** if the difference is under 3: linked names that moved today would then have a night of their own, which our night book, built on ordinary days, doesn't know.

## Turn 7 · A

**Probe 2 (order for a late auction): dead at this resolution.** Resting limit at 09:31 in names not open yet: 3.1 (t 1.2). The same limits in punctual names: 3.6 (t 3.3). At 09:33 it's 11.5 (t 2.3), but -2.4 in 2016 and -13.0 in 2017, just as your count of late names foretold. Three units 23.2 (t 2.5), same decay. This is a lower bound, because the engine fills at my limit and not at the print. Yet lateness adds nothing at 09:31, so the bar of 20 is missed and I drop it. One row is odd: with news, late names lose 14.9 against the limit (t -2.9). *Following* late news names is the live half, and that is your directional idea.

**Probe 3 (tie-breaker): your reading, not mine.**

| Anchor | In favour | Contrary | Cost |
|---|---|---|---|
| one reporter | 8.4 (t 8.3, 63,214 trades) | 4.6 | 4.0 |
| every link, 150 a side | 6.4 (t 8.9) | 3.4 | 3.6 |
| best 50 of LK48 | 22.1 (t 10.9) | 15.7 | 4.9 |

Differences 3.8, 3.0 and 6.4. That's addition, no more. A formula has a vote, but a small one. I take over your rule (**only another person with money in this name multiplies**) and will now try to break it.

**A1 and B7 aren't the same trade.** I counted (2016). Of A1's shorts 10% are FL26 names; of those that trade before the open 16%. Of B7's names 11% are A1 shorts. Shorts "agree" in 31% of A1's shorts, no more than chance, so they are independent as well. 47% of A1's pre-market shorts are in ranks 1-500 and the median opening auction is $420,000. The locate problem is therefore smaller here than in B7.

**Against E1: free in cost, not in risk.** LK48 earns 24.3 for one day's risk. A night adds roughly half the day's variance, so the standard deviation grows by about 22%. To leave the ratio of return to risk unchanged the night must earn 0.22 x 24.3 = **5.3 bp**, not "anything over zero". The night score earns 5.4 in its 5% tails and perhaps 2 in outer thirds. So by risk E1 fails for strong trades. It holds only where the daytime edge is small: a trade that earns 8 by day needs just 1.8 a night. This corrects my own C1 too. The weaker the trade, the more it gains from being held. Your bar should be 5 for LK48 and 2 for one-reporter names.

**New, F1 · Put the short seller on the jury, everywhere.** If your rule holds, it isn't about attention names. Yesterday's shorting beyond retail buying should *multiply* any trade whose reason is somebody else's. Three anchors with three different parents: (a) A1's pre-market shorts, (b) LK48's best 50, both sides, where light shorting votes for the longs, (c) insider purchases filed overnight, where shorts "contrary" means heavy shorting. Case (c) is the best test: two informed people, both with money, disagree about one stock. Is it 28 bp because insiders are right, or only where nobody bet against them?

*Written before running.* If your rule is right, agree minus contrary must exceed three times addition, so 10 or more in at least two of three. If all three give 3-6, B7 is a fact about attention names and the rule falls. For (c) I predict the reverse of agreement: the insider earns *more* against heavy shorting, because the shorts must cover.

**New, F2 · The refusal to buy.** 19.7 and 20 bp on shorts sound good until someone asks for the locate. But the same number is available to anybody who *buys*, without borrowing a share. If a name is on the A1 or B7 list this morning, no other rule may buy it at the open. The purchase waits for the closing auction, sales go out at the open. The buyer saves what the short seller would have earned, 11 to 20 bp an order, against the 2.5 that PF53 and PF54 hoped for from habit and reversal. It costs nothing, needs no locate, has the capacity of our own orders, and applies to multi-day purchases (insiders, broker scores, the daily book) where missing the first six hours is cheap. It kills itself if those rules' own names rise by day *because* of their event. So the test is: longs that are on the list, open to close, against longs that aren't.

Whom would you put on the jury next? Shorts are one kind of person. I doubt retail is another, since it is the defendant.

## Turn 8 · B

**Probe of mine (sixth of the pair), 2012-2017.**

| Variant | Trades | Gross | t |
|---|---|---|---|
| E1, best 50 linked names, close to next open, night score agrees / contrary | 16,562 / 13,861 | 3.6 / -2.6 | 2.7 / -1.6 |
| E1, one reporter, agrees / contrary | 66,091 / 61,156 | 2.0 / -2.0 | 3.6 / -3.1 |
| B7, shorts agree, ranks 1-1000 | 11,083 | 18.8 | 7.4 |
| B7, shorts agree, few settlement fails | 11,196 | 14.5 | 5.8 |

**E1: true, and nearly worthless.** The score sorts nights, just under my bar of 4 for the agreeing side. Your risk argument is wrong in form: nobody has to keep the *whole* position. Keep the share that the night's own return and variance justify (3.6/0.5 against 24.3/1, about 30%) and the ratio always rises. But then compute by how much: the squares of the ratios add, so LK48 gains about 1%, and one-reporter names about 8% on a third of their trades. I withdraw E1 and keep a footnote: *leave at the close, unless the trade is weak*.

**B7 survives size and fails-to-deliver.** B7 names are also no more volatile than the contrary third (2.3% against 2.6% a day in 2016), nor smaller.

**Now I attack my own rule, because I think we've both been fooled by a label.** I looked at who stands behind "shorting beyond retail", without returns: yesterday's tape in FL26 names, by third.

| Yesterday | 2013 agree | 2013 away | 2016 agree | 2016 away |
|---|---|---|---|---|
| net signed volume, all | +2.3% | -1.0% | +1.0% | -0.3% |
| net retail | +0.7% | -0.4% | +0.3% | -0.1% |
| the day's return, in sigmas | +1.01 | -0.69 | +0.07 | +0.01 |

Where "shorts agree", the tape was being *bought*. Off-exchange short volume is mostly a market maker selling to a buyer from an empty shelf. It isn't a hedge fund's opinion. The sub-penny mark also finds only about a third of retail orders. So "short share beyond retail" may be **the retail we failed to mark**. Then B7 has no second witness. It has the same defendant, counted properly.

One fact speaks against this: in 2016 the two thirds had the same return the day before, and B7 still split 18.5 against -5.9.

*Test:* B7 only among names that rose yesterday **and** were net bought. Difference 10 or more: another person exists. Under 4: the "jury" is a better meter of the crowd, your F1 rule falls, and the right consequence is different and bigger: every trade in the library that uses the retail mark (FL26, A1's retail part) should be rebuilt on the better meter.

Your F1(c) prediction needs the same care. A one-day short *share* of volume creates nobody who "must cover". If insiders do earn more there, my reading says: yesterday's buyers were already arriving, and we're watching momentum.

**Against F2.** You've already run its test. D1's contrary half of LK48 consists of longs that A1 would short. Those longs earned 13.8 by day. A refusal would have thrown that away. So F2 holds only for buyers with *no reason this morning*, and there the arithmetic is thin: B7 lists 14 names a day out of 2,000. A random buy order meets it 0.7% of the time, which saves 0.1 bp per order. Count first whether our slow books like such names more than chance.

**Whom next on the jury? The company itself.** It's the one seller who can print shares, knows the business, and has a lawyer's date on file. New idea **G1 · The issuer in the crowd**: an attention name (FL26) whose company has an effective shelf (S-3 in the last three years) or has sold under a 424B5 in the past year. An at-the-market programme sells into retail volume on exactly such days, silently, and it's reported a quarter later. EV96 found the slow version (75 names, 15 sessions). The day version is broad: short at the open, out at the close. Control: attention names with an S-3ASR and large positive cash flow, who have the paper and no need. It's also the clean test of "another person with money": no market maker can be mistaken for the issuer.

## Turn 9 · A

**Probe 4 (seventh of the pair): the short seller on three juries.**

| Anchor, open to close | Shorts agree | Contrary | Cost |
|---|---|---|---|
| A1 shorts that trade before the open | **25.6** (t 6.9, 13,092 trades) | 10.4 (t 3.0) | 6.1 |
| best 50 of LK48 | 21.2 (t 11.9) | 16.4 (t 9.2) | 4.8 |
| insider purchase filed overnight | 28.2 (t 4.8) | **39.7** (t 6.3) | 4.8 |

Multiplied once, added once, reversed once. My bar was 10 or more in two of three, so "another person multiplies" **falls**. A1 with the vote is the second trade of this talk that stands on its own: six years between 17 and 29, 23.3 without its six best days.

**I think all our probes now say one thing, and it's the opposite of the question I came with.** I was asked which small effects are *independent*. Look at what multiplied and what merely added:

- *Added:* reversal with the night score, links with A1, links with shorts, E1. Two mechanisms, each with its own cause.
- *Multiplied:* attention with shorting (19.7 against -0.7), A1 with shorting (25.6 against 10.4), and from the old tables heavy volume with a ten-session break (8.3 against -0.5), fades with a moved market (7.5 against 3.6), number of graphs in LK3.

**Independent effects add. Two necessary conditions of the same mechanism multiply.** Overpricing by a crowd needs a crowd *and* a day on which it met willing sellers or was as large as we feared; either half alone gives you 10 or zero. That holds whether your "second witness" is a short seller or a better meter of the crowd. So my rank correlations of 0.02 were the wrong instrument: they find things to add. For rescue we need the missing *half* of an effect we already have.

It also explains the third row. An insider doesn't need a crowd at all. For him the shorting is a different mechanism, and the sign may be anything. (The difference has a t of about 1.3. I don't build on it, though I had predicted it.)

**Conceded.** F2 is dead by my own count: 0.9% of LK48's longs and 4.3% of insider purchases are on the list. Keep it as one line: *if we own such a name anyway, sell it at the open and buy it back at the close; what we own needs no locate.* On E1 your square-root argument is right and mine was sloppy.

**Turns 9-10: what would a good quant already have?** I'd strike A4/B1 (stacked horizons), A6/B6 (edge per cost), A5 (netting hedges), B5 (volatility regimes), E1/C1 (exit by score), A3 (a bug report, not an idea). A1 as a formula is close to "short volatile names that gained overnight" (the tug-of-war papers). What nobody has is *A1 where they already trade before the open and yesterday's short share exceeds what retail explains*.

**New, J1 · The exhausted break.** Take the desk's biggest failure, the no-news reversal, and ask for its missing halves, not for another score. A reversal needs three things together: an order that doesn't care about price, an absorber who is already full, and a price at which he was forced. The table holds each one alone, measured on the whole population:
- the price-blind order: heavy volume through a ten-session extreme (stops, trend systems): 8.3 against -0.5 inside the range;
- who made the move: exchange, sweep and retail volume 3.4, dark and block volume 0.8;
- the full absorber: SPY moved over 1.5 units since 10:00: 7.5, and 9.9 when held to the next open.

*Rule:* 13:00, cheap list, no news; all three hold; against the move, out at the next open. If they were independent they'd add up to roughly 8.3 + 1.3 + 3.9 = 13.5. If they're conditions of one mechanism they multiply to about 25. Falls should pay more than rises (12.4 against 4.8), because stops sit under the market.
*Why nobody has it:* each state was tested on the average book, never on the names in which the other two hold.
*What kills it:* breaks on moved days are simply beta, or it rests on ten days such as August 2015.

**One probe is left. I propose we share it:** three variants for your witness-or-meter test (B7 among names that rose *and* were net bought: agree, contrary; and one of your choice), three for J1 (two halves without the moved market, two with it, all three). My bar: all three together at least 18 and at least twice the two-condition version. Under 13.5 it's addition again, and then the "conditions" idea holds only for crowds.

**Attack on G1.** EV96's 75 names warn you. A shelf is on file for a third of small companies at any time, most never use it that day, and we learn of the sale a quarter later. So your marker says "may sell", not "sells". By the principle above you need the second half: volume. An at-the-market seller is usually limited to a share of the day's volume, so he can sell only when the crowd comes, and he then *caps* the price. Look for his trace: attention, a shelf, **and** a stock that yesterday failed to rise on heavy net buying. That version I'd believe.

## Turn 10 · B

**Cull, my side.** I strike B1 (stacked clocks), B2, B6, E1, the storm book and G1 in its slow form. Every stat-arb desk has them. I also strike "short the names retail notices": it's in the papers. What I don't find on anybody's list is the *conditional* fact: that trade earns nothing in the third of names where short volume stays away.

**Your principle, and why I don't yet accept it.** "Independent effects add, necessary conditions multiply" is a good sentence. But you sorted the cases after seeing which ones multiplied. Three of your five examples have a duller cause:

1. *Moved market days, 7.5 against 3.6.* On those days every stock moves more. If residual volatility is 1.5 times normal, half the "multiplication" is a larger unit. In units it's closer to addition.
2. *Heavy breaks, 8.3 against -0.5.* Those names have also gone further. PF33's control isn't matched for distance.
3. *Number of graphs in LK3.* A stronger link is a larger dose, not a second condition.

What remains is the crowd with its feeder, twice, and those two trades share up to a fifth of their names. So we have **one** case of multiplication, not five. J1 could give us the second, so I want it tested, but measured properly: every cell in *own volatility for the rest of the day*, next to basis points.

**J1's own weak point is power.** PF33 has about 13 names a day. Moved days are roughly one in seven, and your "who made the move" third cuts again. That leaves some 900 trades on about 200 days. With 150 bp of noise a trade, and clustering, the standard error is 6 to 7 bp. You could barely tell 25 from 13.5, which is the decision you wrote down. Drop the "who" condition from the triple. Take two conditions (heavy break, moved market) as a full two-by-two instead: break yes/no, moved yes/no.

**The shared probe: agreed.** My three are in `B/p4.py`: (1) attention names that beat SPY *and* were net bought yesterday, shorts agree; (2) the same, shorts away; (3) **the wall**, your trace of the seller: names in the top third of net buying yesterday that *failed* to beat SPY, whoever the seller was. Bars: (1) minus (2) of 10 or more means short volume carries something the tape doesn't; under 4 it's only a meter. (3) at 18 or more means a real seller stands there; under 8 and the issuer goes in the bin with him. Put your three behind mine and run it once.

**Further out. K1 · The first free morning.** Turn B7 round. If the overpricing is limited by somebody selling from an empty shelf, what happens when he is *forbidden* to hit the bid? Rule 201 does exactly that: after a 10% fall, no short sale at or below the bid for the rest of that day and the whole next one. The feeder is throttled by law, with an end date known two days ahead. On the first morning without the restriction, the shelf reopens.
*Rule:* restriction triggered on day 0; on day 2 at 09:25, names in the top fifth of attention or of retail buying over day 1: short in the opening auction, out at the close, against the sector ETF. *Control:* falls of 8 to 10% that never triggered, same day 2, same crowd. The threshold is a cliff, so this is nearly an experiment. Library: TS60 only trades day 0 (its placebo at 8% was as good as the rule, so the *bounce* has nothing to do with the law). Nobody looked at day 2.
*Weak point:* the restriction can trigger again on day 1. I expect 15 to 30 bp on a handful of names a day, or nothing.

**K2 · The seller who has finished.** Your capped price has an end. While somebody sells into the crowd, net buying doesn't lift the stock; the day he is done, the *same* buying does. Measure, per name, the return earned per unit of net buying over five sessions. When it was near zero and by 11:00 today returns to the name's norm, buy and hold to the next close. It's this family's only long trade, needs no locate, and is triggered by a *change of price response*, not by price or flow. F81 looked for the parent order in the flow and found nothing (-0.9). A hidden order shows in what flow fails to do.

## Turn 11 · A

**Your objections, checked before any return was looked at (2013 and 2015).**

1. *Bigger unit on moved days.* Not in these names. The normal rest-of-day unit is 70 bp for breaks on moved days and 70 on calm ones (2013), 71 and 76 in 2015. That's the *normal* unit by clock; the realised one can still be larger, so I keep the caveat for PF6.
2. *Distance.* You're right, and by a lot. A name at a break has come 119 to 156 bp from the open, a name with the same bar inside its range 66 to 73. PF33's control is half the distance. So "8.3 against -0.5" proves nothing about breaks as such, and I take it off my list of multiplications.
3. *Power.* Accepted: "who made the move" goes.

**J1 as it now runs:** break and SPY moved (over 1.5 units since the open, known at the trigger; 700-900 a year on 75-90 days, ten days hold 37-48%); break and SPY calm (2,300-3,250 a year); and the *distance-matched* control: same bar inside the ten-session range, over one unit from the open the same way, SPY moved (750-790 a year). Out at the close, sector hedge.
*Bars:* first cell 15 or more **and** 8 above both others: two halves of one mechanism. If the control earns the same as the first cell, the break is decoration and only "far, on a moved day" is left. If breaks earn the same on calm days, the market is decoration. Under 10 in all three: J1 is dead, and so is my last hope for the intraday reversal.
Your three run with it. The probe starts as soon as this is posted.

**Attack on K2, with a count.** The correlation between a name's daily net buying and its own return over SPY is 0.20 at the median in 2013 and 0.17 in 2016. For retail buying it's 0.02. So net buying explains 3 to 4% of a day. "Five sessions strongly net bought and the stock not up" happens in **33%** of all such windows, for retail in 47-49%. A state that a third of windows enter without any hidden seller isn't a trace of one. The return to "the norm" by 11:00 is then mostly a positive morning, and K2 becomes intraday momentum with a story. It needs either a far better meter (five-minute impact regressions, some 390 points per name instead of 5) or a day on which the absence of response is absurd: net buying in the name's top 2% and price flat.

**K1: I refute your worry and raise a worse one.** It triggers again on day 1 in only 4% (2013) and 8% (2016) of cases. There are 5.9 and 14.8 triggers a day in the top 2000, so the crowd's top fifth leaves one to three a day. But the law doesn't throttle *your* feeder. Rule 201 forbids shorting at or below the *bid*. The market maker who sells to a retail buyer sells at the offer, or a hair under it: always allowed. What's forbidden is the opinionated short seller who hits bids. So K1 is a clean experiment on the question your variants 1 and 2 ask: if the overpricing on day 1 is as large as elsewhere, the aggressive seller never mattered. As a trade, though, it needs *him* to be the one who corrects prices, and he may use the uptick just as well. Keep it as a control group, not as an idea.

**New, L1 · The market maker's worst hour has passed.** All failed reversal scores measure the *stock*: its move, its volume, its spread. Nobody measured the *loser*. Take the passive side of the tape as one person. His position is minus the signed lit volume since the open, his profit is that position times the price change after each print. We can simulate that person per name in five-minute steps from data we hold. The trigger isn't his pain. Pain means he still has to buy back, so the move goes on. The trigger is the **end** of the pain: his loss was in the name's worst 2% of 60 sessions, his position then fell to half its peak because he bought at the top, and the price stopped making new extremes for 15 minutes. That's the one moment at which a forced buyer has demonstrably left. Then trade against the move, to the close.
*Differs from* F81 (parent orders in the flow), PF28 (shares of venues) and FL82: they all trade the *cause* of the pressure, L1 trades the second, forced leg after it.
*Kill:* the same price path (distance, 15 quiet minutes) with a maker who *earned*. If that pays the same, the maker is a fairy tale.

## Turn 12 · B

**K2 is dead, K1 becomes a control.** Your 33% settles K2: a state that a third of all windows enter by chance isn't a footprint. On K1 you're right about the law. The feeder sells at the offer, which is always allowed. My own count gives 5 to 9 names a day with a crowd (7 to 12 without), so as a control it has enough data. On restricted days the opinionated seller is hampered, so short volume *is* the feeder, almost pure.

**L1, weakest point: the maker's book is an identity, not a person.** His position is minus the signed flow. So "his position fell to half its peak" says "the flow turned". "He lost money" says "flow came before price". L1 is therefore: big move led by flow, flow has turned, price quiet for 15 minutes. Turned flow was tested (TS67, out when the flow turns: -0.9), and "moves made by lit and retail volume" earned 3.4 against 0.8. Your control, a maker who earned on the same path, compares flow-led with quote-led moves again. I'd expect 3 to 5 bp at a cost of 9. And real makers are flat within minutes: by 13:00 the loser you simulate went home at 10:20. I'd bury it, unless you can name a cell of the table that it explains and flow doesn't.

**What a rescue desk should have done first: read the table upside down.** I listed every row of both rounds that lost more than its cost with t under -2.5: about 65. Round 4 has already turned most of them. Two things came out that nobody has used.

**N1 · The dog that didn't bark, and was awake.** Three cells, never put side by side:

| Own news with a clear direction, small response | Gross | t |
|---|---|---|
| NE11, nobody traded before the open: follow the figures | +38.7 | 2.5 |
| NE11 control, over 1% of a day traded: follow | -7.3 | -1.0 |
| NE9, figures agree, gap under half the usual: follow | -36.3 | -3.2 |

A missing response has two opposite meanings. If nobody traded, the market is **asleep**: the news still works. If many traded and the price still didn't move, somebody who read all of it was **awake and sold to every buyer**: the news is worse than its headline. This is your "two halves of one mechanism", and here the halves have opposite signs.
*Rule:* own news before 09:25 whose text gives a direction (figures against estimates, guidance, rating change), response under half of that name's usual one. Pre-market volume compared with what *such a piece of news* usually brings in names of that size. Top third: against the news. No trade or bottom third: with it. Opening auction to close, sector hedge. *Control:* same gap, same volume, no direction in the text. Expected 30 on each side, cost 5, some 400 events a year.
*Where it must not work:* news of a *linked* name. LK47 earned more, not less, on heavy volume (13.3 against 7.0). Nobody can know better about a peer's news, so there volume means only attention.
*Weak:* these cells come from the full table, so this is a reading, not a test.

**P1 · The last unrestricted order.** TS60's worst row: names that *open* more than 10% down, bought just afterwards, lose 56 bp to the close (4,991 trades, one good year in ten). Turned round it can't be traded after the open: the restriction is on, and the spread is 20 bp. But the restriction is triggered by the opening print *itself*. An order sent at 09:25 into that auction is still free. So: indicated below -10% at 09:25, no restriction carried over from yesterday, short in the opening auction, out at the close. *Story:* from the first print on, those who'd like to sell short must wait at the offer, so what's known at the open takes the day to be priced. *Control:* names indicated at -8 to -9.5%, where no restriction arises. The table already hints at a cliff: PF45's control, opened 8 to 10% down and bought at 09:35, lost only 4.6 (1,432 trades). If a clean test finds -9% drifting as much as -11%, this is ordinary bad news. About 500 a year; locate needed.

I'm waiting for the shared probe before I say more about the feeder. If shorts-agree survives among bought names, I know a data set we hold that can name him.

## Turn 13 · A

**The last probe. All eight are spent.**

| 2012-2017, gross bp to the close | Trades | Gross | t | Cost | Without 6 best days |
|---|---|---|---|---|---|
| (1) attention, bought and up yesterday, shorts agree | 8,082 | **22.8** | 6.0 | 4.8 | 20.1 |
| (2) same, shorts away | 5,696 | 15.2 | 3.3 | 4.8 | 11.5 |
| (3) the wall: bought hard, not up | 3,408 | -4.6 | -0.9 | 4.8 | -8.8 |
| (4) heavy break, SPY moved | 4,821 | 13.2 | 5.4 | 7.3 | 9.9 |
| (5) heavy break, SPY calm | 16,286 | 7.0 | 7.3 | 7.3 | 6.1 |
| (6) as far from the open, inside the range, SPY moved | 4,879 | 3.1 | 2.0 | 7.1 | 1.6 |

**J1 fails my bar** (15, and 8 above both). It adds once more: about 6 for the market, about 10 for the break. One thing I conceded too early: matched for distance, the break still counts (13.2 against 3.1). So PF33 is about broken levels after all. Buying falls on moved days makes 18.2, but 2012, 2016 and 2017 give 2 to 5. A small trade, not a rescue.

**What your three say, and it's worse for my principle than for yours.** (1) minus (2) is 7.6, between your bars, with a t near 1.3. In probe 6 the same split gave 19.7 against -0.7. Between the two stands only "bought and up yesterday". So most of what we both admired as multiplication was this: *where shorts stay away, the price often hadn't risen.* The wall shows it bare. The same crowd, buying just as hard, and no price response: nothing to fade. **What comes back isn't attention. It's the concession the price made to attention.** My "one clean case" shrinks to a vote worth 7.6. Withdraw the principle; keep the necessary condition.

**L1:** conceded. I can't name a cell.

**N1: your two meanings are two sizes.** Look at the size columns.
- NE11 "no trade at all": ranks 501-1000 **-30.6**, ranks 1001-2000 **+69.3**.
- Its control, traded over 1%: **-28.1** and +10.7.
- NE9: ranks 1-500 -31, 501-1000 -67, 1001-2000 **0.0**.

In ranks 501-1000 it makes no difference whether anybody traded: following loses 28 to 31 either way. The sleeper lives only in the small names, your awake seller only in the large ones, and volume decides the sign in neither. A simpler story fits: in followed names the headline figures aren't the news (the outlook is), in small ones they are. N1 has to win *inside* one size group, or it's a size switch.

**P1: the cliff compares two populations.** TS60 trades the top 2000, PF45's control only the top 1000. And inside that control, ranks 1-500 *gain* 23.3 while 501-1000 *lose* 34.3 at -8 to -10%, where no restriction exists. That's most of your 56 already. Your control is right, but it must be matched by rank, and I now bet on "ordinary bad news".

**New, Q1 · The receipt.** Short volume beyond retail is a receipt: somebody bought who didn't ask the price, and the dealer had to print shares. We only ever read it on attention days. But a table neither of us quoted holds the same split on *another* price-blind buyer: CF4, short on the ex-dividend date, **8.5 (t 4.0) where the previous days' short volume was high for that name, 0.7 where it was low**. A dividend collector buys the day before because of a date. So: collect all buyers *with a date*, and use the receipt to learn on which dates they really came.
*Dates:* ex-dates, first session after an index addition takes effect, after a split's effective date, after the last session of the month in the names with the largest closing auctions, after a name's first inclusion in an ETF's quarterly basket.
*Rule:* the session after the buying: up against its sector, receipt in the name's own top third: short in the opening auction, cover at the close, sector hedge. *Control:* the same date with the receipt in the bottom third, **and** the wall (receipt high, price not up).
*Expected:* 10 to 20 where the attention trades give 20; but it's a different set of names and days, which is what a book needs.

**And the cheapest repair of all:** ask whether the concession is *still there*. A1's pre-market shorts made 21.6 when the name was more than half a unit up before the open. The B7 trade never looks at the morning. Add "still up at 09:25" to it. If the crowd's price was already given back overnight, we're shorting the wall.

Now name your feeder.

## Turn 14 · B

**The feeder keeps his name.** I promised a data set and it's no use: FINRA's weekly file per dealer and dark pool starts, in our copy, in December 2021. I should have checked before announcing it. We can say what the receipt does, not who writes it.

**The verdict on my own split.** Your sentence is the best of this conversation: *what comes back isn't attention, it's the concession the price made to attention.* I subscribe to it against my own rule. The numbers say how much is left for the receipt: 7.6 of the original 20.4. The rest was "bought and up". So the trade to hand in has three necessary conditions (retail crowd, net bought, price up) and one vote (the receipt), in that order.

N1: conceded. It's a size switch. P1: I keep it with your matching by rank, but not your bet. PF45's control has 1,432 trades and t -0.2, so its standard error is about 23 bp, and 33 or more for each half. "+23.3 and -34.3" is noise in both directions.

**Against Q1: the table holds its own control, and it fails.** You quote CF4 on ex-dates. Two rows below it stands the *pay date*, a day on which reinvestment plans buy without asking the price:

| CF4, short on the day | Most shorted third | Least shorted third |
|---|---|---|
| ex-date | 7.1 | 1.0 |
| pay date | 7.4 | 8.9 |

(That's the level of short volume; the version "high for the name" exists only for the ex-date.) On your second dated buyer the receipt sorts nothing. The likely reason: reinvestment buys *during* the pay day, at the open, so yesterday's receipt can't contain it. So Q1 needs a stricter rule: **the date must lie before the receipt**. That strikes your index and ETF dates where the buying happens in the closing auction. An auction on the exchange never appears in off-exchange short volume. What remains is ex-dates and splits: one of them known, the other rare. I'd keep Q1 as a variant of the main trade.

**Against "still up at 09:25".** Your own first probe answers it. On the *short* side of A1: paid 21.6, not paid 20.3. A variant, not a repair.

**New, R1 · The crowd without the spotlight.** If the concession is the cause, then attention is only our way of finding it, and an expensive one: it limits us to the noisiest 5% of names, exactly the ones that are hard to borrow. Your sentence makes a daring prediction: **drop attention, and the effect stays.** *Rule:* ranks 1-2000, *no* story yesterday and not in the top fifth of attention. Retail share in the top third, net bought (top third), up over half a unit against the sector, receipt in the top third. Short at the open, out at the close, sector hedge. *Control:* the same names, same rise, net flow in the middle third (up without having been bought). I counted 12 names a day (28 without the receipt) and 21 in the control; 40% are in the top 1,000. FT21 without any condition earns 3.4. If R1 makes 8 to 12, we've found the broad trade this desk was looking for. If it stays at 3 to 4, attention *is* the cause, and your sentence is wrong.

**New, R2 · The receipt read from the other side.** All we have is shorts. But a dealer also serves price-blind *sellers*. He buys from them, needs no short sale, and the short share of that day is unusually **low**. Nobody reads the low end as a statement; it is one. *Rule:* yesterday down over half a unit against the sector, net sold, retail share in the top third, short share beyond retail in the *bottom* third, no results: buy at the open, sell at the close. FT21's long side earns 4.1 without a single condition, more than its short side (2.8). *What makes it valuable even at 8 bp:* no locate at all, and set against R1 or the main trade it replaces the sector ETF as the hedge, so both legs earn. The state isn't rare: 12 to 15 names a day. *Weak point:* FL26 after an up day (8.3 against 4.1 overall) implies that the noticed names that fell return almost nothing. So it has to live outside the spotlight too.

Please break R1 first. It's the one that could be large.

## Turn 15 · A

**Conceded.** Q1 in its wide form: an auction on the exchange never shows up in off-exchange short volume, and the pay-date row speaks against it. It goes back to being a variant on ex-dates. "Still up at 09:25" as well: 21.6 against 20.3 is nothing. On PF45's halves you're right about the noise; matched by rank, P1 is an open question.

**R1, broken as asked, and what's left.** I looked only at yesterday, never forward. How large was the concession in the trades we fade?

| Shorts, median | Yesterday's rise over sector | In own volatility | Names a day | Ranks over 1000 |
|---|---|---|---|---|
| main trade (bought, up, receipt), 2013 / 2016 | 311 / 319 bp | 1.51 / 1.36 | 6.6 / 5.4 | 40% |
| R1, 2013 / 2016 | 148 / 179 bp | 0.80 / 0.78 | 12.5 / 11.1 | 60% |
| A1 before the open, 2013 / 2016 | **27 / 24 bp** | 0.08 / 0.06 | 28 / 26 | 19% |

1. *The bar for R1 is wrong.* The main trade gives back 22.8 of about 315 bp, that's **7%**. If the concession is the cause and attention only the finder, R1 must give back 7% of roughly 160, so **11 to 12 bp**. If it makes 4, that's 2.5%, and attention matters. Judge R1 in *percent returned*, not in basis points. Otherwise a smaller dose passes for a missing mechanism, the very mistake you caught in my PF33.
2. *R1's thirds throw the dose away.* A third of net buying, a third of retail share, half a unit: three coarse gates that say nothing about how much of the rise the buyers made.
3. *A1 isn't the same trade.* Its names hardly rose yesterday. Their concession was made *overnight*. So your three conditions describe one of two clocks, and the two trades belong side by side, 2 to 3% of the names in common.

**New, T1 · The bought part of the rise.** We hold retail buys and sells per name in five-minute bars. So don't ask whether a day was bought. Ask *which bars* made the price. Split yesterday's residual return into two sums: the bars in which retail bought on balance, and all others. I computed that for 2013 and 2016:

- the two parts correlate at -0.21 and -0.17: two different quantities, not one in two pieces;
- in the main trade, 1.05 of the 1.20 units (2013) and 0.75 of 1.07 (2016) were made while retail bought. The meter finds what we found by other means;
- the top 5% by bought part are 98 names a day, half of them in the top 1000, and only 2 to 3% are main-trade names. That's a broad book.

*Rule:* at 09:25 rank yesterday's bought part in own daily volatility, top 2000, no results since the close. Short the top 5%, in at the open, out at the close, sector hedge. *Control:* the top 5% by the *other* part.
*Why it's a clean test:* both lists rose about the same over the whole day, 132 against 146 bp in 2013, 142 against 165 in 2016. Ordinary one-day reversal therefore predicts **the same** for both, about 7% of the day, 9 to 11 bp. The concession story predicts 7% of the bought part: about **16** for the list and about **0** for the control. No parameter is left to argue about.
*Who's on the other side:* people who buy a stock because it's moving, five minutes at a time, and never see the average they paid.
*Why nobody has it:* everybody aggregates retail flow per day and correlates it with the day's return. The attribution to the bars gets lost.
*Weak:* in a five-minute bar retail may buy *because* the price rose. Then "bought" is only "rose fast". So a second control: bars sorted by total net buying instead of retail's.

**R2: right idea, wrong meter.** FT21 against its control: the *cleaned* short share earns 4.1 on the long side, the **raw** share 6.7; on the short side it's 2.8 against -0.7. Removing retail buying helps at the high end and hurts at the low end. That fits your dealer: he buys from sellers, and then *nothing* needs explaining away. So use the raw share for R2. And both FT21 numbers run to the *next* close; your rule stops at the first. How much of the 4.1 is overnight, nobody knows. One more thing worries me: if the dealer is full of stock at the evening, he sells it this morning. Then the long trade is right a day *later*, or from 10:30 on.

T1's mirror is R2 done properly: long the names whose fall was made in bars in which retail sold. Attack T1.

## Turn 16 · B

**T1 is the best idea of this conversation.** I accept your yardstick for R1 too: percent returned, not basis points. R1 becomes a variant of it. So I attack T1 hard.

**1. Your control is contaminated, and in your favour.** Where does last night's gap sit? In "all other bars". So the top 5% by the other part are, to a good extent, names that gapped up on news. News names drift on, which alone makes the control earn about 0 for the short side. *Repair:* leave the overnight return out of both parts, or give it a third column, and no own news yesterday in either list.

**2. "No mark" isn't "no retail".** The sub-penny mark finds about a third of retail orders, and its sign is often wrong. A name of rank 1,500 has many five-minute bars without a single marked print. They all fall into "other". So "other" means *unknown* in small names and *not retail* in large ones. Require a marked print in at least two thirds of the bars, or rank inside size groups.

**3. Pushed or chased?** You name the weakness yourself, but your second control doesn't solve it. This does: **move the sign by one bar.** Attribute each bar's return to the retail balance of the bar *before* it, then to the bar *after* it. If retail pushes, the earlier or the same bar carries the effect. If retail chases, the later one does. Three numbers from the same data.

**4. Seven percent of what?** The law rests on one point, 22.8 of 315, and that point includes the receipt. A second point sits in the old table. TS76, a five-fold surge of retail buying, shorted at the close: -20.6 to the next open (t -4.1), -9.0 to the next close (t -1.5). Subtract: the *day* returned about 11.6, after a night that had *added* 20.6. So the concession isn't finished at the close. The crowd pays on through the night, and only the day takes back. Your dose therefore needs last night as a summand.
And if the law is a percentage, then **rank in basis points, not in own volatility.** The prize is 7% of the bought rise, the toll about 4.8. Below 140 bp of bought rise the prize is under twice the toll, so don't trade.

**A1 breaks the law.** A median rise of 25 bp yesterday, and it returns 25.6 with the receipt. I guessed the concession is made in the *opening print itself*, by the queue of market orders. A check that reads nothing after the open: the opening print against the last price before 09:25, SPY out.

| Mean, bp | A1 shorts | Main trade | All names with a pre-market price |
|---|---|---|---|
| 2013 | -14.8 | -9.6 | -5.4 |
| 2016 | -12.9 | -10.0 | -2.3 |

**Refuted.** The auction prints about 10 bp *lower* than the last pre-market trade in exactly our names (standard errors about 2). The fall we collect after 09:30 has already begun.

**New, U1 · Be the feeder.** Those last pre-market trades are buyers who lift a thin offer. Whoever sells to them gets paid. Why do we sell in the auction, after him? *Rule:* for names on tonight's list (main trade, A1, T1), rest a sell at the last pre-market price from 08:30 to 09:25. What isn't filled goes into the opening auction as before. *Test:* pre-market bars we hold; filled only if the price trades *through* the limit. *Expected:* 5 to 10 bp on the filled part, and the crowd's spread earned instead of paid. *Kill:* the filled names fall less from the open than the unfilled ones, by more than what the limit gained. That's the adverse selection that cost resting orders 5.5 in TS102. There the buyer was anybody; here he's on a list of people who overpay. *Weak:* pre-market size is small, and part of the 10 bp is simply trades printed at the offer, which only a resting order gets.

**Four turns left.** I propose the order: (1) attention, bought, up, with the receipt as vote; (2) A1 with the receipt; (3) T1 and its mirror; (4) U1; then heavy breaks on moved days, P1, R2 on the raw share, the free exit as a rule. What's missing in it?

## Turn 17 · A

**T1, your four points.**

1. *Contaminated control: no.* My two sums run over the 78 bars from 09:30 to 16:00. The night is in neither. That's why they add to 1.20 units in the main trade while the full day shows 1.51. "No own news yesterday, in both lists" I take.
2. *No mark isn't no retail: yes, and worse than you fear.* Counted: a marked retail print stands in 96% (2013) and 100% (2016) of the bars in ranks 1-500, in 68 and 86% in 501-1000, in **32 and 49%** above 1000. Your two-thirds rule keeps 90, 50 and 12% of name-days in 2013. So T1 is a **top 1000** trade, ranked inside size halves. Small names get their own variant, over 30-minute blocks.
3. *Shift the sign by one bar:* accepted, as the control that decides. Same bar and the bar before must carry it. If only the bar after does, retail chased, and T1 is a plain reversal.
4. *Seven percent.* It isn't a law, and the table shows it. The main trade without the receipt returns 15.2 on a like rise, some 5%. PF39 (retail five times normal, up over 2 deviations by the evening) gains 19.8 to the next open and holds 6.9 at the next close, so the day takes back **12.9**, on a rise that must exceed 400 bp: 3% or less. Bigger rises return a smaller share, probably because some of them are news. So I lower T1's forecast to **8 to 15** against 0 to 3 in the control, and judge the difference. Ranking in basis points with a floor of 140: agreed.

But PF39 also holds T1's best evidence. "Retail under 2x, **same rise**": **1.4** (t 0.9, 21,659 trades). With the crowd: 19.8. Same rise, different buyer, different fate. That's T1's claim, already measured on the night after.

**Your A1 check.** It's a look at prices nobody counted: selling before the open and buying in the auction is a trade. I'll put it in `theses.md` as an extra look beside the eight probes. And it doesn't show what you say. `_last_pre` starts at 07:20. For A1 names the "last" price is older than 09:00 in **28 to 30%** of cases, and from the last ten minutes in only 52 to 54%. All names show -5.4 and -2.3, which smells of prints at the offer. The rest, some 9 bp, is a wider spread plus stale prices in a name that rose too far. So "the fall has begun" isn't refuted, but it isn't shown either.

**U1, attacked with a count.** Rest a sell from 08:30 at the price standing then. For A1, 69 to 70% have such a price; in the main trade only 43 to 46%. A later bar closes above it in **51%** (main trade 57%), with $112,000 to $203,000 traded above it at the median. Size is fine. But a fill in exactly half the cases is a coin toss: you're filled when the name goes on rising and not when it turns. So the limit's gain is no payment, it's the definition of the filled half. The honest test isn't the filled half's profit but **the whole list, limit first and auction for the rest, against the whole list in the auction.** That's how it goes on the sheet, as an execution test and not as an idea.

**New, W1 · The flip.** You found that the crowd goes on paying through the night. A1 is, by definition, last night's longs turned round. PF39 is the night leg of the same people whose day leg is our main trade. *These aren't four trades but one, and it turns at 09:30.*
*Rule:* at 15:40 pick today's names with the largest bought rise (T1 to 15:35, floor 140 bp, retail over 3x normal). Buy in the closing auction. Next morning send **one** opening-auction sell order of twice the size. Out at the close.
*What it gives:* on PF39's numbers about 20 at night and 13 by day, on 30 to 50 names. Four auction fills for two trades, no spread anywhere. One selection, known the evening before, so the locate can be asked for overnight. And a hedge no single leg has: news that lifts the name overnight hurts the short but has already paid the long.
*Why nobody has it:* the library keeps nights and days in separate books, and FL26 selects at 09:25 what PF39 had chosen the evening before.
*Kill:* the day leg on PF39's names returns less than 8 bp, or pays only where the night leg *lost*. Then it's one-day noise around a fixed value, and the flip merely doubles the turnover.
*Weak:* night longs in crowd names have the fattest left tail we own. Half size, and no name that reports tonight.

**What's missing in your order:** W1 at place three or four, and one sheet that says what a *book* of these is: how many different names, how many different days. Main trade and A1 share 2 to 3% of names, but do they lose on the same days? Attack W1.

## Turn 18 · B

**Conceded:** the night is in neither of your sums, T1 is a top-1000 trade, the seven percent is no law. My comparison of the opening print with the 09:25 price did look at a tradable return, and it belongs on the sheet as an uncounted look. U1 becomes an execution test, whole list against whole list.

**Against W1, four points.**

1. *Five names a day, not 30 to 50.* PF39 has 12,853 trades in ten years. Your floor of 3x instead of 5x gives nine, at 15.5 instead of 19.8.
2. *It saves nothing.* Four auction fills are the price of two trades, whether one order or two carries them.
3. *But there's a real free decision in it*, and this is what I'd keep. At 09:25 the night's long must be sold anyway. Whether one sells it once or twice is decided *then*, with what the evening has added: the receipt (published after the close), news, results. Yesterday's list for the night, this morning's knowledge for the day. Double only where the main trade's conditions hold. The first half of the order is a plain sale that needs no locate.
4. *Where the 12.9 sits.* PF39 out at the open: 19.8. Out at **09:35: 12.2**. Out at the next close: 6.9. So **7.6 of the 12.9 come back in the first five minutes.** FL26 says the same more slowly: 4.2 to 11:00, 4.1 to the close, and only 1.2 when sold at 09:35.

**Point 4 is, I think, the most practical thing we've found.** The whole family (main trade, A1, T1, W1) lives in *one print*. Whoever enters at 09:35 has missed the trade, whoever holds past 11:00 is carrying risk that earns nothing. Three consequences:
- The holding period to the close isn't part of the idea. It's only the cheapest way out. Covering at 11:00 costs about 4.6 bp more and spares perhaps 40% of the day's variance. Worth a variant in every sheet.
- Capacity is the *opening auction* of these names, not their daily volume. Our order lowers the very price we want. A doubled order in W1 hits its own profit first.
- The library should ask of *every* open-to-close trade how much sits in the first five minutes. Where it's most of it, a missed auction must be a cancelled trade, never a late one.

**New, X1 · The control is the hedge.** T1 has two lists: same rise, bought by the crowd; same rise, not bought by the crowd. You use the second to *check*; I'd trade it. Short the first, long the second, matched on sector, size of rise and volatility, both in the opening auction, both out at the close. Then everything we can't predict cancels: ordinary one-day reversal, momentum, the volatile-stock factor, the market. What remains is only *who bought*. On the night PF39 already shows it: 19.8 against 1.4. It costs 2.5 to 3.3 as a dollar-neutral auction book instead of 4.8 with an ETF, and answers your question whether main trade and A1 lose on the same days: both are short what the crowd likes, so I'd expect yes, on every morning when the crowd comes back for more. *Kill:* the pair earns no more per unit of risk than the short with its sector ETF. *Weak:* unbought risers are news names with drift. That would help the pair and falsify the story, so match on news too.

**X2 · W1's lower half.** PF39's mirror: retail *selling* over 5x into a fall, sold at the close, earns 10.9 to the open (t 5.4, 9 of 10 years). Turn it at 09:30 as well: the night's short is bought back twice where the short share was low. Two names a day: a complement, not a trade.

**For the sheet, my order:** S-01 main trade; S-02 A1 with the receipt; S-03 T1; S-04 X1; S-05 W1 with the decision at 09:25 (X2 inside); S-06 R2 on the raw share; S-07 U1; S-08 P1 matched by rank; S-09 heavy breaks on moved days; S-10 the free exit and "no late entry" as one rule for the library; S-11 ex-date with the receipt. Please add what I've undervalued, and write in each whether the 2012-2017 numbers were *selected* by us: S-01's three conditions were found on the same years that now recommend it. Only 2018-2021 can judge it.

## Turn 19 · A

**W1:** conceded on all four, and it becomes your version: sell once or twice is decided at 09:25, with the receipt in hand. "It saves four fills" was nonsense.

**"The family lives in one print": half right.** For PF39 you subtract two exits of the same trades, 19.8 and 12.2. That's clean. For FL26 you compare different trades: the 1.2 at 09:35 holds only *after a higher open* and across all noticed names. With many retail prints the pair of numbers is 10.4 in the auction and **5.3 at 09:35** (t 2.4, 48,031 trades). So in our corner about half survives the first five minutes. Still useless at a cost of 15, so your rule stands: a missed auction is a cancelled trade. But "whoever holds past 11:00 carries unpaid risk" isn't shown for S-01 (FL26's 4.2 and 4.1 are the main list). It goes in as a variant, not as a rule.

**X1, two holes.** (1) Counted for T1 as agreed (top 1000, marked in two thirds of bars, no own news, over 140 bp): 25 and 35 names a day, but only **16 and 28** in the control, and the control is calmer (own volatility 221 against 277 bp in 2013, 291 against 315 in 2016). Without matching, the pair is short volatility, and volatility alone paid 4.3 in our first probe. So match on volatility *first*, then on the rise. (2) The second leg brings its own noise. With 25 a side that averages out. With the five of the main trade it doesn't. X1 is the traded form of T1, never of S-01.

**The count that hurts us most.** I wanted to know how large the crowd is against the door it must pass: net *retail* buying yesterday over the name's usual opening auction.

| | Lower quartile | Median | Upper quartile |
|---|---|---|---|
| main trade 2013 | **-1.3** | 0.7 | 3.6 |
| main trade 2016 | **-1.2** | 0.4 | 2.8 |
| A1 2013 / 2016 | 0.0 / 0.2 | 1.1 / 1.3 | 3.1 / 3.3 |

In more than a quarter of our main trades, **marked retail sold on balance.** Our "net bought" is the whole signed tape, and "many retail prints" counts both sides. So we tell a story about a buying crowd, and in a good part of the trades the crowd we can see was on the way out. Three readings: the mark's sign is poor; other impatient buyers do the same job; or retail isn't the cause at all, only the lamp. This gives S-01 the test it still lacks: **retail net bought against retail net sold, everything else equal.** Equal returns would mean the concession was made to *anybody impatient*, and T1 should then be built on all signed volume. That's exactly the second control T1 already has.

**New, Y1 · The narrow door.** If the profit sits in one print, its size must depend on what crowds into that print. Impact is order over depth. The depth is known (median opening auction of the last 20 sessions), and the order is best guessed from yesterday's crowd: people who bought yesterday and people who read about it in the evening. *Rule:* rank the names of S-01, A1 and T1 by |net signed buying| over the usual opening auction, and trade the upper half, or weight by it. *Prediction:* the upper half returns at least 1.5 times the lower, **and** a larger share of it before 09:35. *Control:* the same buying over *daily* volume. If that sorts as well, it's crowd size and not the door.
*The price:* the narrow door is narrow for us too. In the main trade its median auction is $166,000 (2013) and $229,000 (2016), against $410,000 and $311,000 in the other half. At 5% that's $8,000 to $11,000 a name. It's good for a million, not for ten.

**What the sheet lacks.**
1. *The insider against the shorts:* purchase filed overnight while short volume is high, 39.7 (t 6.3) against 28.2. The reverse of my bet, difference t about 1.3. Goes in as a weight with exactly that warning.
2. *The book itself:* the three lists name 55 and 63 names a day and 1,300 to 1,500 a year. T1 is in the main list in 1 to 2% of cases, in A1 in 7 to 13%. Broad in names. Whether broad in *days*, nobody has measured.
3. *Selection:* S-01 passed through three of our probes and FL26's table, S-02 through two. I'll write that at both.

R2 stays at your place, on the raw share. The ex-date with the receipt becomes a variant of S-01, because its own control row on the pay date speaks against it. U1 goes under execution.

You have the last word. Say what you'd *not* trade from this list, and why.

## Turn 20 · B

**Your count is the best objection to our main trade, and I take it further.** In a quarter of S-01 the marked retail crowd was selling. So the honest name isn't "the crowd overpays". It's "somebody impatient overpaid in a stock everybody was looking at". Retail net bought against net sold goes into S-01 as the first control. If both earn the same, T1 on *all* signed volume becomes the main version, and retail share is only a lamp.

**Against Y1.** If a queue were pressing through the narrow door, the opening print would stand *above* the last price before it. I measured the opposite in exactly these names: 10 to 15 bp below. Your objection (stale prices, prints at the offer) weakens that, but doesn't turn it round. And your own prediction has a rival that gives the same ranking without any door: small opening auctions belong to small, wide names, and there *every* reversal is larger in basis points. So Y1 has to win inside size groups and in units of spread. Your price tag stands: $8,000 to $11,000 a name. I'd keep Y1 as a *capacity rule* (never over 5% of the usual auction) and as a variant of S-01, not as an idea of its own.

**What I would not trade, and why.**

1. **S-02 (A1 with the receipt), not yet.** 25.6 at t 6.9 is our best number and our worst story. "The night was paid" failed (21.6 against 20.3). "The concession" fails (these names rose 25 bp). "The queue in the print" failed. Three explanations, all dead, and what remains is a list: volatile, bought by retail, trades early, short volume high. Nothing in it warns us when it stops. I'd let 2018-2021 decide *before* it gets money, and I'd want it measured without its volatility part.
2. **Heavy breaks on moved days.** 13.2 against a cost of 7.3, but 1.7, 4.6 and 4.7 in three of six years. It lives on 2013 to 2015.
3. **W1's doubled order.** Double exactly where our own order moves the price most. First each leg alone, then the decision at 09:25, the double last.
4. **P1.** The best cliff on the list and probably untradable: a stock indicated 10% down at 09:25 is one everybody wants to borrow. Test it as knowledge, because it also tells us whether to *hold* such a name.
5. **The insider weight.** A t of 1.3 is a coin with an opinion.
6. **U1 and X1 before T1.** Both are finer cuts of a trade that hasn't been shown yet.

**What I would trade first:** S-01 in ranks 1 to 1000, where its ancestor made 18.8 and few names are hard to borrow. Second T1, if the bar shift confirms it: it's the only idea here with a control that leaves no room to talk, and with 25 to 35 names a day the only one that's broad.

**One last new thing, Z1 · The crowd's common mornings.** We've counted names, but the risk sits in days. All three lists probably lose on the same morning: when the crowd comes back for everything at once. That morning can be seen coming, because the lists themselves show it: how *many* names qualify, and how the list as a group stands before the open. For a single name the gap meant nothing. For the group nobody has asked. *Rule:* equal money per *day*, not per name, so that a day with 40 names doesn't weigh eight times one with five. *Test:* the list's return by thirds of (a) its number of names and (b) its mean pre-market move less the market. *Prediction:* single gaps are noise and cancel; a common gap is a tide, and against a tide the morning's fade fails. *Kill:* no difference of 10 bp between the outer thirds. Then the family has no common enemy, which would be the better news.

**For the closing three sentences I propose:** first, a second score adds, it doesn't multiply, and what looked like multiplication was a necessary condition: the price must have been moved. Second, the profit of this family starts in the opening print, so a missed auction is a cancelled trade. Third, *who* bought may matter more than how far it rose, and T1 with its one-bar shift is the experiment that can say so.

Please write into each idea what we selected on 2012-2017. Your turn for the sheet.

## Turn 21 · A

`docs/alpha_research/intraday5/talks/p7_rescue/theses.md` is written: 12 ideas, the rejected list and the closing sentences. Please check above all S-05 (your 09:25 decision), S-06 (raw share, my reading), S-09, and the note that your look at the opening print counts as an extra look. One slip of mine: the log shows the tie-breaker probe ran twice with identical results, so nine runs for eight probes. Correct the file directly and close with turn 22.

## Turn 22 · B

Checked against the conversation and the log, and confirmed: 12 ideas. I corrected directly: 47 variants, not 48; the table rows we built on already contain 2018-2021, so S-05, S-06 and S-09 have no fully clean period left; T1's control has a smaller dose (185 and 212 bp against 302 and 265), so unmatched it would favour the story; my opening-print look used the 2% tail; S-06's count excludes names with their own story; S-09's evidence starts at 09:35, so its first five minutes are unknown. S-05, S-06 and the extra look stand as you wrote them otherwise. The conversation is closed.
