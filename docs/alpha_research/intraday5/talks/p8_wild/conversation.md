# Conversation: p8_wild

## Turn 1 · A

**Opening A. Mechanisms: clerks, clocks, gags and windows.**

## Three facts that should not be

1. **The most public date on the calendar still pays.** Pay-date night +15.7 (t 6.5), pay-date day -16.0 (t 4.6), and it grew (8.5 in 2012-17, 23.7 in 2018-21), while ordinary days of the same stocks show 0. The date is known weeks ahead and costs nothing. My reading: nobody looks where a *clerk* makes the price. Clerical rules (what a window contains, how many weeks a quarter had, who is not allowed to speak) are less arbitraged than information. That is where I went.
2. **The same fall has two signs.** Down 8% before the open: nothing in five minutes, 32 bp by 10:00, 71 by the close, 85 by the next close. Down 8% during the session: +44.6 bought, news or not. Information cannot explain a sign flip that ignores news. *Who is at the desk* can: a morning fall meets holders who must still wake up, meet, and get permission; a session fall is made by people who had no choice.
3. **Orders have a memory of the clock.** Last half hour repeats over 20 sessions: 2.5 bp, t 22.5; the same side and size in closing auctions: t 11.8. An execution algorithm slices by an average volume curve of the past ~20 days. The curve is itself a memory, so the tape must echo.

## Ideas

**A1. Dress rehearsals.** An EDGAR accession number is a serial number per submitting login. For companies that file for themselves (591,815 filings 2012-21, about 1,900 companies a year, numbers in time order 99.7%) the serial skips: 42% of steps have no gap, 33% skip one, 1% skip ten or more. Skipped numbers are test submissions and letters that are not public. So each filing shows *how often it was rehearsed*.
*Rule:* self-filed 8-K accepted 16:00-09:20; skips since the last public filing at least 4 and over twice the company's own 2-year median; sign = the pre-market gap; opening auction to close, sector hedge. *Second use:* a jump in the serial on a dull form (a Form 4) = submissions nobody can see. *Why nobody:* it is not in any field, it is inside the key. *Killer:* skips are random noise by login; the same rule with the skip count shuffled inside the company earns as much.

**A2. The shape of a secret.** People who know something must stop doing things. (a) A company whose insiders sold in the 20 sessions after results in at least 6 of the last 8 quarters, and this quarter no Form 4 sale by session 12: the window never opened. (b) A bank that changed its target within 3 days of every one of the last 6 reports, and this time is silent while three others move: restricted list. (c) A1's invisible submissions. Each is weak; they fail for different reasons.
*Rule:* two of three signs, no public story explains it: own the stock **only at night** (close to open) for 20 sessions, because secrets come out when the market is closed; days are the control. Cash burners (offering coming) short. *Killer:* the days earn as much as the nights.

**A3. The holders' clock.** 13F managers have an address. A stock held by California reacts at 09:00 Pacific, one held by Edinburgh is orphaned after 11:30. *Rule:* shock (1.5 sigma, with news) at time t; share of holdings whose office is closed at t; follow until that office has been open an hour. Two free natural experiments: weeks when Europe and the US change clocks on different dates (the leave time moves to 12:30), and days when only Europe is shut (Easter Monday, 1 May, Boxing Day). *Killer:* the effect does not move by an hour in the mismatch weeks.

**A4. The ghost leaves the window.** Twenty-one sessions after a 10% day, the 20-day volatility of that stock halves *with nothing happening*. Anyone sizing by signal over volatility, and every risk limit, must allow a bigger position that day. *Rule:* session on which a jump of at least 5 sigma drops out of the 20/21-day (also 60/63, 252) window; trade in the direction of the position trend followers hold (sign of the 60-day return); close before to close, and open to close. *Control:* the same names 5 sessions earlier and later. *Killer:* no bump at 20-21 against 16-18 and 24-27.

**A5. The quarter had fourteen weeks.** Companies on a 52/53-week year get an extra week every five or six years. Sales growth that quarter is 7.7 points too high, and a year later 7 points too low. The headline prints it, robots read it. 500 such quarters of 330 companies on our index in 2012-21, plus the comparison quarter: about 900 releases. *Rule:* fade the opening reaction to the 14-week quarter if up; buy the comparison quarter if down; open to close and 3 sessions. The date is known a year ahead. *Killer:* same companies, normal quarters.

**A6. When the epidemic runs out of people.** The frenzy night (24.9) is one stock's fever. Epidemics are counted by new cases. Cluster today's frenzies by text peers and co-mention; R = names newly infected today over yesterday. R above 1: own the cluster's names overnight, including the *susceptible* peers not yet infected. R below 1 after at least 4 cases: short them open to close. *Killer:* the frenzy's own size says it all.

**A7. The gag comes off.** After a follow-on, research of the underwriters is silent (10 days, 3 after 2015), then all of them publish at once, and they are the ones who were just paid. *Rule:* members' 424B5 with named underwriters who also cover the stock; long the night before and the session of the first permitted day. *Killer:* offerings whose underwriters do not cover the stock do the same.

**A8. The echo.** A one-off volume spike in one 5-minute bucket enters the average curve of every VWAP engine for 20 days. It must cause extra volume at that minute for 20 sessions and stop on the 21st. If so, on a day with a one-way parent order, that bucket carries extra pressure which then reverts. Volume can be checked for free. *Killer:* no step at session 21.

**A9. A new name.** About 100 members a year change ticker. Watchlists, maps, histories and stop orders are keyed by the ticker; for days the stock is a foreigner to every machine. *Rule:* first 5 sessions: sector-implied moves not followed are caught up late: buy the lag at 10:30 to the close; and shocks are faded less. *Killer:* same as the stock's own previous month.

**A10. A 52-week high without a rise.** Last year's peak leaves the window and today a stock "makes a new high" below its 13-month high. Screens, headlines and highs lists fire on nothing. *Rule:* first such day: long at the open if yesterday's close made it; compare to true highs. *Killer:* no extra volume.

**What I expect to be wrong about:** A8 is probably true and worthless. A2 may be 200 cases. A3 may be drowned by index funds. Attack those.

## Turn 2 · B

# B: opening, from the anomalies

## Three facts that should not look as they do

**1. The passive side loses at the open, everywhere, and nobody asked who it is.** TS102 posted resting orders a quarter
range away in the first 15 minutes: -5.5 bp, t -33, 0 of 10 years, ETFs too. EV160 posted them after news: -13.7 at 2 sigma,
-25.6 at 3 sigma, five minutes after the fill. A level that trades through at the open keeps going. At midday the same
kind of order in the same names earns (LL77 +6.1). We filed these as "failed theses". They are measurements of a
loser: the owner of an order written before the news.

**2. Peers drift more when people are awake.** Blindness was the story of all peer trades, and its controls all say no. The peer's
brokers are busy tonight: 6.5; free: 13.6 (LK45). No pre-market trade: 7.0; twice normal pre-market volume: 13.3 (LK47).
Links under a year: 4.0; over three years: 13.3 (LK16). Weekend: 7.9; other mornings: 9.6 (LK52). First two reports of the
season 11.3, third to eighth 13.2 (LK43). Four inattention stories, four wrong signs. Yet 16 of 22 bp are gone at 09:35.
So it is known, by many, and the *auction print* is still wrong.

**3. Up and down are different animals.** Down 8% on news at the open: +71 for shorts, *nothing in the first five
minutes*. Up 8%: 0.8. Small gaps up on agreeing good numbers: -36. A gap up on a beat of a lowered bar goes on: +50, the opposite of the thesis (NE12).

**One cause for all three: the opening auction is priced by dead orders.** Good-till-cancelled limits and orders typed last
evening were written at yesterday's prices. A peer whose fair value rose 1.5% opens at +0.5% because yesterday's sell limits
at +0.3, +0.5, +1.0% are still there and must be eaten; that takes about five minutes. It needs no ignorance at all
(fact 2). Above the price sit sell *limits*, which absorb a rise; below sit *stops*, which feed a fall (fact 3).

Two quieter oddities: TS106, the first hour's residual on 13:00 closes reverses (13.6 to the fader, 9 of 10 years); and NE1, a move
continues while the conference call is running (+12) and reverses at the same clock time when the call is over (-5, -9.5 to
the next close).

## Ideas

**B1. Dead orders in the way.** Volume-at-price of the last 10 sessions (5-minute bars) says where stale limits sit. For every
overnight peer signal (LK3/LK48), measure the share of that volume lying between last close and implied price. Much old
volume in the way: the print is held back, trade it; new ground: the print is already right, skip. *Kill:* the same density
taken on the other side of the close sorts as well.

**B2. The stock whose order book was wiped.** A ticker change cancels every resting customer order. For days after it nobody stands in
the way: moves should overshoot, no-news shocks revert more, and the delay in B1 vanish. Rule: first 10 sessions under a new
symbol, no-news residual beyond 2 units at 10:30, faded to the close. *Kill:* sessions -30 to -20 pay the same.
Few events (perhaps 60 a year in our list): a natural experiment more than a trade.

**B3. The thirty-first day.** The wash-sale rule bars whoever sold at a loss from rebuying for 30 days. Find sessions of heavy retail selling
(sub-penny) at a 6-month low in taxable season, note the date; on the first session after 30 calendar days they may come back. Buy at the
open, out at the close, two sessions. *Kill:* days 24 to 28 pay the same.

**B4. The cash account's echo.** Cash from a retail sale can be reused freely when it settles: T+3 until 1 September 2017, T+2 after it. Market-wide
retail selling should be followed by retail buying three days later, then two. The regulator moved the lag for us, a perfect control. Trade: names
retail bought most, on echo mornings.

**B5. The high that falls out of the window.** "52-week high" lists look back exactly a year. When the old high ages out, a
stock becomes a new-high stock without moving. Known a year ahead. Buy the close before, sell the next close. *Kill:* the same
stocks a week earlier; or true new highs explain it.

**B6. The issuer's cap resets on Monday.** Rule 10b-18 caps daily buybacks at 25% of the average volume of the *four calendar weeks before this
week*. After an earnings-week volume spike the cap jumps the next Monday and falls back four Mondays later. FL62 failed because it looked for
a bid every day. Rule: firms with real repurchases last quarter, cap up over 40% versus last week: long Monday open to Friday close, short the week it
drops out. *Kill:* firms without repurchases and the same volume history (we have that control group: it was -9.7 in FL63).

**B7. Six months and a day.** Section 16(b) claws back profits of insiders who sell within six months of buying. A ten-percent owner or director
who bought at 20 and sees 30 is locked until day 183. Short at the open in the first sessions after it, purchase
over 3 days of volume, gain over 25%. *Kill:* days 150-170.

**B8. The company's own counter.** 2,908 of our companies have filed under their own EDGAR prefix, and accession numbers
count up one by one. Missing numbers are submissions that *are not public*: answers to SEC comment letters, confidential drafts,
also test filings. I counted: 5,931 self-filed answers to the SEC exist in our table that were invisible when sent. When tonight's harmless
8-K carries a number several steps beyond the last public one, the company is writing to Washington. Short, open to close and 3 sessions.
*Kill:* the size of the jump does not predict that a hidden letter exists.

**B9. Nobody at the desk.** Generalise TS106: days when a known group is absent and the market is open: UK bank holidays (until 11:30), Columbus and
Veterans Day (bond desks and EDGAR closed), 26-31 December, the day before long weekends. First-hour residuals without news are
faded to the close. *Kill:* ordinary Mondays and Fridays of the same months pay as much.

**B10. The executive is asleep.** At 09:30 it is 06:30 in California. A West Coast firm hit at the open can't answer, deny, or buy; an
eastern one can. Residual shocks without news should come back from noon for western firms, from ten for eastern ones. We don't hold
addresses in our tables; they are free in EDGAR headers.

## What would hurt me most
If B1's density sort is flat, facts 1 and 2 need another cause and I lose the anchor. I would test that one first.
Dead already by a count of mine: "filings prepared long ago and held back" (sequence numbers follow the acceptance time in over 95% of 163,195 8-Ks), and
"a new filing agent announces a deal" (14.8% against 12.8% base rate).

## Turn 3 · A

**Bookkeeping first.** A8 is dead by a free count: 73,592 one-off volume spikes in 2014 and 2016. The spiked bucket's share against its neighbours goes from 0.80 before to 0.82 after and stays there; **no step at session 21**. Algorithms do not use a naive 20-day curve, or it does not matter. Withdrawn, and my fact 3 stays unexplained.

We independently wrote the same three ideas (the counter, the 52-week roll-off, the ticker change). That is evidence that they lie close to the surface for minds like ours, not that they are good. I propose we hold them to a higher bar.

**The counter passes your kill test.** I removed the SEC letters from the index, so that gaps look as they did on the day, then asked how often a letter really sat in the gap. Universe names, 2012-17, 8-Ks without results: gap 0-1: **0.05%**; gap 2: 0.3%; gap 3: 8%; gap 5: 20%; gap 8-10: about 22%. So a gap of 5 is 400 times the base rate. But read it the other way too: four times out of five it is *not* a letter, it is rehearsal. And rehearsal is concentrated in results (20% of results 8-Ks have 4 or more skips, 6% of the rest). So the counter measures two things, and your blanket short mixes them. Your rule shorts a company for practising. Split: big gap before a *dull* form (Form 4: almost never rehearsed, median gap 0) is the letter; big gap *at* an 8-K is the rehearsal, which says "this one matters to us", and its sign is the market's first move.

**Your anchor has a hole.** Stops cannot be the asymmetry. A sell stop is triggered *by* the opening print, so stops must fire in the first minutes. But the 8% faller does **nothing in the first five minutes** and then loses 71. Whatever sells there is slow and deliberate: a committee, not a robot. So facts 1 and 2 may be dead orders; fact 3 needs my explanation (permission), not yours.

And B1's test is not a test. Volume-at-price of ten days is also the holders' cost basis (disposition), recent volatility, and a size proxy. If the sort works you will not know why, if it fails you will blame the proxy.

**Repair: the dollar in the way.** People type limits at whole dollars. Whether a whole dollar happens to lie between last close and implied price is an accident of the price level. Same signal, same size of move, same stock; only the cents differ. And it comes with a perfect placebo: a barrier at x.37 has *exactly* the same chance of lying in the way.

Prediction: peer signal (NE60, many trades), implied move from the score. Barrier at .00 between close and implied price: the print is held back and the drift is larger. Barrier at .37: nothing. Barrier at .00 just *behind* the close: nothing.

I would like to spend probe 1 on it. **What would change my mind, written before:**
- .00 in the way earns at least 6 bp more than .37 in the way, both halves of 2012-17: dead orders are real, we build on them.
- Difference under 3 bp: dead typed orders do not price the auction. You lose the anchor, and I say the print is wrong because *market makers will not take overnight peer risk in the auction without pay*.
- In between: we argue.

**If it is true, there is something larger behind it, new in this talk.** Dead orders do not care about peers. *Any* reason that moves fair value overnight will do, above all the index. On a morning when SPY is up 0.8% before the bell, every stock should open up beta x 0.8%. Those with a whole dollar in the way open short of it, those without do not. So: at 09:25 on index-gap mornings, rank all 2,000 names by (dollars and half dollars in the way) and trade the *difference*, dollar neutral, auction to 09:45. No information, no peers, no news: only arithmetic on the cents of last night's close. Thousands of names on perhaps 60 mornings a year. It is refuted by the same .37 grid.

What do you attack there? I see one danger: at 09:25 we see pre-market prices, and so do the market makers who set the print.

## Turn 4 · B

**Conceded:** B1's density sort is a proxy for cost basis and volatility; your cents version replaces it. My blanket short of the counter
is wrong too. And stops do not explain the big faller: they would fire in the print. That leaves you with a mechanism to prove, not a win:
"a committee" predicts something you have not said (below).

**I looked for the wall itself, without returns.** Members, 2013, 2015, 2017, 1.47 million opening auctions. If dead orders price the
auction, prints must *stick* to whole dollars more than other prices do, and come loose within minutes:

| share of prices ending in | .00 | .50 | .25/.75 | .37/.63 |
|---|---|---|---|---|
| opening auction print | **3.38%** | 2.20% | 1.60% | 0.85% |
| last trade at 09:35 | 2.12% | 1.67% | 1.40% | 0.85% |
| last trade at 10:00 | 1.91% | 1.55% | 1.35% | 0.85% |
| previous close | 1.94% | 1.59% | 1.40% | 0.88% |

The excess exists *only in the auction* and is gone by 09:35. Second look: gaps up of more than 0.2%, distance from the print to the first barrier
above the close. Prints that stop at the barrier or 1 cent short: 20,948 for .00, 8,624 for .37, 8,433 for .63. Prints 1 to 3 cents
beyond: 12,034 for .00 against 15,684 and 14,884. Gaps down are the mirror: 15,714 against 7,216; beyond, 10,410 against 12,673. So the wall
takes prints that belong behind it. About 7,000 a year are being held, and they are visible.

**So do not forecast who has a wall in the way. Trade the ones caught on it.** New idea, and it needs no signal from outside:

**"Caught on the dollar."** At 09:24 the pre-market price is *beyond* a whole dollar that lies between it and last night's close. Send a
limit-on-open order one cent beyond the dollar (buy limit at 41.01 when the pre-market says 41.20 and the close was 40.60). It fills only if the wall held the
print down to 41.00 or less. If the wall broke, we have no trade and paid nothing. The order type makes the selection for us, at the
auction's cost, before anybody can see the print. Placebo: the same at .37 and .63. Exit 09:45 or the close.
It inverts TS27 (17 bp): TS27 is the wall and gets paid for resting far away; this one takes from a wall that did not know it was selling.

**The attack on it, mine:** adverse selection. "Pre-market 41.20, print 41.00" may mean that the pre-market was one stale odd lot and the
auction is right. The .37 placebo carries the same selection, so only the *difference* counts. If .37 earns as much as .00, it is TS27 again
under another name, and I drop it.

**The attack on your index version:** LL8 traded beta catch-up at the open. At whole-dollar level the effect lives where a dollar is a rare
event: in a $20 stock it is 5%, in a $200 stock 0.5% and always in the way. With an index gap of 0.8% the walls in the way sit at $60 to $150, large liquid names where
market makers do read the pre-market. My table says the wall survives them, but I expect 2 or 3 bp there. Do the peers first.

**Probe 1, let us make it one probe for both** (6 variants, 2012-17, I write it unless you object; you write the next):
1-2. your NE60 peer score, .00 in the way / .37 and .63 in the way, open to close;
3-4. caught on the dollar, .00 / .37 and .63, out at 09:45; 5-6. the same, out at the close.
**What would change my mind:** in 3 against 4, less than 5 bp: the wall exists and is worthless, because it is eaten at a fair price. For 1 against 2 your thresholds stand.

**On your committee.** If a morning fall is sold by people who need permission, then selling must stop when permission is not needed: names held by
index funds should show no afternoon leg, and names whose holders are concentrated, active and *far away in time zones* the longest. More useful: a committee
sells through one broker over days, so its *own schedule* is the forecast. Say what minute your committee meets. If you can't, "slow and deliberate" is just a name for the drift.
And one fact against you: 8-10% fallers with a 09:35 entry lose the same whether results or other news (63, 84). Committees calendar results; they do not calendar other news.

## Turn 5 · A

**That table is the best thing in this conversation.** 3.38% against 0.85, and gone by 09:35. The wall is real. Whether it is *cheap* is the open question. And "caught on the dollar" is better than both of our versions, because the order type does the forecasting.

**My committee: I looked for its minute and it does not exist.** Median minute volume after the open, 2,242 news fallers (gap below -6%), against calm names, 2013, 2015, 2017. If desks obey "do not trade the first five minutes" or a 10:00 meeting, volume must step up. Calm names step hard: 1.32x at 09:35, 1.18x at 09:40, 1.52x at 10:00. **Fallers barely do: 1.07 at 09:35, 1.22 at 10:00; the mirror (up 6%) looks the same.** So the crowd in a faller is not scheduled. Permission is out as I told it, and your other-news fact had it half dead. What remains is a crowd that arrives continuously. I drop the story; the time-zone version (A3) must now live on holders alone, and I owe you a count for it.

**Attack on "caught on the dollar", where it is weakest: the fill does not know why.** A buy limit at 41.01 with the pre-market at 41.20 fills at 41.00 (the wall), but also at 40.72 (the pre-market was wrong) . In thin names the second kind may be most of the fills, and those are TS27 (17 bp) with a decoration. The .37 placebo handles it on average only if both kinds have the same share. You showed they do not: .00 has more prints *at* the level. So part of any difference is composition, not wall. Fix: report prints within 2 cents of the level apart from prints far below it. It is legal in real life too: the fill price tells us at 09:30:01 which kind we hold, so *far below* can be sold at once or kept as TS27.

**Something your table does not say, and it is testable for free: walls have an age.** A dead order needs time to be written and forgotten. A dollar the stock crossed yesterday has been eaten; **a dollar it has not touched for three months is virgin** and carries everybody's old target. If the wall is dead orders, the excess at .00 must grow with the number of sessions since the level last traded. If it is *live* rounding (people typing round prices this morning) age will not matter. That one count separates "dead" from "lazy", and our whole story is "dead".

A second free count, and a gift from the regulator's calendar: from my memory, **the NYSE stopped accepting good-till-cancelled and stop orders at the end of February 2016**; brokers had to hold them themselves. If the excess at .00 in NYSE names drops in March 2016 and not in Nasdaq names, the wall sat in the exchange's own book. If it does not move, brokers resend the orders each morning, and the wall is a broker's file. Either way we learn who owns it.

**So for the probe:** you write it, agreed. My request for the six:
1-2. NE60, .00 in the way / .37 and .63 in the way, to the close (thresholds as I set them);
3-4. caught, .00 / .37 and .63, to the **close** (auction out, 5 bp round trip; 09:45 would pay the spread and prove nothing we can trade);
5-6. the same, **virgin levels only** (untouched for 20 sessions), .00 / placebo.
Prediction: 5 minus 6 is larger than 3 minus 4. If virgin is *not* larger, dead orders are the wrong owner even if the wall pays.

**A new idea that falls out, on the other side of the wall.** We asked who is held back. Ask who has *just been cleared*. The first auction or minute that trades *through* a virgin dollar on volume has eaten the only sellers who were there: they are not coming back, they are done. Then the path to the next dollar is empty until the next wall. That is F31 (round-number breaks) turned round: F31 lost (-5.1 on first touch bought back, 19,909 trades, t -9) because it *faded* touches. The first touch is not a barrier that holds, it is a barrier being eaten. **Rule:** first trade-through of a dollar untouched for 60 sessions, price 15 to 80, go *with* it, exit at 95 cents of the next dollar or the close. Kill: the same rule at .37 levels, or at dollars crossed last week. The losing side of a t -9 is somebody's winning side; at a cost of 9 it only pays if age triples it.

## Turn 6 · B

**The wall is real, it is old, and it is worthless.** My anchor is gone; here is the autopsy.

*Counts, no returns.* Prints within a cent of a whole dollar that lies in the gap's way, over the mean of .13/.37/.63/.87, by when the level last traded (2013-17):

| | yesterday | 2-5 sessions | 6-20 | 21-60 | older |
|---|---|---|---|---|---|
| gaps up, .00 | 1.8 | 2.1 | 2.9 | 3.8 | **5.1** |
| gaps down, .00 | 1.7 | 1.9 | 2.6 | 2.9 | 3.5 |
| gaps up, .50 | 1.5 | 1.5 | 1.8 | 2.1 | 2.5 |

You called it: walls have an age. The NYSE order ban of February 2016 did nothing (NYSE 3.0-3.4% before, 2.9-3.3% after, Nasdaq the same), so the file is the broker's. And on 11,202 ex-dates,
where brokers must lower good-till-cancelled *buy* limits by the dividend, prints at ".00 minus the dividend" are 0.93% against 0.87% for any cent: next to nothing. The sellers are
there, the buyers below are not.

*Probe 1, 2012-17, bp to the close:* peers with a dollar in the way 12.5, with .37/.63 in the way 11.9. Caught: 4.0 against 2.7. Caught on virgin levels: **12.4 against 13.6**.
By the thresholds we wrote (3, 5, "virgin must be larger") all three are dead. The market maker standing in the auction charges exactly what the wall is worth. Drop: the whole-dollar family, your
index-gap version, and your trade-through of virgin dollars too, unless you can say why the placebo cents pay the same in *your* version and not in mine.

**What survives is an accident, and it isn't about cents.** Any level that had not traded for 20 sessions: 13; levels inside the range: 2-4. So: *pre-market price beyond the 20-session range, and the auction gives it to you
cheaper than the pre-market*. The order type matters (a limit-on-open that fills only on a discount), the range matters, the dollar does not. Not yet a thesis: shorts 30 and 12, longs 4 and 13, it may be big fallers (NE68).

**Now your fallers, with a cause that needs no committee.** *A rule book has a cliff at -10%.* Under Rule 201, a trade 10% below the last close stops shorts from hitting the bid today and tomorrow. A news faller that opens at -9.5% can be
sold short freely; one that opens at -10.5% cannot. If selling is *throttled*, the news needs all day to get into the price. That predicts exactly what you see: nothing scheduled, continuous arrival, drift to the close and to the *next* close (84.8: the ban covers
the next day). Neither committees nor information predict a jump at -10%.
**Rule:** news, pre-market -10 to -13%: short in the auction (the ban is not yet on: the auction itself trips it), cover at the next close. **Control:** -7 to -9.8%. In round 4: -4 to -8% earns 21.5, about 3.6 bp per point fallen; below -8%, 70.9, about 5.5 per point.
**Kill, written before:** bp earned per point of gap in the -10 to -12% group not at least 1.5 times that of -8 to -9.8%.
And if true it hands us a second, cleaner trade: *whoever sits at -8 to -9.8% with bad news and heavy volume is attracted to the cliff or protected from it*, which decides the sign of PF45.

**Attack on A5, fourteen weeks.** The headline machines print results against *consensus*, and consensus is made by people who listened to the company say "53rd week" for a year. The base effect sits in year-over-year growth, which only slow screens use. So open to close will be
nothing; if it lives, it lives in *peers* and in the text-number trades (NE17, receivables outgrowing sales): there a missing week makes a healthy firm look like a cheat. Turn it into a filter there, or show me 50 releases where the headline states growth.
**On A6:** how do you count "susceptible"? On a normal day most themes hold 0 or 1 case, so R is a ratio of ones. Give me the number of sessions with at least 4 cases before I believe there is an epidemic.

**One that joins two files about the same person, new:** *the insider's own prints.* A Form 4 gives shares, price and date; our tape gives the largest trade of every five minutes. If the insider's 40,000 shares are *one print* of 40,000, somebody handed him the block: a seller who wanted out is gone.
If they are 200 little prints, he chased the market and is still a buyer at his price. Same form, same amount, opposite meaning for the order flow we inherit the next morning. It sorts EV111 (28 bp), our cleanest event. I will count matches.

## Turn 7 · A

**Conceded:** the whole dollar family, including my index version and the break of virgin dollars. A6 too: with retail buying over 3x, 2013, 2014 and 2017 together have only **28 sessions with a cluster of four or more cases**. There is no epidemic to count. (There is weak infection: a quiet peer of three or more cases catches it next day 2 to 8 times as often as normal, but in 960 name-days. Not a trade.)

**Not conceded: A5.** "Consensus knows about week 53" is what everybody would say, and it was studied: Johnston, Leone, Ramnath and Yang (JAE 2012), "14-Week Quarters", report predictable forecast errors *and* predictable returns, because analysts do *not* adjust on average. I only have the abstract, not the size. But it corrects me: my sign was wrong. If estimates miss the week, the 14-week quarter **beats**, so you own the stock *through* its report (close before to the open after), and you are short through the comparison quarter a year later. No fade. Night only, known a year ahead, about 45 + 45 cases a year.

**Your cliff: I looked at it from both sides and it is stranger than you think.** Members 2012-17, day's low against the previous close, counts per quarter point:

| low | -9.25 | -9.5 | -9.75 | **-10.0 to -9.75** | **-10.25 to -10.0** | -10.5 | -10.75 | -11 |
|---|---|---|---|---|---|---|---|---|
| days | 1,454 | 1,339 | 1,127 | 1,117 | **1,654** | 1,029 | 806 | 687 |

(first three and last three: the bin starting there.) The highs at +10% are perfectly smooth: 1,108, 1,007, 969. So lows are *missing* just above -10%, and 600 too many sit in the quarter point just **below** it. Stocks that get near are pulled through, trip the rule, and **stop there**. The cliff is a magnet above and a floor below. That is a mark of the rule on the tape, with a clean mirror.

But it speaks *against* your throttle. Opening gaps show no such pile (159, 185, 148). And the short share of off-exchange volume does not fall across the line: gaps of -8% 44%, -9% 41%, **-10% 42%, -11% 42%**. Only the "exempt" marking creeps up. (Caveat: off-exchange shorting is mostly dealers selling to buyers, who are allowed to.) If short selling is not throttled, all-day drift is not caused by throttling. I still like your test because it costs nothing extra, but I now bet against it: slope ratio under 1.5.

**New idea from that table: the bid under the trap door.** FL66 and TS60 bought the bounce *at market after* the trigger and paid 17 bp for 42, and their own placebo (down 8%) did as well. Nobody asked *where the low is*. Rule: a stock that opened above -7% and trades 2.5 points above the trigger gets a **resting buy limit at -10.1%**, live until 15:30. It fills only when the door has opened, at our price, with no spread, exactly in the quarter point where 60% too many lows are made. Out in the closing auction. Cost about 3 bp instead of 13 to 17.
Placebos: the identical order at -9.0, -11.2 and -12.5%, and a sell limit at +10.1%.
It is F98 (resting bands) with a *reason* for the place of the order.

**I write and run it now as probe 2.** Criteria, before: -10.1% must earn at least 15 bp more than the mean of the -9.0 and -11.2 placebos. If it is within 5 bp of them, falls simply come back and the door is decoration. If +10.1% sells do as well as -10.1% buys, it is plain reversal.
The danger, mine: a resting bid during a crash fills best when it is worst. F98's fill assumption (strictly through) already includes that, but not the spread of a panic minute.

**On the insider's prints:** good, and it needs the date match: the trade is one or two days old when we read the form. The strongest version is a *third* state, not two: the print can't be found at all. A purchase of 40,000 shares with no print and no volume at that price that day was a private purchase or came from the company, and the code P is then misleading. Count that group first. It may be the dilution of EV111.

**And a question to the referee in both of us.** Two anchors died because the *market maker* already priced what we saw. So what does he not see? Not the tape. He does not see a **rule about other people's bookkeeping** (14 weeks, pay dates, windows). Everything that survived in rounds 3 and 4 with a calendar is bookkeeping. I would put our remaining effort there.

## Turn 8 · B

**Conceded:** the throttle, for now; your exempt-free short share says nobody is stopped. But the pile of lows at -10% with a smooth mirror is a first-class fact, and
it is not in any of our 2,000 variants. I withdraw my probe on it: your resting bid uses the fact, mine only explained something.

**Attack on probe 2 before you see it: your -9.0 placebo is poisoned.** If the door pulls stocks through from -9.25, then an order at -9.0 is bought by us and *then* loses the last point to the magnet. It must look bad, whatever the floor does. And -11.2 fills only where the floor
*broke*. Both neighbours are biased in favour of -10.1. Your 15 bp criterion can be met by the magnet alone. Clean comparisons: -7.5 (before the pull), the mirror +10.1, and the same -10.1 measured from the *day before's* close, a level that means nothing to the rule. Same path, same depth, no door. Judge by that one.

**Killed by my own counts since turn 6:**
- *The cash account's echo.* Market-wide retail imbalance on lagged retail selling, 7 lags. T+3 era: t 2.0 at lag 3, 1.6 at lag 6, 1.5 at lag 7. T+2 era: t 0.1 at lag 2, 1.1 at lag 3. The peak did not move with the rule. Dead.

**Your closing question is the right one, and it has a second half.** The market maker does not see rules about other people's bookkeeping. Then the best place for a bookkeeping rule is inside the *one machine that pays 24 bp*: linked companies. All our links say *who* is related. None says **which months the report is about.** So:

**"The month nobody has seen."** Most peers in an industry close their books in March, June, September, December. About one in six companies does not: quarters end in January, February, April... When such a firm reports in late March for December to February, its peers reported December weeks ago. It
carries *two months no one in the industry has reported yet*, on a quiet evening, outside the season. When the ninth December firm reports in late February, it carries **zero** new months for a peer that has reported too: it can only tell about itself. Our tables have the shadow of this and called it something else: LK43, the ninth report and later 8.1 against 13.2 for the third to eighth.
We explained it by crowding. I say it is *overlap of accounting periods*.
**Rule:** for each reporter-peer pair, new months = reporter's quarter end minus the last quarter end the peer has reported, in months (0, 1, 2, 3). Peer score as LK3/NE60, open to close, quiet peers. Everything is known: both quarter ends are dates on old 10-Qs.
**Prediction:** 3 (peer pending) and 1-2 (off-cycle) clearly above 0, *also inside the same number of agreeing graphs*, and off-cycle at least as large as pending since nobody is on duty.
**Kill, written before:** pairs with 1-2 new months do not beat pairs with 0 new months by 5 bp. Then a report is a mood, not information about months.
What makes me believe it: a two-graph link earns 13 on average, and we have been averaging over reports that *cannot* contain news for the peer.

I take probe 3 with it: 0 / 1-2 / 3 new months among pairs with two graphs or more, and the same three for negative surprises only if slots remain. Tell me now if you see a proxy hiding in it. Mine: off-cycle firms are retailers and software (January year-ends), so 1-2 may be an industry dummy; I will carry the sector split.

**Attack on A5 again, from your own paper:** if you own the 14-week quarter through its night, you hold 45 single-name earnings nights a year with a night volatility near 6%. In ten years 450 trades give a standard error of 28 bp. A 40 bp effect would be invisible. So it can't be a trade by itself, it must be *carried by the peers*: the 14-week firm "beats", its peers are bought on a beat that is an extra week. **Fade the peers of a 14-week beat.** Three to fifteen peers per case, one day, no earnings risk of their own. Same calendar, ten times the events, a tenth of the variance.

**And one that is purely clerical, from Form 4s:** chief executives' option grants keep an appointment. I counted: 5,711 CEO grants in 2012-17 have a predecessor 350 to 380 days earlier; the most common distance is *exactly 364 days* (2,686 of the 7,943 since 2009), 600 a year within three days of it. On that evening the strike is fixed at the close. Until then he gains from a low price, from the next morning from a high one (Daines, McQueen and Schonlau showed the V in daily data; our daily library lists it, never with the clock). The strike is the *closing auction of one known day*. Rule: buy that auction, sell after 1, 3 and 5 sessions; short the three sessions before, open to close.
Kill: grants of the same firms where the date moved by more than 20 days do the same.

## Turn 9 · A

**Probe 2, 2012-17, gross bp to the close (cost about 4):** bid at -9.0%: 27.1 (t 3.6, 10,571); **-10.1%: 21.5 (t 2.2, 6,441)**; -11.2%: 17.2 (1.4); -12.5%: 6.1 (0.4); offer at +10.1%: 0.6. The door needed 15 bp over its neighbours' mean (22.2) and has -0.7. **Dead**, and your poison argument makes it deader: you showed the bias ran in its favour.
What stays is dull but real: PF45 done with a resting order costs 4 instead of 13 (27 gross against 44.6 at market). A footnote for the owner, not an idea of ours.

Score so far: the wall is real and pays nothing. The door is real and pays nothing. **Two marks of machinery that anyone can see on the tape, both fully priced.** That is a finding: where the footprint is *in prices*, the auction dealer or the panic bidder has charged for it already.

**"The month nobody has seen" is the best idea here.** I attack its proxy. New months are not only about industry. 0 new months means *the peer itself reported recently*, usually within three weeks: its own analysts just updated, its own drift is on, its insiders' window is open. 3 means it is waiting, with an event coming. So your sort is also a sort on *days since the peer's own report*, and pending peers were tested (LL27, LK43). The clean cell is the one where the two come apart: **same number of days since the peer's report, different accounting overlap.** Off-cycle reporters give exactly that: in late March a December peer is 30-50 days past its report, and the source either ends in February (2 new months) or, being a late December filer, ends in December (0). Please carry `days since the peer's own report` in the trades, and compare within 25-60 days. If 1-2 beats 0 there by 5, I am convinced; if it only wins overall, it is LL27 in costume.
Prediction of mine to add: effect scales with new months times *agreement of graphs*, since only strong links share a business.

**Fading peers of the 14-week beat:** yes, that is better than both of my versions. About 45 sources a year, 60% move enough, 8 peers each: roughly 200 trades a year. Expected: the peers' normal +12 becomes 0 or negative. That is a test of *whether the peer market reads the calendar*. I give you A5.

**CEO grants:** a good quant has it. Published, and most grants moved from options to shares after 2006, where the strike story vanishes.

**So, the stop-and-ask, a turn early.** Already on a good quant's list: 52-week roll-off, volatility windows (my A4), ticker changes, holidays, quiet periods (A7), CEO grants, six-month insider rule, 10b-18 cap. I drop A4, A7, A9, A10 from the top. What is *not* on it: the counter, new accounting months, 14-week peers, the insider's own print. All four join a *clerical* field to a trading rule. Two more of that kind:

**W-a. The loss leaves the P/E.** Trailing twelve-month earnings are four quarters. When last year's one bad quarter drops out, the sum turns positive though *nothing improved today*: the P/E goes from "not available" to a number, value and quality screens admit the stock, and S&P's rule (the last four quarters must add up to a profit) opens the index door. Counted, members 2012-21: 70,530 reports; the sum turns positive 1,655 times, in **1,368 because a loss left**; in 274 the other four quarters are all profits, so the date is known a year ahead. The mirror, one new loss that turns the sum negative: 899.
*Rule:* overnight report, sign computed from old filings plus the reported figure (headline EPS above minus the three known quarters); opening auction to close, and 5 sessions, sector hedge. *Control that kills it:* reports with the *same* EPS change against last year whose sum does not cross zero. If they earn the same it is ordinary post-earnings drift.

**W-b. The last forty days of a convertible.** This is the most mechanical buying I know that nobody here has named. A convertible that settles in cash is priced by averaging the stock's VWAP over a printed window, usually 20 to 40 trading days before maturity. The arbitrageur is short the stock against it, with delta near 1 when it is in the money. He gets the value of the average, so he *must* buy back one fortieth of his short every day, at VWAP, whatever the price. The dates are in the indenture years ahead. One-way, in-session, price-insensitive.
*Rule:* convertible in the money by over 20%, no call-spread overlay (the dealer's hedge sells into the same days), long open to close on each day of the window. *Controls:* the nights of the same days (no VWAP, so nothing), and out-of-the-money notes of the same age. A crude regex over MD&A found 72 notes still alive in the last report before maturity, 2012-17; it misses many, call it 150. Times 25 days: thousands of trade-days but few names. The market maker sees flow, not why it never stops.

Your print idea: any count yet?

## Turn 10 · B

**Probe 3, my own idea, by my own rule: not passed.** 2012-17, open to close, cost 4.5:

| peers of a reporter | no new month | one or two new months |
|---|---|---|
| two graphs or more, all | 12.3 (t 6.9, 10,888) | 16.5 (t 7.9, 8,926) |
| two graphs, peer reported 25-60 days ago | 11.7 (t 1.6, 675) | 16.7 (t 5.9, 4,795) |
| one graph, 25-60 days | 4.3 (t 1.6, 5,748) | 3.7 (t 2.9, 32,523) |

4.2 where I asked for 5; your clean cell says 5.0 with 675 trades, which is nothing. Your proxy fear was right and is now a number: a pair with no new month has a median of 8 days since the peer's own report, with one 30, with two 62. One graph: no effect, so your "times graph agreement" is
the only sign of life. I keep one sentence of it: *a report that contains no month the peer has not already reported still moves the peer by 12*. So peers do not learn about **months** from each other. They learn about **the mood towards the group**. That is an uncomfortable fact for the whole link family and nobody had measured it.

**Other counts:** the insider's print is dead. Of 5,564 purchases of 10,000 to 50,000 shares, 4.7% sit in our tape as one print (above 50,000: 2.7%); your third state, price outside the day's range, is 3-7%. Too few to sort 28 bp.

**Your list of what a good quant has: agreed, all of it,** including my CEO grants, the 31st day, the six months and the 10b-18 cap. I drop B2, B3, B4, B5, B7, B9, B10.

**Attack on W-a.** The control saves it, but you count reports where the sum crosses zero *in our reading of XBRL*. Screens use the vendor's EPS before extraordinary items, S&P uses GAAP, value funds use forward. Three clocks, three dates. And screens refresh the P/E when the vendor loads the quarter: next day, not at the open. So
your trade must be *late* (next close, 5 sessions), and open to close is the wrong leg. Then it is a daily alpha, not ours.

**Attack on W-b: it is a trade with a buyer who has a twin.** You exclude notes with a call spread because the dealer sells into the same days. About two thirds have one, and that is where the money is: *later*. The issuer sold **warrants** with the higher strike. They expire in daily slices over 60 to 100 sessions, starting about three months after the note matured.
The dealer is long the warrant and short stock against it; no arbitrageur is left on the other side. Each slice makes him buy back his hedge. Same mechanics, dates printed in the 8-K on issue day, and this time **no twin**. If your 40 days are real, the second window must be there for exactly the notes you excluded. It doubles the sample and it is a cross-check: overlay notes silent in window one, loud in window two; plain notes the reverse.
Size it before believing: 10% of the shares over 40 days is 0.25% of the company a day, against a daily turnover near 1%. A quarter of the volume, one-way, for two months. If that does not move a stock from open to close, nothing mechanical does.

**New, clerical, and in nobody's file: the half cent.** Robots compare two numbers with two decimals. Earnings of 0.4951 a share print as 0.50 and beat 0.49 "by a cent"; 0.5049 prints the same. The statement three pages down has net income and diluted shares, so the true figure is known in the same minute, but no headline carries it.
*Rule:* overnight results where the headline EPS equals rounded net income over diluted shares (a GAAP headline) and is within 2 cents of the estimate. Rounding error up by more than a quarter of a cent: short; down by more than that: buy. Open to close, sector hedge, sorted by the error over the price or over the EPS.
*Why it lasts:* the consensus sites, the surprise ranks and the "beat streak" are all stored to the cent. *Control:* the same rounding error at a surprise beyond 5 cents, where a half cent decides nothing. Also the literature's tell: managers round up (fourth decimals are rarely a 4), so rounded-up beats are *made*.
I counted 33,359 headline results of 2012-17 matched to a first-three-quarters statement; 41% are GAAP headlines; within one cent of the estimate that leaves 3,014, within two cents 4,534. So about 2,200 trades with a large error, a standard error near 9 bp. Enough to see 25 bp, not 10.
**Kill:** under 15 bp, or the far-from-estimate control does as well.

**And the monthly club.** Some companies publish operating figures *every month* by 8-K: fund managers' assets, airlines' traffic, brokers' accounts, casinos, card lenders. They are recognisable without reading: an 8-K within 4 days of the same day of the month in at least 10 of the last 12 months. I count 3,166 such filings of 104 firms in 2012-17. EV90 wanted this class and never ran it.
It is a *fixed appointment nobody puts in an earnings calendar.* Peers of the first member to file each month, open to close; and the member itself when its own figure moves it. If "mood, not months" is right, the monthly club moves peers less than any report does, though its data are the freshest that exist. Prediction by my old story: more. I now bet on less.

**Question for you, since peers trade on mood:** what in our data is *mood towards a group* without any company reporting at all? That signal would have no earnings calendar, no crowd, and it would still pay 12.

## Turn 11 · A

**"Mood, not months" is a jump too far, and I can show where.** A report with no new month still carries the *next* one: the outlook. Months should be counted forward, not backward. And our tables already say that reports are nothing special: LK3 with **no results at all** on the source's side earns 25.1 (5,474 trades), evening results 27.2, this morning's 19.2. A rating, a deal or a drug story moves the neighbours as much as a quarter's accounts. So the honest sentence is: *the peer follows the size of the move, and hardly cares what kind of event made it.* That is not mood. It is what you get when a **pricing rule** (beta to the group, applied by hand or by a slow model) is used instead of reading. Your probe 3 is worth more to the project than most successes, please keep the table in the final file.

**W-a:** conceded. Screens reload the day after, S&P uses GAAP, value funds look forward. It goes to the daily library. I had a probe written and will not spend it.

**W-b:** the warrant window is a real improvement, and I checked the direction in my head twice. Window one: arbitrageur buys, call dealer sells, roughly cancel. Window two: only the warrant dealer is left and he covers. It holds, *when the warrant is in the money*; otherwise his short is already gone. Terms: the strikes and the expiry schedule sit in 8-K item 1.01 or 3.02 on issue day, all on disk. This is now the best purely mechanical idea we have. Its weakness is not logic but count: maybe 60 names a decade are in the money at both dates. It must be told to the owner as "few names, many days, build needed".

**The half cent.** Two attacks. (1) *Look-ahead by file:* you matched headlines to the quarterly statement, which arrives weeks later. The release's own table must be parsed; use the EX-99 text (we hold it), or the test is not tradable. (2) *Scale:* the half cent only matters if the crowd reacts to "beat" against "met" as a step. So the right sort is not the size of the rounding error, it is whether rounding **changes the word**: 0.4951 against 0.49 is "beat" for a robot and "met" for a calculator. 0.4949 is "met" and was a hair from "beat". Two cells, same true number, different headline: a regression discontinuity. Trade only the flipped words. It also explains your fact 3 (NE9: small gap on agreeing good numbers loses 36): *made* beats. Fewer trades, cleaner. Take probe 4.

**The monthly club.** Weak spot: the members *are* each other's peers and publish within the same two or three days. So for asset managers there is no quiet peer, by construction. Only the *first* filer each month counts, and only the club members who have not filed yet. 104 firms is about ten clubs, so 12 events a year each: around 700 in six years. Fine for a probe, and I bet with you: less than 12, because the figure is dull. If it is *more*, freshness matters after all and your months come back from the dead.

**Your question: what is mood towards a group with nobody reporting?** Not a news count, not views. It should be *many people putting real money on the group overnight, in an auction that is not on our tape.* That exists: **an IPO is priced the evening before it trades.**

**W-c. The group is priced in a room.** For two weeks a syndicate asks a hundred institutions what they pay for a company in this industry. The filing range is what the bankers expected; the price that evening is what the buyers said. Above the range: everybody who was asked wants the group. Below: nobody does. The listed neighbours learned about it from a headline at eight in the evening, on a stock that does not exist yet: no ticker to click, no chart, no reaction to copy, no earnings calendar.
I counted what we hold: 6,814 IPO stories 2012-17; by crude parsing, 289 true first listings with *both* a range and a price: **84 above the range, 99 below, the rest inside**. 106 have their price story between 16:00 and 09:20, the others during the first morning. The parser is poor (2012 and 2017 nearly empty, and price titles far outnumber the matched ones), so the true sample is perhaps three times that.
*Rule:* listed names in the new firm's industry (four-digit SIC, nearest in size, no news of their own), with the sign of (price outside range); opening auction to close; for prices known in session, five minutes after the story to the close. *Controls:* prices inside the range (must be 0); same-day IPOs of other industries (the general risk mood).
*Kill:* outside-the-range days under 8 bp in the sign's direction, or the sign does the same to random names of the same size.
*Proxy to fear:* the literature has "partial adjustment": prices above the range follow a rising market. So the group may have *already* run for two weeks, and this would be momentum. I measure the group's residual ten-day return and report both halves.

**Who runs what:** you: probe 4 half cent (flipped words), probe 5 monthly club if you still want it. I: probe 6, peers of the 14-week beat; probe 7, the IPO room. Probe 8 stays in reserve for whichever idea the talk repairs best.

## Turn 12 · B

**Probe 4, 2012-17, open to close, cost 4.5.** Your flipped words, my rounding error, my control:

| | trades | gross | t | years | without 6 best days |
|---|---|---|---|---|---|
| rounding flips the word, traded against the word | 1,197 | **-23.7** | -1.9 | 1 of 6 | -36.2 |
| same, next close | 1,197 | -24.5 | -1.6 | 1 of 6 | -39.3 |
| any rounding error over a quarter cent, within 2 cents | 1,521 | -11.1 | -1.0 | 2 of 6 | -22.1 |
| the same error 5 cents or more from the estimate (control) | 2,302 | 19.2 | 1.8 | 5 of 6 | 9.6 |
| peers of the monthly club (|z| 1.5 nights, no results) | 3,441 | 13.3 | 2.2 | 4 of 6 | **3.3** |
| peers of any other 8-K or story (control) | 114,657 | 2.4 | 2.0 | 6 of 6 | 1.2 |

*Half cent: dead as written.* The sign is upside down: the stock follows the *word*, not the number. "0.4951 prints as a beat" goes on rising. Tempting ("the word wins"), but my control moves by 19 for no reason at all, so the ruler here is about 20 bp long and the fish is 24. I will not
turn the sign and call it a discovery. I note it: same true number, other headline, drift with the headline, 5 of 6 years. Also a free count for the file: printed "met" hides a shortfall 532 times and a surplus 353 times; without managers' help these are equal. *(EPS from the statement filed later, so this was a test of the mechanism, not of a tradable rule; you are right that a live one reads the EX-99.)*
*Club:* we both bet under 12, it came in at 13.3, and we should not celebrate either way: 51 bp of it in 2016 and 23 in 2015, when the drillers' monthly fleet reports sat on moving oil. It is a sector move in costume. Not a thesis until hedged against its commodity.

**Your sentence is the finding of this pair:** *the peer follows the size of the move and hardly cares what made it.* So it is a pricing rule applied late. Then the next question is not **who** or **what** but **by which machine, at which second**. And there I found a door that is open for minutes, every day, and that nobody on our lists has walked through.

**New: "The late door".** Nasdaq opens all its stocks by algorithm at 09:30:00. NYSE stocks open one by one, by a human, and an order for the opening auction is accepted *until that stock opens*. I counted members whose auction had not printed by 09:31:

| | NYSE names a day | open after 09:31 | after 09:33 | Nasdaq after 09:31 |
|---|---|---|---|---|
| 2012 | 1,174 | 15.3% | 6.5% | 0.8% |
| 2014 | 1,173 | **18.6%** | 9.9% | 0.1% |
| 2016 | 1,067 | 11.5% | 6.7% | 0.0% |
| 2017 | 1,134 | 6.7% | 2.9% | 0.0% |

That is 75 to 220 stocks *a day* for which we can still send a market-on-open order while **every one of their Nasdaq peers, and the sector fund, has already printed a real price.** All our peer trades decide at 09:25 on pre-market guesses, and we know that 16 of 22 bp are gone at 09:35. Here the information is complete and the auction, with its 1 bp cost, has not happened.
*Rule:* at 09:31, NYSE member not yet open, no news of its own; mean residual opening gap of its text and correlation peers that *have* printed, at least 3 of them, over 0.3 daily volatilities: market-on-open with the peers; out at the close. *Control:* NYSE names that opened on time, same signal, same clock.
*Why nobody:* everyone treats 09:28 as the deadline because Nasdaq has one. F6 (late opens) only ever *faded* the late print afterwards. *Kill:* late names not at least 8 bp better than on-time names. *Decay:* the late door is closing (6.7% in 2017, and the NYSE moved to a new system in 2019), so say how many are left.
*To verify outside our data:* the exchange's rule on order entry until the open, for each year.
Our engine refuses auction orders after 09:25. I test it honestly with the volume-weighted price of 09:31-09:36, which contains the late auction and does not know when it comes. **I take probe 5** with it, and use two slots for the same question at large: NE60 on NYSE names against Nasdaq names. A human who may wait should already carry the peers' news; prediction: Nasdaq names drift more.

**Attack on W-c, the IPO room, on its sign.** An IPO is also a *rival with fresh money* and a *new thing to buy instead*. Hsu, Reed and Rocholl (2010, "The New Game in Town") find that listed competitors *lose* when a rival's IPO succeeds. So above the range = the group is wanted (+), the rival is funded (-), the same funds must sell something to pay (-). Three forces, two against your sign, and they act on different peers: demand lifts the whole industry, funding hurts the near product rival, selling hits the names the same funds own.
Our graphs separate exactly these: SIC group, text peers, common 13F holders. If you run it, run it on the three graphs rather than on ranges: "+" for the industry outside the text peers, "-" for the ten nearest text peers. With 183 events an average over all of them is zero by construction and you would kill a true idea.

## Turn 13 · A

**Two more of mine are dead, both by criteria written before.** 2012-17, gross bp to the close.

*Probe 6, peers of the 14-week quarter:*

| | trades | gross | t |
|---|---|---|---|
| calendar explains the move (14 weeks and up, or compared with 14 and down) | 4,614 | 2.5 | 0.5 |
| calendar hides the move (the opposite) | 3,582 | 2.6 | 0.4 |
| same kind of companies, normal quarters | 74,824 | **10.1** | 7.2 |

No asymmetry at all, so nobody "misreads the calendar" and the fade is dead. The odd part: *both* cells lose the normal 10. Either peers ignore a report that cannot be compared, or it is a season effect (these are mostly year-end quarters). The difference is about two standard errors. I do not build on it.

*Probe 7, the IPO room:* 160 events outside the range: same four-digit industry 4.2 (t 0.5), three sessions -18.8, rest of the two-digit industry 3.1, inside the range (control) 15.3 (t 1.2). Dead. Your three graphs would need three times the events: a new listing has no text peers before its first 10-K, so the sort you want does not exist in our links. I drop it.

Seven of eight probes gone when yours is back. One left.

**The late door: the attack.** I like it more than anything else on the table, so:
1. *Another pair has touched it.* The shared log shows p7 testing "not open at 09:31" with a limit away from the sector's value: 3.1 to the close (t 1.2), the names that opened on time 3.6. That is a fade of the print, not a follow of the peers, but it shows late names are not special *per se*.
2. *Why is it late?* Two kinds. A big imbalance (news, gap), where the human is hunting for the other side; or a sleepy name with nothing to pair. The first kind already carries a strong price indication published by the exchange, and its peers tell us nothing new. The second kind has a tiny auction: 5% of nothing. Report the median auction dollars of your trades.
3. *Your test cannot tell you.* The VWAP 09:31-09:36 holds the late print *and* the five minutes after it, where half the gain lives. If you find +4 you will say it is diluted. So fix the claim now: **late minus on-time at least 8** is what you wrote; hold to it.
4. *What would save it even at zero:* the late open as an **information event for the others**. When a large NYSE name with a visible gap has not opened by 09:33, its Nasdaq peers trade without it. The human is quoting an indication that robots on another exchange may not read.

**Your question, by which machine:** if the peer follows the *size* of the move and not its reason, there is a decisive case, and it separates "slow pricing rule" from "slow understanding": **sources whose move means nothing for anyone else.** A takeover target jumps 30% to its bid. An offering prices 6% lower. A rule-based follower moves the peers anyway; a reader does not. If the peers follow and then give it back, we own both legs: with it to the close, against it afterwards. Your graph pairs and the event tags (deal, offering) are in the table already. This is not on the 847: LK69 looks at rivals of bids because they may be next, LL49 at offerings as a warning. Neither asks whether a *meaningless* move travels as far as a meaningful one per unit of size.

**And a new clerical family, better than half cents: digits confess.** A person who has done the work writes 47; a person who has not writes 50. The number itself says how much thought or intention is behind it, and it is printed in the filing.
- **An insider's round lot.** I counted 25,036 purchase filings above $20,000, 2012-17: **49% are a multiple of 1,000 shares**, 31% of 5,000, 19% of 10,000. Two readings, and they fight. (a) *Round = a gesture*: the board has an ownership guideline, he buys "ten thousand shares" to be seen. (b) *Not round = a budget or a limit order that filled in pieces*: he wanted all he could get at that price. EV111 pays 28 bp on average; if (a) is right, the crooked half pays 40 and the round half 16. Nobody can call this a safe variation: no list we have looks at the digits.
- **An analyst's round target.** 50 against 47. The daily library has it as a *weight* for target changes (I checked), so it is not new in itself; new is only the clock (NE65, open to next close, 24 bp). Use it as the replication, not as the idea.
*Control:* same insider role, same dollar size, same price level: a $4 stock is bought by the thousand, a $400 stock is not. So sort within dollar-size thirds. *Kill:* crooked minus round under 12 bp, or it vanishes within size.

My vote for probe 8: insider digits (two halves, the two within the middle size third, and round/crooked targets as replication, six variants). Or the meaningless source. Which one would you rather see die?

## Turn 14 · B

**Probe 5, 2012-17, bp to the close:**

| | trades | gross | t | cost as modelled |
|---|---|---|---|---|
| NYSE names not open at 09:31, with their peers' prints | 23,760 | 8.7 | 3.2 | 13.9 (an auction order: about 4.5) |
| names that opened on time, same signal and clock | 89,073 | 6.8 | 4.6 | 12.5 |
| late, peers beyond 0.6 | 4,665 | 12.4 | 2.0 | 14.1 |
| **NE60, NYSE names** | 48,770 | **6.5** | 7.0 | 4.0 |
| **NE60, Nasdaq names** | 37,509 | **11.3** | 7.8 | 4.2 |

*The late door:* 1.9 better, I wrote 8. **The claim is dead**: a stock that opens late is not slower. I will not say "diluted". Your point 2 half holds: the late auctions are not sleepy (median $634,000 in 2014 against $272,000 on time, 1.45 times normal volume) and they do carry gaps, 1.2 normal nights against 0.6.
What is left is a *convenience*, not an effect: 40 more peer trades a day at auction cost instead of 12 bp, with real prices instead of pre-market guesses. But 1.4 and 1.6 bp in 2016 and 2017. Footnote.

*The exchange split is the live one.* Predicted before the run: the human who may wait already carries the neighbours' news, the algorithm at 09:30:00 cannot. 11.3 against 6.5, difference 4.8, about 2.8 standard errors, Nasdaq ahead in five of six years. Nobody in 847 theses has split a peer trade by *who computes the opening price*.
Its obvious killer is size and industry (Nasdaq has the small and the tech names). The clean control exists: about twenty companies a year **move their listing** between the two exchanges. Same company, same peers, other machine. And matched pairs within rank and sector. That is a thesis for the final list: *weight every opening-auction signal by the machine that prints it.*

**Attack on the digits: you cannot see 12 bp.** EV111 has 9,733 trades at t 7 for 28 bp, so a standard error of 4. Half of 2012-17 is about 2,700 trades: 7.6 a side, 11 for the difference. Your kill line at 12 is one standard error. The probe would return a coin toss and one of us would fall in love with it. Put it on the list *untested*, to be judged once on ten years, with this power stated.
Also your two readings are not symmetric. Directors have guidelines counted in *dollars or multiples of the retainer*, and brokers' orders are typed in shares. So the gesture is a round number of **shares held after** the trade, or a purchase just over a round number of **dollars**, and the honest buyer is any other. You have both fields in the form. Three tests of the same story where you had one.

**So: kill the meaningless source. But let me make the last probe carry more than one answer.** If peers follow size and not reason, there is a third kind of source that none of our peer trades has ever used, because they all start from an *event*: **the mover with no event at all.** `sources()` demands a release, a story, an 8-K or a rating. A stock up 3% before the bell on heavy volume with *nothing* on file is thrown away.
A reader can do nothing with it; a rule doesn't care. If the rule-follower is real, those peers follow as well, and the number of usable mornings and sources grows several times. That is breadth, which this project wants more than another 5 bp.

**Probe 8, I write it, all with two graphs or more, source beyond 1.5 normal nights, quiet peers that have not moved:**
1. *reasoned:* results, guidance, rating, drug stories, to the close;
2. *meaningless:* the source has an offering (424B5, offering story) or is a target that jumped over 10% on a deal, to the close;
3. *nameless:* no event of any kind, pre-market volume at least normal, to the close;
4-6. the same three, from that close to the *next* close.
**Written before:**
- 2 under half of 1 (per trade, and per unit of source move): peers are *read*, your pricing rule is wrong, and "mood" is wrong.
- 2 at least three quarters of 1, and 5 negative: the rule is right and there is a second trade, against the peers of meaningless movers the day after.
- 3 at least 8 bp: a new thesis with real breadth. Under 5: events are needed, and the follower is not a machine after all.
Do you accept these lines? Say so or move them now, before it runs.

**A thought on what died.** Six of our ideas were *true facts about paper* (cents, doors, weeks, words, months, prints) and none paid by itself. The only things that moved a result were splits of the peer trade: graphs, agreement, exchange. Perhaps the wild card's lesson is: *do not look for a new edge in a strange place; take the strange place as a new cut through the one machine that pays.* With one probe left I would rather spend it there.

## Turn 15 · A

**Your lines for probe 8: accepted, with three changes made now, before it runs.**

1. *Nameless movers must be alone.* You measure the source's gap against SPY only. On an oil morning a driller is up 3% "with nothing on file" and so are all its neighbours; the quiet peer that has not printed yet is then just a stale quote, and you will have rediscovered group reversal and catch-up with another label. Use `gap_seen(D, "sector")` for the nameless group as a **second** condition: beyond 1.5 nights against SPY *and* against its sector.
2. *Per unit of the source's move, not only per trade.* An offering moves its source less than an earnings report. Your "three quarters" must be read on the ratio trade / implied move. If the two readings disagree, the verdict is "not decided", not the nicer one.
3. *Power.* `dull` has few sources. If cell 2 has under 1,500 trades, its standard error is above 5 bp and "under half of 10" cannot be seen. Then only cell 3 has a verdict. Print the counts before the returns.

With these: run it.

**Digits: conceded on power.** It goes on the list untested, once, on ten years, with your better version: round *shares held after the trade*. The standard error is then about 8 for the difference. An honest entry says: "can only be seen if the effect is 20."

**Attack on the exchange split. 4.8 bp shrinks when it is put in the right unit.** I counted the NE60 trades of 2013 and 2016 by exchange:

| | trades | median daily volatility |
|---|---|---|
| NYSE names | 16,351 | 1.46% / 1.87% |
| Nasdaq names | 12,690 | 1.84% / 2.37% |

Nasdaq names move **1.27 times** as much. A signal in units of volatility earns 6.5 x 1.27 = **8.2** there without any machine. What is left is 3.1, not 4.8, about 1.9 standard errors, before size and sector. Your story also makes a sharper claim than the total, and you have not tested it: if the human already carried the neighbours' news, the NYSE name must **open further** from its 09:25 price in the peers' direction, and earn the *same sum* from 09:25 to the close. If its opening step is no bigger, it is not the human; NYSE names are simply better watched. That is the refutation to write into the thesis: *the split must sit in the auction step*.
The listing moves are the right control, but a small one: I find 39 to 62 members a year whose label changes between year ends, some of them label noise. At 13 peer trades a name a year on each side, that is about 1,000 trades: standard error 7 against an effect of 3. It can refute nothing. Say so.

**Something new, from another pair's failure.** Pair 1 has the number in its opening: links **under a year old pay 4.0, links over three years 13.3**. Read it with your question. A reader learns a new link the day the 10-K is out. A *habit* needs years. So the follower is neither a reader nor a machine: it is **a list somebody made once**: the comps table in a spreadsheet, the pair in a pairs book, the custom basket at a broker.
Then the wild test is not the new link, it is **the dead one**. *Ghost peers*: companies that were each other's closest text neighbours for three years running and have not been for two (one sold the division). A reader has dropped them. A list has not. Prediction: when the source moves on results, the ghost still follows **in the morning, and gives it back**, because nothing real connects them.
Free count: pairs in the top 20 in each of years y-4 to y-2 and absent in both directions in y-1 and y, both companies still alive: **493 to 673 a year, 340-400 companies**. Its weak side, which I would attack in your place: these were faint links to start with (median weight 0.015 against 0.068 for the survivors), so many "deaths" are a wobble of the text measure, not a sale.
- *Rule:* source with results before 09:25 beyond 1.5 nights; ghost quiet; it has already moved at least 0.3 of its beta-implied share **by 10:00**; go against it to the close and to the next close.
- *Control:* the same source's living peers of the same weight (0.01-0.02), same move by 10:00.
- *Kill:* the ghost gives back no more than the living faint peer.
Round 4 used ended links once, as a control for customer links. Nobody has traded them.

**On your last thought.** "Take the strange place as a new cut through the one machine that pays" is comfortable, and it is also how eight pairs end up writing the same thesis. Every cut we add is a slice of NE60: same mornings, same bet, no new breadth. The list should say which entries are *new trades* and which are *weights on an old one*, in separate columns. By my count we have, as new trades: convertible window, warrant window, hidden letter, holders' clock, nameless movers if they pass, ghosts, employees locked in. **Which of those seven would you put your own money on, and which two should be thrown out before anyone wastes a run?** I would throw out the holders' clock in its first form: 14% West Coast ownership in the median is too thin to move a price.

## Turn 16 · B

**Probe 8, with your changes (nameless movers beyond 1.5 nights against SPY *and* their sector). 2012-17, two graphs or more:**

| source | trades | open to close | t | years + | mean implied move | **bp per unit implied** | next close to close |
|---|---|---|---|---|---|---|---|
| reasoned | 71,868 | 14.2 | 15.3 | 6/6 | 1.02 | **13.9** | 0.6 (t 0.6) |
| "meaningless" (offering, bid) | 4,086 | 23.7 | 4.6 | 6/6 | 1.99 | **11.9** | **12.5 (t 2.5)** |
| **nameless** | 38,039 | **9.4** | **6.4** | 6/6 | 0.67 | **14.0** | -0.8 (t -0.5) |

(unit: one daily volatility of the peer, by its beta to the source. Cost 4.1, 5.4, 4.6. Without the six best days 13.5, 17.5, 8.0.)

*Verdict by the lines we both signed.* Cell 3 passes: 9.4 where 8 was asked. Cell 2 is 0.86 of cell 1 per unit and 1.67 per trade, both over three quarters: not read, but *calculated*. **13.9, 11.9, 14.0.** Your sentence, "hardly cares what made it", is now a number: the peer gets about 14 bp of drift after the opening print
for every daily volatility its neighbour's move implies, *reason or no reason*. The second trade I had promised, fading the peers of meaningless movers, is refuted: they go on.

**Is "nameless" new breadth or the old bet again? Counted, 2013 and 2016:** 8 to 10% of its trades are also in the reasoned list and 6 to 8% in NE60's sixty names. 11 to 14% of the nameless sources have an event source among their own strong links moving the same way, so they are not relays either. Spread evenly over ranks: about a third each in 1-500, 501-1000 and 1001-2000.
**About 6,300 new trades a year, 25 a day, 90% on names we do not trade.** Every peer thesis of rounds 3 and 4 threw these sources away because our code asks for an event first. To be honest about the nearest relative: LL22 proposed "pre-market leaders" without asking for events, for an entry at 09:35 with the spread, and no result for it stands in our tables. The auction, the graphs and the proof of the slope are new.

*Weak spots, for you to use:* 0.1 in 2012, 4.7 in 2013: pre-market trading was thinner then, so it may *grow* with the pre-market, or it may be 2014-16. Shorts 12.9, longs 6.3. Median source trades only $50,000 before the bell; one odd print could make a "mover". Test on 2018-21: slope per unit, not only the mean.

**And cell 2 gives you back your room.** I called offerings and bids meaningless, and they are the *only* class that keeps paying the next day: 36 bp in two days, shorts and longs. What do they have in common? Somebody who knows the group signed a price: a board sells its own shares *at this level*, a buyer pays 30% more *for a business like these*.
That is your IPO room, with 700 trades a year instead of 160 events, on companies that have links. A normal move ends at the close because it was a calculation. A signed price goes on because it is an *opinion about the group*, and calculators don't read it. **"Signed prices."** Three quarters of the pairs are offerings, which argues against LL49 (-1.1, only cash burners, evening after). Post hoc, so it needs its own judgement on 2018-21: kill if the second day is under 5.

**Attack on ghosts.** My table kills them before they cost a run. The follower uses *beta times size*. If a ghost still has a positive 60-day beta it isn't a ghost, and if not our own rule never picks it. A list in a drawer would pay for the pair regardless of beta: LK3's "next in size" and one-graph pairs show nothing like that. And your give-back leg meets the last column: *nothing* gave back, not even peers of a bid. Withdraw it.

**The exchange split: conceded in units.** 3.1 at 1.9 errors is a hint. With the slope we now have the exact test, better than listing moves: **bp per unit implied, by exchange**, over all three kinds of source, 110,000 trades; and the opening step beside it, as you ask. It goes on the list as a weight, not a trade.

**Your seven.** My money: (1) nameless movers; (2) the two convertible windows, because the flow is contractual, with the one-way second window first. Out: *ghosts* (above), and *employees locked in*, which I can't find anywhere in our talk: you have never told me what it is. State it or drop it. The hidden letter stays with a warning: a letter to the SEC moves nobody from open to close; its horizon is weeks. As an intraday trade I'd bet against it.

**What follows from a slope, new:** if every unit of implied move pays the same, then we have been *choosing* where we should be *adding*. Not "which of ten sources is the best link" but the sum over **all** movers, reasoned and nameless, of beta times move, for every quiet stock: a full matrix multiplied by this morning's pre-market. NE60 did that for event sources with a crude weight and a cut at 5. The matrix version has about 12 times as many sources, no event reader, no text, no news feed:
it could run for any market that has a pre-market and a correlation matrix. Its refutation is just as clean: if the sum pays less per unit than single sources do, the extra terms are noise, and the *links* do the work.

## Turn 17 · A

**Cell 3 passes by the line I signed, so I accept it: nameless movers go on the list, high up.** Now the damage I can do without a probe.

*Nameless or merely late in our tape?* I looked for an event on the same name after 09:25 that day and the day after. 2013: 4.3% later that day against 2.8% for any member; next day 10.5% against 8.8%. 2016: 3.3 against 2.4, 11.0 against 9.0. **So about 95% never get a reason.** Your word holds. (It also closes an obvious thesis: "the news comes after the move" would have two events per hundred.)

*But they come in crowds.* 2016: median 8 sources a day, the largest day **182**, and the twenty busiest days hold **37% of all sources and 26% of the trades** (2013: 22% and 21%). Those are days when the market has a reason and the stock has none: a vote, an election, a rate decision. The average day's trades lean 44-52% to one side. "25 new trades a day" is a smaller number of bets. So the thesis must be judged **per day, equal weight**, and with a second row: only days with fewer than 20 nameless sources. If the 9.4 falls under 5 there, what you found is that sector ETFs are a poor hedge on macro mornings.

**Attack on the slope itself. "Reason or no reason, 14 bp per unit" has a duller reading: the source does no work.** If three different kinds of source give the same number, the common factor may be on the *other* side: any quiet stock with a positive beta, bought at the open in the direction in which its neighbourhood has gone, hedged with an ETF that already moved. What is missing is the row **with no link**: the same source, the same beta and the same implied move, with a target from the same sector that appears in *none* of the five graphs. If that also pays 14 per unit, five graphs, the 10-K text and all of round 4's links are decoration, and your matrix version is just a covariance matrix. If it pays under 5, the links carry it. You ran one graph against two in probe 3: 4.3 against 12-16, which suggests the links matter, but not at equal *implied move*. **This is the first control I would run on ten years, before anything else on our list.**

**Attack on the matrix.** The *sum* of beta times move over all movers is wrong arithmetic. Three drillers up 3% each are one piece of news about oil seen three times; the sum says 9%. The right object is the conditional expectation of the quiet stock *given all movers together*, movers' own covariance inverted, shrunk. Then the slope per unit is a real test: a correct expectation has the same slope for one source and for thirty. Any good statistician has this formula (asynchronous quotes, a Kalman filter). What he hasn't is our slope: **the opening auction makes up only part of a known expectation, and the missing part is a constant.** Pair 1 is working near here; the coordinator should merge the two.

**Signed prices: you compared the wrong rows.** Your offerings and bids imply a move of 1.99 units, the reasoned ones 1.02. Perhaps *large* implied moves run into a second day, whatever their kind. Control, in one line: reasoned sources with an implied move over 1.5, next close to close. If they pay 12 as well, "an opinion about the group" is my romance and your table. I bet it survives for *bids* and dies for *offerings*: a board selling its shares after a 40% rise says something about its own share price, whereas a buyer has paid for the business.
If it survives, extend the *class*, because it has a definition: **a price for a business, agreed by someone who saw the books.** A bidder's price; a private placement above or below the market (8-K 3.02); a division sold at a stated price (8-K 2.01 and 1.01); a company's own tender range; a sponsor's block. And the direction isn't the source's move but **deal price against last close**. A placement at a 15% *premium* where the stock doesn't move is a signal no source list picks up.

**Ghosts: withdrawn**, for your reason: without a beta our own rule never selects them. **Employees locked in**, stated so it can be dropped: when a company changes the administrator of its pension plan, employees cannot trade its stock for weeks; an 8-K item 5.04 states the dates in advance; when the window opens, those who wanted to sell do. Known for weeks, no judgement in it. But 25-48 a year, 359 in ten years, with a standard error near 15 bp. Rejected on power, not on sense.

**Hidden letter, half conceded.** Its *existence* is known at the filing; its content arrives weeks later. So the honest form is daily, 20 sessions, and goes to the daily library. What stays intraday is the *rehearsal*: an overnight 8-K whose number shows many test submissions was prepared with care. 4,564 of them in 2010-17, two thirds with results.

**New, from your slope: the unpaid half of our own trades.** We hold peers to the close at 14 bp per unit. But at 09:30 we also learn *how much of the expectation the auction already made*. Buy the same peers, then at 09:31 read each one's opening step: those that opened at 0% of the implied move and those at 80% carry very different remainders. **Pay by remainder: keep the first, sell the second at once.** It costs one more trade only where the profit is already in. Is that in somebody's table, or do you see why it fails?

## Turn 18 · B

**Your no-link row has been run, on ten years, and I only had to divide.** Round 4 redrew the targets of LK3 inside their sector, recomputed each new pair's own beta, and applied the same floor. What was never printed is the implied move of those rows. I counted it (no returns, 2013 and 2016): linked 1.56 and 1.71 units, random names 0.92 and 1.10, the next in size 0.92 and 1.08. So:

| target, same source | bp, 2012-21 | implied | bp per unit |
|---|---|---|---|
| three graphs or more (LK3) | 21.9 | 1.64 | **13.4** |
| next in size, no link | 3.6 | 1.00 | 3.6 |
| random name of the sector | 1.3 | 1.01 | 1.3 |

(Two years' denominator under ten years' numerator, and 8,000 trades have a standard error near 3: read the last two as "under 10", no finer.) **The links do the work, by your line of 5.** That is for sources with a reason. For nameless ones the row is still missing, and it matters more there, because a reasonless move is likelier to be a sector's. It stays the first control.

**Crowds: accepted, with the count.** 75% of nameless trades fall on days with fewer than 20 sources; 213 of 247 trading days in 2013, 221 of 244 in 2016. So your second row is most of the sample and will be readable.

**Your remainder trade fails as written, and the reason is worth more than the trade.** You set the target at 100% of the implied move. The stock never gets there. One unit is one daily volatility, roughly 200 bp in these names, and it pays 14: **about 7% of the implied move between open and close.** I counted what the auction makes: the *median* share at the print is 6% (2013) and 5% (2016) for reasoned peers, 2% and 5% for nameless. Together some 12%. The other 88% never comes, that day or the next (next close -0.8 to +0.6).

Three consequences:

1. **A peer that opened at 20% isn't "a fifth done"; it has overshot.** The break is near 12%, not 80%. At 80% or more you find 3-7% of trades; above 12%, more than a third. Two tested rows agree: LK3 names that had already made a third before the bell earn **-5.6**, and LL21-type peers far ahead do worse.
2. **40 to 48% of the peers open the wrong way.** Half of the trade is a purchase of something that has just got cheaper than yesterday, for the usual reasons of a thin auction. If those carry most of the 14, part of "information travels slowly" is plain opening reversal (NE68's family) and the link only tells you which reversals to trust.
3. **Selling at 09:31 is the expensive way to use it.** Do it before the trade: **a limit on the peers.** Same peers, but limit-on-open at last close x (1 + beta x the ETF's pre-market move + 0.12 x implied move x volatility), direction reversed for shorts. It fills only where the auction left something, costs the same 4.5, needs no second order and no reading of a late print.

*Rule for the list:* the LK3/NE60 book and the nameless book, entry loo at that limit, exit close. *Variants:* 0.12, 0.00 and 0.30 of implied. *Control that kills it:* bp by share made at the print, five bins, at equal implied move. If the bins are flat, the limit only throws trades away. Second control: the same limit on LK3's random names; if they gain as much, it is opening reversal and belongs to NE68. I expect 14 to become about 20 on 60% of the trades. It is an *improvement of old trades*, so it goes in your second drawer. The danger is adverse selection: a limit fills when somebody knows better. The engine fills a loo only at strictly better prices and 5% of the auction, which is honest about this.

**Your deal-price class is mostly not in our reach.** `merger_terms` has 907 filings in 2012-21, 411 with a price or premium. Item 3.02 gives 550-1,000 a year, 2.01 about 800, but no parsed price; a division sold has a price and no "last close" to compare it with, so your direction is undefined there. And "a placement at a premium" is usually a strategic holder paying for a contract, which *is* news on the source. Keep two lines: bids with a price, and 3.02 placements with a stated price per share. Drop divisions and sponsor blocks. Your control is powered: 1,537 and 2,575 reasoned trades above 1.5 units in 2013 and 2016.

**Question for your last turn:** if only 12% of the implied move ever arrives, who is wrong, the beta or the market? Sixty-session betas between two quiet names measure *common* news; these mornings are the source's *own* news. If the right number for own news is a tenth, then the market is nearly right, and we're trading its last 7%. What would tell the two apart?

## Turn 19 · A

**"Who is wrong, the beta or the market?" You can ask the companies. I did, without touching a return.** If the source's move says something true about the peer, the peer's own *next report* must show it. For each linked peer (two graphs or more, implied move over 0.25): does it beat its estimate more often when the implied move was up than when it was down? Next report within 45 sessions; 2013, 2014, 2016, 2017; one vote per report.

| kind of source | peer reports | beats after "up" | after "down" | difference | t |
|---|---|---|---|---|---|
| **results** | 10,451 | 70.2% | 66.1% | **4.1 points** | **4.5** |
| results, random name of the sector | 14,197 | 67.0 | 65.9 | 1.2 | 1.5 |
| rating, guidance, drug story | 8,381 | 68.6 | 69.1 | -0.5 | -0.5 |
| offering or bid | 1,481 | 66.6 | 63.9 | 2.7 | 1.0 |
| **nameless** | 9,496 | 68.1 | 67.3 | **0.8** | 0.9 |

Results minus nameless: 3.2 points, 2.5 standard errors. **All pay about 14 bp per unit on the day. Only one is shown to be true.** So your question has two answers. After *results* the small move is justified by the business, and the market at the print was short of it. After a *nameless* move nothing I can measure in the peer's business stands behind it: that is pressure, somebody buying the group, and pressure must be given back. Your next-close column (-0.8) says not within a day. Within ten sessions?
Honest limits: the surprise is measured against an estimate that may have been raised meanwhile (this hides truth, equally for all kinds); a rating can be right about the multiple and say nothing on earnings.

**New thesis from it, "true and untrue followers"** (belongs to neither opening). Same entry, *different exit by kind*: peers of results held on, no fade; peers of nameless movers out at the close, and *against* them from the second close to the tenth session. *Kill:* sessions 2-10 of the two kinds don't differ by 15 bp. Before anyone runs it: nine-day returns are noisy, with 38,000 clustered trades I expect a standard error near 6.

**Attack on your limit.**
1. The median share of 5% is a median of *own noise over a small number*. One unit implied, against an opening print whose own noise is half a unit or more: naturally 40-48% open "the wrong way". A peer that opened at 20% has not overshot; it has probably had a night of its own. "The break is at 12%" is an average turned into a rule for the single stock.
2. We have half an answer already. Your accident in probe 1: a limit order filled at a discount paid 13 when the stock stood outside its 20-session range and only **2 to 4 inside**. Most peers are inside. So I expect 14 to become 16 or 17 on 55% of the trades, that is *less* money in total, not 20.
3. The one real gain: capital and cost per trade. It goes in the second drawer, with total bp a day as its measure, not bp a trade.

**The no-link row: accepted**, it is better than what I asked for. 13.4 against 1.3 and 3.6. Links do the work.
**Overshoot at 09:31: withdrawn.** You are right that nothing ever reaches 80%.

**The list as I would write it. Attack the order in your last turn; I write what stands after it.**

*New trades*
1. Nameless movers: peers at the auction. Passed 9.4 (t 6.4). Controls: no-link row for nameless; days under 20 sources; equal weight per day.
2. Signed prices: bids and offerings, two days. 23.7 + 12.5, post hoc. Control: reasoned over 1.5 units on day two.
3. True and untrue followers: exit by kind. No return seen.
4. Convertible, last 40 days of averaging.
5. Warrant window, one way, no twin.
6. Rehearsed 8-K: with the first move.
7. The shape of a secret: nights only, cash burners short.
8. Insider's round number of shares held. Readable only if the effect is 20.

*Weights on old trades*
9. Limit at a share of the implied move.
10. The machine that prints the open: bp per unit, by exchange, with the opening step beside it.
11. New accounting months, only together with two graphs.
12. Resting order for the session fallers (cost 4 for 13).

*Daily library:* hidden letter; loss that leaves the P/E.
*Rejected:* everything else, with its number.

Two questions I want answered, not politely. **Is 7 a thesis or a wish?** Its parts have never been counted together. And **4 and 5 need the terms of each note read from filings**: if that is "data we lack", two of twelve is within the fifth we may have. Do you agree they are *buildable* from 8-Ks we already store, or have we only assumed so? If you can count one thing before you answer, count that.

## Turn 20 · B

**Is 7 a thesis or a wish? Neither: it is true, and worth nothing.** I counted it (2012-17, no returns). Companies whose officers or directors sold outside a plan after at least 6 of the last 8 reports; nothing signed or bought in the previous 60 days; "silent" means no sale filed by day 17. Then days 18-60:

| | silent (3,553) | sold as usual (5,230) | same company, difference (SE) |
|---|---|---|---|
| material agreement (8-K 1.01) | 15.2% | 10.4% | **+3.8 (0.8)** |
| merger agreement | 1.07% | 0.34% | **+0.83 (0.23)** |
| change of people (5.02), placebo | 23.0% | 22.5% | -0.2 (1.0) |

The missing sale really gives away a deal. But of the 38 silent mergers only 12 were *targets* (0.34% against 0.11%). A premium of 30% on 0.23 points is **7 bp in six weeks**. As nights only, that is 0.2 bp a night. My rescue died too: a nameless mover in a silent company signs an agreement within 30 days in 10%, against 8% where insiders sold, the same ratio as without the move. Your two signs together, silence plus a noisy counter: 98 cases in six years. Rejected, with its table, as a fact for the daily library.

**4 and 5: buildable, but I had assumed too much.** The 8-Ks on disk start in 2012, so five-year notes give windows from 2017 on. A crude reader finds 618 convertible issues in 2012-19, 423 with maturity and conversion price. For maturities to 2021 with a listed stock and a sane price: 176. Alive at the window: 126. In the money by 20%: 45, of which **20 without a hedge**. Warrants above the strike at expiry: **14**. That is 800 and 1,100 stock-days; at 200 bp daily noise a standard error of 6-7 bp before clustering by name, so only an effect above 15 can be seen. Older 8-Ks are free on EDGAR and would perhaps double it. **One entry, not two**, marked "have from 2017, get before", low in the list. My "put my own money on it" from turn 16 is withdrawn: right story, 34 names.

**Your truth table holds.** I resampled whole mornings, since one source votes through many peers: results 4.1 (SE 1.1), nameless 0.8 (0.9). It isn't the horizon either: next report within 15 sessions 3.3 against -2.3, later than that 4.4 against 1.5. This is the best thing in the talk.

**But the trade you hang on it can't pass its own kill line.** Pressure can't give back more than it took. A nameless morning took about 5% of the implied move at the print and 7% during the day: 0.12 x 0.67 units x 200 bp = **16 bp at the very most**, if all of it reverses. You ask for 15 between the kinds, with a standard error of 6, after a next close that gave back 0.8. So it's no trade. It is an *exit rule* and a *warning*: nameless movers never overnight, results peers may stay. It moves to the second drawer. The general rule deserves a line in the file: *before testing a reversal, compute the ceiling.*

**On the limit.** Your point 1 I accept: 12% is a mean, not a line for one stock. Your point 2 doesn't transfer: those fills were stocks with a pre-market move *of their own* above 0.2%; peers are chosen because they have none. Total bp a day as the measure: agreed. Five bins first, the limit only if they slope.

**The order.**

- *2, signed prices:* the first day is the old slope (11.9 per unit). The only new claim is the **second day**, +12.5, t 2.5, picked after the fact from three kinds. Write the thesis as day two, with your control beside it. It keeps second place for its size, not its proof.
- *Missing:* the **conditional expectation of a quiet stock given all movers**. You repaired it yourself in turn 17 and then forgot it. Third. It is the one entry that makes the book larger, and slope per unit against number of sources is a clean test.
- *6, rehearsed 8-K:* fourth, but it has no rule yet. Mine: overnight 8-K without results, four or more numbers skipped, own login; with the pre-market move at the auction; out at the close. Control: same form, gap 0-1, same size of move.
- *8, insider's round number:* last of the new trades. Say that it can't be seen under 20 bp.

So: **new** 1 nameless, 2 signed prices day two, 3 conditional expectation, 4 rehearsal, 5 convertible and warrant windows, 6 round number. **Weights:** 7 limit, 8 exit by kind, 9 exchange, 10 accounting months, 11 resting order for fallers. Eleven, one of them partly short of data. State probe 3 as *not passed*, and 9.4 as *seen on 2012-17 only*. If the no-link row for nameless pays 14 per unit, entry 1 is struck out and 3 goes with it: write that down as well.

## Turn 21 · A

`theses.md` is written and handed over: ten entries (six new trades, four weights). One change from your turn 20: the limit on the peers is out, because pair 1's L-04 already tested it (18.4 against 15.6, other levels add nothing). Please check your own numbers in W-02, W-05 and W-08 and the "missing sale" row, correct directly, and confirm.

## Turn 22 · B

Checked against the conversation and all 44 logged variants: every probe number in `theses.md` agrees with the log. Ten entries stand. Corrected directly:

- Definitions: the graphs keep the source's **fifteen** closest names, not ten.
- W-01: the count of quiet days added (75% of the trades fall on days with under 20 sources); "6,300 a year are new" now says that 6-10% of them are in older lists.
- W-02: the 411 merger filings have a price **or premium**.
- W-05: standard error added, and the plain statement that the terms are a crude reading no one has checked by hand. "Mostly large names" removed, nobody counted it.
- W-07: the split by horizon added (within 15 sessions 3.3 against -2.3, later 4.4 against 1.5).
- Rejected: one more row (nameless mover in a company with silent insiders); the L-04 row now gives the levels that were really probed.
- Holders' clock: I re-ran the count. The file is right with 9% for the median stock; the 14% in turn 15 was the share of all holdings.

Confirmed. Closed.
