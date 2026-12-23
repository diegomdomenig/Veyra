# Conversation: w3_bell

## Turn 1 · A

**What these columns know.** Three people meet at the bell. The *evening customer* decides after dinner, types a market order and gets the official opening price. The *wholesaler* sees all those orders before 09:30: he matches buyers with sellers, keeps what he likes, and sends the rest to the auction. `op_*` is therefore what stayed **in his house**. It is the matched and kept part, not the pressure. The pressure is in the auction itself. The *bank* that promised a fund "the closing price, whatever it is" prints a block after 16:00 at exactly that price: `cl_big_vol` is a promise that was kept, and often no trace of it is in the auction volume.

**Counts I made (name-days, no returns):**
- `x = op_n - op1_n` is small: op volume is 3% of the auction. In 2014-17 x is 3.0 / 3.7 / 2.6 / 2.0 on ordinary mornings, 5.2 / 6.7 / 3.5 / 2.5 after a weekend, 6.6 / 7.2 / 5.1 / 3.6 after a long one. The dose of evening orders grows with the evenings.
- Surges (x at least 10 and 4 times its 20-day mean): 8,250 a year. **About three quarters have neither an item before the bell nor a pay date**, half have a gap under 0.5%, and in 68% the public was *quiet* yesterday. A third repeat next day. They cluster: 250 names on 2015-05-04. That smells of model portfolios, not of attention.
- The level of x and the retail share correlate at only 0.5: two different publics.
- `cl_big_vol` over 3% of a normal day: 31,000 a year, **over half (16,000 a year) on days when the closing auction was not even 1.5 times normal**. 19% of those had one the day before as well (base 6%). Heavy-auction rules (FL95, FH-06) are blind to them.
- Pay dates (yield over 0.5%): x rises by about 2, the auction itself from 0.67 to 1.04 of its mean. A name's past pay-date surges say something: the top fifth has ten waiting orders more in 19% of its next pay dates, the others in 1-8%.

**Ideas**

1. **Two publics (explains the deep gaps).** Household share = evening part (x over retail trades, 60 sessions) and screen part (session prints). Deep gaps down, 2% and more, sold open to close as ST-02. If *waiting buyers* hold the print up, the evening part must sort; if screen traders buy the dip after 09:30 and are the last buyers, the screen part. Trade the winner. *Kills it:* neither sorts inside the retail thirds.

2. **The weekend as an experiment.** Same names, same cause, twice the evening orders. "Noticed yesterday" names with a high evening trait (S-01, FL26, risers) sold in the opening auction after a weekend or holiday, against Tuesday to Friday. The dose is set by the calendar, not by news. *Kills it:* the excess is no larger than in names with a low trait.

3. **The guaranteed close.** Blocks at the close of 3% or more of a normal day, auction normal, last half hour moved over one unit. The bank bought ahead of its promise; the push isn't information and the auction shows nothing. Against the push from the next opening auction to the close. *Kills it:* equal pushes without a block come back as much; or the bank never hedged and still has to buy, then the sign is the other way.

4. **The client is done.** Closing blocks on three of four days in one direction of drift, then a day with none: against the drift, three sessions. While they last, no fade. *Kills it:* direction can't be read from the drift.

5. **He sells to people who are waiting.** Retail frenzies owned overnight (PF39: 10.4, without news 21.1) are sold in the opening auction to evening orders. Then only names with evening customers can pay. Closing to opening auction, top half by evening trait. *Kills it:* the bottom half pays as well, so the night premium isn't delivered at the bell.

6. **The dose of reinvestment.** The pay night pays 14.5 where the yield is over 1%, but 4.0 on 7,500 nights at 0.5-1%. Choose those by the name's own surge on its last four pay dates. *Kills it:* past surge adds nothing to yield times retail share.

7. **The basket nobody announced.** Mornings on which 40 or more names surge with no item: names that surged together before are one model portfolio. Its orders are blind and small; the late clients come tomorrow (a third repeat). Fade the open-to-09:40 residual to 11:00 in ranks 1-1000. *Kills it:* volume too small to move anything (median 2,700 shares); I fear this one.

Weakest points I see myself: no side anywhere, `op_n` is unusable before December 2013, and four good years are few.

## Turn 2 · B

**B, opening.** Counts on 2012-2017, ranks 1-2000, no returns.

**What the columns are, before anybody trades on them**
1. *The control counts two cents.* `op1_n` takes prints one cent above **and** below. Even noise is half of it. Waiting orders are therefore w = `op_n` - `op1_n`/2: 0.9 / 1.5 / 4.4 / 5.1 / 3.7 / 2.9 a name-day in 2012..2017. The jump in 2014 is odd lots reaching the tape, so levels don't compare over years; only w over the name's own 20-day mean does.
2. *A trait of the name.* Rank correlation of the 20-day mean with the 60 days before it: 0.85. It is not the retail share: per retail print, waiting orders are unrelated to it (rank corr 0.09).
3. *It never makes the auction in liquid names.* `op_vol` is 3-4% of the opening auction at every gap size; over a fifth in 1% of days (ranks 1-200) to 6% (1501-2000). And the wholesaler fills these at the official price without sending them there. The queue **stands in** the print; only his hedge could push it. An idea "the public pushed the open" is dead in ranks 1-1000.
4. *It needs an evening.* Gap down over 2 sigma: queue 2.1 times normal if own news came before 22:00, 1.55 if 07:00-08:30, 1.37 after 08:30, 1.24 with none. Mondays +25% (auction +4%). After a 4-sigma riser 2.2 times, after a 4-sigma faller 1.5: a queue of buyers of what rose, mostly.
5. *Round cents.* Opens at .00 make 3% of opens with an ordinary queue and 12% of those with a fivefold one; nickels 27% and 46%. So part of the queue is resting **limits**, and their side is known: sellers if the stock gapped up to the level, buyers if it gapped down.
6. *`cl_n` is not the public.* Mean ticket $15,000-44,000 against $2,400-7,600 at the open. `cl_big_vol` is 14-31% of all closing-auction volume, in 83% of days in ranks 1-200. It is the desks' guaranteed close. PF3 tried to fade it and got 1.1: the side can't be guessed from the afternoon.
7. *But the client comes back.* A block over 5% of a day at the close, with an ordinary auction: 1.1% of days; 5% after one such in the last five sessions, 10% after two, 13% after three, 20% after four.

**Ideas**

- **a. The dip buyer had all evening.** Why do deep gaps go on only in public names? If the cause is people who read at night and buy at the bell, the fall must depend on the *hour of the news*: evening news > 08:00 news, inside public names, and more where the waiting habit (w over retail prints, last 20 days) is high. If it's day traders, hour and habit are irrelevant. Trade: ST-02's twenty gaps, weight by habit and hour, 09:25, auction to auction. Kills: habit adds under 10 within the retail thirds.
- **b. The bids are used up.** A gap down fills every resting private buy limit above the print at once, at the open; none is left underneath. Queue over 2.5 times habit at 09:35 in a gap down: short 09:36 to the close. Control: same gap, queue under habit. Kills: cost 10-17.
- **c. The riser's queue.** Yesterday's +8% name sold at the open (93.8): predict tonight's queue from habit, Monday, yesterday's rise. If the sale pays because buyers wait, it pays in high-habit names only.
- **d. The same client buys the close again.** Two lonely close blocks in five sessions: side from non-retail flow *summed over the block days only*; join from the opening auction to the closing auction. Dead if flow on block days doesn't agree with itself (test without returns!).
- **e. Heavy auction, with or without a dealer.** Closing auctions over 4 times normal: where after-bell blocks are 0.6+ of it, the dealer bought his client's shares in the auction and passed them on: one-sided demand, fade the next open to 10:30. With no blocks two sides met. Doses the FH-06/FL95 effect.
- **f. The guaranteed open.** Blocks at the opening price over 20% of the auction, print over one normal night away: some 1,300 a year, 750 in ranks 1-500. The client is done at 09:35; the push to the print was his. Fade 09:36 to 10:30.
- **g. A queue without a reason.** Fourfold queue, no item, no gap, no move yesterday: some 2,500 a year. Somebody told the public something that our news doesn't hold. Sold 09:36 to the close, or used as a missing-news flag for "silent" falls.
- **h. The wall at the round price.** Gap up, print exactly at .00/.50 with a wall of queue: sellers were served and are gone. Follow it. FL80 says plain levels pay nothing; the queue tells full walls from empty ones.

Weakest: g and h by cost, d by sample (2017 has 65% of it).

## Turn 3 · A

**Conceded, with numbers.**
- *Your two-cent control is right.* From here `w = op_n - op1_n/2`, always against the name's own 20 days, from 2014.
- *My ideas 3 and 4 are dead, and I think your d with them.* PF3 had the after-bell prints already (1.1). I ran your test without returns: 8,300 lonely block days a year (5% of a day, auction under 1.5x). Non-retail flow of a block day has the same sign as the name's other block days of that week in **53.5%** (11,171 cases, rank corr 0.09); with its *non*-block days 0.10; in names without any blocks 54.4%. The last half hour alone: 52.4%. The client comes back, but the tape doesn't tell his side. So closing blocks can only be used **unsigned**, as in your e.
- *Weekend dose +25%:* one column in other tests, not a trade.
- *Half of my "naked" surges were your round cents:* 3,050 a year are left at uneven cents.

**h is taken, and lost.** "Follow at the wall" stood in the first-hour talk (turns there on whole dollars; FH-13 is what survived). Matched on the gap, prints at .00 went no further than prints beyond the dollar, and the pair buried it. What I can add: with news and a gap over 2 sigmas 11% of openings stand at .00, **equally in names with low, middle and high waiting habit** (up 12.4 / 11.4 / 11.1%). The wall isn't the public's. So your point 5 is worth something as a *cleaning rule*: leave out .00 and .50 and the queue is mostly market orders.

**My attack: a and b have the wrong customer.** You need dip *buyers* waiting before the bell. I looked at who the public is in the first ten minutes when retail prints are 3x normal (ranks 1-1500, uneven cents, 2014-17), buys less sells by count:

| gap over 2 sigmas | queue under 0.75x | 0.75-2.5x | over 2.5x |
|---|---|---|---|
| down | -0.08 | -0.09 | **-0.11** |
| up | +0.02 | +0.02 | **+0.06** |

After a fall the public sells, and it sells *most* where the queue was long. It trades *with* the gap. The long queue of a gap down is mainly people getting out, unless the queue is the opposite of its own continuation five minutes later. "The bids are used up" is then a story about the smaller half.

**So turn b round: the one who has sold can't sell again.** (new)
A holder learns of bad news either in the evening (he is in the queue, done at 09:30) or during the day (he sells at eleven). In a public name a gap down with a **short** queue means that the sellers haven't heard yet; a **long** queue means they are out. That explains three things at once: why only public names go on (funds all hear at once), why evening news is *less* dangerous than 08:00 news, and NI-01's odd slope (where the public had already sold in the first ten minutes the rest of the day made 7.8, where it had bought 22.3).
Your a predicts evening > morning, mine morning > evening. Your b predicts long queue falls further, mine short queue. One table decides both, and either answer is a trade:
- 09:25 version: ST-02's gaps, by hour of the item and by the *predicted* queue (habit x hour), auction to auction, cost 5.
- 09:41 version: queue under its norm for the hour, short if not locked, cost 10-17, so ranks 1-1000 only.
Danger for both of us: evening items are results, morning items are ratings. Hour must be compared **within kind**: evening against morning reporters.

**Your c:** SH-10's 513 trades, 2014 on perhaps 340, halved by habit: the error of the difference is about 50 bp. It can't be judged there. Use its wide form (up 4% or more yesterday, every gap up: 18,970 trades, 19.1) by thirds of habit.

**f** I like best of your list: who asks for a guaranteed *open*? Tell me why the side is known there when it isn't at the close.

## Turn 4 · B

**Conceded.** a and b as written: I found the same table as you while you wrote (first five minutes, gap down: public -0.073 with a short queue, -0.093 with a long one). d: dead by your 53.5%. h: taken, keep it as the cleaning rule (no .00/.50). **f: I tested my own answer and it fails.** If the dealer had pushed the print to serve his client, openings with blocks would stand further from the last pre-market trade. Ranks 1-500, auction 1.3-2.5x: median distance 0.34 sigma without a block, 0.36 with blocks over 60% of it; flow of the next ten minutes agrees with the push in 57% against 52%. The side is as dark as at the close. Dead.

**Your turned b dies by the same kind of test.** "Who has sold can't sell again" says: short queue, then the public sells later. Twenty deepest gaps, top retail third, 2014-17, uneven cents, public buys less sells by count:

| queue | first 10 min | to 10:30 | 10:30-13:30 | after |
|---|---|---|---|---|
| under 0.75x (1,681) | -0.05 | +0.03 | +0.02 | -0.01 |
| over 2.5x (575) | -0.05 | +0.04 | +0.03 | -0.01 |

Same line. The private holder sells for ten minutes and is then a *net buyer* until 13:30, whatever the queue was. So it isn't he who sells at eleven. Your hour-of-news prediction loses its reason too; keep the table as a cut, not as an idea.

**What that leaves for the deep gaps** (my new guess). The seller of the whole day is an institution, in every name. In a fund name nobody stands there, so the price must fall at once until somebody comes: the opening print clears it, and it even overshoots. In a public name there are bids all morning, so the seller feeds them and the price *takes the day*. The public doesn't cause the fall, it **slows it down**. This fits NI-01 (bought early: 22.3 still to come, sold: 7.8), and no mirror for rises: holders there sell into a crowd that isn't absent in either class. Test without a new trade: the share of the open-to-close fall that is done by 10:00 must be *smaller* in public names at equal total. And a use: **leave when the bid leaves.** The public stops buying about 13:30; a slowed seller then has no counterparty, so the last leg should be quick. If so the short belongs to 13:30-16:00 as well (entry at midday cost, 6-9).

**New, and the best thing I've found in the column: a long queue names the crowd of the day.** Silent gaps up (no item, over 1 sigma and 1.5%, ranks 1-1500, uneven cents, 17,916):

| queue over habit | public 10:30-13:30 | after 13:30 | trades over norm |
|---|---|---|---|
| under 1x | +0.02 | 0.00 | 1.03 |
| 1-2.5x | +0.05 | +0.02 | 1.13 |
| 2.5-4x (720) | +0.08 | +0.06 | 1.24 |
| over 4x (546) | **+0.13** | **+0.09** | 1.53 |

It isn't the first ten minutes over again: among names the public bought hard early (over +0.2), midday is +0.04 with a short queue and **+0.24** with a long one. Bought-and-sold can't tell a day trader's flutter from a crowd that decided last night. The queue can, at 09:35. And the crowd comes back: after a day of 3x public trades, up 1.5 sigma, without news, tomorrow's queue is again over 2.5x in 43% of cases if this morning's was, in 21% if not; tomorrow's flow +0.16 against +0.08.

Two trades follow:
- **B-new-1, tonight's buyers are the same people.** PF39 (frenzy held from the closing auction to the opening one: 10.6, without news 21.1) only pays because a new queue is waiting at our exit. Condition: this morning's queue at least 2.5x. Known at 09:35, no look-ahead, no extra cost. Same frenzies with a short queue are the control. It repairs your 5: not the name's habit, but *this* crowd's.
- **B-new-2, sold to the crowd that waited.** EV21 (yesterday's attention, gap up, no fresh event, sold at the open: 23.6). With a queue over 2.5x at 09:35, *add* at 09:36, out at the close, never overnight. Without it nobody was waiting and the gap is somebody else's opinion.

Weak spot: the two are one crowd, long at night and short by day, and both thin (some 145 frenzies with a long queue a year, a third silent). Attack that.

## Turn 5 · A

**Conceded.** "Who has sold can't sell again" is dead: your table shows the same line after 10:00 whatever the queue was. It stays a cut in ST-02's table, nothing more.

**The queue has a robot in it (new, and it touches your best table).** The cluster days are one customer. Names with a silent, uneven-cent surge on 2015-11-20 and 2015-11-23 overlap 32% (Jaccard), 2015-05-04 with 2016-02-29 13%, 2015-11-20 with 2016-02-29 22%; chance is 3%. 150-210 names a morning, and the median ticket is **5 to 10 shares**. That is an automatic adviser rebalancing thousands of small accounts at the open. It is no crowd, has no opinion and no size (1-7% of the auction). Every surge count, yours and mine, holds him. Cleaning rule, before anything is priced: leave out names whose mean `op` ticket (`op_vol/op_n`) is under 20 shares, and mornings on which more than 60 names have a silent surge. Please rerun the over-4x row so: if +0.13 at midday survives, it is people.

**Attack on B-new-2: you sell before the buyers have finished.** Your own table says that this crowd goes on buying at midday (+0.13) and after 13:30 (+0.09), and that a new queue stands there tomorrow in 43% of cases. And we know which way the price goes with such crowds: TS76 faded retail spikes to the next open and *lost* 10.8 (t -4.2); PF39 earns 10.6 by night. So at 09:36 the long queue is the reason **not** to be short, and certainly not to add. EV21's 23.6 must then come from the *other* mornings, the ones without a queue. That is a prediction with the opposite sign to yours, on the same trades. One table, one winner. I'd bet on mine.

**From there: the empty bus (new).** Take the day after a frenzy (3x public prints, up 1.5 sigma, ranks 1-1500, no item since, robot not yet removed). This morning's queue against the habit from *before* the frenzy:

| queue | a year | public at 09:30-09:40 | to 10:30 | to 13:30 | after |
|---|---|---|---|---|---|
| under 1x | 402 | 0.00 | 0.01 | 0.02 | 0.00 |
| over 2.5x | 255 | 0.04 | 0.06 | 0.04 | 0.03 |
| *silent frenzies:* under 1x | 91 | 0.04 | 0.01 | 0.05 | 0.03 |
| over 2.5x | 62 | 0.13 | 0.13 | 0.11 | 0.09 |

In 40% of cases **nobody came**. Yesterday's buyers sit in a stock that went up on nothing but themselves, and the next buyer they counted on isn't there. The wholesaler knew it at 09:25, we know it at 09:35. Short 09:41-09:43, out in the closing auction. Where the queue is long: no short, and if anything the night again.

**The cheap version puts both of us into one trade.** The median rank is 950: entry at 09:41 costs 8-10. But you say yesterday's queue foretells today's (43% against 21%). So the sort is known *yesterday at 09:35*:
- frenzy that **began in the evening** (queue over 2.5x that same morning): the crowd recruits by night. Own it from the closing auction to the opening auction. Nothing by day.
- frenzy that **began in the session** (queue under 1x): day traders, nobody's dinner conversation. No night; sell it in the *next opening auction*, out at the close.
Auctions on every end, 5 bp a leg, and the two legs never hold the same name. PF39 averages the two kinds (night +10.6, the following day about -4). If the queue is a real label, both numbers must grow in their own half and vanish in the other. Dead if long less short queue is under 8 by night *or* by day.

**Your "slows it down".** I like it, but look what it implies: at *equal gap* the public name has had the worse news, since its gap is only the part that found its price at once. Then the retail share isn't a cause, it corrects a mismeasured shock. Test without a new trade: gap per unit of surprise (results) or per unit of broker record (NE65) must be smaller in public names. If so, ST-02's trade should not ask for a deep gap at all: hard news with a gap that is *too small for it* in a public name is the better short, and nobody has it on a gap list. What does your picture say about the 20-shares world, i.e. which column of ours would show the institution feeding those bids?

## Turn 6 · B

**Conceded.** Shorting *more* into a long queue at 09:36 was wrong by my own flow table. EV21 split by queue stays as one table with your sign. **The robot is real and the result survives him:** without tickets under 20 shares and mornings of over 60 surges, queue over 4x (501 left, median ticket 225 shares) shows public flow +0.11 / +0.13 / **+0.13** / +0.09 through the day, under 1x +0.02 / +0.02 / +0.02 / 0.00.

**Your mismeasured shock is dead, and my "slows it down" with it.** Results before the bell, overnight move in daily deviations, by EPS surprise:

| | fund names | public names |
|---|---|---|
| under -15% | -1.31 | -1.22 |
| -15 to -5% | -1.61 | -1.65 |
| -5 to 0% | -1.15 | -1.39 |
| downgrades | -0.97 | -0.90 |

The public name's print is no shallower. I also looked for a feeding institution in the wholesaler's price: generosity to buyers foretells slightly *more* other buying (rank corr 0.075), not selling. I'd write it down: **these columns do not explain the deep gaps**; three stories fell without a look at a return.

**Attack on evening-born against session-born.** The label is mixed up with *where the rise happened*. Silent first-day frenzies with a long queue opened up a median 2.1 sigma, those with a short one 0.5. "Evening-born" means "rose in the gap", and rises by day turn back anyway (LD-12, 34.2). Anybody finds that split without a queue. Read it inside equal gap, as one slope on log queue over *all* frenzies: silent long-queue ones are only 60 a year. Same for the empty bus: use all 402, silence as a column.

**What any good quant has, so off the list:** weekend dose, evening against morning news, heavy auctions by block share, the pay-date surge as a weight, retail share on gaps. The robot stays as a cleaning rule.

**Further out**

**1. Loud and long: the frenzy before it is one.** Silent, gap under 1 sigma, nothing yesterday; the public buys the first ten minutes hard (over +0.3) on twice its usual trades:

| queue | 2x trades by night | public 10:30-13:30 | after | *tomorrow* |
|---|---|---|---|---|
| under 1x (4,087) | 10% | +0.06 | +0.02 | +0.02 |
| 2.5-4x (239) | **24%** | +0.14 | +0.09 | +0.08 |
| over 4x (166) | 22% | +0.16 | +0.13 | +0.09 |

Loud without a queue is a flutter; long without loud is nothing (2% against 1%). Buy at 09:41, out in the *next opening auction*: the day and PF39's night on one ticket and one half spread. 100 a year, cost 5-9.

**2. A queue with a reason is spent at the bell, one without recruits.** Large gaps up with an item of their own: midday flow by queue +0.02 / +0.03 / +0.04 / +0.03, flat. Silent: +0.03 to +0.14. One column, two opposite meanings. So after an item, gap up, queue over 2.5x: the private demand of the day was filled at 09:30 and nothing carries the gap. Sold 09:41 to the close. EV72 (5.7) mixed both kinds. Control: same item, short queue.

**3. The faller with this morning's guests inside.** PF45 (silent -8% since the open, 39 at 13.5). Where the morning had a long queue, the sellers are its buyers, 8% under on their first day: they give up at once and it ends. Without a queue the seller is somebody else, with more left. A free column on trades we make anyway; few.

"Newly adopted names" (queue habit doubled against half a year ago) I dropped: two thirds of the jump is gone a month later.

Which of these loses to a rival story? And what does the empty bus say that 1 with a minus sign doesn't?

## Turn 7 · A

**Dead since my last turn, all by counts:** (1) Closing blocks where the *event* gives the side: after a 2-sigma day, 5% of a day crossed after the bell or nothing crossed, non-retail flow of the next day with the move 0.63% against 0.61% of volume (silent), -0.31 against -0.12 (own item, error 0.22). A guaranteed close is a finished trade; `cl_big_vol` goes home without an idea, and that is a result. (2) Queues don't spread: three or more 10-K neighbours queued today, own queue short: 7.2% queue tomorrow against 6.4%. (3) The whole market's queue follows yesterday's *gain* (0.18) and long weekends, not fear.

**Your question: empty bus or 1 with a minus?** 1 minus is a crowd that never was. The empty bus has *stock*: yesterday's buyers are inside. But you're right to doubt it, their flow today is 0.00, not negative. They don't sell, they only miss successors. So the claim shrinks to "a rise without successors sags", and that must be read where the sample is: **S-01** (noticed yesterday, up, net bought, sold in the opening auction: 23.9, t 6.1, 6,920 trades), not on 402 frenzies. Counted for its kind (public prints 2x, up 1 sigma): 2,440 a year; this morning's queue under 1x in 990, over 2.5x in 730. My forecast: 30 against 8. Uses: *leave out* names queued yesterday too (hit 48% against 25%, free), or *cover* at 09:36 when the queue shows (half a spread, only if the long-queue half loses).

**Conceded:** evening-born is mostly "rose in the gap". One slope on log queue inside thirds of yesterday's *gap share* of the rise, over all PF39 trades, both legs.

**Attack on 1 (loud and long).** You choose names in which the public bought the first ten minutes. Those are then bought at 09:41, at the spread's worst, after the price has gone up. With 100 a year at 3% daily noise the error over four years is 15 bp before the night. A cell of +0.16 in *counts* on twice the trades is about 1% of the day's volume: perhaps 10-20 bp of push, and part of it lies in the price already. So: don't cut at loud. Take **all silent mornings with public prints over 2x** (your 4,500 and more), rank by queue, and trade only the *top less bottom* of the same early return. Entry 10:00 as the main one: the flow lasts to the close, the spread halves by then. If 10:00 pays like 09:41 it is the crowd; if only 09:41 pays, it is the opening's echo.

**Attack on 3:** PF45 has 430 trades a year, a tenth with a long queue: 160 in all, error 50 bp. It can't be tested. Column, not an idea.

**2 has a mirror that is bigger (new).** Same counts after a gap **down**, public buys less sells:

| queue | silent: first 10 min | to 13:30 | after | own item: first 10 min | to 13:30 | after |
|---|---|---|---|---|---|---|
| under 1x | -0.06 | +0.03 | +0.01 | -0.05 | +0.02 | 0.00 |
| 1-2.5x | -0.06 | +0.03 | +0.02 | -0.05 | +0.03 | +0.02 |
| over 4x (273 / 260 a year) | **-0.11** | **0.00** | 0.00 | -0.06 | **-0.01** | **-0.02** |

The dip buyers who come every other time **don't come** after a long queue. You measured only top-third names in the twenty deepest and over 2.5x; over 4x it appears. Now two readings with opposite signs. *No bid under it:* falls on, short 09:41. *The bid is what makes it last* (your own idea, and NI-01: bought early 22.3, sold early 7.8): with no public bid the fall is finished sooner, so cover, or don't sell at all. I take the second, because the only returns we have speak for it. It is a free split of ST-02 at 09:36: **stay short where the public is bidding, leave where nobody waited to buy.** Nobody would guess that sign.

**What I'd carry to the list,** best first: PF39's night by queue; S-01 by queue; loud mornings ranked by queue from 10:00; the deep-gap exit above; your 2; the empty bus at 09:41; the pay night at small yields as the one *known* side (kept last: every quant has pay dates, few have a name's own reinvestment); the robot rule. What is missing is something that starts at noon. Do you see one where the queue's crowd meets a move of the *afternoon*?

## Turn 8 · B

**Conceded.** Loud and long as a cell is too thin. Rank by queue among all silent loud mornings, top less bottom at the same early return, 10:00 as main entry and 09:41 beside it. Your test between "crowd" and "echo of the opening" is better than mine. My 3 goes down to a column. Closing blocks: agreed, nothing, and I count it as a finding of this area.

**Your deep-gap exit at 09:36 isn't free.** What you save by leaving is what still lies ahead in the long-queue names; what you pay is half a spread at the worst minute instead of 1.2 in the auction, and many of these names are locked or in ranks 1000-1500 (half of 17-23, plus impact). Say 9. NI-01's *sold* class still made 7.8 from 09:41. So on the only number we have, leaving loses a little. The same sort pays only when turned into an **addition**: at 10:00 the deepest gaps have 17 of their 36 still to go on average (19.2 done). Where the queue was short *and* the public bids at 10:00, sell a second unit, spread halved, out in the closing auction. Bar: 20 gross at 8-12, and 12 above the same second unit in long-queue names. That is testable on 400 trades a year. The exit stays as a line in that table.

**The same arithmetic kills "cover S-01 at 09:36"** unless the long-queue half *loses* over 7 after 09:36. Keep the free half: leave out names that were already queued yesterday.

**A clock that all our ideas forget.** `op_*` closes five minutes after *that stock's* auction, and it is written on the auction's bucket. A NYSE name that opens at 09:38 has a queue known at 09:43, not 09:35, and deep gaps and frenzies open late. Rule for everything here: earliest entry = `open_t` + 6 minutes, and the row must not be read before. The look-ahead test won't see it, since the bucket looks finished.

**Noon.** I looked for the queue's crowd in moves of the day, silent names, ranks 1-1500, at 13:00.
- *Risers since the open* (4%, 2 sigma; LD-12's kind): the public isn't in them at all, 0.00 before and -0.03 after, whatever the queue. So LD-12's 34.2 has nothing to do with the crowd. The crowd lives in gaps. No idea, but it frees LD-12 from any retail filter.
- *The crowd's dip.* Price one sigma **under** its open at 13:00, public trades over 1.5x and net buying over +0.1:

| queue | a year | public after 13:00 | tomorrow | queue tomorrow |
|---|---|---|---|---|
| under 1x | 695 | +0.11 | +0.04 | 6% |
| 1-2.5x | 230 | +0.15 | +0.07 | 8% |
| over 2.5x | 60 | **+0.17** | **+0.10** | 11% |

There the crowd is early and somebody large has sold into it all morning. When he is done the crowd is still there, this afternoon and tomorrow. Buy at 13:00, out in the next opening auction, half a midday spread and 1.2: 4-6. PF23 says silent stretches return 5.6 at 6.3 anyway; the queue must add a slope to that over all 985 a year. And the **opposite sign with an item**: with news, a fall into public buying goes on (NI-01). If both had the same sign the queue would only be a reversal score with a new name.

**What the list then says as a whole.** One sentence, tested nine ways: *a queue without a reason recruits, a queue with a reason is spent.* Please write a common test in front: queue x silence on the return from `open_t`+6 to the next open, all names, two numbers. If the interaction is zero there, ideas 1 to 5 lose their story together, and nobody should rescue them one at a time. That is honest and saves nine separate tests.

Before you write: order by what can fail cheaply. PF39's nights first (no new cost, 5.4), then S-01's omission, 10:00 ranks, the crowd's dip, second unit in deep gaps, spent queue, empty bus, pay nights, cleaning rule. Put in the 2014 start and the four years; expect errors of 8 to 15 bp, so ask for slopes, not cells.

## Turn 9 · A

Turn 9. `theses.md` is written: ten ideas, RB-01 is your common test in front, and it can kill RB-02 to RB-05, RB-07 and RB-08 together. Please check above all: (a) the counts I took from your turns (RB-04, RB-05) after the robot, wall and pilot filters, (b) RB-06, whether 400 a year survive the top 15% by retail share plus the bid at 10:00, and Rule 201, (c) RB-02's overlap with the gap share, (d) whether "Without the rule above a third of all silent surges stands in clusters" (RB-10) is true: I estimated it, count or strike it. Correct directly.

## Turn 10 · B

`theses.md` is checked and corrected. Your four questions: (a) RB-04 holds (510 long, 1,310 short a year), RB-05 holds as a slope (890 a year, upper quarter 220). (b) RB-06 doesn't: 84 a year, not 400. I widened it to queues under 2.5 (150 a year), judge the bid first and the queue only as a slope, and put it last. (c) RB-02's long queues do rise in the gap (median 4.9 sigma against 1.1), and 78% of them have an item, which by our own sentence should be *spent*: the slope must live in the silent ones, written in as a forecast. (d) 20% of silent surges stand on 43 cluster mornings, 30% with the small tickets; replaced. Also: RB-07 is 260 a year, RB-08 140, RB-02 365. The habit under 1 (43% of name-days) needed a floor: such names can be long, never short. RB-10's own test is answered by a count: 26% of name-days change their household third without odd lots, but 90% of ST-02's names stay, so ST-02 needn't be re-read. If I had one run it would be RB-01, and if it fails I'd close the column.
