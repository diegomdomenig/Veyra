# The price of the other side (w3_tickets): nine ideas

*2026-12-23. A wrote, B checked and corrected. Signs come from flows, from published findings of 2012-2017 and from counts of **flows only**: no return after any event was
looked at, the trade store wasn't used (0 looks). Conversation: `conversation.md`; scripts: `data/research/intraday/r6/pairs/w3_tickets/`.*

## First: three columns don't measure what brief3 says

1. **`nn_*` is reversed.** A public buy prints a fraction *under* the ask. If the print before it was at the ask, ours is a downtick. So `nn_bs` = the public bought right **after another buyer**, `nn_bb` = after a
   seller. (One-tick names, by net non-retail flow from -1 to +1: `nn_bs / (nn_bs + nn_bb)` 0.28 → 0.70.) Good for: "in company or alone". Not good for: "bought into a falling price". `tick_*` is still right for the clean flow.
2. **`imp_*` sees only the last cent**, so it is a price in one-tick names only (a quarter to a third of the names). There it follows what has just been traded and says nothing about the next half hour
   (rank correlation with later flow -0.007 and -0.003, with the public's earlier side -0.05 to +0.04). F-09 is dead by its own line. Good for: the level of both sides as a faint mark of moving markets.
3. **`mid_*` depends on the parity of the spread**: at two ticks the middle is a whole cent and vanishes. One-tick names against their own norm only. Midpoint orders live for a day; a swollen afternoon of results leaves 1.05 of norm the next morning.
   Good for: nothing we could trade.

And one that is better than it looks: **retail flow in shares is the flow of tickets over $20,000** (correlation 0.75-0.79; they are half to two thirds of retail shares). Odd lots are another public: 0.05-0.17 with the large
ones, memory of 0.39 after a day against 0.10. Every older result "by retail volume" was about the large tickets.

## The law behind RT-01, 03, 04, 06, 07

**The small customer leans against a move that has a reason, and so the price stops too early.** Household names, odd-lot net less habit: gaps down over 3 deviations +0.08 to +0.12, 1.5-3 +0.02 to +0.06; gaps up 1.5-3 none (+0.01 to +0.03),
over 3 -0.04 to -0.11. On the deepest gaps the small ones buy from 09:35 to the close; in other names hardly. On downgrades they buy household names and sell fund names. The lean on a name's own falls repeats from half-year to half-year at 0.24
(household names 0.32; in shares 0.11), and foretells today's lean on a deep gap at 0.25 (retail share 0.12). It lasts one session: +0.065, next day -0.021.
Where a move has **no** reason, whoever leans is a liquidity provider and is paid: slope zero or the reverse.

**One family, one decision:** the slope "leaned less along" of RT-01, 03, 06 and 07, each in its own units, pooled by precision, one sign. The family is **dead if the pooled t on 2012-2017 is under 2.5, or if RT-04 shows the same slope without an item.**

**Definitions**
- *Small net* = (`odd_buy_n` - `odd_sell_n`) over their sum *n*, without the bucket 14:00-14:05 (a savings broker's batch, 2014 to early 2016). *Habit* h = the same over the 60 sessions before.
- *Lean* = -sign(move) x ((buys - sells) - h n) / (n + 50): positive = against the move. The 50 shrinks thin days (with 100 tickets chance alone gives 0.10). At least 30 tickets by the decision, unless said otherwise.
- *Programme day*, left out: one side over 4 times its norm while the other is under 1.5 and volume under 1.5 (126 of 20,822 large falls).
- *Household* = top third by retail share of 20 sessions (`f77.retail_share`), names with `retail_ok` only. *Item* = own story, 8-K, rating or release since the last close.
- Odd lots are on the tape since 9 December 2013, so all odd-lot ideas have **2014-2017**. Marks are cleanest until 2015 (single $20,000 prints within 0.01 cent of a whole cent: 36 / 35 / 16% in 2013 / 2015 / 2017). In 2018-2021 the tick pilot disturbs small names until September 2018.
- Always: ranks 1-1500, over $5, no early close, $25,000, own industry fund. Report in bp and in units of the name's deviation.

---

### RT-01 The cushion is taken away at four o'clock
- **From:** finding 1 (results or a call today: 12.0 / 15.4 / 3.7 over night, no cause). If it fails, the night has nothing to do with the public, and the law loses its best witness.
- **Story:** by day small customers buy what fell on results and sell what rose. They absorb part of the news, so the price isn't done at 16:00. At night nobody absorbs. The payer is the saver who was glad of the discount. It lasts because he is never told, and nobody can see him in share counts.
- **Rule:** LW-01's trades exactly (results or a call today, sector-relative move over one daily deviation at 15:40), sorted by lean from 09:30 to 15:40. With the day's move, closing auction to next opening auction. *Leaned*: over 0.06; *along*: under -0.06.
- **Second half of the test:** results of the evening before without a call today (LW-01's evening group, -4.3): the slope must have the same sign and at least half the size.
- **Control:** same sort by net *shares* of retail; by the move's size; by volume; by retail share (NE59: nothing). The slope must hold inside thirds of each. **Dead** if leaned less along is under 8, or the evening group's slope has the other sign.
- **Variants:** household names only; out at 10:00 (reported, not traded: a second spread).
- **Arithmetic:** counted 2014-2017: 8,188 today-names with 30 tickets (3,443 leaned, 1,808 along), 8,269 evening names (3,512 / 1,932). A night deviates by some 130 bp: error of the difference about 4. **17 at 3.7** for the leaned, 860 a year; along 5.
- **Column:** `odd_buy_n`, `odd_sell_n`. Shares won't do: net shares go with the odd lots at 0.17 only.
- **Data:** have. **Nearest:** LW-01, NI-02, WC-02 (public selling by volume into falls without a cause). New: the small public's side against the move, as a cause.

### RT-02 The bell remembers: one auction, two trades
- **From:** PF41 (night before the pay date 14.5 / 10.7 / 4.7; open to 10:00 sold 12.9 / 5.6 / 10.6) and E-01.
- **Story:** brokers and plan agents reinvest dividends in one opening auction, at any price, on a date known weeks ahead. Who does it is a property of the holders, and it repeats: the pay-date auction over its norm goes with the mean of the name's last four at **0.39** (yield: 0.25; same past against the auction five
  sessions later: 0.007). In the first five minutes odd-lot buys are 0.14 of a normal day's, 0.01 on every other day, and that excess repeats at 0.52. The payer is the plan member.
- **Rule:** regular dividends declared before the ex-date. *Memory* = mean over the last four pay dates (at least three) of opening-auction volume over its 20-session norm. Taken from 1.5 on (about the top quarter). *Night leg:* long, closing auction before the pay date to the pay date's opening auction. *Day leg:* double the order in that auction, short, out at 10:00.
- **Control:** at equal yield, top against bottom fifth by memory; high-memory names five sessions later. **Dead** if top less bottom is under 5 in payers under 0.75%, or if it vanishes inside thirds of E-01's computed dose.
- **Variants:** day leg to the closing auction (cost 4.8 instead of 10.6); all yields with the ticket by memory.
- **Arithmetic:** counted, memory 1.5 or more, 2014-2017: 1,851 payers under 0.75% yield (460 a year; the auction itself came to 1.35 to 1.69 of norm) and 1,153 over it (290 a year; 1.9 to 2.1). Fifths by memory under 0.75%: 1.70 against 1.02, 1,290 each.
  PF41 sets the ceiling: its nights under 0.5% make 0.9 (9,541), at 0.5-1% 4.0, so all low yielders together make about 2. **Night: 7 at 4.7 under 0.75%** (bottom fifth 0), a thin profit, really the test; **15 at 4.7 over 0.75%**, the trade.
  Error of top less bottom 3-4. **Day leg: 12 at 10.6 to 10:00, 7 at 4.8 to the close**: neither pays well alone, so only over 0.75%, and only if the first passes. Under 1% PF41's day leg is thinner still (over 0.75%: 6.7).
  Capacity: a share of an auction that is swollen, on both sides.
- **Column:** none needed for the trade; `odd_buy_n` of bucket 0 and `op_n` less `op1_n` say who it is. Honest: brief3 only led us to it. It can use 2012-2013.
- **Data:** have. **Nearest:** E-01 (up into the pay date; "own last four pay-date auctions" stands there as a filter that was never probed), PF41, FL59. New: the memory as the ranking, and the low yielders that both leave out.

### RT-03 The deepest gaps, by who has caught this name before
- **From:** finding 5 (household names go on falling; F458: no rival mark explains it).
- **Story:** in names whose small customers have always bought the falls, the opening price is held up by orders that are certain to come. The seller is served all day and the price sinks to where it belonged at 09:30.
- **Rule:** F453's twenty deepest gaps at 09:25. *Past lean* = small net on the name's own days under -1.5 deviations in the last 250 sessions, less its habit, at least 100 tickets. Ranked inside thirds of the retail share. Short the top third, opening to closing auction.
- **Variants:** out at the next open (F453: 43.5 against 36.0, no extra cost); distance under the 250-day high as a stand-in for the lean in all years (surprise of the small net on falls 0.012 near the high, 0.104 at over 50% under it).
- **Control:** retail share inside thirds of past lean. **Dead** if the share still sorts there and the lean doesn't sort inside thirds of the share.
- **Arithmetic:** 11,144 of the twenty deepest have a past lean (2014-2017); household third 2,041 / 961 / 713 from high to low. Single trades deviate by 5-6%: error of top less bottom about 24. It **can't decide alone** (and what isn't seen can't be called dead: a miss here counts only through the pooled slope): read it as a slope inside the family. **60 at 5.4**, bottom third 20; 500 a year.
- **Column:** `odd_*_n`. In shares the lean is nearly no trait (0.11).
- **Data:** have. **Nearest:** F453, NI-01 (today's flow of the first ten minutes, dear entry), F-02 (temper by shares, for fades). New: known before the bell, by the small ones only.

### RT-04 One o'clock: two meanings of a lean
- **From:** PF23 / FA-01 (13:00 stretches faded: 3.5 to the close at 5.3, 6.4 to the next open at 4.7). It is the family's control and a trade in the session of its own.
- **Story:** with a reason behind the move, leaners stand in the way of news: the move goes on. Without a reason they supply liquidity and are paid with everybody who fades.
- **Rule:** ranks 1-600, $20 and more; at 13:00 a sector-relative move since the open over 1.5 deviations of that stretch; lean from 09:30 to 13:00, at least 30 tickets. Four cells: item or none, leaned or along (0.06). Trades at the market 13:01: *none, leaned:* against the move. *Item, leaned:* with it. Closing auction; next open as a column.
- **Control:** the along cells. **Dead** if (item: leaned less along, followed) minus (none: the same) is under 6. If both slopes have one sign, the law is about flow, not about reasons.
- **Arithmetic:** counted 2014-2017 (deviation of the stretch = 0.8 of open to close; any own or shared story counts as an item): 67,824 stretches, 56,971 with 30 tickets; without an item 11,586 leaned and 10,354 along, with one 6,945 and 4,932. At 100 bp a stretch the error of the interaction is about 3: **this can be decided**.
  PF23 as a whole makes 3.9 at 5.4 to the close and 6.8 at 5.6 to the next open, so the better half can hardly make more than **6 at 5** (no item, faded; 9 at 5 to the next open, which is the version to trade), 2,900 a year; **5 at 5** followed with an item: a test, not a trade, unless the item is a release, a rating or an 8-K.
- **Column:** `odd_*_n`; the crowd by *share* sorts nothing in PF23 (w2_crowd).
- **Data:** have. **Nearest:** PF23, FA-01, FL74 / TS75 (retail buying of dips, by volume). New: the interaction of lean and reason.

### RT-05 The duel on the risers' night
- **From:** PF39 (public buys 5 times its norm into a rise, held over the night: 10.6 at 5.4; without news 21), against the law of RT-01.
- **Story:** two forecasts of opposite sign for the same name. *They come back:* small buyers of a frenzy buy again the next day (top third by surprise +0.12 in the first half hour, 2.5 times their normal tickets; bottom third -0.05), so the night pays where they went **along**. *The cushion:* it pays where they **leaned**.
- **Rule:** names up 2 deviations at 15:40; slope of the night on the small ones' surprise; with and without an item apart. Forecast fixed now: without an item positive (they come back), with one negative (the cushion). Trade: without an item, surprise over +0.06, bought in the closing auction, sold in the opening one; the *frenzy* cell (tickets over twice their norm) apart, it is the one PF39 speaks for.
- **Control:** the same by `large_*_n` (they never return: +0.01 to +0.02 in all thirds). **Dead** if the slope without an item isn't positive, or top less bottom third is under 6.
- **Arithmetic:** PF39's own nights alone are too few (1,766 with 20 tickets a day, error 16), hence all risers over 2 deviations. Counted 2014-2017 at 15:40, 30 tickets: without an item 8,029 (2,550 leaned, 2,352 along, of them only 505 a frenzy); with one 10,858 (4,102 / 2,767). Error of leaned less along 3-4 without an item, so the *duel* can be decided; the frenzy cell alone can't (error 9). **7 at 5.4** for all 590 a year, **14 at 5.4** for the 125 frenzies. Sold at the bell, not later: PF39 out at 09:35 makes 5.5.
- **Column:** `odd_buy_n`, `odd_sell_n`; share counts can't tell the thirds apart. **Data:** have. **Nearest:** PF39, F-04 (all retail tickets by number), TS76.

### RT-06 Gaps up go on only beyond three deviations
- **From:** the hole in finding 5 (gaps up don't go on) and B's attack on the law.
- **Story:** small holders sell a rise only when it is large (over 3 deviations -0.04 to -0.11; at 1.5-3 nothing). Only there is good news held back. F453's mirror took the largest gaps in *per cent* and mixed wild names with real surprises.
- **Rule:** household names, own item, gap up at 09:25 over 3 daily deviations (and 1%): bought, opening to closing auction. **Control:** the same at 1.5-3. **Dead** if over 3 less 1.5-3 is under 20; then the lean isn't the cause of finding 5, and this must be written there.
- **Variant:** entry 09:46 if small net has turned negative by then.
- **Arithmetic:** 1,367 over 3 and 2,136 at 1.5-3 in 2014-2017. Error about 17: a direction, not a proof. **20 at 5**, 340 a year. The gap itself needs no column, so 2012-2013 can be added.
- **Column:** none for the trade; `odd_*_n` gave the threshold. **Data:** have. **Nearest:** F453's mirror (-2.0), EV21 (gaps up *without* news, sold), CF11b's mirror (-15.2: up 3% with news, any crowd, bought; this speaks against us). NE68's mirror speaks for us: up 8% before the open, bought in the auction, 21.7 / 2.0 / 5.4. New: the threshold in deviations, set from flows.

### RT-07 Downgrades from half past ten
- **From:** the third bullet of brief3 (household downgrades go on after the open) and CR-01.
- **Story:** at 10:30 one can *see* whether the small ones hold the name up against the note, instead of supposing it from its retail share.
- **Rule:** household names, downgrade known by 09:25, opened lower; lean 09:30-10:30, at least 20 tickets. Leaned over 0.06: short at the market 10:31, closing auction. **Control:** the along cell (870); equal gaps without a rating. **Dead** if leaned less along is under 10, or leaned under its cost.
- **Variant:** next opening auction.
- **Arithmetic:** 2,410 with 20 tickets in 2014-2017, 710 leaned, 870 along. Error about 9: a second witness. **14 at 6**, 180 a year.
- **Column:** `odd_*_n`. **Data:** have. **Nearest:** CR-01, CR-03, NI-01. New: entry when the cushion is seen.

### RT-08 One count, two signs
- **From:** findings 3 (the fifth and later faller of a day comes back more: 62.9 against 25.3) and 5 (household gaps go on), never joined.
- **Story:** the list of losers is one list. The more names on it, the less each is caught: surprise 0.065 with up to 4 household fallers a day, 0.026 with over 50, though those falls are larger. Uncaught falls overshoot and come back; caught ones stop too early and go on.
- **Rule:** at 09:25 the number of household names that open down 1.5 deviations (net of beta times SPY). F453's household gaps: full ticket under the median of the last 250 sessions, none in the top fifth. The same count, updated in the session, *raises* the ticket of PF45's fallers, bought in the session.
- **Control:** the index's own fall and volatility. **Dead** if both trades rise with the count (then it is the market's volatility), or if the household gaps don't earn less on high counts.
- **Arithmetic:** a weight, no trades of its own. The count is small: median 3 names, top fifth over 5. F453's household gaps (top 15% by share) since the count has a history: 5,689, of them 1,848 under the median and 1,272 in the top fifth. At 5.5% a trade the error between the two is **20 bp**, so this can show a sign and no more. If 60 under the median and 25 in the top fifth,
  leaving the top fifth out gives **+7 on 49.9 at 5.4**. Our counts are of whole-day falls, not of openings: that step is a guess. PF45's side: 420 fallers a year, already 62.9 against 25.3, so only the gaps are new. F457 already gives half of the crowd's extra in PF45 to the hedge: use the joint hedge.
- **Column:** `odd_*_n` showed the cause; the count needs none and runs from 2012. **Data:** have. **Nearest:** SH-02, ST-08, ST-03 (counts of freed names). New: opposite signs from one number.

### RT-09 When the index falls, savers buy what they know (wild)
- **Story:** on days when SPY falls over 1%, small customers buy household names that did *not* fall on their own (+0.020 to +0.030 against -0.016 on calm days). Those names end the day too dear against fund names of the same beta.
- **Rule:** SPY down 1% or more at 15:40. Names with a residual under one deviation and no item: short the top fifth by retail share, long the bottom fifth, matched on beta and industry, about 150 a side; closing auction to the next close.
- **Control:** days with SPY *up* 1% (must not pay the same way: else it is beta); 0.3-1% down for the dose. **Dead** under 6, or if the up days give as much with the other sign.
- **Arithmetic:** 111 days in 2012-2017, 18 a year, only 4 in 2017 (up 1%: 139). A basket matched by industry deviates by 34 bp on an ordinary day (28 to 40 by year), more after such days: error about 4. The surprise is small (0.04), so **8 at 5** for both legs, and it earns in nervous years only.
- **Column:** `odd_*_n` (the reason). **Data:** have. **Nearest:** TS22, CF16 (who sells the morning after). New: the names that did nothing.

---

## How much can be decided
RT-01, 02, 04 and the duel of RT-05 have errors of 3-4 bp and can be decided on these years. RT-03, 06 and 07 only as one pooled slope; RT-08 gives a sign; RT-09 is worth one cheap look. **Order: RT-04 and RT-01 first**: together they decide whether there is a law at all. RT-02 doesn't depend on it. In-session at one end or both: RT-02 (out at 10:00), RT-04, RT-07, RT-08 (its PF45 half).

## What B checked at the end
Counted again or for the first time: RT-02 (payers by yield), RT-04 (cells), RT-05 (cells, frenzies), RT-08 (openings), RT-09 (days, deviation of the basket). Lowered: RT-02 for low yielders 9 to 7, RT-04 with an item 8 to 5, RT-05 from 12 on 500 to 7 on 590, RT-09 from 10 to 8.
Not checked: that the lean of RT-01 isn't just the size of the move (larger moves are leaned against more: 0.021 / 0.039 / 0.044 at 1.5-2.5 / 2.5-4 / over 4 deviations). The control by size inside thirds is therefore the first table to read there.
The trade store was not used by B either.

## Rejected
- *The wholesaler's gap as his inventory* (F-09, A): it doesn't move with his position. *The improvement level as a gate for resting orders* (A6, B3): perhaps 30,000 fills in one-tick names, error near 5 between outer thirds, for a hoped 4; and the last bucket's range does the same for nothing.
- *The middle is still busy on results nights* (A1, B1): next morning 1.05 of norm. *The middle went quiet after a fall* (A2), *parted twins with a swollen middle* (A5): parity of the spread, too few events.
- *One order, two clocks* (A): he is 2.5% of the afternoon's volume; 450 cases a year. *Finished by tonight* (B2): falls with it.
- *Telephone tickets* (A3), *small catch, large let go* (A4), *savers against traders* (B6), *large or small behind the mark* (B5): large tickets have no memory, and in 2017 part of them aren't the public's.
- *Frenzy in company* (A7), *who joins the knife* (B4): NI-01 with a finer column, and the ten-minute return says the same.
- *The hand that lets go* (B): mostly chance; the real cases (529) go on selling the next day. *Falls inside the session by lean* (A): F-07 sorted them already, 38 became 6.
- *One wallet* (B): the total bought grows with the number of fallers, and nothing is sold to pay for it.
- *Rises at the high are chased, rises far below it are sold* (A): not in the counts beyond 3 deviations.
- *Weekly savings plans* (A): no weekday stands out. *The two o'clock batch* (B): real, $1m a day, gone in 2016. *Programme days* (B): 0.2% of a day's volume.
