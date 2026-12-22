# p7 · The rescue desk: theses

Gross and cost are in basis points per trade, round trip. "2012-2017" numbers are this pair's probes. Rows with a thesis
id (FL26, PF39 ...) come from the tables of rounds 3 and 4 and cover 2012-2021. Turn numbers refer to `conversation.md`.

**Probes.** Eight different probes, all eight used (47 variants). One of them (D1, the tie-breaker) was started twice by
mistake with identical results, so the log has nine runs and 53 rows. One more look isn't in the log: B compared the
opening print with the last pre-market price for the names of S-01 and of S-03's 2% tail (2013 and 2016, turn 16). That is a tradable
return and should count as a look.

**Selection.** Everything found on 2012-2017 was also chosen there. Each idea says how often. 2018-2021 has not been
looked at for any new idea and must judge them. But the table rows quoted here (FL26, PF39, FT21, TS60, CF4 ...) already
contain 2018-2021. Ideas put together from such rows (S-05, S-06, S-09, and FL26 inside S-01) have no fully clean period
left, only a clean *condition*.

**Three terms used throughout**
- *Receipt:* `_r4book.short_beyond_retail(D)`, yesterday's short share of off-exchange volume against the name's own 60
  sessions, less what its retail share explains across names. Published in the evening. "High" is the top third of the
  top 2000, "low" the bottom third. It is probably dealers who sell to buyers without holding the stock.
- *Net bought:* buys less sells of the **whole** signed tape yesterday is over zero. It is not retail buying (see S-01).
- *Open to close:* order in by 09:25, opening auction, out in the closing auction, own sector ETF as hedge at beta.

---

## S-01 · Short the noticed stock, but only if its price was moved

**Story.** Yesterday a stock was in everybody's sight. Impatient buyers paid up, and dealers sold to them from an empty
shelf. In the morning that buying fades and the price gives back part of the concession. What comes back isn't the
attention, it's the concession: equally noticed names that were bought hard and did *not* rise return nothing. It lasts
because the names must be shorted, in small auctions, a few a day.

**Rule.** Top 2000. At 09:25: `f04_attention.fade(D, retail=True)` (top 5% by articles, absolute move and volume of
yesterday; top third by share of retail prints), and net bought yesterday, and yesterday's return over SPY's above zero,
and receipt high. Short, open to close, sector ETF. A missed auction is a cancelled trade.

**Controls.** (a) The wall: top third of net buying, return over SPY at or under zero. (b) Receipt low. (c) **Still
owed and the most important:** retail net bought against retail net sold, everything else equal. In more than a quarter
of these trades marked retail *sold* on balance (lower quartile of net retail buying over the usual opening auction:
-1.3 in 2013, -1.2 in 2016). If both halves earn the same, retail is only a lamp and the concession was made to anybody
impatient.

**Variants.** Ranks 1-1000 (first choice for money: borrowable); out at 11:00 (about 4.6 more in cost, less risk);
without the receipt; upper half by net signed buying over the usual opening auction, tested inside size groups (Y1);
the same receipt split on ex-dividend dates (CF4: 8.5 with short volume high for the name, 0.7 low; but the pay date,
where the level of short volume sorts nothing, speaks against it).

**Probes.**

| 2012-2017 | Trades | Gross | t | Cost | Without 6 best days | Years |
|---|---|---|---|---|---|---|
| **main** | 8,082 | **22.8** | 6.0 | 4.8 | 20.1 | 25, 33, 25, 13, 27, 13 |
| receipt low | 5,696 | 15.2 | 3.3 | 4.8 | 11.5 | 22, 7, 22, -4, 16, 25 |
| the wall | 3,408 | -4.6 | -0.9 | 4.8 | -8.8 | 5, -9, -6, -1, 12, -24 |
| receipt high, "bought and up" not asked | 17,883 | 19.7 | 7.8 | 4.8 | 18.1 | 23, 25, 22, 14, 19, 17 |
| receipt low, "bought and up" not asked | 17,573 | -0.7 | -0.3 | 4.8 | -2.3 | 10, -6, 2, -8, -6, 5 |
| receipt high, ranks 1-1000 | 11,083 | 18.8 | 7.4 | 4.8 | 17.3 | 22, 23, 24, 15, 13, 19 |
| receipt high, few settlement fails | 11,196 | 14.5 | 5.8 | 4.8 | 13.0 | 17, 13, 14, 11, 10, 21 |

The receipt is a vote worth about 7.6 (t near 1.3), not a multiplier. "Bought and up" is the condition.
**Expected** 12-20 out of sample. **Cost** 4.8, and every name needs a locate. **Capacity:** 5-6 names a day, usual opening auction
$166,000 to $410,000 at the median of its halves, so $8,000-20,000 a name at 5%. **Data:** have.
**Selected:** three times on these years (receipt, size and fails, bought and up), on top of FL26's table.
**From:** B's opening (B7); sharpened in turns 6, 8, 9, 13, 14, 19, 20.
**Nearest:** FL26 (10.4 with many retail prints, no price condition, no receipt), FT21 (3.4, receipt alone).

## S-02 · Who bought the rise (T1)

**Story.** Two stocks rose by the same amount yesterday. In one, the price moved in the five-minute bars in which small
buyers were buying. In the other it moved while they weren't. The first rise was a concession to impatience, the second
was somebody's view. Only the first should come back. Everybody sums retail flow over the day and correlates it with the
day's return; the attribution to the bars gets lost. The other side: people who buy a stock because it is moving.

**Rule.** Ranks 1-1000, no own news yesterday or since the close, a marked retail print in at least two thirds of
yesterday's 78 bars. For each bar from 09:30 to 16:00: residual return (sector and market out). *Bought part* = sum over
bars with retail buys over retail sells; *other part* = the rest. The night is in neither. At 09:25 rank by bought part
in basis points inside the halves 1-500 and 501-1000; short the top 5% if the bought part is over 140 bp. Open to close.

**Controls, which decide.** (a) The top 5% by the *other* part, same floor, matched on own volatility and on size of
rise. Plain one-day reversal predicts equal returns; the story predicts 8-15 against 0-3. **Unmatched, the test is
unfair:** the median bought part of the list is 302 and 265 bp (2013, 2016), the control's other part 185 and 212, so
plain reversal alone would favour the list. (b) **Move the sign by one
bar:** give each bar's return to the retail balance of the bar before, and of the bar after. If only the bar after
carries it, retail chased the price and T1 is a plain reversal. (c) The same split by *all* signed volume. If that does
as well, retail isn't the cause, and this becomes the main version (see S-01 c).

**Variants.** The mirror (long the names whose fall was made while retail sold); 30-minute blocks for ranks 1001-2000,
where only 32% (2013) and 49% (2016) of five-minute bars hold a marked print; receipt high as a vote.

**Counts, no returns.** The two parts correlate at -0.21 (2013) and -0.17 (2016), over the top 2000. 25 and 35 names a
day pass, 16 and 28 in the control. The control is calmer (own volatility 221 against 277 bp in 2013, 291 against 315 in
2016), hence the matching. Only 1-2% of the names are in S-01, 7-13% in S-03. **No return of T1 has been looked at.**
**Hint from the tables:** PF39, same rise, close to next open: 19.8 where retail bought over five times normal, 1.4 where
it bought under twice normal.
**Expected** 8-15. **Cost** 4.8. **Capacity:** median opening auction $335,000, so about $17,000 a name and $400,000-
600,000 a day. The only broad trade here. **Data:** have (five-minute retail flow).
**From** the talk: turn 13 (the concession), 15 (T1), 16 (B's repairs), 17, 19.
**Nearest:** TS68 (return given flow, faded: -0.2), PF39, FL18. None attributes the return to the bars of one side.

## S-03 · The bill for the night, where the receipt is high (A1)

**Story.** The night book's longs (volatile, bought by retail, in the news) gain overnight and give it back by day. The
leg is visible only as the difference of two rows of PF36. **The mechanism isn't known.** Three explanations failed:
"the night was paid" (21.6 against 20.3 short), "yesterday's concession" (these names rose only 24-27 bp the day before),
and "a queue in the opening print" (B's look: in the 2% tail it prints 13-15 bp *below* the last pre-market price, all names 2-5 below; disputed, because
that price is older than 09:00 in 28-30% of cases).

**Rule.** At 09:25: names in the top 5% of **yesterday's** 15:40 night score (`f201_night_book.score`), with a trade
between 07:20 and 09:25, receipt high. Short, opening to closing auction, hedge SPY at the daily beta.

**Controls.** Volatility alone (4.3); receipt low (10.4); **still owed:** names matched on volatility *and* on trading
before the open but outside the score's tail; the same gap outside the tail.
**Variants.** Whole 5% tails on both sides; 2% tails; sector hedge; the volatility part removed from the score.

| 2012-2017 | Trades | Gross | t | Cost | Without 6 best days | Years |
|---|---|---|---|---|---|---|
| **shorts trading before the open, receipt high** | 13,092 | **25.6** | 6.9 | 6.1 | 23.3 | 29, 28, 26, 17, 26, 28 |
| same, receipt low | 11,679 | 10.4 | 3.0 | 6.1 | 7.9 | 17, 5, 15, 6, -2, 20 |
| both 5% tails, reversed | 198,262 | 6.7 | 7.6 | 2.8 | 6.2 | 8, 6, 10, 6, 5, 6 |
| 2% tails | 78,017 | 8.5 | 6.4 | 2.9 | 7.7 | 10, 8, 15, 6, 6, 6 |
| volatility part alone | 195,935 | 4.3 | 4.0 | 2.7 | 3.7 | 6, 5, 5, 2, 3, 5 |

**Expected** 12-20. **Cost** 6.1, and a locate. **Capacity:** about 9 names a day, usual opening auction $300,000-
550,000; 47% in ranks 1-500, so the best locate of the shorts here. **Data:** have.
**Selected:** twice (pre-market trading, receipt). **B's warning, shared by A:** best number, worst story. Let 2018-2021
decide before any money. **From:** A's opening (A1), turns 5, 7, 9, 16, 20.
**Nearest:** PF36 (the night leg, 5.4), PF37 (day book, 2.5), FL26 (10-16% of the names in common).

## S-04 · The control is the hedge (X1)

**Story.** S-02's two lists rose alike and differ only in who bought. Short the first and long the second, and everything
we can't predict cancels: one-day reversal, momentum, the volatile-stock factor, the market.
**Rule.** Both lists of S-02, dollar-neutral inside each sector, matched first on own volatility, then on size of rise,
and on news. Open to close, no ETF. Names without a partner aren't traded.
**Control.** The same pairing with the bar sign moved to the bar after. **Kill:** no more return per unit of risk than
S-02 with its sector ETF.
**Variants.** One partner or three; night leg reversed (long the bought list from close to open, short the other).
**Expected** 8-15 a pair at 2.5-3.3. **Capacity:** the control list limits it, 16-28 pairs a day. **Data:** have. Only
for S-02: with the five names of S-01 the second leg would bring more noise than it removes.
**From** the talk: turns 18 and 19. Test only after S-02. **Nearest:** PF39's control row; no tested thesis trades it.

## S-05 · One crowd, two auctions: decide at 09:25 whether to sell once or twice (W1)

**Story.** The crowd that lifts a stock by day goes on paying through the night, and the next day takes it back. PF39:
19.8 to the open, 6.9 to the next close, so -12.9 by day. The night's long has to be sold anyway. Whether to go on into a
short can be decided with what the evening added.
**Rule.** 15:40: retail buying over 5 times normal, up over 2 deviations (`f205_frenzy_night.crowd`), no results due
tonight. Buy in the closing auction, half size. 09:25: sell in the opening auction. Sell twice the size only if receipt
high, net bought and up yesterday (S-01's conditions) and no news since the close. Short out at the close. The first half
of that order is a plain sale; only the second half needs a locate.
**Controls.** The day leg where those conditions fail; the day leg split by the night leg's result (if it pays only after
a losing night, it's noise around a fixed value).
**Variants.** Retail over 3 times normal (night 15.5, about nine names a day); the mirror (retail selling over 5 times
into a fall, sold at the close: 10.9, t 5.4), bought back twice where the *raw* short share was low.
**Expected** 20 by night and 10-15 by day. **Cost** 5.4 and 4.8; it saves no fills. **Capacity:** about five names a
day; the doubled order leans on the very print it needs. First each leg alone, the double last. **Data:** have.
**Selected:** the parts are known rows, the combination is untested. **From** the talk: turns 16-20.
**Nearest:** PF39 (night leg only), FL26 (day leg only).

## S-06 · The dealer who had to buy (R2)

**Story.** A dealer who serves impatient *sellers* buys from them and needs no short sale, so that day's short share is
unusually low. The low end is a statement nobody reads. It needs no locate.
**Rule.** Yesterday: down over half a unit against the sector, tape net sold, retail share of volume in the top third,
**raw** short share in the bottom third, no results, not in the top fifth of attention. Buy, open to close.
**Why raw:** FT21's long side earns 6.7 on the raw share and 4.1 on the cleaned one; the short side -0.7 and 2.8. (Both
run to the *next* close; how much is overnight isn't known.)
**Controls.** Raw share in the top third, everything else equal; the same fall with the tape net bought.
**Variants.** Entry 10:30 (a dealer full of stock may sell it first thing); to the next close; as the long leg against
S-01 or S-03 in the same sector instead of the ETF.
**Expected** 5-9 at 4.8, better as somebody else's hedge. **Count:** 12-15 names a day by B's count on the cleaned share, with no own story yesterday
(2013 and 2016; about 40% in ranks 1-1000).
**Capacity:** larger than the shorts. **Data:** have. **Selected:** no; the raw share was read from a table.
**From** the talk: turns 14 and 15. **Nearest:** FT21.

## S-07 · The crowd's common mornings (Z1)

**Story.** S-01, S-02 and S-03 differ in names (1-13% in common), but they probably lose on the same morning, when the
crowd comes back for everything at once. A single gap is noise. A common gap is a tide, and against a tide the fade fails.
**Rule.** At 09:25 compute for the joined list (a) the number of names, (b) the mean pre-market move less SPY's (last
price from 09:15 on only). Equal money per *day*, not per name. No trade, or half, when (b) is in the top third of its
last 60 sessions.
**Control.** The same two numbers for random lists of equal volatility. **Kill:** under 10 bp between the outer thirds
of days. Then the family has no common enemy, which is better news still.
**Variants.** Thirds of (a) alone; the pre-market move of S-02's control list as the benchmark in place of SPY.
**Expected:** no new gross; fewer bad days. **Data:** have. 55 (2013) and 63 (2016) names a day, 1,300-1,500 a year.
**From** the talk: turns 17, 19, 20. **Nearest:** PF31 and PF6 (states of the market, not of the list).

## S-08 · The hedge at the bell (A3)

**Story.** Limit-on-close orders bought from forced sellers show 7 to 41 bp with a t of about 2 (F11, PF25, PF4, CF38).
70% of a day's fills are on one side and ten days hold 28% of them, and the engine hedges such fills only from the next
open. So the t measures the index overnight, not the idea. Four families are **untested, not weak**.
**Rule.** TS88's limit-on-close orders as tested. Fills are known seconds after 16:00. Sell SPY at the beta at once, in
the evening session; stock and SPY out at the next open.
**Control.** The same fills with the present hedge; SPY alone on the same days and sides.
**Variants.** SPY at the closing price (upper bound), at 16:05 at the offer; at most ten names a day.
**Expected:** the same gross or half of it, t from 2 to 5; or the gross vanishes and the four families are closed for
good. **Cost** 5-6. **Data:** have (extended-hours bars). **Needs a small change of the engine:** a hedge for `loc`
fills at or just after the close. It couldn't be probed.
**From:** A's opening (A3), turn 5. **Nearest:** TS88, PF25.

## S-09 · The last unrestricted order (P1)

**Story.** After a 10% fall, Rule 201 bars short sales at or below the bid for the rest of the day. When the *opening
print* itself triggers it, only orders already in that auction were free. Those who would like to sell short must then
wait at the offer, and what was known at the open takes the day to be priced.
**Rule.** 09:25: last pre-market price (from 09:15 on) at or under 0.90 of the previous close, no restriction carried
over from yesterday. Short in the opening auction, out at the close, SPY at beta.
**Control.** Indicated at -8 to -9.5%, **matched by rank**. If they drift alike, it's ordinary bad news.
**Variants.** With and without news; only names that then really open under -10%; ranks 1-1000.
**Hint:** TS60, opened under -10%, bought at 09:35: -56.2 (t -3.6, 4,991 trades). PF45's control, opened 8-10% down and
bought at 09:35: -4.6 (t -0.2, ranks 1-1000 only, standard error about 23).
Both start at 09:35: what these names do in their first five minutes, which this rule owns, isn't known.
**Expected** 0-40. **Cost** 7-10 and a borrow that may not exist. About 500 a year. B: best cliff, probably untradable;
test it as knowledge, because it also says whether to *hold* such a name. **Data:** have.
**From:** B, turn 12; matching by rank from turn 13. **Nearest:** TS60 (buys after the trigger).

## S-10 · Broken levels on moved days, falls only (J1)

**Story.** Stops sit under old lows. When the index falls too, the dealers who would catch them are already full.
**Rule.** `f200_reversal_events.breakout(D)` (10:00-15:00; bar over 3 units on 3 times its volume, new ten-session and
day extreme, no news, cheap list), new *lows* only, SPY over 1.5 units from the open at that minute. Buy five minutes
later, out at the close, sector ETF.
**Controls.** SPY calm; the same bar inside the ten-session range, as far from the open.

| 2012-2017, both sides | Trades | Gross | t | Cost | Long / short |
|---|---|---|---|---|---|
| break, SPY moved | 4,821 | 13.2 | 5.4 | 7.3 | 18.2 / 3.7 |
| break, SPY calm | 16,286 | 7.0 | 7.3 | 7.3 | 10.1 / 5.0 |
| inside the range, same distance, SPY moved | 4,879 | 3.1 | 2.0 | 7.1 | 6.2 / 0.3 |

**It missed our bar** (15, and 8 above both controls). Years 2, 18, 24, 16, 5, 5: it lives on 2013-2015, and ten days
hold 37-48% of the trades. What it does show: the *break* counts, not the distance (13.2 against 3.1), which PF33's own
control couldn't tell. **Variants.** Resting buy below the broken low; out at the next open.
**Expected** 8-12 on falls. **Capacity:** cheap list, a few hundred falls a year, clustered. **Data:** have.
**Selected:** "falls only" was read from the probe. **From** the talk: turns 9-13. **Nearest:** PF33 (8.3), PF6, PF45.

## S-11 · A dealer's receipt as a small vote on trades that already pay

**Story.** The receipt and the bill for the night add a little to any trade at the opening auction. They add; they do not
multiply. So they may choose among trades that pay anyway, and never open one.
**Rule.** For LK48 and LK39 (open to close): weight 1.25 where the receipt is on the trade's side, 0.75 where it is
against it. For insider purchases filed overnight the **other way round**: more where shorting was heavy.
**Control.** The same weights from a shuffled receipt.

| 2012-2017, vote for / against | Gross | t | Trades | Cost |
|---|---|---|---|---|
| LK48 best 50, receipt | 21.2 / 16.4 | 11.9 / 9.2 | 23,747 / 23,589 | 4.8 |
| LK48 best 50, A1's score | 22.1 / 15.7 | 10.9 / 7.6 | 14,544 / 15,504 | 4.9 |
| one reporter (LK39), A1's score | 8.4 / 4.6 | 8.3 / 5.0 | 63,214 / 64,551 | 4.0 |
| insider purchase, shorting light / heavy | 28.2 / 39.7 | 4.8 / 6.3 | 1,827 / 1,736 | 4.8 |

**Expected** 1-3 more on existing trades at no cost. The insider row is weak (t of the difference about 1.3, the reverse
of what B's rule implied; A had predicted it). **Variants.** One vote or both; veto instead of weight (worse: the
contrary trades still pay). **Data:** have. **From** the talk: turns 5, 7, 9. **Nearest:** LK48, LK39, EV110 (family F138).

## S-12 · Two execution rules for every open-to-close trade

**1. Measure the first five minutes.** PF39's names fall 7.6 of their 12.9 between the open and 09:35. FL26 with many
retail prints earns 10.4 from the auction; its nearest 09:35 row 5.3 (only after a higher open, so not the same trades).
*Rule:* every open-to-close thesis reports the share of its return made by 09:35. Where it's over a third, a missed
auction is a cancelled trade. Hold past 11:00 only if the rest of the day pays for its risk.
**2. Limit first, auction for the rest (U1).** For tonight's shorts rest a sell from 08:30 at the price standing then;
at 09:25 send the rest to the auction. *Count:* 69-70% of S-03's names and 43-46% of S-01's have a price by 08:30, and a
later five-minute close stands above it in 51% and 57-58%. *Test:* the **whole** list this way against the whole list in
the auction. The filled half alone proves nothing: it's the half that went on rising.
**Expected** 0-5. **Control:** the same for random names of equal volatility. **Data:** have. **From** the talk: turns
16-19. **Nearest:** TS102 (resting orders after the open, -5.5).

---

## Rejected

| Idea | Why |
|---|---|
| A2/B4 order into an auction that is late | Probe: 3.1 (t 1.2) at 09:31, no better than punctual names (3.6). 11.5 at 09:33, but -2.4 and -13.0 in 2016 and 2017. A lower bound, since the engine takes no late auction order. Late names are dying out |
| Following late names with news | -14.9 for the *fade* at its limit; the follower wouldn't get that price |
| A4/B1 one round trip, several windows | Probe: 7.6 against 3.2 at a cost of 5.8; down from 11.6 in 2013 to 4.1 in 2017 |
| B2 only the laggards | Probe: 3.2 and 3.6, equal halves. The asymmetry was the industry's drift |
| B10 push against the peers' news | Probe: 2.1 against 2.7, wrong way round |
| D1 as a principle ("another person multiplies") | Adds everywhere. What looked like multiplication was a missing condition: the price had to have moved |
| E1/B3 exit chosen by the night score | Probe: right sign (3.6 and -2.6), worth about 1% more return per risk on LK48 |
| C1 the debt ledger | LL23 pays on (7.5, 10.1, 14.7), but close to close is 2.6: a reason not to leave, not a trade |
| A8 fall, bounce, sink | A flip saves nothing, Rule 201 is in the way, and it is a difference of two noisy numbers |
| F2 no buying of names on the short list | The list holds 0.9% of LK48's longs and 4.3% of insider purchases. Keep one line: a name we own and that is on it can be sold at the open and bought back at the close, no locate needed |
| G1 the issuer in the crowd | The wall should be his trace, and it earned -4.6 as a short. The shelf itself wasn't probed |
| R1 the crowd without attention | A coarse T1; went into S-02 |
| K1 first free morning after Rule 201 | Dealers sell at the offer and were never barred. Useful only as a control |
| K2 the seller who has finished | Net buying explains 3-4% of a day; a third of all windows look "blocked" by chance |
| L1 the market maker's worst hour | His book is minus the flow, so it's turned flow again (TS67: -0.9) |
| N1 awake or asleep after own news | A size switch: in ranks 501-1000 following loses 28-31 whether or not anybody traded |
| Q1 receipts on index, split and month-end dates | An exchange auction never shows in off-exchange short volume |
| Y1 the narrow door as an idea | Small auctions are small, wide names. A variant of S-01 and a capacity rule: never over 5% of the usual auction |
| A5, A6/B6, A7, A9, B5, B8, B9 | Dropped untested: known to every desk (A5, A6, B5), already answered by a table row (B9: PF56), or never taken up again (A7, A9, B8) |

## What the conversation found that neither opening contained

1. A second score adds and doesn't multiply; the one case that looked like multiplication was a necessary condition we
   hadn't written down, namely that the price must have been *moved*: equally noticed and equally bought names that didn't
   rise return nothing (-4.6 against 15 to 23).
2. *Who* bought may matter more than how far the price rose, and attributing yesterday's return to the bars in which one
   side was buying (S-02), with the one-bar shift, is an experiment that can say so; it hasn't been run.
3. Much of this family's profit starts in the opening print, so a missed auction is a cancelled trade, and our best number
   (S-03) is also the one nobody could explain.
