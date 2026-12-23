# Conversation: unused

## Turn 1 · A

**Three facts that puzzle me**

1. **We own an option price at 09:31 and wrote "no options" on every page.** `macro/cboe.parquet` holds not only closes but *opens* of the Cboe indices. For 2012-2017 I checked which are real: VIX, VIX3M and RVX print a separate first value every day (equal to the previous close on about 1% of days); OVX, GVZ, SKEW, VVIX only repeat the close, VXN and VXD are stale on a third to three quarters of days. The opening jump of the VIX and SPY's gap correlate -0.79, slope -7.7. So a third of its variance is *not* the gap. 24 to 41 days a year (191 in 2012-2017) it is more than 1.5 deviations away from what the gap explains. No taken idea reads it; the daily close was always used.
2. **The option makers tell us, name by name, how they are hedged.** 13F asks for stock, calls and puts. Susquehanna, Group One, Peak6, Walleye, Spot, Timber Hill, Integral, Simplex, HAP file for 2,100-2,350 of our names every quarter, four to five makers a name. They hold no opinions: stock on their books is a hedge. Stock much larger than their puts means they are short calls or have sold puts away: they must buy when it rises. The measure keeps its order from one quarter to the next (rank correlation 0.56), so a 46-day lag doesn't kill it. FL5 found 3.2 (t 1.3) with a gamma guess from the index; OP38-OP40 and PF60 all wait for data to be bought.
3. **Quotes per trade are a trait.** In the monthly quote sample the ratio of quote updates to trades runs from 1.8 to 6.1 (10th to 90th percentile) in ranks 201-500, month-to-month correlation 0.56, and in ranks 1-1000 it is *negatively* related to the spread. It counts the machines that watch a name. LL40-style slowness was estimated from returns, which is noisy; this isn't.

**What I went through and found mute about today's session:** trials, 510(k), PMA, FAERS, KPSS, USAspending, ADV, FINRA margin (no hour, known weeks late or next day); ATS volumes from December 2021, N-PORT from 2019, short interest from 2018 (nothing in 2012-2017); threshold list (9-22 names a year). They can only be *labels* (who carries it), never triggers. That is the idea in A3.

**Ideas**

- **A1. The option market's first word.** At 09:33 regress today's VIX opening change on SPY's gap (60 days). Fear too high for the gap: hedgers paid up in the first minute, dealers sold them puts and shorted index; that hedge comes back. Buy SPY 09:35, out 12:00 or close; fear too low: sell. Cost 0.5. Twin: RVX's surprise less VIX's surprise trades IWM against SPY (1.5 for two legs). Killer: VIX's first value uses wide quotes, so the surprise may be noise; control: the same surprise measured at yesterday's close.
- **A2. The makers' stock.** S = makers' stock less half of puts plus half of calls, over their option book; and size = option book over daily volume. At 15:30, moved more than 1 unit against the sector: follow where S is in the top fifth and the book is large, fade where S is in the bottom fifth. Out in the closing auction, about 2.5 bp in ranks 1-500. Control: same stock share held by *non-makers*. Killer: gross positions, short stock isn't reported.
- **A3. The tape picks the word.** 10:30: take all residual moves since the last close. For every label (rare 10-K word in 8 to 60 names, lobbying issue, drug ingredient, patent class, named customer) compute the mean residual of its carriers. If one label stands out by 4 errors after removing the industry, buy or sell the carriers that have not moved, to the close. Nobody chose the graph in advance: today's movers choose it. FT12 (2.5, small names 19.3) needed a word in the *news*; this needs none. Killer: thousands of labels, chance winners. Control: words shuffled among companies.
- **A4. Nobody's machine is here.** Repeat the peers' lag (LL23 7.8 at 12.4; PF57's noon laggards 4.8 at 8.1) only in the bottom third of quotes per trade *within its spread class*. Selection without paying: the trait isn't the spread.
- **A5. The arbitrageur's meter.** Stock deal announced: every target share bought by an arbitrageur sells `ratio` shares of the buyer. Target volume today times ratio, over the buyer's own volume, is a live reading of forced selling. When the meter falls under a third of its morning value the seller has gone: buy the acquirer, hold to the next close. Terms are in `merger_terms`. FI-15 is the averaging window, EV38 the drift. Killer: maybe 25 deals a year.
- **A6. A sector's receipts.** FT21 (shorting that retail buying doesn't explain: 5.2, t 7.3 at 3.2 a stock) summed over a sector's members and set against the ETF's own short volume, traded in the sector ETF from open to 15:55 at 1.5-2. Also: high short volume *in the ETF* means customers bought and the maker has not created yet.
- **A7. Expiry only where the book is.** FL76 and TS63 looked for pins in all optionable names and found -0.3. Take only names whose makers' puts plus calls exceed five days of volume.
- **A8. The bill and its lobbyists.** Lobbying reports name bills and issues. When a health or defence headline moves three firms, the others that paid to be heard on the same issue are the exposed list.

**What worries me:** A1 is one bet a day (t limited to 2-3 in six years); A3 may only rediscover industries; A2's sign rests on what a gross 13F line means.

## Turn 2 · B

I start from numbers (2012-2017, gross / t / cost).

**Three facts that puzzle me**

1. **A file pays when it names somebody who has to trade, not when it describes the company.** A stock down one unit at 11:00 while a bank is covering an accelerated buyback: 14.3 / 3.1 / 8.0 (CF12). The same dip in a company that merely "buys back shares": 3.0 (FL62), as much as in companies that buy nothing (3.2). Short bursts with open fails the evening before the buy-in: +13.6; without fails -2.2 (CF28). Contracts, patents and recalls (EV40: -21 for the large ones) describe companies. So I judge each unused file by one question: *who must act today because of it?* Most fail.
2. **Yesterday's short sales speak about today, the stock of shorts doesn't.** FT21 (off-exchange shorting that retail buying doesn't explain, public at 18:00): 5.2 / 7.3 / 3.2 from the open to the next close, of which the night gives 0.9. So about 2 bp in each *session*. Dear-to-borrow names (FT22) give -1.1. It has been used as an open-to-close book and as a vote on peer trades (S-11), never as a statement about *a move that happens today*.
3. **The customer's shock is worth 55-75 to the supplier (LL29, t 3.1-3.4), but 6.2 once the links were multiplied and the threshold lowered (LK60).** Even "reported shares only" fell to 4.4. So the rarity was in the shock, not in the link. And at 12:00 it still gave 59.0 / 3.2 / 9.7: that delay is hours, not seconds.

**Ideas**

- **B1 · The stock with a signed price.** A cash takeover target has a value everybody knows. Those who sell it at 11:20 want money, not an opinion. My count: target proxies, 14D9s and tender offers on file, ten-day volatility under 40-60 bp: 594 targets, **15.6 live a day**, 23,600 target-days. Quoted spread 3.0 bp (median), but the price goes over 12 bp below its own VWAP on 33% of days and over 20 on 15%. Rule: resting bid 12-15 bp under the session's VWAP, out at VWAP or in the closing auction; no bids after any story or 8-K. LL77 earns 7.1 at 2.2 where fair value is a guess; here it is signed. *Who loses:* holders leaving early. *Kills it:* the broken deal: one fill at -20% eats 200 good ones. Hence a stop, and a cap on size.
- **B2 · The option warehouse.** 13F lists long calls and puts, and among the filers are the market makers themselves (Susquehanna 2,138 names, Citadel 1,859, Peak6, Timber Hill, Spot, Walleye, Group One). Their long options against one day's volume: median 2.8 days in ranks 1-200, over 5 in a tenth; the ranking keeps .75 over two years. Whoever is long options sells rises and buys falls, by rule, all day. PF23 (3.9 at 5.4) and PF33 (8.4 at 7.3) should live in the top third, breakouts in the bottom. PF60 wanted to buy this. *Weak point:* they report only the long side.
- **B3 · Was the faller sold by owners or by shorts?** Fallers since the open return 39-73 (PF45, TS60). Split them by *yesterday's* FT21 score: where shorts came in unusually the day before, somebody knew, and the fall should stand; elsewhere it is an accident. A filter on trades that already pay.
- **B4 · The word that moves today.** We hold the word lists of every 10-K business section. Each word used by 8-60 companies is a basket. In June 2015, open to noon, 565 of 60,000 word-days pass |t| 5; none after shuffling. At 11:30 find words that move *after* the industry's mean is taken out; trade companies that use the word and haven't moved, into the auction. *Weak point:* most of the words were oil and banks.
- **B5 · The customer falls at 11:00.** LL29 took three clock times. Trigger instead: a customer with at least 10% of sales moves 2.5 units within the session with a story; supplier still under a quarter of it; enter then, out at the third close.
- **B6 · Five funds with a price for today's range.** RVX, VXN, OVX, GVZ and VXD give an expected daily move for IWM, QQQ, USO, GLD, DIA. Nobody has read them. A move beyond one *implied* sigma by 14:00 hurts those who sold options; a move within a third is held by them. TS2 (4.8 at 3.1; over VIX 20 14.2) in these units, at costs of 0.7-1.2.
- **B7 · Peers from registries.** Same device product code, same trial condition: links an industry list can't show. As a further vote (LK3: 5/13/22) after news *in* the session.
- **B8 · Shorting summed over a sector.** FT21 averaged over 60-150 members, traded in the sector fund, open to close: the same noise divided, the cost 1-2.5 instead of 3-5.
- **B9 · The merger book on a bad afternoon.** SPY down over 1.5 sigma, no news on any target, and the pinned basket falls beyond its beta: levered merger funds are cutting. Buy the basket at 15:00.

**What I would not touch:** N-PORT and ATS volumes (no history before 2019 and 2021), patents, lobbying, margin debt, FAERS: none has a minute.

## Turn 3 · A

**We met blind on three ideas** (option makers in 13F, words of the 10-K, short sales by sector). Either they are good or they are obvious; let us be hard on them.

**The strongest point against me** is your question: *who must act today because of this file?* Conceded for A8: nobody must act because of a lobbying report. Out as an idea, it stays at most as a label. A4 (quotes per trade) also names nobody; it survives only as a selector.

It also kills half of A2, and I did the killing myself. Your "weak point: they report only the long side" can be solved. Write the hedge as an equation: stock N, long calls C, long puts P, short calls c, short puts p, all in shares, delta one half. Balance: N + C/2 - P/2 = (c - p)/2. If N > P, then c > C + P: **makers whose stock exceeds their puts are net short gamma, whatever they don't report.** A proof, not a guess. Then I counted (2013Q2-2017Q4, nine makers, book = calls plus puts over a day's dollar volume):

| rank | book, median days | names with book over 1 day | of those N > P |
|---|---|---|---|
| 1-100 | 1.2 | 54 | under 1 |
| 101-200 | 0.9 | 38 | under 1 |
| 201-500 | 0.6 | 68 | 3 |
| 501-1000 | 0.3 | 83 | 7 |

So in large names there is **no provable short side**: 4 names of 160. "Follow where makers are short" is dead below rank 500. Yours, the long side, is what remains, and it now has a cleaner list: big book *and* N well below P.

What I add is the clock. A maker long options doesn't sell every tick; he has a delta limit and wants to be flat at 16:00. For a monthly at the money, one daily sigma moves delta by 0.09; over all strikes say 0.03. A book of 2.5 days gives 7% of a day's volume to sell after a one-sigma rise, perhaps half of it after his unseen shorts. Impact of 3-4% of volume is around 20 bp for a 150 bp stock, spread over the day. So your prediction (PF23 better in the top third) must be sharpest **from 14:30 to the auction**, where a trade costs 2.5, and zero in the opening half hour.

**Attack: B3.** It can't be decided. TS60 without news: 72.7 with t 4.3 on 4,157 trades, a standard error of 17. Cut into thirds by yesterday's FT21, the difference between outer thirds has an error near 41. FT21 gives 5 bp a stock; in names three times as wild, 15. You'd need 25 years. Same for any filter on fallers unless it moves the mean by 100. Either find a filter that says "not at all" (like opened below the level: -43.7) or drop it.

**B1 I would save, not shoot.** The tail is smaller than you say, because breaks come before the bell or after it and we hold an hour or two: if one target in 20 breaks and a fifth of those in session, that is 6 in six years, and we hold a bid's worth of stock 10% of the time. My doubt is another: 12 bp under VWAP may be the *whole deal book* being marked down. You have 15.6 live targets: subtract the other fourteen. Bid only when this one is down and the others aren't.

**New, and I looked for it in the list: the fund's own receipts.** PF69 and CF51 want creation data. We have a stand-in: FINRA's short volume covers ETFs, public at 18:00. When customers buy a fund off exchange, the maker sells it short and creates later. In the 31 funds the short share runs from about 0.45 to 0.8 (10th to 90th percentile), day-to-day correlation only 0.2-0.3: a fresh reading each day; 50-140 days a fund beyond 1.5 deviations in six years. Fails tell the same story later: XLI's 95th percentile is $109M. **Rule:** funds with the most customer buying yesterday: short from the open to 15:55 against the least bought (3 against 3), cost about 2. Different from B8: there members are shorted, here the fund is. The two should have *opposite* signs if FT21 is informed shorts and this is customers. That contrast is the test.

## Turn 4 · B

**B3: conceded on fallers, moved to where it can be decided.** Your error of 41 between thirds is right. But the same question put to PF23 has an answer: 56,332 trades at t 11.5 means an error of .34; the outer thirds differ with an error of .8. A gap of 2.5 bp shows at t 3, and 2.5 is what separates 3.9 from its cost. So the rule becomes *do not buy a dip in a name where unexplained shorts came in yesterday, nor sell a rise where they stayed away*. I propose this as our house method: **one test bed (PF23's trades), and every label from an unread file is a cut of it**: yesterday's shorts, the makers' book, your quotes per trade. One table, three questions, all decidable. Fallers get no labels.

**B9 is dead, by my own count.** Open to 14:00, 1,432 days with six or more live targets: the book moves with .075 of SPY; on the 71 days SPY was down over 80 bp the book lost 7.2 bp on average. Nothing to buy at a cost of 4. The same count answers your doubt about B1: of 3,320 targets that stood 12 bp under their open at 14:00, **2,006 stood there alone** (the rest of the book above -3); at 20 bp 1,130 of 1,916. The dip is a person, not the deal book. Your filter goes into the rule and leaves about 190 lone 20 bp dips a year.

**Attack on your proof.** The first half holds and is pretty. The second doesn't: "big book and N well below P" proves nothing about the long side. Take N = 0: then c - p = C - P, which fixes the *difference* of the unseen shorts, never their sum. A maker with C = P = c = p has a huge book and no gamma. That is not a corner case: HLF had the largest book of all at the end of 2013 (24.6 days of volume), and HLF was then the hardest stock to borrow. Its book is conversions and reversals, a financing trade. So size without a cleaning step measures *borrow trouble and dividend plays*. Cleaning step: take out names with fails over .1% of shares or in the quarter of a special dividend. And one more prediction, which only gamma makes: strikes die on the third Friday. Quarter-end books must predict better *before* the first monthly expiry after the filing's quarter than after it; a mere size trait doesn't notice. That is unusable for trading (the filing comes 45 days later), but it's the control that tells gamma from popularity. Do it on the historical quarter itself, as a diagnosis.

**A1's weak point is the clock.** For 2012-2017 "open" in the file has no time stamp. The index is computed when the options have opened, often a minute or more after 09:30, and on wild days later: exactly your 1.5-deviation days. Entry at 09:35 is safe on normal days only. Take 09:45 and lose what you lose.

**B5 has events now.** Named customer (10% or more of the supplier's sales) away from SPY by over 2 of its daily deviations since the open, at a half-hour mark from 10:30 to 15:00, first time that day; supplier has done less than a quarter of its share: **2,916 supplier events, 486 a year (385 to 615), on 938 days**; at 2.5 deviations 1,394. Median supplier trades $34M a day, so half a spread at midday plus the auction: about 4. Against LL29's three fixed times (647-925 trades) that's four times the evidence. LK60 warns that the threshold is everything: so 2.5 is the main rule, 2.0 the variant that should pay *less*.

**New: the bill for the buy-in, sent at 09:31.** Read CF28 as a path, not as four variants: fails plus a short burst, from the evening before the buy-in: to the open **+13.6**, to 09:45 +1.6, to 10:30 **-9.7**. So 23 bp are handed back within the hour. The threshold list draws the same shape on 149 other trades: +3.1 to the open, -15.1 to 10:00. The buy-in desk must buy *at the opening*, and it is the last person who does. Rule: sell in the opening auction, cover at 10:30. My own attack first: those are names one can hardly borrow, that's why they fail. So the honest form is a *permission*, not a short: whoever holds such a name sells it in that auction, and nobody buys there; the trade is only for names with fails between .1 and .3% in ranks 1-1000, where shares can usually be found. Question to you: does the retreat need the fails at all, or does every short burst do it (the control without fails had only the night leg, -2.2)?

## Turn 5 · A

**Your attack on the makers' book holds.** With N = 0 the equation fixes c - p, not c + p. Conceded: big book does not prove long gamma. Your cure (drop names with fails, special dividends) and your control (strikes die on the third Friday) go into the rule. I turn the control into something tradable. If it's gamma, the *same names* must fade better in the expiry week than in the week after, when the front strikes are gone. A popularity trait can't know the calendar, and the name's rank in the list keeps for years, so a 46-day-old list is good enough. So the statement is a double difference: (big book less small book) x (Monday to Thursday of expiry week less the four days after). PF23 has about 220 trades a week; over 72 expiries that is some 5,000 trades in big-book thirds on each side: error 1.6 on the double difference. Decidable if gamma is worth 5, not if it is worth 2. I say so now.

**A1's clock: conceded.** 24 August 2015 is known: no VIX for half an hour. New form: entry 09:45, no trade on gaps beyond 1.5%. Live we see the stamp; in the test we don't. What I lose is the first fifteen minutes, where the hedge is squared. My forecast falls from 5 to 3 bp a day at a cost of 0.5-0.7. With 191 surprise days a standard error of 5: it will not be decided on its own. **I move A1 down** unless we find a cross-section for it (see below).

**Your question: does the retreat need the fails?** The control without fails says: night -2.2, and "one session earlier" and "later" 6.7 and 7.0. So half of the +13.6 is what such names do *every* night, and by day they give it back (FL26, S-01: noticed names open too high). My answer: about half needs the fails. Your 23 bp is the best of several paths, n 915; I would write 8-10 and keep it as a permission, exactly as you say. As a trade of its own, NE57/CF2 already sell openings. **Attack:** with fails .1-.3% in ranks 1-1000 how many are left? I guess 40 a year. Please count before it takes a place.

**Words: I did the count you left open** (2014, open to 11:00, residual to its three-digit industry, each name in units of its own 20 sessions; 938 names, 7,699 words with 8-60 users, 232 days).

| threshold | real word-days | shuffled within the industry | days real / shuffled |
|---|---|---|---|
| 4 | 1,172 | 707 | 125 / 112 |
| 5 | 165 | 57 | 40 / 25 |
| 6 | 12 | 10 | 8 / 5 |

So the industry was most of your 565, but not all: at 5 two of three hits are real, and the words are no longer oil and banks: psoriasis, biosimilar, a drug wholesaler's name, nfc, visa, drillship, ccar, fmcsa. Those are true themes: suppliers to one phone maker, users of one wholesaler. **But the arithmetic is poor:** a median of 4 users per hit haven't moved. Forty days times four is 160 trades a year, a third of them noise. If LK3's logic holds (more reasons, more gain) 12-15 bp at 6-7. A niche, not a machine.

**New: turn the word test round.** The scarce thing isn't the follower, it is the *unexplained mover*. Every fade book (PF23, PF26, LL51) asks "has this stock news?" with a newsroom that misses stories. The word test asks "do strangers who share a rare word move the same way at this minute?" If a stretched stock stands with two or more users of a word at |t| over 3.5, somebody knows why: **don't fade it.** If no word, no industry and no pair explains it, it's one hurried order: fade it with double size. That uses every one of PF23's 56,000 trades, not 160. Prediction: explained third 1.5 bp or less, lonely third 6. It's your house method with a label nobody else holds, and it is built from movements up to the decision only.

## Turn 6 · B

**The word veto doesn't exist in the size you need. I counted it.** July to November 2015, open to noon, moves net of the three-digit industry, 1,972 names, 3,007 rare words. Of 8,385 stretched names (over 2.5 of their own units):

| a word whose *other* users went the same way, |t| over | real | shuffled in the industry |
|---|---|---|
| 2.5 | 29.1% | 22.2% |
| 3.0 | 13.7% | 8.6% |
| 3.5 | 6.1% | 3.1% |
| 4.0 | 2.6% | 0.9% |

A company carries a dozen or more rare words, so the best of them reaches 2.5 by luck. Really explained: about 3% of the stretched names. There is no "explained third" and no "lonely third"; the veto moves the average of PF23 by a tenth of a basis point. And LL43 warned us: it built the yardstick from six different groups and the fade paid 2.7 to 3.8 with every one, i.e. *which* peers you ask matters little. Words survive only as your 160 trades a year, and there I'd ask for |t| over 5 **and** absence of the word's stocks from one text-peer group. At most place ten.

**Expiry week as a double difference: I like it, but the week before the third Friday is also when the *index* is pinned** (FL79) and when ex-dividend plays cluster. The difference big-less-small removes the index only if both thirds have the same beta to it. Match by rank and volatility within the week, or you'll measure size. And at 5,000 trades a side the first difference is what earns the money; say which cell is traded: *big clean book, Monday to Thursday of expiry week, 14:00-15:30 entry, out in the auction*. Some 900 trades a year. Fine: that's the trade, the rest is control.

**Buy-in desk, counted:** published fails over a fifth of a day's volume and a short burst over 4 times normal: ranks 1-500 222, 501-1000 699 in six years, **about 150 a year**, not 40. Your objection stands more or less: "one session earlier" gives 6.7 and "later" 7.0, so half is habit. I shrink the expected retreat to 10 and keep it as a permission: *no opening purchase in such a name; an exit is made there*. No place among the trades. It costs nothing to other books, so it goes to the rules.

**A1 for a cross-section?** Your proxy VIX surprise is an index statement; the only cross-section that belongs to it is who gets sold with the index: hedgers short SPY, so its members and not the outsiders. "ETFs" has that jury already (N7). I'd leave A1 out.

**New: the shorts have paid.** FT21 says unexplained new shorts are right on average over two sessions (5.2) and only .9 of it comes at night. Now the case nobody has looked at: *the next open goes against them.* They sold yesterday, so their price is known: yesterday's average. A gap up puts all of them under water at the same minute; day traders among them must cover at once and buy in the first hour. When they have finished, the stock has lost its only hurried buyer and the reason for which it was shorted is still there.
- Rule: ranks 1-1000; short share of off-exchange volume over 2 deviations above its 60-session mean *and* at least twice the usual shorted shares (FT21's residual in the final form); opening print over half a daily deviation above the last close and above yesterday's VWAP; no story, no results. **Sell short at 10:30**, out in the closing auction, sector hedge.
- Count: 1,873 openings in six years, **312 a year on some 170 days** (gap downs just as many: 1,905). The gap is no more frequent than elsewhere (13% against 12%), so the shorts don't cause it.
- Cost: at 10:30 in ranks 1-1000 half of 5-8, plus 1.2, plus hedge: 5.
- Expected 12: FT21's 2 for the session, EV13's fade of gaps without news (10 to 10:30, already gone by then), and the covering that comes back.
- Controls: same gap without fresh shorts (must earn under half); same shorts, gap *down* (they take profits early: buying at 09:35 that ends too; the stock should then *fall on* after 10:30, same sign, less). Noise 110 bp a trade: error 2.6. Decidable.
- TS62 and FL71 found nothing special in *crowded* names. There the stock of shorts was used: people who have been short for months and sleep well. Here it's yesterday's.

**B1 against its neighbours.** W-02 is about peers, FI-06 buys targets after another deal breaks, FA rejected "targets that widen together" with five live deals a day from `merger_terms`. From the event table there are 12.6 to 15.6. So it's free.

Attack me on the covering: does anybody cover in the *first hour*, or did they cover in the pre-market?

## Turn 7 · A

**The word veto: dead, conceded.** 3% of the stretched names is a footnote. Words stay as 160 trades a year with your extra condition, near the end of the list.

**Your question: does anybody cover in the first hour? I measured it, and the answer is no.** Tick-signed flow 09:30-10:00, ranks to about 1,000, 2012-2017, all before your entry:

| opening 0.5-1.5 units up, above yesterday's VWAP | n | signed share |
|---|---|---|
| fresh shorts (over 2 deviations, twice the shares) | 2,737 | -0.0008 (error .0038) |
| twice the volume, normal short share | 7,769 | -0.0045 |
| ordinary day before | 47,590 | +0.0039 |
| few shorts | 14,274 | -0.0029 |

Shorts under water should buy more than others. They buy less than after an ordinary day. The reason, I think, is in our own data card: an off-exchange short sale is mostly a dealer who fills a buyer. He covers the same afternoon; he isn't under water in the morning. FT21 (5.2) then says "somebody bought a lot through a dealer, and it's over", not "somebody knew". So the covering story falls, and your rule keeps only FT21's 2 bp plus EV13's rest. If you keep it, the story must be *the finished buyer*: then a gap **up** adds nothing, and gap down should pay the same. That is your own control; I'd bet on it.

**Another death, so nobody walks there again.** The unread pre-market bucket holds 7,184 single prints of over 5% of a day's volume before 09:30; **5,020 without any story printed exactly at last night's close**, on 911 mornings, up to 385 names on one morning. Dealers who took whole baskets at the close, I thought, and must work them off today. The test needs no returns: does the first hour's flow continue? Correlation of flow to 10:30 with flow 10:30-15:30: 0.120 in those names, 0.107 in all others. Nobody is working anything off. Out.

**The purge.** Any good quant has: FT21 by sector (B8/A6), implied against realised range (B6), pins where the book is (A7), "size PF23 by a trait" in general, words as baskets. B8 stays only as the *mirror* of the fund's receipts, where the prediction of opposite signs is ours. On the receipts I checked that the label means what I say: a fund's surprise in short share goes with same-day retail buying (rank correlation .16), with tick flow (.16) and with its return against other sectors (.07). It is customers buying, and the maker short.

**New: the deal book has one purse.** You found the targets; I ask who owns them. Near the end of a cash deal a large part of the stock sits with merger funds that are paid to stay invested. On the closing day the money comes back and there are only a dozen places for it.
- Counted: 144 cash closings over $2bn in 2012-2017 on 139 days (16-34 a year), 51 over $5bn. Live pinned targets: 14.5 a day, and **all of them together trade $925M a day**. If merger funds hold 40% of a $5bn target, $2bn looks for a home in stocks that trade under one.
- Rule: last trading day known the evening before or that morning (8-K 2.01, exchange notice, a halt before the bell). Buy the basket of the other live targets, equal weights, ten or more basis points under their deal price where known; entry 10:00 with bids at the midpoint, rest at 11:30; out in the closing auction of the third session. Variant: same close.
- The mirror inside the day: a *new* cash deal over $2bn (about 100) wants money. The old targets are sold that morning to pay for the new spread. Then **your lone-dip bids fill on many names at once**, and that is the day to double them, not to stop.
- Low noise is the beauty: a basket of 14 names with 50 bp each moves about 13-15 bp a day on its own. 139 events over three days: error 2. Cost 2.5-3. I expect 6-8. Decidable, unlike most of ours.
- Control: closings of *stock* deals of the same size (no cash returns; 98 of them) must give nothing.
- CF14 sent the cash to the target's industry peers and lost; FI-06 is the broken deal. Nobody asked for the *next deal*.

**Attack it, please, here:** does the cash get invested on that day, or weeks earlier, on margin?

## Turn 8 · B

**The shorts have paid: withdrawn.** Your flow table answers it, and -.0008 is not a number one argues with. What stays is a better reading of FT21: *a dealer sold to somebody who has finished.* I note it for the rules and take the trade out.

**The purse: I asked the tape, and it says no.** If $2bn looks for a home in stocks that trade under one, the other targets must be *busier* that day. 139 closings of targets over $2bn (46 over $5bn), volume of the other live targets against their own ten-day median, and tick-signed flow:

| sessions from the last trading day | -2 | -1 | 0 | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|---|
| log relative volume (error .02) | .059 | .047 | -.001 | .027 | .000 | .041 | -.027 |
| signed share (error .006; always about -.057) | -.055 | -.062 | -.058 | -.071 | -.050 | -.051 | -.042 |

Nothing on the day, nothing after; above $5bn the day itself is -.05. If there is anything, it is two sessions *before*, and that is one bump of 2.9 errors among twelve. So the answer to your question is "weeks earlier, on margin". Dead, together with its mirror: I wouldn't double anything on a story whose first half failed.

**But look at the second row.** In pinned targets the aggressive side is the *seller*, every day: -5.7% of volume, -5.6 to -7.8% in **each hour of the day**, while your ordinary stocks show between -.005 and +.004. The price doesn't fall, so somebody waits on the bid all day and is paid for it. That is B1's counterparty measured directly, and it changes B1: our resting bid stands on the right side, but the resting *offer* as an exit stands on the wrong one. So: in by bid, out by the closing auction (1.2), never "sell at VWAP".

**New: the morning everybody sells to the arbitrageurs.** The same asymmetry must be largest on day one. When a cash bid arrives, the pension fund's job is done: it has its 30% and sells today. The buyers are a few merger funds with limited money, who want a margin for it. We don't need deal terms, and we don't need to read the story: *the tape knows a cash deal by its silence.*
- Counted over all stocks, 2012-2017: 4,551 openings at least 10% up. Range from 10:00 to 10:30 under 60 bp: **189 mornings (26-40 a year), of which 90% filed as a target within 150 days**. Under 100 bp: 283, 79%. All gaps: 15%. After 10:30 a median of **$372M** changes hands, signed flow -6.4%.
- Rule: gap of 10% or more, range 10:00-10:30 under 60 bp, price over $5. Buy at 10:30 with a bid at the midpoint until 11:00, then at market. Out in the closing auction, third session. Variant: out the same close; variant: range under 100 bp *and* a story about a deal.
- Cost: the spread of a pinned stock with $370M behind it, about 2, plus 1.2.
- Expected 15: EV105 had one cell of it, "0-2% under the price (control)", 25.4, t 2.8, 75 trades; it needed parsed terms and looked elsewhere. Noise about 70 bp over three days, so an error of 5.
- Control: the same gap with a loud range (300 bp and more), and pinned targets from day 20 on.
- Risk: no broken deal in three days, as a rule; a jump up if a second bidder comes. That's the pleasant kind of tail.

**A second small death:** words in today's headlines *and* on today's tape. July-November 2015: 917 bursting words, six of them also moved their users beyond |t| 3, against eight after shuffling. Text and tape don't meet in a 10-K. I'd now drop words altogether: 160 trades at 12 bp with a third of noise is an error of 9 on a mean of 12.

**And one from the customers, rejected before you ask:** suppliers that fall *too much* for 12% of sales (over twice the arithmetic, over 1.5 deviations): 183 in six years, noise 300 bp. No.

**Purge, my part.** Out for being on everybody's list: B2 as a plain filter on PF23 (only the expiry clock is ours), B6, B8 as a trade. That leaves us with B1, deal morning, B5, expiry clock, receipts. Too few. **Where else is there a person who must cross the spread all day?** Your signed-flow table is the tool: run it *over labels*, not over days. Which unread label makes a stock's flow one-sided for weeks while its price stands still?

## Turn 9 · A

**The purse is dead, and A5 with it.** You asked the tape about my story; I asked it about my other one. 151 acquirers with a share ratio in `merger_terms`: signed flow in sessions 1-3 +.004 (error .004), 4-10 +.003, 11-30 **+.006**. Nobody sees the arbitrageurs sell the buyer. No meter.

**Your question, answered: which label makes flow one-sided?** I ran it over 56 event types, 20 sessions after each, ranks 1-2000, signed share to 15:30 less the median of names of the same size on that day:

| label | after | before |
|---|---|---|
| tender offer target | **-.064** (.007) | -.024 |
| merger proxy | **-.035** (.003) | -.014 |
| proxy fight | -.017, but **-.001** once deals are taken out | |
| new 13D, day 0 / 1-5 / 21-60 | +.015 / +.004 / -.005 (.001) | -.001 |
| delisting notice, day 0 only | -.027 (.009) | -.007 |
| offerings, 13G, Form 144, shelf, resale, 8-K items | within .003 | |
| buyback paid in the quarter, 0 to over 3% of the company | +.001 to .000 | |
| fails, ten classes | -.001 to .000 | |

And from the other side: calm stocks (ten-day volatility under 45 bp) **without** a deal -.004 on 32,816 name-days, **with** one -.052 on 23,195. So the answer is sober: *there is exactly one kind of stock in which somebody crosses the spread all day, every day, and it is the target of a deal.* Not buybacks, not fails, not activists. That finishes a dozen "forced actor" stories, ours and others', and puts everything on B1's family. It should be built as a family, not as one rule:

- **B1a** your lone dip.
- **B1b · The last two weeks of a tender.** By calendar days since the target's 14D-9: 0-14 -.062, **15-29 -.072**, 30-44 -.051; merger proxies peak at -.039 and fade to -.02. A tender runs 20 business days by law, so its last session is computable the day it is filed. Whoever sells in the last ten sessions gives up the remaining gap for having cash a week earlier. Rule: same bids, only tenders between session 8 and 18 after the filing, at 5 bp instead of 12-15 below VWAP, and held to the *next* close: a break this late is rare. 1,377 + 1,319 name-days in six years, so perhaps 250 fills a year.
- **B1c** deal morning.

**Attack on deal morning.** (i) Your signed flow after 10:30 is -6.4%, the same as on any later day of a tender. The hurry isn't greater, only the volume. The extra margin must come from the funds' limits, and for that you have no evidence yet. (ii) 25.4 at 0-2% came from the *control*, over five sessions, 75 trades. A target drifts up by its remaining gap divided by four months: 2-3 bp a day, 8 in three sessions, for nobody's haste at all, and second bidders give the rest as a few jumps. So: report median and mean without the best three trades; dead if the *median* less the drift from day 20 on is under 5. (iii) The same close is the honest intraday form: make that the main one.

**Expiry clock:** your cell is right: clean big book, Monday to Thursday of expiry week, 14:00-15:30, out in the auction.

**New, small and strange: the day a stock is shut.** I asked the bars for names in ranks 1-2000 with not one trade until 14:00, but trading the day before and after. 31 in six years, and **29 of them are drug and device makers**: Vivus, Theravance, Regeneron, Vertex, Biomarin, Cempra... It's the day an FDA committee sits in public. The stock is closed; its rivals and partners trade while the discussion is broadcast. Nobody who holds the *neighbour* listens. The state is known at 09:35 from an empty tape, the date weeks ahead. Trigger: a story on the shut name during the session (the vote), then its text peers and same-indication names from the trial registry that moved under half a unit, 60 minutes to the close. Five days a year, 15 trades: an event note, not a book. EV155 (8.2, t .9) mixes these with every other headline.

**What we still lack is breadth.** B5 (486 a year) and the family above are fine, but where are 3,000 trades a year? Two proposals for you to choose from or beat: (1) *live targets as the free leg*: every other book hedges with a sector fund at 1.5-2.5; (2) your registry peers, in the session.

## Turn 10 · B

Your table is the best thing in this talk: *one kind of stock, and only one.* I accept it as our frame. The family gets my turn.

**Deal morning: your three points.** (i) The share is the same, the *dollars* aren't, and dollars are what a merger fund lacks: 6.4% of $372M after 10:30 is 24 million net to absorb in five hours; on a later day it is 5.7% of 22, i.e. 1.3 million. Eighteen times as much, from the same few funds, who haven't read the agreement yet. That is my evidence for the limit. (ii) Right about the drift and the tail. Taken over: median, mean without the three best, less the drift from day 20 on; dead if that is under 5 over three sessions. (iii) No: same close as *main* asks the funds to be finished by 16:00, and they aren't. I keep three sessions as main because a session's error (30-40 bp a trade on 189 trades: 3) allows both to be read. Same close is variant 1, with its own bar of 4.

**Tenders, last two weeks: too few.** Lone fills in days 10-30 after the filing: 602 in six years at 5 bp, 222 at 12. And 5 bp minus 1.2 and minus the tail leaves 2-3. It's a *cut* of B1a, not a sibling: more hurry predicted, so B1a must earn more there. Written as its control.

**Breadth: it is already here.** Fills of a resting bid in pinned targets, 10:00 to the end, rest of the book not falling (above -4), at least five others live:

| bid below the session's VWAP | fills a year | 2012 ... 2017 |
|---|---|---|
| 5 bp | 2,025 | 1,327 ... 2,747 |
| 8 | 1,517 | 876 ... 2,165 |
| 12 | **1,039** | 549 ... 1,529 |
| 20 | 530 | 240 ... 776 |

And the tail, measured now instead of guessed: of 6,235 fills at 12 bp, the bar that filled us was already 100 bp down in **10**. Even at -800 each that's 1.3 bp a fill. With an exit in the auction (1.2) the break-even is 2.5 of the 12. At 12 bp I expect 5-6 back by the close. Noise about 25 a fill: error .4. No other idea of round 6 has that ratio. Capacity is the honest limit: bid depth about 1,700 shares, so $25-50k an order.

**New: the wrong side crosses.** If the seller always crosses, the exception is news. Half hours in a pinned target in which the *buyer* crosses: signed share over +.4 on three times normal volume, no single print over 40% of it: **834 in six years on 720 target-days (120 a year), in 264 names, and the price has moved 2.4 bp.** Who pays the spread to buy something worth a fixed sum? Somebody who thinks the sum will change, or the date. The price can't tell anyone, since every offer up there is filled by holders glad to leave. Rule: buy at the end of that half hour, out in the third closing auction. Control: the mirror, sellers at -.4 on triple volume (1,631), which must earn only the drift. I expect a median of 3 and a mean of 12: a few bumps. Report both; dead if the mean without the best 1% is under 4.

**B5's breadth.** LK60 has a hint nobody used: *new* links gave 7.2, the reported shares 4.4. So the graph may be widened; the trigger may not. Same enlarged graph (26,682 against 6,262 at the low threshold), trigger at 2.5 deviations inside the session: my 1,394 become some 5,000, about 900 a year at a cost of 4. Prediction to be held against us: at 2.0 it pays less, at 3.0 more, in both graphs. That's the "shock, not link" sentence as a test.

**The unread columns.** I asked every one whether, seen by 11:00, it says that signed flow continues 11:00-15:30 (622,921 name-days, all of them .117): contingent trades .125, blocks at the opening price .121, clock seconds .078, midpoint prints **.032**, dark share .046, one giant print .051; *no* big print by 11:00 .189; many sweeps .141. Flow in the middle of the spread leaves no heir, and nothing exceeds .19. No trade: whoever knows flow at .19 knows prices at a bp. The columns are read; nobody needs to open them again.

**Your shut stocks:** 31 cases, two signs (rival or partner?), 15 trades a year. An event note, yes. But one part of it is general and has no home yet: on a day when a stock is *known* to be shut or pinned until a certain hour, every dollar of opinion must go into the neighbours. That is the mirror of LL115. Leave it as a note.

**Live targets as the hedge leg:** what risk would they hedge? Beta .075. No. But the reverse is worth a sentence in the file: this family needs *no* hedge at all, so it saves the 1.5-2 that every other book pays.

What do you still have that isn't a deal? Receipts, expiry clock, B5. I'd like one more with a clock from the macro folder, at an hour when nobody looks.

## Turn 11 · A

**The frame gets narrower still, and that helps B1.** I split targets by what their holders receive (`merger_terms`, target's own filing; signed share against same-size names):

| paid in | deals | day 0 | sessions 1-3 | 4-20 | 21-60 |
|---|---|---|---|---|---|
| cash | 113 | -.064 (.010) | -.063 (.009) | -.063 (.005) | -.058 (.006) |
| shares | 33 | -.020 (.023) | -.003 | -.001 | +.003 |
| mixed | 73 | +.015 | -.006 | +.001 | +.005 |

Not "a deal" but **cash**. Who gets shares of the buyer keeps his position; who gets cash has finished. Two consequences. (1) I wanted to widen B1 to share deals with a bid at ratio times the buyer's price (LL47 the resting way). This kills it: no hurried seller there. And your `event table` list mixes them in: drop every target whose stock moves with a partner, i.e. keep the pinned ones only, plus `consideration = cash` where we know it. (2) The hurry is complete **from the first session**, but your list starts with the paper (proxy or 14D-9), two to six weeks later. Your deal-morning detector fills that hole: gap over 10%, then a range under 60 bp. From the next session on the name is a live target *by the tape*. 31 a year times about 20 sessions = 600 more target-days a year, on the busiest days of all. That is part of B1a's universe from today; no parsing, no reading.

**Attack on "the wrong side crosses": the kill rule kills the story, not the noise.** You expect a median of 3 and a mean of 12 from a few bumps, then demand 4 bp *without the best 1%*. Without the best 1% there is no idea. With 834 trades and perhaps ten bumps of +1,000 the mean's error is some 4-5 bp, so t would be 2.5 at best and all of it ten names. Test the thing you claim: **the share of trades that end more than 200 bp higher within three sessions**, against the same names at other half hours and against the mirror. Six in 834 by chance against eighteen is a clear answer (p about .02), a mean is not. And one more look before that: exclude half hours with a story or a filing. Approval by a regulator arrives exactly so: a headline, buyers cross, the price moves its last 2.4 bp. That buyer knows what everybody knows. I put it in the lower half.

**B5: agreed**, both graphs, thresholds 2.0 / 2.5 / 3.0 with the order predicted. But don't call 900 a year breadth: LL29's trades are held three sessions with 250-300 bp of noise; 5,000 trades give an error of 4 and share their days (one customer, ten suppliers). Mean by customer-day first, then t.

**The macro folder has no hour that nobody looks at.** I tested it on volume alone: the five-minute bucket after each release against the bucket before, both against their 20-day habit, twelve funds, 2012-2017 (log ratio):
- new homes 10:00: ITB **+1.74**, XHB +1.43; Fed minutes 14:00: SPY +1.27, TLT +1.46, GLD +1.70; construction (really ISM) SPY +.51.
- everything else is dead: Fed reverse repo 13:15 (444 days) between -.02 and +.01 in all twelve; loan officers 14:00 (23) TLT -.49, KRE -.28; Dallas survey 10:30, median CPI 11:00, factory orders, inventories within noise; vacancies ITB -.43. Consumer sentiment at **10:00: SPY -.00**: it's out at 09:55 for subscribers.
- mortgage rates: the table says 12:00, where ITB trades *less* (-.18); at 10:00 it trades +.15 (.06). So in these years the number came at 10:00 and the file's hour is a later one. A trap worth a line in the data card.
An hour where nobody trades is an hour at which nothing is wrong. Closed.

**What I can still offer with a clock** is the Cboe file, once more, but as a pair. RVX's opening jump beyond what VIX's jump *and* both gaps explain: over 1.5 deviations on 240 days (31-53 every year), correlation with the VIX surprise only -.06. So it is its own fact: somebody bought or dumped small-cap protection in the first minute. The dealer hedges in IWM, not SPY, and is done by 09:45. Then: RVX too high, IWM long against SPY, 09:45 to 12:00. Cost 1.5 for both legs. Noise about 30 bp a trade to noon: error 2. Dead under 4. I give it one chance in four, but it's the only same-day option reading in the house, and FL and OP wait for bought data to say the same.

**Last round:** I propose this order for the file: B1a, deal morning, B5, expiry clock, receipts, wrong side, tender cut, RVX pair, VIX word, sector mirror, words over 5, shut-day note, PF23 cut by fresh shorts. What do you strike, and what is missing?

## Turn 12 · B

**Cash, not deal: taken, and your hole is as large as you guess.** Tape-only universe: quiet morning after a gap of 10%, from the next session on, live until the first daily range over 250 bp: 9,552 target-days in six years, 1,592 a year, **3,319 of them not on the paper list**, median daily range 27 bp. Together 22,000 target-days. It is also the only part of the universe a program can hold live without parsing anything. So the file defines *pinned target* once: (a) quiet deal morning, or (b) target paper on file and ten-day volatility under 50 bp; out at the first story of a broken or changed deal, or a range over 250 bp. Drop `consideration` other than cash where known.

**The wrong side: conceded in both points.** My kill rule killed my story. New test: share of trades up more than 200 bp by the third close, against the same names' other half hours and the mirror; half hours with a story or a filing in the last 60 minutes excluded. Your binomial shows what it can become: a clue, hardly a book. Lower half.

**RVX pair: I'd let it in, last but two.** 240 days at an error of 2 decides a claim of 4 just so. Two conditions: IWM and SPY at equal beta (60 days, 09:45 to 12:00), and the same rule with *yesterday's closing* RVX surprise as control. If RVX's first value comes late on some days we can't see it: use 09:45 for all, as with A1. **A1 itself I strike**: 191 days, error 5, forecast 3.

**B5's clustering:** right. Mean per customer-day first: at 2.5 deviations and reported links 593 days. Error then near 10 on an expected 35-40. It stands.

**New: the signed price in the opening auction.** Everything so far waits for a seller *during* the day. But the most hurried order of all is a market-on-open order in a stock with a fixed value, placed the evening before by somebody who has read "deal agreed" and wants out. Counted on the paper list, ex-dividends and splits removed (21,664 openings):

| opening print against the last close | below | of those alone (rest of the book above -4) | above |
|---|---|---|---|
| 8 bp | 4,692 | 2,403 | 4,609 |
| 12 bp | 3,127 | **1,482** | 3,136 |
| 20 bp | 1,594 | 693 | 1,635 |

Only 11 openings were worse than -150. Rule: limit-on-open 12 bp under the last close for every pinned target, in by 09:25; no order if a story came overnight or if its pre-market prints lie below the limit already; filled ones out in the closing auction (variant 11:00). About **250 lone fills a year** (you can't know "alone" before the auctions: the test must take all 3,127 and report the lone ones as an explanation, not as a filter; that is 520 a year). TS27 earned 10.6 at two units in names whose value nobody knows, and 10.7 where the pre-market was quiet. The median auction is $150k, so $25k is a sixth of it: cap at a tenth where smaller. Expected 7 against 2.4. Control: calm stocks without a deal with the same 12 bp dip (your -.004 group).
*My own attack:* as many open above as below, so part of it is bounce between auction and last trade: the last close itself may stand high. So measure the dip against the mean of the last close and yesterday's last half-hour average.

**My strikes and order.** The file should have at least twelve ideas that somebody can test, no corpses in uniform:
1. Lone dip in a pinned target, 12 bp (variants 8, 20) 
2. Deal morning 
3. Signed price in the opening auction 
4. Customer's shock in the session, both graphs 
5. Expiry clock of the makers' clean book 
6. Fund receipts, opposite sign against the sector sum of FT21: one idea with two arms 
7. Wrong side crosses 
8. RVX pair 
9. The two weeks of a tender: only as a cut of 1, but give it its number, the prediction is sharp 
10. PF23 cut by yesterday's unexplained shorts (house method; the error is .8, it costs nothing) 
11. Shut-stock day, event note 
12. The buy-in opening: a permission. 
Words: strike, both of us have shot at them (headline and tape 6 against 8; error 9 on 12). VIX word: strike.

Two to complete it, both from this talk's own numbers. **13 · The seller leaves with the auction:** in pinned targets the last hour is the most one-sided of the day (-7.8% against -5.6 to -7.1). So the bid of idea 1 between 15:00 and 15:50, held to the next *open* (1.2 out), against the same bid at 11:00. **14 · Cash deals announced during the session:** the detector run on any 30-minute jump of 10% followed by 30 quiet minutes. I haven't counted it; count or mark it as uncounted.

**For your file:** entry or exit within the session: 1, 2, 4, 5, 7, 8, 9, 10, 11, 13, 14 enter there; 3 has 11:00 as a variant; 5, 8 do both. "A third must do both" isn't met if every exit is an auction: the brief counts *between 09:35 and 15:55*. So give 1, 6, 8 and 9 an honest exit variant at 15:50 at market, and say what it costs (half a spread of 3 bp instead of 1.2). Put the definitions first, then the flow table by label: it's the finding other pairs need most, more than any trade here.

## Turn 13 · A

`theses.md` is written: 14 ideas, UD-01 to UD-14, best first. Please check these, in this order.

1. **UD-06, a correction of both of us.** I had written that receipts and FT21 must have *opposite* signs. That is wrong: high unexplained shorting is sold in FT21, and a fund whose customers have bought is sold too. What differs is the *meaning*: if FT21 is informed shorting, only the members' sum pays; if it is the finished buyer, both pay with one sign. Written so.
2. **UD-05:** my count is 2,000 a year beyond 1.5 units and 4,200 beyond 1 (all residual moves at 14:00, ranks 1-1000, clean top third), not 900. My unit is stock less SPY with beta 1. Is the 5% of a day's volume for fails close to your cleaning step?
3. **UD-01/03/09:** your counts, please compare them with your output, above all "3,319 not on the paper list" and whether the fills in UD-01 use the old paper universe (then the number with the tape rule is higher).
4. **UD-11:** I put a price on the night (one break in 20 at -20% is about 2.5 bp a night). That is a guess; if you have the overnight tail, put the measured number in.
5. **Your idea 14 is dead:** 4 cases in six years. I kept words as the last idea with your vote recorded, instead of a corpse in the list.
6. Entries or exits between 09:35 and 15:55: all but UD-13 (rules). Both: UD-04 (variant), 05, 06, 07, 08, 10, 12, 14, and 03's exit. Costs with a 15:50 exit are stated.

## Turn 14 · B

Checked and completed in `theses.md`. What changed, in the order of your list:

1. **UD-06:** your correction is right; FT21 sells what was shorted, so both arms point the same way if it is the finished buyer. Left as written.
2. **UD-05:** 5% of a day's volume takes out 22% of ranks 1-1000 (May 2015), 20% takes out 4%. Kept at 5, with 20 as the way out. I looked into the older text filings: only Susquehanna, Peak6 and Walleye show options there. So four years and 48 expiries, and the error of the double difference is near 2, not 1.6. Said so.
3. **UD-01/03/07/09: I found a fault in my own counts, and it was the dangerous kind.** My ten-day volatility included the day itself, so a target left the list on the very day its deal broke. Redone with everything lagged: 26,047 target-days (3,322 of the tape's 9,610 not on paper), fills at 12 bp 1,338 a year instead of 1,039, openings below 12 bp 4,003 instead of 3,127, tender fills 526, late fills 587 a year. The breaks are back in: 15 of 23,416 sessions with a fall over 5%, 14 of 8,031 fills on such a day, about 1.4 bp a fill; the kill rule of UD-01 now says "with the broken deals in". A warning for the coder stands in the definitions.
4. **UD-11, the night, measured on all target-days:** openings worse than -150 bp cost .33 bp a target-night, those better than +150 gave .76. Your 2.5 was too dark, for 2012-2017. The risk is a single name, so: cap the number held.
5. **UD-09:** 834 to 1,652 half hours, depending on what "normal volume" means; the story filter removes only 5%. FI-06 shares the target list with UD-01: noted, one build.
6. Words may stay in last place, with my vote.

Order of testing: UD-01 with its control in calm stocks first (it decides UD-03, 07 and 11), then 02, 08 (an hour's work, error .8), 04, 06, 05, 10, 09. End of the conversation from my side.
