# Area "micro": microstructure at a minute's speed (prefix MS)

*Pair A and B, 2026-12-22. Numbers are gross bp per trade on 2012-2017 unless marked "expected". Nothing here is a tested trade. Counts stop at the
moment of entry; looks into the trade store are listed at the end. In every arithmetic line: **counted**, **from a parent** (a tested idea), or **hope**.*

## What the talk settled

1. **A microstructure effect is as large as a tick or a spread, and crossing costs a spread.** So "coarse stocks do X" never pays by itself. Three things can:
   a *law* that removes one side of the market, a *payer who is visibly gone*, and an *auction*, which costs 1.2 bp whatever the spread is.
2. **In small stocks the quote isn't late, only the last trade is.** Beta to SPY's move in the same five minutes: midpoint 1.06-1.10 in every size group, last
   trade 1.09 / 1.06 / 1.04 / 0.91 (ranks 1-200 / 501-1000 / 1001-1500 / 1501+). Every lead-lag result in ranks 1001+ carries an artefact of 0.06-0.15 x the index move.
3. **A debt to the sector is not a promise.** Counted three times: sleepers with a debt over 0.75 units wake toward it in 60 of 108 cases a year; 4,976 openings
   exactly unchanged against 66 bp of sector gap have 50 bp open at 09:35 and 49 at 09:45; walls break like any other extreme (74% against 69% within the hour).
4. **Rule 201 bites only where the spread is one tick.** A short sale must be a cent above the bid: with a spread of ten ticks that is nearly a market sale,
   with one tick it means the queue at the offer. Two footprints agree, seen before any return: at -10% volume *falls* by 15% against its neighbours in names
   under $15 and not in names over $30; and closing prints of one-tick names are too high on the last locked day (+0.083 units) and not on the first free one (+0.008).
5. **Our cost model doesn't know the name.** In ranks 501-1000 the persistently tight fifth costs 3.6 bp quoted, the wide one 11.2; the model says 4.7 and 7.5.

**Words used below.** *Unit*: the name's normal move over the same clock window, from `rv` (`D.vol`); in MS-04 and MS-09 always the **two-hour** unit, daily `sigma` x sqrt(120/390), also for the single bucket. *One tick*: 2 x half-spread x price under 1.3 cents, taken from
the **midday** row of `r3/hs` (bucket 6) on the day, whatever the hour of the trigger (the early rows call half of these names wide). *Normal volume*: `dv20` of the same buckets.
*No news*: no story and no 8-K since the previous close **up to the decision**. *Fence*: round-trip spread over daily deviation.
All limits fill only if the print is **strictly better**. Half-cent ticks have been decided by the SEC for stocks with tight spreads; relief from compliance has been
extended more than once (a 2026 order names November 2027, to be checked). When they come, MS-01 to MS-05 and MS-12 shrink with them.

| Id | Title | In / out | Expected / cost | A year | Trust |
|---|---|---|---|---|---|
| MS-01 | The lock that bites | session / close | 70 / 13 | 250 | high |
| MS-02 | Did the sellers vanish here? | session / close | 80 / 13 | 60-100 | medium, few |
| MS-03 | The gate, sold the evening before | close / next close | 25 / 5 | 540 | medium |
| MS-04 | The hiccup | session / session or close | 4.5 / 3.3 | 660 | medium |
| MS-05 | The far cent | close / next open | 5.5 / 3.7 | 3,200 | medium |
| MS-06 | Dear names belong to the auctions | auction / auction | +3 over the parent | 1,600+ | medium |
| MS-07 | One list for every fade | 13:00 / close | 6 / 4 | 1,900 | medium, not new |
| MS-08 | The lottery of October 2016 | as the parents | decides others | - | a test |
| MS-09 | The burst that stays awake | session / session | 1 / 4.2 | 415 | low, a test |
| MS-10 | Down again under yesterday's lock | session / session | 15 / 20 | 110 | low, a control |
| MS-11 | Jumps that leave home | session / session | 3.5 / 4.2 | 1,000 | low |
| MS-12 | Hit when value is already there | order rule | saves 2.5 | on others | medium |

---

## MS-01 · The lock that bites
- **Story:** TS60 buys a stock without news when it first trades 10% down: 72.7 to the close (t 4.3, cost 18.0), but its placebo without news earns 37.3. Either large falls simply come
  back, or the law makes the difference. If it is the law, it can only work where it forbids something: in stocks whose spread is one cent. There the short seller must queue at the offer and
  the last sellers are owners. Who pays: owners who sell into a book the shorts have left. It lasts because it is written in a rule and the stocks are cheap, dear in spread and frightening.
- **Rule:** Ranks 1-2000. First minute after 09:35 with a low at or under 90% of `ref`, opened above it, not locked from yesterday, no news, **one tick**, before 15:00. Buy two minutes later (market,
  VWAP of three minutes), out in the closing auction. Hedge beta x SPY. $25,000, at most 5% of the auction's normal dollars. All events.
- **Control:** (1) same trigger, spread over three ticks: must earn no more than the placebo; (2) placebo: down 8% and never 10%, *also split by ticks*: no difference allowed there. The number that counts is the
  difference of differences. (3) 407 pilot names, coarse by lottery from October 2016 (MS-08), measured from VWAP to auction. **Dead** if the one-tick half isn't at least 25 above the wide half after the placebo's own split.
- **Variants:** out after 60 minutes (TS60: 41.5); with news (TS60: 20.6); price under $15 instead of ticks.
- **Arithmetic:** counted by the midday spread: 1,498 one-tick and 2,280 wider triggers without news in six years, very uneven (76 to 520 a year, 2016 most, in the slightly smaller count by the spread of the hour). Cost: tick 12-14 bp, half of it in, 1.2 out, 1 for the hedge, and a
  margin: B's quotes show that these names do *not* widen at the trigger, while $20-80 names widen by half. If the law explains everything: over 100 here and about 37 there; if nothing: 73 in both. Expected 70 is the middle (hope). $25,000 a trade.
- **Data:** have. B's sample puts one tick *at the moment of the trigger* at 24% of all cases, the model at 40%: the model's group is diluted.
- **Nearest:** TS60 (pools both worlds), FL66 (its magnet half can be crossed out: no rush at -9%), PX-06, FH-04. New: dose and response of the law.

## MS-02 · Did the sellers vanish here?
- **Story:** The bite can be seen event by event. If the sellers were shorts, they are gone five minutes after the lock; if they own the stock, volume goes on.
- **Rule:** Trigger of MS-01 without the tick condition, with or without news. k = the 5-minute bucket of the trigger. Ratio = volume of bucket k+1 / volume of bucket k. Under 0.4: buy one minute after k+1 ends, out in the closing auction.
- **Control:** ratio over 0.8 (must earn the placebo at best); the same ratio at the first touch of -8% in names that aren't locked (if it sorts as well there, it is only "volume dries up", AF-01's family). **Dead** if the sort is no larger at -10% than at -8%.
- **Variants:** one tick only (main for the verdict on the law); out after 60 minutes; ratio against the name's normal fade of bursts instead of 0.4.
- **Arithmetic:** counted: the ratio's median is 0.67-0.77; under 0.4 in 25% of one-tick and 23% of wide triggers without news, so 56 and 94 a year. Expected 80 (hope: MS-01 plus a sort). Cost 13.
- **Data:** have. **Nearest:** M-06 (retail absent), TS60. A sort inside MS-01: never add the two up.

## MS-03 · The gate, sold the evening before
- **Story:** M-01 sells the first opening after a lock and earns 51.2 to that day's close (t 5.9; never locked: 17.4), but an opening auction there takes only $6,500-9,500. The evening before, the lock still holds: desks that
  normally sell short into a buy imbalance and cover next morning stand behind the bid, and the closing print is too high. We offer above the market, which the law allows, to buyers the usual supplier can't serve.
- **Rule:** Session on which the name is locked from yesterday (`ssr_prev`) and has made no new trigger up to the cut-off, **one tick**. Limit-on-close, short, limit = last price one minute before the name's `cutoff` (strict fill: the print is at least a cent higher).
  Buy back in the closing auction of the next session, the first free one. Hedge beta x SPY. $25,000, at most 5% of the auction.
- **Two numbers first:** last locked close to first free open, and that open to its close. If the night is negative by more than half the day's gain, M-01 stays at the open and this is only a note on capacity.
- **Control:** the same with a spread over three ticks (closing prints there show no push); names that fell 8-10% and never locked; M-01 itself split by ticks. **Dead** under 15, or if wide names pay as much.
- **Variants:** limit + 1 unit; out at 10:30 of the free day (the first hour is when they sell); **long use:** who holds TS60 or MS-01 into the second day sells it in this auction instead of the next opening. No borrow needed.
- **Arithmetic:** counted: 7,219 such name-days in six years, 3,588 in ranks 1-1000 (price $17, closing auction $1.06m, lower quarter $0.59m); 45% fill, so 540 a year, 270 in ranks 1-1000. Push at the print: 0.075 units, some 2-3 bp, four standard errors.
  Expected 25 at 5 (from M-01, less an unknown night). **Borrow:** before 2018 our table holds the flat general rate for all of these names; the test can't see a dear loan. Capacity from this side is unknown.
- **Data:** have. **Before live:** read the closing-auction rules for short orders under Rule 201; we found the text for reopening crosses only. **Nearest:** M-01, FL67 (second leg, blind to ticks and price).

## MS-04 · The hiccup
- **Story:** On a busy day a burst of volume is one of many; nobody can say whether the order is finished. In a stock that has slept for two hours it is visible within ten minutes. After 40% of such bursts both following
  buckets are silent, after 25% both stay awake, the rest is mixed (measured by the two buckets together, six in ten go back to sleep). One hurried order hit a thin book and is gone. The market makers who took it want to get rid of it and nobody comes. Too small and too rare for a desk, too slow for a machine that must be flat in a minute.
- **Rule:** Ranks 1-500, 11:30-15:00. (a) The 24 buckets before: volume under 0.8 of normal, range under 0.9 units. (b) One bucket with at least 3x normal volume and a step of at least 0.2 units, net of beta x sector. (c) The next two buckets
  each under 1.2x normal. (d) No own story (at most 5 tickers) or 8-K since the last close, up to the entry. (e) Not pinned: ten-day deviation at least half of the 250-day one. Then trade against the step at the market, sector hedge. Out when the step is made good (known at the bucket's end), else closing auction. First one per name and day, $25,000.
- **Control:** the same burst and step on a day with volume over 1.2 before it (LL83's pool, 1-2 bp); sleepers whose twin moved in the same bucket. **Dead** if not 2 bp above the busy pool.
- **Variants:** *twin sort:* the most correlated name of the last 60 sessions (over 0.4) slept through it (227 a year in ranks 1-700) against moved too (71): the first must pay, the second not; at least four fifths of the step still there (57%); closing auction only.
- **Arithmetic:** counted: 152 a year clean in ranks 1-200, 508 in 201-500 (568 more in 501-700); step 21-22 bp, 0.88 of it left at the entry (quarter points 0.55 and 1.22). About 20 bp x a fifth to a quarter: expected 4-5 (hope; no parent). Cost 3.0 to the auction, 4.5 when the target is met inside, 3.3 mixed.
- **Data:** have. **Nearest:** LL83, TS44, AF-01 (a wet day turns dry; this one never was wet), LL57.

## MS-05 · The far cent
- **Story:** In a stock of $5-20 a closing print can only sit on one of two cents, 5-20 bp apart, and which one is decided by a few late orders. Resting on-close one cent away earns the grid. Nobody with a real budget bothers for forty cents a hundred shares. And before the cut-off we can see on which side value lies inside the cent.
- **Evidence (B's look at CF38's control, 1.5 gaps away, next open, daily deviation 1.0-1.5% / 1.5-2.0%):** under $20 7.0 (t 4.0) and 5.1 (2.8), above 1.7 and 2.1. All deviations under $20: every year 2012-2017 positive (7.3, 7.3, 1.9, 5.0, 6.8, 7.5). At 3.0-4.5% deviation the order turns round (4.2 against 8.5): there the cent is small. Against it: ranks 501-1000 at $10-20 pay -0.5 (t -0.2).
- **Rule:** Ranks 1-1500, tick over daily deviation above 1/20, one tick, not locked, no news today, volume so far **under 1.5x normal**. V = VWAP of the last two full buckets before the name's `cutoff`; L = V rounded down to the cent; f = V's place inside the cent. f of 0.5 and more: limit-on-close **buy at L** only.
  f under 0.5: limit-on-close **sale at L + 1 cent** only. Out in the next opening auction. Strict fills: the print is a whole cent beyond, so at least 1.5 ticks from V. $20,000, at most 5% of the auction. Hedge netted over the list.
- **Control:** the near side (buy when f is low, sell when it is high); names with a tick under 1/60 of the deviation at the same distance in bp. **Dead** if far minus near is under 1 or fine names pay the same.
- **Variants:** without the veto on busy days; price under $20 with 1.5 normal gaps, as in CF38; out at the next close.
- **Arithmetic:** counted on every fourth session: 31,474 name-days, median tick 11 bp, strict fills on the far side 27%: some 3,200 a year in ranks 1-1500 (twice that with 1501+, whose auctions are $0.16m). Expected 5.5 at 3.7 (from CF38, nearer limit). Names a day fell from 143 (2012) to 84 (2017). Auctions: $1.04m in ranks 501-1000, $0.45m in 1001-1500.
- **Data:** have. **Nearest:** CF38, TS88, FL12 (distance in gaps, blind to the cent), PF25.

## MS-06 · Dear names belong to the auctions
- **Story:** The spread is a fence. Where a round trip costs 13 bp, an error of 10 bp is nobody's business all day. An auction charges 1.2 whatever the fence. So the sort key turns round: inside the session trade names with *many* deviations per spread (MS-07), between two auctions names with *few*.
- **Rule:** A sort of tested trades with both legs in auctions, not a new signal: LK48 (open to close), NE37 (open to close), EV111 (open to close), TS88 and CF38's control (close to open), PF24 (next close). Fence = median spread of the name's last three monthly samples (`quote_spreads_u2000`, usable from the
  next session; the model where missing) over yesterday's `sigma`. Top third of the fence *within its rank fifth and deviation third*, same entry, exit and size as the parent.
- **Control:** the lower third; the 407 pilot names, whose effective spread rose from 10 to 15 bp in October 2016 while the auction stayed as cheap. **Dead** if the top third beats the bottom third by under 3 bp in fewer than four of six parents.
- **Variants:** tick over deviation instead of the spread; price under $20 as the crude version.
- **Arithmetic:** LK48 alone has 4,900 trades a year at 24.9, so 1,600 in the third. Expected 3 more than the parent at the parent's cost (hope). First hint from the lottery, CF38's control: treated names 2.2 before and 5.5 in 2017, others 2.9 and 1.7: +4.5 with an error of nearly 4. **Against:** in CF38's main trade, when a real order hits the auction, price sorts nothing.
- **Data:** have. **Nearest:** PF23's cheap list (the opposite sort, right for the session), F-family studies by size.

## MS-07 · One list for every fade
- **Story:** Not new, and we don't do it because our cost model hides it: it is about 20% too dear on average and misses single names by a factor of two. Fades earn a share of the *deviation* and pay the *spread*.
- **Rule:** PF23's score at 13:00, unchanged, all of ranks 1-1000, no price band and no rank band. Expected gain = 5.6 x |score| / 2.9 x sigma / 125 bp. Cost = half the name's own effective spread at midday (median of its last three monthly samples, usable from the next session) + 2.2. Trade when gain exceeds 1.5 x cost, out in the closing auction.
- **Control:** the same number of trades a day by |score| alone; by the model's spread instead of the measured one. **Dead** if the measured list doesn't beat both, net, *with cost charged at the measured spread for all three*.
- **Variants:** factor 1 and 2; PF33's breakouts by the same list.
- **Arithmetic:** counted, ranks 601-1000 by persistent spread: tight third 3.1 effective, deviation 111, 36 deviations per spread; wide 7.8, 198, 25. So the gain is 15-40%, not the whole difference in spread.
  *Corrected in the final check:* the fixed 2.2 (auction and hedge) flattens the list. Put into the formula, the score a name needs is 2.5-3.3 in every third of every rank group: tight names are calm, wide ones are wild, and the two nearly cancel. The list helps most where it lets in volatile
  names with a decent spread and drops names whose spread the model gets wrong. If the hedge is netted over the list (1.7 instead of 2.2) it sorts a little more. Expected 6 at 4 (from PF23: 5.6 at 6.3 beyond 2.5 deviations), estimated 1,900 a year (PF23's tail counts in ranks 1-600 and 601-1000, not a count of the rule).
- **Data:** have. Live: our own quotes. **Nearest:** PF23, PF58 (wide *moments*, not wide *names*), FA-02.

## MS-08 · The lottery of October 2016 (a test that judges others)
- **Story:** The tick pilot gave some 400 of our names a five-cent grid by lottery. If their fades earn more from that month, fades are pay for the grid and belong in auctions; if not, they are pay for pressure and MS-07 is the right list. And Rule 201 began to bite in names where it never had.
- **Rule:** Treated = share of five-minute highs, lows and lasts on a five-cent grid in December 2016 over 0.56 (407 names; 1,580 are under 0.3, three between; the exchanges had published the list in September 2016). Before: January 2015 to September 2016 (leave October 2016 out: the names were switched in weekly waves). After: November 2016 to December 2017. For PF23, PF6's control, LL57, CF38's control, MS-01 and every fade this round tests:
  gross treated minus untreated, after minus before, matched on rank and price over $15. Entries and exits at VWAP or auctions, never last price to last price.
- **What the lottery changed (counted, price over $15):** the tick rose from 1 to 5 cents, some 11 bp; quoted spreads from 15.0 to 20.5, effective from 10.2 to 15.4; the others stayed at 5.8 and 4.5. Only 6% were one-tick names before; afterwards 48% of them quote one (five-cent) tick.
- **Decision:** a rise by a third of the added tick (about 4 bp) = grid; under 1 = pressure; anything whose error exceeds 2 = no verdict, and that will be most parents (CF38's control has an error of nearly 4). LL57 and PF23 are the best hopes.
  For MS-01: 484 first locks in treated names from November 2016 on, 1,050 from January 2015 to October 2016; 1,676 and 4,397 in the others (all ranks, with and without news, from 09:35 to 15:00; the condition on the open isn't in these counts). Only the treated names that really quote one tick can feel the law, so expect half of MS-01's difference: a rise of 25-30 in the treated, none in the others.
- **Control:** placebo month October 2015. **Trade if grid:** none beyond MS-05 and MS-06; the pilot is over. **Data:** have; retail marks are useless there (`retail_ok`). **Nearest:** the cross-check proposed under PF58, never run.

## MS-09 · The burst that stays awake
- **Story:** The other side: volume stays at 2.5x for ten minutes and 1.3x for the next twenty. Somebody has started, and we know when. This must be positive if MS-04's story is right; if it is zero, bursts say who is gone, never who is coming.
- **Rule:** MS-04 (a), (b), (d), (e); the next two buckets each at least 1.2x normal. Follow the step; out when a bucket falls under normal volume, at the latest after 60 minutes. Ranks 1-500.
- **Control:** busy-day bursts, followed. **Variants:** to the close; the twin woke too. **Dead** under 4.
- **Arithmetic:** counted under exactly this rule 415 a year, step 27 bp, 1.15 of it there at the entry (the talk's 960 took the two buckets together and had no filters). Expected 1 at 4.2: joining orders has always failed (TS67 -0.9, t -3.6). It costs nothing to run beside MS-04 and must be shown with it. **Data:** have. **Nearest:** TS67, FL15.

## MS-10 · Down again under yesterday's lock (MS-01's own control, tradable if we are wrong)
- **Story:** On the second locked day the law is already in force. A further fall switches nothing on, so there should be no bounce beyond what large falls do anyway. If there is one, TS60 never was about the law.
- **Rule:** Name locked from yesterday, opened above 95% of `ref`, first minute after 09:35 at or under 95%, no news, one tick. Buy two minutes later, out after 60 minutes; hedge SPY.
- **Control:** same fall in names that fell 8-10% yesterday and never locked. **Variants:** to the close; wide names. **Verdict:** equal to the control = supports MS-01; above it by 25 = MS-01's story is wrong.
- **Arithmetic:** counted 657 one-tick and 1,498 wide cases without news in six years. Expected 15 at 20 (both legs cross 14 bp): loses on purpose. **Data:** have. **Nearest:** TS60, FL67.

## MS-11 · Jumps that leave home
- **Story:** LL83 fades every lone jump and gets 2.1 at 8.3. A third of the jumps *close* a gap at least as large as themselves that the stock had opened against its sector before; fading them sells the repair. Another third *widen* such a gap: these may be fades.
- **Rule:** Ranks 1-500, 10:30-15:00, no news. J = a 5-minute residual return (to beta x sector) of at least 6 standard deviations, `D.vol(t-5, t, resid=True)`. (LL83 counts minutes in median units and finds five to ten times as many; these are the large ones.) Its peers' condition kept: fewer than three jump with it. G = residual return over the two hours before J.
  *Leaver:* G has J's sign and |G| >= |J|. *Homecomer:* G has the other sign and |G| >= |J|. Fade leavers at the next bucket, out after 30 minutes.
- **Control:** homecomers, faded (should be zero or negative). **Dead** if the difference is under 3. **Variants:** 8 units; to the close; homecomers followed.
- **Arithmetic:** counted 43 jumps a day in ranks 1-1000 (80 bp); in ranks 1-500 4,760 a year, 1,520 leavers and 1,500 homecomers, before the filters for news and peers, so perhaps 1,000 leavers. Expected 3.5 at 4.2 (hope, and lesson 3 speaks against it). To the close costs 3.2. **Data:** have. **Nearest:** LL83, PF26.

## MS-12 · Hit when value is already there (order rule)
- **Story:** In a one-tick stock value moves inside the cent while the quotes stand still. When value is just under the offer, buying at the offer costs a fifth of a tick, not half.
- **Rule:** For any market order of another idea in a one-tick name under $20: value = VWAP of the last five minutes x (1 + `beta_sec` x the sector ETF's move since the middle of them). Buy in the first minute in which value lies in the upper third of its cent, sell in the lower third; at the latest after ten minutes.
- **Control:** a fixed wait of five minutes. **Dead** if implementation (signal price to fill) improves by under 1 bp. **Variants:** five minutes; upper half.
- **Arithmetic:** a third of a tick: 2-3 bp at $10-15 (hope). PF23 in ranks 1-600 under $20: 5.8 at 9.3 would become about 7 of cost, still not enough alone; with MS-07 it adds names. **Data:** minute bars give a hint only; the proof needs quotes of the signal minutes (B's sample days first). **Nearest:** TS82, PF58.

---

## Order of testing and overlaps
- **First MS-01 with its controls and MS-10**, in one module: they share the trigger, and one table answers whether the law works. Then MS-08 (the lottery), which uses the same names. Then MS-03, MS-04 with MS-09, MS-05.
- **Don't add up:** MS-02 is a sort of MS-01; MS-06 sorts other people's trades; MS-07 is PF23 with another list; MS-03 replaces M-01, it doesn't join it. PX-06, FH-04 and MS-01 are three doors to one event.
- **Clock:** nine of twelve enter in the session (MS-03, 05 and 06 don't; MS-08 follows its parents). MS-04, 09, 10, 11 and 12 also leave in it.
- **Most doubtful:** that the model's spread finds the one-tick names (24% by quotes, 40% by model). Where the monthly sample has the name, use it.

## Cuts for other areas (no ideas of their own)
- **Reopenings (FA-03):** Nasdaq keeps short orders out of a reopening cross that prints at or below the last bid of a locked stock. Split by "locked before the pause".
- **Closing-auction limits (TS88, FL12, PF25, CF38):** none after a day of 1.5x volume without a known forced order. CF38's control by volume so far (daily deviation 1-3%): 4.4 / 4.0 / 2.6 / -0.5 for under 0.7 / 0.7-1 / 1-1.5 / 1.5-3.
- **Follow trades in ranks 1001+:** measure the leader-follower gap at midpoints or from the follower's next trade, never from its last one.
- **LL56 tested the wrong pairs:** many of its frequent "share classes" are mergers (predecessor and successor).

## Rejected, one line each
- **Sell into a floor the sector has fallen through / buy from a ceiling (A1), the sleeper with a debt (B5, B10):** the debt isn't paid (60 of 108); volume at walls is 0.8 of normal, nobody storms them.
- **The unfilled desk order must go on-close at 15:45:** closing auctions of names with an old wall are 0.96-1.02 of normal, like the others.
- **Rest one cent in front of a wall:** walls break in 74% within an hour, ordinary extremes in 69%; zero before the race with machines.
- **The wall you know from yesterday (B9):** 27 events a year.
- **Breaks through walls, withdrawn walls, the seller of three days (A3, A5, B6):** every quant's list; walls end on 2x volume, but blind breaks lose (FL80) and nothing says the known seller is the last.
- **Old wall in front of a new fact (A4):** 50-70 cases a year.
- **Opened exactly unchanged (A7):** real (2,446 against 1,200 by chance in 2013-2017), but the gap to the sector stays open.
- **The fine twin speaks first (A8):** quotes of coarse stocks aren't late; what is left is under a tick.
- **Net selling that can't move a one-cent price (B1):** true and a tenth of a tick.
- **The active share class against the quiet one (B2):** nine true twins a day.
- **The short who can't hedge sells the twin (B12):** his offer is lifted in the bounce; about 25 events; PX-06 has it as a variant.
- **Seconds of the minute, odd lots, sizes that repeat, humans at nickels:** FL84 -0.3, FL73 0.2, TS73 -0.2; highs end in 0 or 5 cents as often as chance.
- **Stale last prices as a trade (LL7):** the quote has moved already.
- **Splits:** 35-54 a year, 21-36 of them in ranks 1-1000. Too few.

## Looks into the trade store
Eleven in all. A, three on CF38's control (expected under 1.1, 1.5 gaps): by volume so far; its first bin by year; the same under $20. B, eight: FL7 (last half hour, 20 sessions) by price and rank (the evening habit doesn't care about the tick:
1.6-2.9 in every large cell); CF38's control by price and rank, by deviation under $20, by deviation above, by year under $20, by year in the pilot names and in the others (ranks over 500, price over $15); CF38's main trade by price. The question was fixed before the first look at each trade;
the split by deviation, by year and by pilot came after the first cut had agreed with the story, so MS-05's evidence is one finding seen from five sides, not five findings.
