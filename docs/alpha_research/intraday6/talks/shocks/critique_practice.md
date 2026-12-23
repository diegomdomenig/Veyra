# Shocks: critique, lens PRACTICE

*2026-12-22. 2012-2017 only, no returns computed. Counts from `r3/days`, `r3/news`, `bars1`, `bars5` and the pair's own event files. "Noise" = standard error of the mean, taken from the parent's own gross / t and scaled to the new number of trades.*

**Faults that run through the file**

1. **The noise is understated.** The file says 120-200 bp a trade. For session fallers the table says otherwise: PF45's 39.1 at t 3.2 on 2,546 trades means about 615 bp a trade, crowd days included. FL71's row gives 530, TS96 245. So SH-05's error is near 45, not 7-12.
2. **Kill lines sit inside the noise** in SH-01, 02, 05, 07, 08 and 10. Only *paired* comparisons (same trades, other hedge or other order) can decide there.
3. **Three rules don't do what they say:** SH-09's control is empty, SH-10 loses nine tenths of its trades to its own volume condition, and SH-11's fills aren't holes.
4. SH-02, 05, 07 and 08 are PF45 with four hedges.

| Id | Verdict | Score | My gross / cost | Trades a year |
|---|---|---|---|---|
| SH-00 | keep | 8 | a table | 440 |
| SH-01 | repair | 7 | 8 / 6.5 | 40 |
| SH-02 | repair | 7 | 35 / 18 | 100 |
| SH-03 | repair | 6.5 | 13 / 10 | 375 |
| SH-04 | repair | 5.5 | 6 / 5.5 | 220-315 |
| SH-05 | drop | 3 | 30 / 34 | 33 |
| SH-06 | repair | 6 | 3 / 4.5 | 500 |
| SH-07 | drop (column of SH-00) | 4 | 5 / 4.5 | 43 |
| SH-08 | drop (column of SH-02) | 3 | 33 / 23 | 100 |
| SH-09 | repair | 5.5 | 10 / 9 | 172 |
| SH-10 | repair | 4 | 15 / 5 | 70 |
| SH-11 | drop | 2 | 3 / 5 | 380 |
| SH-12 | repair | 4.5 | 1.5 / 0.8 | 93 |
| SH-13 | drop | 2 | 0 extra / +4 | 600 |

---

**SH-00 The table first. KEEP, 8.**
2,634 fallers confirmed: 734 drugs, 398 oil, 1,502 others. *Objection:* it can't decide herd against lone. The gap of 42 between later and first ten has noise of 29. What it *can* decide is the hedge, because that is paired.
*Change:* report the paired difference (sector fund less industry fund) with a t by day.

**SH-01 The reason belongs to somebody else. REPAIR, 7.**
Count confirmed: 505 pairs, 259 days, but only 302 different S-days.
*Objections:* (a) *travels* (198) against *traded* (277) has noise of about 13; "under 10" is a coin toss. (b) The move is measured against SPY and traded against the sector fund. Net of the sector fund the median displacement falls from 1.7% to 1.2%, and in 22% of the pairs more than half is gone. (c) "Own item" isn't defined: tickers on an article are in no order, so a list of ten names counts as S's story.
*Rule:* item with at most two tickers, or S's own filing. P must keep half of its move *net of its sector or industry fund* at the entry. One signed number: *S alone* and *unread* faded at item + 2, *travels* followed at item + 10. Closing auction. Alive if the signed mean is above cost.

**SH-02 The industry breaks. REPAIR, 7.**
Counted with the rule as written: 890 entries on 199 days (12, 23, 131, 328, 349, 47 by year). Ten days hold 23%.
*Objections:* (a) The control overlaps the trade: the rule also buys the *first three* names once the fourth breaks (293 of 912), late, and these same names are the "lone" control. (b) XBI's spread is 6.7 in 2013, 6.8 in 2015, 3.6 in 2016, XOP's 1.9-3.0: cost 18, not 17. (c) Noise 25 equals the kill line.
*Rule:* PF45's code unchanged, every name five minutes after its *own* touch. Label: is it the fourth or later of its industry (known at the touch)? 619 such trades, 103 a year. Hedge XBI or XOP at the 60-session beta. Judge: later against the first three, same hedge, by day. No arrival clock.

**SH-03 Sell the jump by an offer, then at the market. REPAIR, 6.5.**
2,251 jumps confirmed, 979 of them drugs or oil; the pin filter removes 354 (16%).
*Objections:* (a) "One cent above the bid" can't be coded: we store no bid. (b) The engine knows one order type per trade; "offer, then market" has to be worked out inside the rule. (c) The parent was sold five minutes after the touch; nobody has priced +15 to +30. (d) Borrow on small drug names that jump 8% is unknown before 2018.
*Rule:* offer at the last trade price, filled only if a later bar trades *through* it, for 15 minutes, then at the market. Judge paired: the same trades at touch + 5 (parent), touch + 15 at the market, and with the offer. The offer lives if it adds 2 bp over *all* trades, unfilled ones included. Noise of the gross 6.

**SH-04 The scar. REPAIR, 5.5.**
*Objections:* (a) "From a high", "back" and "low" aren't fixed. With five-minute closes I get 135 first round trips (29, 18, 25, 36, 22, 5), not 202. (b) All names of an event stand on one side, hedged with SPY: 22-34 bets a year. (c) MX-03 and RG-09 are the same trade.
*Rule:* one table with MX-03. SPY at five-minute closes, extremes from bar highs and lows; sector or industry fund back within a third; hedge with that fund; at most five names a fund. Weight by tape as written. Judge the slope by day. The quiet-day control stays.

**SH-05 The two broken ones. DROP, 3.**
200 pairs confirmed. But the median rank is 989 for the jumper and 1,000 for the faller; only 56 pairs lie wholly in ranks 1-1000. PF45 costs 21 beyond rank 1,000 and 13.5 before it, so two legs cost about 34, not 29. The noise is about 45, and 139 of 200 shorts are SIC 28, mostly drugs, with unknown borrow.

**SH-06 The echo with a balanced tape. REPAIR, 6.**
4,377 confirmed, 58% of them in 2015-16.
*Objection:* most "echoes" are partly the sector. S and P are measured against SPY and the trade is hedged with the sector fund. Of 3,514 balanced echoes I could match, P's median move falls from 1.65% to 1.0% net of the sector fund; in 39% more than half disappears (46% with XBI and XOP), and in 10% the sign turns.
*Rule:* as written, but P's own unit is measured *net of the fund used as hedge*; 70% still show 0.6%. Out in the closing auction (saves about 1.5). Main number: balanced less one-sided, matched by size of the residual. No kill by sign: both signs are informative, and FA-01 needs the answer. Noise about 3: an experiment, not a trade.

**SH-07 The industry fund after the fourth name. DROP as a trade, 4.**
Falls out of SH-00 as a difference of two hedges. Noise (my guess: 8) equals the kill line. The exit at 15:50 pays XBI's full spread for a reason (leveraged funds) without a trace in the names. Closing auction, one column.

**SH-08 Broken against its nearest unbroken. DROP, 3.**
*A bug in the industry:* outside drugs and oil I count 224 industry-days with four broken names, and **81 of them belong to "industry -1", names without a SIC code**. 73 (software and services) follows with 44. The forecast equals SH-02's at 5 more of cost. If wanted, one hedge column in SH-02.

**SH-09 Day two at ten. REPAIR, 5.5.**
*The control doesn't exist.* I count 1,031 events; 1,024 locked. Names that opened at -8% and never got below -9.5%: **5** in six years.
*Also:* at 10:00 the price may sit *on* the low, so the stop goes off at once.
*Rule:* openers of -5 to -8% with news that closed below their open: **594 locked, 345 free** (low above -9.5%). That is the control, within one band of gaps, noise about 17. Trade itself: openers at -8% as written, without a stop (TS96's stop as variant), out in the closing auction. Alive over 15 gross; the lock's share is a second question. Merge with OF-02. Median rank is about 520, so cost is 9, not 11. Noise 8.

**SH-10 The second morning of a jump. REPAIR, 4.**
*The count is wrong by a factor of eight.* Without an item I find 458, close to the file's 468. With the rule's own "3x volume" **60 remain, ten a year**; with a gap over 3%, 23. FL71's 414 trades were mostly another animal: news allowed, ranks to 2000.
*Rule:* drop the volume condition. Make it a cut of EV21 (gap without a fresh item, 23.6 at 4.8): yesterday up 8% from open to close, gap over 2% seen at 09:25, sold in the opening auction, out in the closing one; exit at 12:00 as variant. Compare with EV21's other gaps. Noise 25: it can only support EV21.

**SH-11 Holes with addresses. DROP, 2.**
(a) *The list is short:* in 2016 "at least three holes in 60 sessions" gives 4.5 names a day in ranks 1-1000, not 40. (b) *The fills aren't holes:* the bid 1.5% under the price of five minutes ago fills about 380 times a year there, and **1%** of the fills are holes (sector shift left out). The rest are ordinary slides. (c) *The data:* of 2,429 holes in 2013, 2015 and 2016, 404 fall on 4 August 2015 and 206 on 31 August 2015, spread over many names. That looks like faulty tape, and it would fill the list for 60 sessions. Elsewhere a third are lone prints on ordinary volume. LL77 is the better order.

**SH-12 The bonds asleep. REPAIR, 4.5.**
At five-minute closes I count 555 on 347 days, not 682: 93 a year. Median jump 14 bp, so 3 bp is a fifth of it. Noise 1.4, kill line 3 for a difference: a t of 2 at best.
*Rule:* all jumps, sorted in thirds by TLT's *and* HYG's answer (MX-09's list), lowest third faded, highest followed; the difference is the test.

**SH-13 The first free hour. DROP, 2.**
The file itself expects nothing and shows that leaving at 10:45 costs 4-7 more. One extra exit row in M-01's next run.

**Order:** SH-00 with SH-02's label; SH-03 (paired); SH-01; SH-06; SH-09 with OF-02; SH-04 with MX-03.
