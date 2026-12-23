# Conversation: w3_tickets

## Turn 1 · A

**I counted before I believed.** Half hours of May 2013, 2015, 2016, 2017 (names with a one-tick spread for the first three points, no returns after anything; `pairs/w3_tickets/a_count*.py`).

1. **Improvement is not a quote of inventory.** Gap A = improvement per share for sellers less for buyers. Its rank correlation with the public's net side of the *previous* half hour is -0.05 / -0.01 / -0.01 / +0.04; with its own last value 0.06-0.09; with the last price move 0. By F-09's own rule ("if it never moves with the imbalance the thesis is dead before a return is looked at") F-09 is dead. In the same half hour the gap goes with the side traded, but with a sign that turns in one-tick names over whole days (-0.15 in 2013, +0.15 in 2017). That is a change in the business, not fear. What is left: the *level*, both sides together, falls a little when prices move (-0.05 to -0.08).
2. **`nn_*` doesn't mean what the brief says.** In a one-tick name a public buy prints at the ask less a fraction. If the last print was at the *ask* it is a downtick, so `nn_bs`; if it was at the *bid*, an uptick, `nn_bb`. So "buying into a falling price" mostly means "buying just after somebody else has lifted the offer". Read rightly it is new: did the public arrive *in company* (`nn_bs + nn_sb`: same side as the last print) or *alone* (`nn_bb + nn_ss`)? 44-49% come in company; own memory 0.16.
3. **The middle is the one column that remembers.** Midpoint prints over off-exchange prints, less the name's mean: 0.48-0.50 from one half hour to the next, and it hardly reacts to the price (-0.05). Trap: a spread of two ticks has its middle on a whole cent, so `mid_n` vanishes when the spread goes from one tick to two. Always compare with the same spread.
4. **"Shares bought and sold" always meant the large tickets.** Net retail shares go with the net of $20,000 tickets at 0.75, with the net of odd lots at 0.17. Odd and large sides hardly know each other (0.11-0.17). Odd lots persist (0.37), large ones don't (0.12-0.18). So PF49, TS76 and PF39 tested the rich; the small crowd was never asked by side.

**What each fears.** The wholesaler is paid for flow that knows nothing, so he fears tickets that know. The dark-pool trader fears being seen, so he waits in the middle and goes on tomorrow. The odd lot fears missing it. The $20,000 ticket is a client of an adviser, or a programme.

**Ideas**

- **A1, the middle is still busy.** A name with results or a call today goes on overnight (12.0 / 15.4 / 3.7), nobody knows why. If it is an institution that isn't finished, midpoint prints from 14:00 to 15:40 stand above the name's norm for that hour. The event gives the side, which the middle never has (why FL75 failed). Limit: top less bottom third of the middle must be 8 or more. Killed if total volume sorts as well.
- **A2, the middle went quiet.** Session fallers without news (39 / 3.2 / 13.5): buy only once the midpoint share falls back below norm after having swelled during the fall: the seller has gone. Sweeps and flow couldn't tell (F401), because he wasn't on the tape. Killed by few events.
- **A3, telephone tickets.** Downgrades in household names go on. If advisers ring their clients, `large_sell_n` rises between 09:45 and 11:00 while odd lots buy. Enter 11:00, closing auction. A direct proof for CR-03's story, which had only brokers' names.
- **A4, small catch, large let go.** The deepest gaps fall only in household names. In the first ten minutes: odd lots buy, large tickets sell. Same total flow, opposite make-up. NI-01 (22.1 at 17) mixed the two.
- **A5, twins.** Which leg was pushed can't be read from flow. Drop parted pairs in which *either* leg's middle is swollen: somebody is working there and will go on. 10 to 15 at 5.5.
- **A6, the professional's gate.** Our resting orders in the largest names (7.1; wildest fifth 12.3 at 2.4) die of informed fills. The improvement *level* is a professional's price for just that risk, minute by minute. Rest only while it is at or above the norm. 15,000 fills a year: the one idea here with real power.
- **A7, frenzy in company.** Public buying alone against a selling tape is absorbed; in company with it the wholesaler must cover in the same direction and the price overshoots. PF39's nights by company, not by size.

**Weakest:** A4 pays 09:41 spreads; A2 may have 40 events a year. **What kills all of it:** the tick pilot, odd lots only from December 2013, so three clean years.

## Turn 2 · B

**Opening B: three of the new columns don't measure what brief3 says. That comes first, because the ideas follow from it.** (Counts 2012-2017; 48 sampled sessions with measured quotes, 6.0m buckets of 5 minutes, 2014-2017. No returns after anything.)

1. **`nn_*` reads the other way round.** A public buy prints a fraction *under* the ask. If the print before it was at the ask, ours is a downtick; if it was at the bid, an uptick. So `nn_bs` ("bought into a falling price") means the public bought **right after another buyer**. Test: one-tick names, by net non-retail flow of the same bucket from -1 to +1, `nn_bs/(nn_bs+nn_bb)` rises 0.28 → 0.44 → 0.70, and `nn_sb/(nn_sb+nn_ss)` falls 0.71 → 0.45 → 0.28. With wide spreads the slope is the same but flatter (0.32 → 0.48). `nn_bs` is the joiner; `nn_bb` meets a seller.
2. **`imp_*` sees only the last cent.** It is 1.21 tenths of a cent at a one-cent spread and 1.29 where the spread is 35 cents (2014). A true improvement can't be equal there: a fill 2.3 cents inside shows as 0.3. It is a price in **one-tick names** only (about a quarter of buckets). There it behaves like one, faintly: buyers get 1.50 when the public sells hard and 1.35 when it buys hard; sellers mirror it. Both sides get less in moving buckets (1.27 against 1.51 in still ones). But buy less sell improvement says **nothing about the flow of the next half hour** (rank correlation -0.007 with retail flow, -0.003 with the others', 137,000 half hours). He charges for what has happened; he doesn't forecast it.
3. **`mid_*` depends on the parity of the spread.** With a two-cent spread the middle is a whole cent and can't be seen: 10.1% of volume at one tick, 6.0% at 2-2.5, 7.9% above 5 (2016). A "dry-up" is often a spread that went from one cent to two. Again: one-tick names only, against the name's own norm.

**What is really new**
- **Two publics.** Daily imbalance by number of odd lots against that by value of large tickets: rank correlation 0.12 (one-tick), 0.05 (others). The old "retail flow" in shares is the large tickets' flow (0.79). Large tickets are 51% of retail shares in 2012 and 64% in 2017. So every retail result by volume was about people with $20,000 orders. Odd lots have habits (autocorrelation 0.39 after one day, 0.22 after twenty), large ones hardly any (0.10 / 0.05).
- **Midpoint orders live for a day.** Surges over twice the norm on normal volume (1,200-3,000 a year): 2.4 times the norm, next day 1.10, then 0.98; the norm of all days is 0.92. Within a day half hours correlate 0.44. A surge in the morning leaves the afternoon 24-29% over the norm, with no more volume than usual.

**Ideas**
- **B1. The working order and the night.** On results days, names that go on overnight (12.0 at 3.7): is the midpoint share of 14:30-15:40 still twice the norm? The institution isn't finished (nights go on) or is (they don't). One-tick names, auction to auction. *Kills it:* total volume sorts as well.
- **B2. Finished by tonight.** Residual move over 1.5 deviations, no news, midpoint surge: a single buyer pushed it, and the count says he is gone tomorrow. Fade from the closing auction to the next close. *Control:* equal move, dry middle (somebody in a hurry who knows something): should go on. Cost 2.4-5. *Kills it:* no difference.
- **B3. He takes back his improvement.** In a one-tick name, improvement on **both** sides falls 25% under its norm while the price is still. That is fear, not direction. Use: veto on resting orders (LL77, PX-06). *Kills it:* last bucket's range vetoes as well.
- **B4. Who joins the knife.** Deep gaps in household names sold at 09:41 made 22 at 15-17 if the public bought. Split that buying: met sellers (`nn_bb`) or joined a bounce (`nn_bs`)? Joiners overpay and are followed by nobody. *Kills it:* the ten-minute return sorts as well.
- **B5. Large tickets or small ones behind the household mark?** The 49.9 of the household gaps: large tickets are traders on margin, small ones savers. Weak power: only about 90 gaps a year are in the top 15% by one and not near it by the other. A slope inside the class, not a cell.
- **B6. Savers against traders.** First half hour, large and odd-lot counts both over 0.3 and opposite: 1,300-1,750 a year in ranks 1-1000, median rank 170-250, no unusual gap. Go with the large tickets from 10:00 to the closing auction. Cost about 4. I expect 3-6 gross; it dies easily.
- **B7. The falling stock where savers stop buying.** Falls inside the session (39 at 13.5): wait until odd-lot buyers no longer outnumber sellers. *Kills it:* fewer than 60 a year.

**The point I would attack myself:** columns 1-3 shrink the universe to one-tick names, mostly under $50, and spreads there are *dear in bp* when the price is under $15.

## Turn 3 · A

We found the same three faults alone, so they can stand as fact: `nn_*` is reversed, `imp_*` and `mid_*` need one-tick names, "retail flow in shares" is the large tickets. I drop F-09's trade with you.

**Your strongest point against me: midpoint orders live for a day.** I took it to A1/B1 and counted results days, one-tick names, 2012-2017. Midpoint share of 14:00-15:40 over its norm, against the *next* day:

| that afternoon | n | next morning | next afternoon | volume next day |
|---|---|---|---|---|
| under 0.6 | 660 | 0.85 | 0.87 | 1.32 |
| 1.0-1.5 | 2,216 | 1.02 | 1.00 | 1.35 |
| 1.5-2 | 367 | 1.05 | 1.04 | 1.32 |
| over 2 | 103 | 1.22 | 1.13 | 1.47 |

Conceded: "he isn't finished tonight" is not what the middle says. Only 470 of 6,100 results days are swollen at all, and nearly nothing is left the next day. A1 and B1 shrink to one column on LW-01's trades, sign open. That isn't an idea.

**Attack on B6** (savers against traders, go with the large tickets). You say large tickets have hardly any memory (0.10 after a day; I have 0.12-0.18 after half an hour). Then no more of them is coming, and nobody is left to pay you from 10:00 on. "Traders on margin" is a guess: a $20,000 print with four decimals can as well be a fund's average-price fill, whose fourth digit is random, so its *side* is random too. That also explains why it has no memory. Before B6 or B5 is priced: do prints of $20,000 land in 0.4-0.6 cent as often as chance says (20%)? We don't hold that by size, so the honest name of the column is "large sub-penny print, side doubtful". B5 and my A3, A4 suffer the same way. Odd lots, with a memory of 0.39, are the clean half.

**New 1: one order, two clocks.** Your facts put together: a surge in the morning leaves the afternoon 24-29% over the norm, and the next day it is gone. So an institution's order ends *at the bell*, and that gives a sign that flips at a known minute. Take PF23/FA-01's 13:00 stretches (fade to the close 3.5 at 5.3, to the next open 6.4 at 4.7).
 - *Middle swollen* 09:30-13:00 (over 1.5 times norm): he is still at work. The fade earns nothing by 16:00 and everything after. Enter in the closing auction, out at the next open: cost 2.4 instead of 4.7.
 - *Middle normal or dry:* fade at 13:00 as before.
 Prediction to refute: 13:00 to close, swollen less normal at least 4 lower; close to next open at least 4 higher. If both legs look alike in both groups it is dead. 56,000 trades, perhaps a tenth swollen: enough to see it.

**New 2: the receipt.** Something you can't have expected, because it isn't a crowd but a machine. On pay dates (15,571 payers in our pool, 2014-2017) odd-lot buys of the **first five minutes** are 0.14 of a whole normal day's odd buys, against 0.01 on every day around it. At the open plus one day and minus one day: nothing. Sells: nothing. Large tickets: nothing. That is brokers reinvesting dividends. And it is a trait: the excess goes with the same name's own excess of the quarter before at **0.52**, while it goes with the yield at only 0.10. E-01 and PF41 (pay night 14.5 / 10.7 / 4.7; with much retail 19.5, without 0.9) had to *compute* the dose from yield, market value and retail share. We can now *read* it: how many such tickets came on the last four pay dates. Trade: long in the closing auction before the pay date, sold in its opening auction, for all yields, chosen by receipt per dollar of a usual opening auction. The new part is the 0.25-1% yielders (4.0 today), 10,700 of the payers, where yield is a poor guide.

**My question:** which *other* machines have a fingerprint only these columns show? I looked for weekly savings plans: no weekday, no bucket stands out. The first five minutes of odd buys in a name without a dividend may show others.

## Turn 4 · B

**Your question about random digits can be answered with data we hold, and you are wrong, so far.** Take buckets with *exactly one* sub-penny print in them: `imp` over shares is then its exact fraction, and `mid_n` = 1 says it was in the middle. Four months each of 2013, 2015, 2017:

| one print of $20,000-200,000 | 2013 | 2015 | 2017 |
|---|---|---|---|
| within 0.01 cent of the whole cent (chance: about 3%) | 36% | 35% | 16% |
| mean improvement, tenths (random digits: 2.0) | 1.26 | 1.28 | 1.69 |
| middle | 29% | 32% | 40% |

A random fourth digit can't do that. In 2013 and 2015 the sides of large tickets are a wholesaler's; by 2017 a good part isn't. Odd lots go the same way (60% within 0.01 cent in 2015, 37% in 2017; middle 15% → 35%). So neither half is "the clean one", and the marks are *best in the early years*. Above $200,000 62-74% sit in the middle; those are institutions. Your doubt stands for 2017 and must be a column in every test.
I tried to make a filter of this ("names whose improvement is near 2.0 aren't really public") and it failed its own test: the public's side has no more memory in the purest third (0.20-0.31 against 0.24-0.30). Dropped.

**B6: conceded**, for your better reason: large tickets don't come back.

**Attack on your New 1, one order, two clocks.** I counted it. Ranks 1-600, 13:00, 1.5 deviations from the open: about 10,000 a year, 3,200 in one-tick names, **430-480 with a swollen middle**. With a night's deviation near 1.2% that is a standard error of 2.4 bp over six years, for a difference of 4. "Enough to see it" isn't so. And the size: a morning surge leaves 27% more midpoint volume, on 9% of all volume. He would be 2.5% of the afternoon's trading. That doesn't hold a price against a fade. Stretched names have a fuller middle anyway (1.00 of norm against 0.90), because they trade more. Drop it, or keep it as a free column on PF23.

**Attack on New 2, the receipt. The idea is right, the column is wrong.** The excess is a median of 3 odd-lot tickets; that buys nothing. I looked for the shares. On pay dates the **opening auction itself** grows: median 1.04 of its norm under 0.25% yield, 1.15, 1.34, 1.58 (0.75-1%). Does a name repeat it? Auction size over norm against the mean of its last four pay dates:

- rank correlation **0.39**; the same past against the auction *five sessions later*: 0.007. Your odd-lot receipt against the auction: 0.10. The yield: 0.25.
- Under 0.75% yield, fifths by the past: 1.02 / 1.08 / 1.18 / 1.30 / **1.70**, with yields that hardly differ (0.3% to 0.5%). 1,290 payers in the top fifth.

So: **the bell remembers.** Long from the closing auction before the pay date, sold in the opening auction, for payers whose last four pay-date auctions were 1.5 times normal or more; short from the bell to the close as the second leg (PF41's way back: 8.5, open to 10:00 12.9). The new part is the low yielders that PF41 and E-01 throw away. Honest: this needs *no* column of brief3 any more, only your question. `op_n` and `op_vol` then say who it was (they go with it: 0.10 of the auction in the top fifth, 0.04 elsewhere).

**The other machine you asked for, and a warning.** Every weekday from spring 2014 to early 2016, between **14:00 and 14:05**, odd-lot *buys* jump 24-46% over the buckets around them, sells don't. It is a batch: AT&T, GE, Ford, Apple, Kinder Morgan; twenty names hold half of it, and the list is the same in both halves of 2015 (0.99). It is a savings broker that sends its clients' orders at two. It vanished in 2016-17 (single bursts at 11:05 and 14:35 remain). It moves no price ($1m a day in all) and it lives in no year that judges us. Lesson: **odd-lot tickets are partly robots with a clock**. Any rule on odd lots must leave out 14:00-14:05 or compare with the name's own bucket.

**New: the small ones come back.** PF39 (public buys 5 times its norm into a rise, held over the night: 10.6 at 5.4) has no cause. Who pays at the next open? Those who return. I counted 16,351 frenzy days, 2014-2017, *flows only*. Thirds by the odd lots' own net side that day:

| odd lots that day | odd lots, next first half hour | their buy tickets against norm | large tickets, next first half hour |
|---|---|---|---|
| -0.20 | -0.07 | 1.2 | +0.01 |
| +0.06 | +0.02 | 1.8 | +0.02 |
| +0.36 | **+0.17** | **2.2** | +0.02 |

The large ones are never back; the small ones are, on the same side. A share count can't tell the thirds apart (large tickets are +0.11 to +0.17 in all of them). Rule: PF39's nights, only where odd-lot tickets are net bought over 0.2; closing auction to opening auction, cost 5.4; I expect 16-20 against 4-6 in the bottom third. Dead under a difference of 8, or if the retail count without odd lots sorts as well. PF39 already pays 21 without news: small *and* silent should be the best cell.

**My question:** those small buyers are back after the bell, not in the auction. So does the night pay, or 09:30-10:00? And is there a mirror: small *sellers* after a fall?

## Turn 5 · A

**Conceded:** two clocks (your 2.5% of volume kills it better than the standard error), my doubt about 2013-2015 marks, and the receipt's column: the auction's own memory (0.39) is the better meter. But then say plainly in the thesis: E-01 already holds "own last four pay-date auctions" as an unprobed *filter*. New is only the ranking and the low yielders.

**Attack on "the small ones come back".** I followed frenzy days hour by hour (retail shares 5 times the 20-day mean, more bought than sold, up 3%, at least 40 odd tickets normally; 2014-2017). Net side of odd lots on the next day:

| | first 5 min | to 10:00 | 10-11 | 11-13 | 13-15 | last 30 min |
|---|---|---|---|---|---|---|
| small ones had bought (over 0.2) | 0.16 | 0.25 | 0.24 | 0.27 | 0.30 | 0.26 |
| small ones had sold (under -0.1) | -0.14 | -0.07 | -0.02 | -0.07 | -0.11 | -0.13 |

That isn't a crowd coming back in the morning; it is level all day, and lowest at the bell, where you want to sell to them. Much of it is the *name's habit* (your own 0.39 from day to day). So the thirds of your table sort names, not days. Two repairs: subtract the name's own mean of the 60 sessions before; and since they buy all of the next day, compare the next opening auction with 10:00. With my filter there are only 282 such days in four years; how do you get 16,351? If at "5 times" you count thin names with ten tickets, the net side is noise.

**New: the leaner. I think it is the cause of finding 5.** The same clock on the 20 deepest gaps (small net; an ordinary day of a household name has 0.09-0.12):
- household names: -0.08 at the bell, then +0.12 to **+0.19 until the close**. Other names: -0.19 at the bell, then about 0.03. Large tickets: near zero in both.
- the 20 highest gaps up in household names: 0.07-0.10, just as on any day.
- downgrades: household names +0.10 to +0.13, fund names **-0.03 to -0.07** all day.

So the small customer leans against a *fall* and does nothing about a *rise*. That is the asymmetry nobody could explain: he pays part of the bad news for the seller, the opening price stands too high, and it sinks while he goes on buying. After good news nobody leans, so nothing is left over. And in fund names, where small ones sell along, the print overshoots and comes back (CR-06).

**It is a trait known before the bell.** Half-year by half-year, a name's lean = odd-lot net on days under -1.5 deviations less its net on quiet days:
- repeats at **0.24**, in household names 0.32. The same in *shares* repeats at 0.11. The chase on rises: 0.07, median zero.
- on the deep gaps, the past fall-net foretells today's small net at 0.25; the retail share, our mark until now, only at 0.12. The two marks share 0.40.

**Rule.** The 20 deepest gaps (F453), at 09:25: odd-lot net on the name's own falls in the last 250 sessions (at least 100 tickets). Rank within the retail-share third. Short the leaners, opening to closing auction, about 5 bp. Household names split 2,041 / 961 / 713 by thirds of lean. Forecast: leaners 65, the bottom third 20.
**One law, three places**, always "after a fall, the more they lean the worse it goes on": (a) deep gaps; (b) household downgrades; (c) no-news falls inside the session: buy only where the small ones *sell along* (39 at 13.5 should be 60 there and 20 at leaners).
**Refuted if** the retail share still sorts inside thirds of the lean while the lean doesn't sort inside thirds of the share.
**Weak point:** single trades deviate by 5-6%, so top less bottom has an error near 24 bp in these years. Only (a)+(b)+(c) pooled, one slope with one sign, can decide it.
Nearest: F-02's temper (slope of *share* net on returns, for fades of rises and falls). By shares it is nearly not a trait.

**Before turn 6:** where is the lean strongest that nobody has looked? My guess: names *under* a price they remember.

## Turn 6 · B

**The small ones do come back.** You were right that 16,351 held thin names; I repaired it your way: at least 40 odd tickets a day normally, own mean of 60 sessions taken off. 6,247 frenzy days are left, 2014-2017 (you had 282 because you also asked for +3% and 40 a *side*). Thirds by the day's own surprise: next first half hour -0.05 / +0.01 / **+0.12**, their buy tickets 1.5 / 1.8 / **2.5** times norm. The habit is slightly *negative* in the top third, so it isn't the name. Conceded: they buy all of the next day, no more at the bell than later. But PF39 out at 09:35 makes 5.5 against 10.6 at the bell: the price is highest where the orders of the night meet. Exit stays the opening auction; 10:00 is a column.

**Attack on the leaner: its asymmetry isn't there.** You compared raw nets, and household names have a habit. Own 60-session mean taken off, household third, 2014-2017:

| gap in daily deviations | under -3 | -3 to -2 | -2 to -1 | quiet | 1 to 2 | 2 to 3 | **over 3** |
|---|---|---|---|---|---|---|---|
| small net | +0.073 | +0.055 | +0.039 | -0.013 | +0.026 | +0.019 | **-0.061** |

Error 0.007 at both ends, 1,000-1,300 name-days each. The small customer *does* sell into large gaps up, nearly as hard. So your law says: the largest gaps up in household names go on *up*. F453 bought them: -2.0, and F458 found no slope by retail share. Either the law is wrong, or the seller of a rise differs: he can sell only what he owns and is soon done, the buyer of a fall has a wallet. You must say which **before** the test. If gaps up of leaners (bought) don't earn, "the public pays part of the bad news" isn't the cause of finding 5.

**Your question, where is the lean strongest?** Your guess holds. Falls over two deviations, surprise of the small net: 0.012 within 3-10% of the 250-day high, 0.030 / 0.051 / 0.085 / **0.104** at 10-20 / 20-30 / 30-50 / over 50% under it. Up 60% from the low: -0.009. Price under $10: 0.110, over $80: 0.010. They average down. That distance is known in every year and needs no column, so it can be tested in 2012-2013 and wherever marks are bad.

**New 1: one wallet.** If savers cushion falls with their own cash, the cushion is thin when much falls at once. Counted, household names down 1.5 deviations, by how many such names fell that day: surprise 0.065 (up to 4) / 0.062 / 0.050 / 0.041 / 0.037 / **0.026** (over 50). The falls on crowded days are *larger*, which alone would raise it. It joins two results nobody had linked:
 - finding 3: the fifth and later faller of a day comes back more (62.9 against 25.3). Less cushioned, so the price overshot.
 - finding 5: household gaps go on. Cushioned, so the price stood too high.
 *Rule:* deep gaps of household names (top 15% by share, twenty deepest, 49.9 at 5.4), size of the ticket by the number of household names that open down 1.5 deviations at 09:25: full below the median, none in the top fifth. Forecast 65 against 25. **One number, two signs:** the same count must *raise* the session fallers that are bought and *lower* the gaps that are sold. If both rise with it, it is only the market's volatility.

**New 2: the leaner who doesn't lean.** Past lean on own falls sorts today's lean (0.20 for me; share 0.11). In the top third by past lean, 5,160 falls of two deviations, the small ones **sell against their habit** by 0.1 or more in 810. The people who always catch this stock have let go. That is capitulation read off the hand that drops, not off volume. Buy in the closing auction, out at the next close, own fund; cost about 4-5, 200 a year. Control: the same selling in names that never lean (1,460 cases) should give nothing. Dead under 12, or if the control is within 8.

**New 3: the whole wallet on one day.** When SPY falls over 1%, small customers buy household names that did *not* move (+0.020 to +0.030, against -0.016 on calm days). By your law those names are now too dear against fund names of the same beta. Baskets: short the top fifth by retail share, long the bottom fifth, beta and industry matched, closing auction to the next close; 25 days a year, about 150 names a side, 5 bp for both legs. Dead if the reverse pays after SPY rises too (then it is beta).

**Which of ours would any good quant already have?** I would strike: the split of deep gaps by first-ten-minute flow (NI-01 again), midpoint share on results nights, the improvement level as a volatility veto unless it beats the last bucket's range, large tickets after a downgrade (CR-03 with another column), parted twins with a swollen middle. All are "known trade times new column". Keep: the leaner, the wallet, the hand that lets go, the bell that remembers, small ones coming back.

**Asked of you:** go one step past the wallet. The cash must come from somewhere: what do the small ones *sell* on a day they lean, and is that name pushed down for nobody's reason?

## Turn 7 · A

**Your attack holds, and I commit before the test.** I repeated it with habit taken off and by distance from the high (I hoped rises at the high are chased and rises far below it are sold; they aren't, dropped). Household names, small net: gaps down 1.5-3 deviations **+0.02 to +0.06**, over 3 **+0.08 to +0.12**; gaps up 1.5-3 **+0.01 to +0.03** (no lean), over 3 **-0.04 to -0.11** (lean). So the law now says something nobody has asked: household gaps up *with an item of their own* go on **only beyond 3 deviations**, and earn nothing or less at 1.5-3. F453's mirror took the largest gaps in per cent, whatever the volatility, so it mixed both. Fixed now: bought from auction to auction, over 3 less 1.5-3 must be 20 or more. If it isn't, the lean isn't the cause of finding 5, and I'll write that in the thesis.

**One wallet: the arithmetic is against it.** With a fixed wallet the *total* stays, and the share per name falls as one over the number of names. Yours goes from 0.065 with up to 4 fallers to 0.026 with over 50: the total grows five times or more. That is no empty purse. And I looked for what they sell to pay for it (days with a flat market, fifths by odd-lot tickets caught in fallers): flat household names at their high -0.015 in the lowest fifth, -0.008 in the highest; 15-30% below it -0.031 and -0.030. Nothing is sold, anywhere. The plain reason for your slope: on a crowded day a fall is mostly the market's, and people lean against news about a *company*. So test your count on residual falls; if it dies there, it is F457's ST-08 again (crowd falls are the market, not the name). Keep it as a weight, without the purse.

Also dead, by our own files: my third place (c), falls inside the session. F-07 sorted PF45 by retail selling, and the difference shrank from 38 to 6. And it was wrong in theory: where there is no news, whoever leans is a *liquidity provider* and gets paid. The law holds only for moves **with an own item**. Moves without one (PF23) are therefore its control: there the slope must be zero or the reverse.

**New: the cushion is taken away at four o'clock.** The one place with power. Results or a call today, joined in the closing auction, out at the open: 12.0 / 15.4 / 3.7, cause unknown. If small customers absorb part of the news by day, the price is not done at 16:00, and at night nobody absorbs. So the night should pay **where they leaned against the day's move by 15:40**, and little where they went along. Both directions: they buy the fallers, sell the risers. Counted 2014-2017 (move over one deviation, at least 30 odd tickets that day, own habit off):

| | leaned by over 0.1 | between | along by over 0.1 |
|---|---|---|---|
| down | 1,571 | 1,504 | 881 |
| up | 1,520 | 1,785 | 772 |

They go on leaning the next day (0.05 and 0.04), those who went along go on too (0.14 and 0.08): so the cushion is back at 09:35, and the opening auction is the right exit. A night deviates by some 130 bp, so leaned less along (3,091 against 1,653) has an error of **4 bp**: this can be decided in four years. Forecast 17 against 5. Dead under 8. Rivals to beat inside thirds: size of the move, volume, retail share (NE59 found no difference between crowds by *share*, so a slope here would be the column's own).

**New, inside the day: the adviser rings, the saver leans.** Household downgrades known before the open, 3,357 in four years. At 10:30 the small ones' net less habit is known. Lean over 0.1: short at 10:30, closing auction, about 5.5 bp. Along: nothing. It is CR-01's household leg, entered at the time when we *see* the cushion instead of supposing it. Error near 9 bp: a second witness, not a proof.

**So one law, four witnesses, one sign:** deep gaps by past lean; gaps up beyond 3 deviations; results nights by today's lean; downgrades from 10:30. One control: the same slope without an item. I would write them as one family with one pooled decision.

**For turn 8:** give us two ideas that don't need the lean. Your "hand that lets go" and "small ones come back" are candidates; attack them yourself first. And is there an hour at which leaners stop on the day itself, so that a short could be *closed* there?

## Turn 8 · B

**The purse is conceded.** The total grows, so nothing is emptied, and your search for what they sell found nothing. But your replacement ("crowded falls are the market's") doesn't hold either: my falls were already residual to beta times SPY, and the slope is *steepest* where the name is the only faller of its two-digit industry: 0.057 (up to 14 household fallers that day) / 0.043 / **0.023** (over 25), errors 0.004-0.006. With company in the industry: 0.050 / 0.041 / 0.038. So it is attention: one list of losers, many names on it. It stays what you called it, a weight, and one with a sign: thin cushion, less continuation. It costs nothing and exists in every year.

**Attack on the family, 1: finding 1 already holds its counter-example.** Results *the evening before* and no call today: the public has had a whole session to lean, more than anybody who heard at noon. Your law says those nights go on where they leaned. They turn **back**: -4.3, t -3.9, 9,620 nights. If the cushion were the cause of the 12.0, this group should show it best. Either (a) inside it, the leaned names go on and only the others turn back, or (b) the night pays for *fresh* news and the lean is decoration. So evening-before reporters are not a footnote, they are the second half of the test: the slope leaned less along must have the **same sign and at least half the size** there. If not, the family loses its best witness.

**Attack 2: our two best ideas contradict each other, and that is a gift.** A frenzy night (PF39: up 2 deviations, public buys 5 times its norm) with small ones net buying is your cell "up, went *along*". Your law: nobody cushioned, the price is done, the night pays little. Mine: they are back tomorrow, so the night pays most. Same name, same bell, opposite signs. Write it as **one duel**: nights of names up 2 deviations, slope on the small ones' surprise by 15:40. Positive: those who return pay (mine). Negative: the cushion pays (yours). With an item and without one apart, because both can be right: cushion where there is news, crowd where there is none. PF39 pays 10.6 with news and all, 21.1 without; that already leans to "both".

**My own two candidates, attacked.**
- *Small ones come back:* too few. PF39 nights in names with 20 odd tickets a day: 1,766 in four years, 549 above +0.1 and 421 under -0.1. At 250 bp a night the difference has an error of 16; I forecast 12. At three times the norm 1,090 against 758, error 12. It can't be decided alone. It lives only as one arm of the duel, as a slope over all risers.
- *The hand that lets go:* "sells against habit by 0.1" is mostly dice: with 100 tickets, chance alone gives 0.10. By deviations of its own noise under -2: **529** of 5,160 falls in four years. Those are people: they sell on next day (-0.19 and -0.09, a day later -0.03 and -0.01). And there is the trouble: if they *go on* selling tomorrow, the closing auction isn't the end of it. In names that never lean the same selling goes on just as long (-0.20). So the hand isn't special. I drop it as a trade; it stays as the bottom end of your slope.

**When do the leaners stop?** Not during the day, you have shown that; the *day after*. Household names, falls over 2.5 deviations, small net less habit: day 0 **+0.065**, day 1 **-0.021**, day 2 +0.013, day 5 0.000. Rises: -0.042, then +0.002. The cushion stands for one session and is partly sold again the next morning. So (i) no exit before the first close; F453 agrees (noon 24.9, close 36.0, next open 43.5); (ii) your results names lean on for a second day (0.05) only because you picked those that had leaned; the group doesn't; (iii) for deep gaps the *next open* is the natural exit: 7.5 more for no extra cost.

**What contaminates odd lots: programmes.** On 2,616 name-days a side jumps to over four times its norm by 12:30 while the other side is ordinary, at normal volume: Linear, Paychex, Dover, 3M sold together on 2 June 2015; 55 names sold on 16 March 2016. Model portfolios changed for thousands of small accounts, and employees' shares sold on the day they vest (LinkedIn, Juniper, eBay; the trade is taken: CF5, NE29, and it lost). I hoped to trade the second day; the visible money is 0.2% of a day's volume. Dead. But of 20,822 falls of two deviations only **126** are such days, so the lean on falls is people. Leave them out with that rule all the same.

**Added, no lean needed: the bell, both sides.** *One name, two trades, at a price nobody must predict.* For payers with a remembered swelling of 1.5 or more: long closing auction to opening auction, then **short the same opening auction, out at 10:00** (PF41, over 1%: 12.9, t 5.6, at 10.6) or in the closing auction (8.5 at 4.8). The memory is known the evening before, so the order for the bell is simply twice the size. What is new and testable: at *equal yield*, does the remembered swelling sort the night? Payers under 0.75%, top against bottom fifth: auctions 1.70 against 1.02 of norm, 1,290 each; a quiet night deviates by 80 bp, so the error is 3 bp; forecast 9 against 2. This one can be decided, needs no sub-penny digit, and reaches back to 2012.

**For the page:** I'd take, best first: (1) results nights by lean, with evening-before reporters as second half; (2) the bell that remembers, two legs; (3) deep gaps by past lean and by drawdown; (4) the duel on risers' nights; (5) gaps up over 3 deviations with an item; (6) downgrades from 10:30; (7) thin cushion: one count that must raise PF45 and lower the gaps; (8) index-fall baskets, wild. Say in the head that `nn`, `imp` and `mid` were misread, and what each can still be used for. And give the *pooled* slope one number that kills the family.

## Turn 9 · A

Turn 9. `theses.md` stands: nine ideas in your order, with two changes. RT-04 is new (13:00 stretches, item against none, leaned against along): it is the family's control *and* a trade inside the session. RT-06 names CF11b's mirror (-15.2) as evidence against us. Counts I added: today-reporters 3,443 leaned / 1,808 along, evening reporters 3,512 / 1,932; downgrades by 10:30 only 710 / 870, median lean zero, so RT-07 is weak. Please check above all: RT-02's error and the 150 high yielders, RT-04's guess of 2,500 stretches with 30 odd tickets by 13:00 (I haven't counted it), RT-05's 500 a year, RT-08's count, RT-09's 40 bp, and the costs against the table. Correct the file directly.

## Turn 10 · B

Checked and corrected in the file; nine ideas stand, order kept.

- **RT-04 is much larger than you guessed:** 56,971 stretches with 30 tickets in four years (no item 11,586 leaned / 10,354 along; item 6,945 / 4,932), error of the interaction about 3. It decides the law together with RT-01, so test these two first. As a trade it stays near its cost; only the version to the next open (9 at 5) is one.
- **RT-02:** 460 payers a year under 0.75% with a memory of 1.5, and 290 over it, not 150. But PF41's own nights under 0.5% make 0.9 and at 0.5-1% 4.0, so 9 for the low yielders was too much: 7 against 0 is the test, 15 over 0.75% the trade. Day leg only there.
- **RT-05:** without an item 590 a year went along, but only 125 of them are frenzies. 7 for all, 14 for the frenzies. The duel itself has an error of 3-4 and can be decided.
- **RT-06:** added a witness for us, NE68's mirror (up 8%, bought in the auction: 21.7, t 2.0).
- **RT-08:** the count at the open has a median of 3; error 20 between its ends. A sign, not a proof. I took the 15 bp kill line out, because chance alone would cross it.
- **RT-09:** 111 days, 18 a year, 4 in 2017; basket 34 bp a day. 8 at 5.
- **Open, and written there:** larger moves are leaned against more, so RT-01's first table must be the slope inside thirds of the move's size.
