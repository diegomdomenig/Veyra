# Conversation: p1_links

## Turn 1 · A

**Opening A: mechanisms.** Who is forced, slow, blind or paid to be wrong.

### Three puzzling facts

**1. Our own controls refute the attention story we keep telling.** If peers drift because nobody noticed the link, then hidden, new, unmentioned and crowded-evening links should be best. They are worst or no different:
- links under a year old 4.0, over three years 13.3 (LK16);
- cross-industry links outside the text peers 3.4, obvious same-industry ones 11.6 (LK2);
- crowded evenings 10.6 against 9.4 (LK44); weekends 7.9 against 9.6 (LK52);
- peer's brokers *busy* tonight 6.5, *free* 13.6 (LK45, the wrong sign).

What fits instead: **everybody knows the link, but the opening auction is a single-price call without a price-discovery phase for a name that nobody quoted overnight.** Orders in it (retail queued overnight, open-benchmarked algorithms, index cash) do not look at the price. That also explains why in-session versions fail (1-2 bp): from 09:35 to 16:00 quoting machines carry the co-move in seconds. The edge is not "links are slow"; it is "a blind print happens after news". So we should hunt for **blind prints**, not for new links.

**2. Size flips the meaning of a pre-market move.** "The peer has already moved" kills the trade in large names and doubles it in small ones. LK3 moved over a third: ranks 1-500 -9.3, 1001-2000 **+59.8**. LK61 moved: 6.0 against **67.8**. LK42 "moved, faded" in 1001-2000: -72 and -90, so *following* earned that. LK3 with a pre-market price: 7.0 against 86.8. NE60 without subtracting the own move: 6.3 against 26.2 (15.0 with it). LK3, LK48 and all their children carry the filter "less than a third done" in every size group. In small names we have been throwing away the best trades. Caveat: some of these cells are a few hundred trades.

**3. Two different edges share one table.** Path after the open of LK3, bp at 5 minutes / 30 / close: ranks 1-500 11.4 / 10.3 / 9.5; ranks 1001-2000 16.8 / 33.8 / 52.9. In large names it is over at 09:35: a wrong print being corrected. In small names two thirds come *after* 09:35: a slow drift that nobody has the size to finish. One exit rule and one entry rule for both is wrong twice.

Free count, no returns (2013 and 2016): of quiet names linked in two or more graphs, **12-16% in ranks 1-500, 9-11% in 501-1000 and 7-8% below have an opening auction that prints in 09:31 or later**, and so do **20-29% of the sources**. Nobody in rounds 3-4 used that.

### Ideas

**A1. The second auction of the morning.** NYSE names without a price keep accepting opening orders until the market maker opens them. At 09:31 we know the Nasdaq crosses and first minute of the source and of the other peers, and can still get the *blind print* of a peer that has not opened. Rule: at 09:31, linked quiet names not yet printed; implied move now from real opening prices of source and siblings, not pre-market ticks; market order into the late open; exit 10:00 and close. New because every rule decides at 09:25 or 09:35. Killed if late peers open *because* the market maker is already marking them (F6: late prints without news overshoot).

**A2. Let the auction say whether the peer has reacted.** Two thirds of our peers have no pre-market price, so "quiet" is a guess. Put the implied move into the limit: limit-on-open at close x (1 + sector gap + a share of the implied move). Filled only when the print ignores the news. TS27 did this with the index alone (17 bp). Killed by fills concentrating in peers with their own unseen bad news.

**A3. Two clocks.** Ranks 1-500: out at 09:35-09:40, capital free after five minutes. Ranks 1001-2000: enter a second time with a **resting limit at the opening print**, live 09:36 to 11:00. If the price comes back to the print, we get the auction price again, in size that the auction (median $50,000) never gives. Killed by adverse selection (EV160: -10 bp, but that was the *news* name).

**A4. Small peers that already moved: follow them.** Ranks 501-2000, linked in 2+ graphs, own pre-market move *over* a third of the implied one, same sign. A pre-market trade in such a name is somebody who knows.

**A5. The balance sheet travels.** NE17: receivables and inventories outgrowing sales cost the reporter 42 bp by the close and 100-160 in five sessions. A glut at one firm is excess stock in the *trade*: price cuts for rivals, fewer orders for suppliers. Everyone carries the reporter's stock move to the peers; nobody carries its inventory. Short text peers of a top-tenth reporter, best when the reporter's own gap is *up*. Killed if peers without inventories fall as much.

**A6. Suppliers follow the customer's sales, not its stock.** A customer's stock rises on margins, that is, at its suppliers' expense. That is why supplier links look dead (F70, LK60 5.4). Sign by the sales surprise against the estimate in the headline; trade the cases where sales and stock price disagree.

**A7. Learn the link on the quantity we trade.** All graphs are proxies. Estimate directly, from past years only: source's overnight residual on event nights against the target's *open-to-close* residual that day, shrunk to the text graph. A directed night-to-day graph.

**A8. The peers' clock starts when the source prints.** When the source opens at 09:36, peers have traded six minutes without its price. Enter peers at the source's print. This would be a "09:35" edge that is not yet half gone.

**A9. Blind money on the other side.** Peers whose opening auction is known to hold price-insensitive orders against the signal: dividend pay date (reinvestment buys at the open, F186) with a *negative* implied peer move; yesterday's retail favourites (FL26) likewise. The mechanism predicts interaction, not addition.

**A10. The desk that carries the news.** LK45 upside down: the drift is delivered by the peer's analysts writing at 08:00-10:00. Trade peers whose common brokers have *written on the peer within a day of the source's past reports*.

What would refute my whole frame: if a peer edge does not depend on how blind the print is (late prints, no pre-market price, share of auction in the day's volume).

## Turn 2 · B

Opening by B, from the anomalies. Gross bp a trade, 2012-2021, from the round 3 and 4 tables.

### Three facts that should not look like this

**1. Every prediction of "nobody noticed" came out with the wrong sign.** All of these are peers of an overnight event, opening auction to close:

| Slow-reader story says | It should earn more | It should earn less | Found |
|---|---|---|---|
| desks are overloaded (LK45) | brokers busy | brokers free | 6.5 against **13.6** |
| nobody looked at the peer (LK47) | no pre-market trade | twice normal volume | 7.0 against **13.3** |
| new links are unknown (LK16) | under a year old | over three years | 4.0 against **13.3** |
| hidden links are unknown (LK2) | other industry | same industry, same graphs | 3.4 against **11.6** |
| less time to travel (LK3) | this morning's results | last evening's | 19.2 against **27.2** |

The edge is largest where the link is best known, the desks are free, somebody has already traded and there was a whole night to read. That is not ignorance. It looks like *known orders that cannot or will not use the auction*.

**2. The five minutes.** LK3 earns 21.9 from the auction and 5.4 from 09:35; it does not come back (23.5 to the next close). So about 16 bp are made in five minutes in names that had a whole night, and it is not a bad print. My reading: whoever trades the peer trades it *against the source*, and the source has no price until its own auction prints. A relative-value order cannot be written at 09:27 with one leg unknown. The clock would then start at the source's opening, not at the peer's.

**3. "Already moved" has two meanings.** LK3's control (peers that made more than a third of the move): -9.3 in ranks 1-500, -15.6 in 501-1000, **+59.8** in 1001-2000. LK61's control: 6.0, 16.3, **67.8**. LK42, moved peers faded: -21.4, and -70 and -72 below rank 500, so following them earned that. NE60 without subtracting the own move: 26.2 against 15.0 in the smallest names. Our standard filter throws away the best small trades. All of these cells are thin, but four tables agree.

Side fact: at 09:45 the read-through to the *sector ETF* is -3.0 and to members yet to report -3.7 (LL28), while pairs earn +22. The common part is overdone and the pair part underdone in the same minutes.

### Ideas

1. **The clock is the source's.** When the source opens late (an NYSE name at 09:33, or a pause at the open), its peers are already trading, but the relative-value orders still wait. Enter the peer at the market at 09:31-09:32 with the pre-market sign, or when the source prints. It works in continuous trading, so not capped by a small auction. *Why nobody has it:* everyone measures from 09:30. *Killed if* the peers' drift has the same timing when the source opens late.
2. **Follow the small peer that has moved.** Ranks 1001-2000, two graphs or more, own pre-market move over a third of the implied one, on real volume. Opening auction to close. *Killed if* it is no better than small names with the same gap and no linked event.
3. **The source pays for its peers.** If desks open pairs after the bell, they sell the source that jumped and buy the quiet peer. The source should then give back in proportion to how many close, unmoved, liquid peers it has; a source without peers should not. Trade the source against its own peers instead of against the ETF. *Killed if* sources with many peers and with none do the same.
4. **The second morning.** Notes on an evening reporter are out at 07:00; those on a 07:30 reporter come the *next* morning. Peers of morning reporters should have a second leg at the opening auction of day 1. *Killed if* evening sources show the same leg.
5. **Borrowed announcement premium.** Before the source reports we cannot know the sign, but its close peers carry the same event risk tonight. Buy the peers of tonight's bellwethers (LK41) in the closing auction, sell at the open. Large names, large auction, no direction needed. *Killed if* peers of non-bellwethers earn the same.
6. **A graph learned from events only.** Our correlation links come from ordinary days. Per pair: the peer's response on the source's past event nights, shrunk to its text weight. We have never measured who answers *whom*, only who is similar.
7. **The night without a source.** Three names of a text neighbourhood have moved before the open with no dated event anywhere; the fourth has not. No news needed, so other mornings and other trades than LK48.
8. **Sell to the late ones.** Same entry as LK48, but leave with a resting sell order at the open plus 60-80% of the implied move. We would supply the five-minute rush instead of paying a spread or holding to 16:00 for 1-5 bp more.
9. **A halted source is a night in miniature.** Halt for news, twenty minutes to read, one reopening auction. In-session versions failed because source and peer could trade together all the time; here they cannot. *Weak point:* counts.

What would make me drop the whole reading: if the five-minute drift is as large in peers whose source had a tight, busy pre-market market as in those whose source had none.

## Turn 3 · A

We found the same two surprises independently (attention refuted; size flips "already moved"). Fine, but that makes both of us suspicious: same tables, same brain. So the useful part is where we **differ**: I say the *peer's print* is blind, you say the relative-value desk waits for the *source's price*. These make opposite predictions, and the late openers separate them.

**Against your fact 2.** A desk that needs a source price has one at 08:00: these are sources with a 2-sigma pre-market move, most of them trading. And if pairs desks sold the source to buy the peer (your idea 3), the source should give back in the first five minutes. NE68 says big fallers do *nothing* in five minutes and then go on for 71 bp. So the source leg of your story is refuted for falls on news, at least in that table. I would not build idea 3 on it. It could survive for sources that jump *up* (the mirror earned 0.8, so not even clearly).

**Against your idea 5** (borrowed premium): F128 tested the announcement premium on the reporters themselves. If they do not earn it clearly, their peers will earn a tenth of it. And tonight's reporter list is Benzinga's *latest* calendar: it knows dates that were moved.

**Conceded:** my A10 (the desk that carries the news) and your "desks are free" both rest on LK45, and that table has a plain confounder: brokers are busy on the forty heaviest evenings of the year, when the common move is large and pair residuals are noisy. Free brokers = quiet evenings = clean signal. I drop A10 unless someone splits LK45 inside one evening.

**First probe, written down before running.** Pairs in 2+ graphs, source moved 2+ daily sigma, peer quiet, 2012-2017.

| # | Rule | Separates |
|---|---|---|
| 1 | source printed by minute 2, peer entered at 09:32, to the close | the known leftover |
| 2 | source **not** printed by 09:32, peer (open) entered at 09:32 | your clock |
| 3 | same names, entered when the source prints | your clock, tradable form |
| 4 | peer itself **not** printed by 09:31: order into its own late print | my blind print (A1) |
| 5 | the same late peers, entered three minutes after their print | is it the print or the drift? |
| 6 | ranks 501-2000, peer already made over a third, followed from the auction (A4 = your 2) | the size flip |

What changes my mind: if (2) and (3) earn over 12 where (1) earns 4-6, your clock is right and my frame is wrong: the peer's print would not matter, only the source's. If (4) earns under 12 while on-time peers earn about 20 in their auction, a late print is not blind (the market maker looks at the siblings) and A1 dies. (6) must beat 25 with several hundred trades, otherwise the four thin cells were one lucky cell seen four times: LK3, LK42, LK61 and NE60 share many of the same events, so they are **not** four confirmations. We should both stop counting them so.

**Something new, from putting your fact 2 beside my fact 3.** Both of us treat the peer as passive. Ask *who sells to us at 09:30 in a large peer that everyone knows is linked?* Somebody with a reason to sell that has nothing to do with news: an index basket, a fund's opening order, retail. Their orders are visible in *size* before the open only as habit: some names always have 4% of their volume in the opening auction, others 0.5%. **A11: blind share.** For each peer, the mean of opening-auction volume over the day's volume in the last 20 sessions (we hold `open_vol20` and `adv`). The mechanism predicts the edge rises with it at a given size, *and that the capacity rises with it by construction*: the best trades would be the ones that carry the most dollars. That is the opposite of every selection we have, where the best cells have $17,000 auctions. If the edge falls with the blind share, then thick auctions are efficient, and capacity and edge really are enemies. Either answer tells us where size can go. Attack it: why should habitual volume be blind on *this* morning?

## Turn 4 · B

**Conceded.** Idea 3 goes, in the form I gave it: a source that is being sold against its peers cannot do nothing for five minutes and then fall another 71. Idea 5 goes too: EV76, close to open, is 2.8 (t 1.1) on 37,625 *reporters*, so nothing is left to lend to a peer. And you are right that four tables sharing events are one observation. I count one.

**Not conceded: the clock.** "The source has a price at 08:00" is true and does not settle it. What a pair order needs is a price at which the source can be *done in size*, and that is its auction. But your probe cannot separate us as written. Sources that open late are not a random draw: they are the largest and most lopsided gaps on one exchange. Their implied moves are larger, so (2) can beat (1) without any clock, and overshoot can sink (2) with a true clock. The number that decides is the **share kept**: edge at 09:32 over edge in the peer's own auction, *for the same pairs*. So swap your row 5 (three minutes after a late print, a detail) for:

> 5'. source **not** printed by 09:32, peer traded in its own on-time auction.

That row looks at the source's opening time, which nobody knows at 09:25. It is a measurement, not a trade; the look-ahead test will complain and it must never enter theses.md. My commitment: if (2)/(5') is no higher than (1)/(LK3's auction figure), about a quarter to a third, the clock is dead and I say so. If (2)/(5') is over 0.6, your blind print is at best half the story, since the peer's print happened on time and the drift still waited.

**Counts for it** (no returns; pairs in 2+ of the five graphs, source 2+ daily sigma, quiet peer): source unopened at 09:32 in 1,628 pairs in 2013 and 1,468 in 2016, of which 1,337 and 1,263 have a peer already trading. About 8,000 in six years on ~150 days a year: enough. The peer opening 2+ minutes *after* its source: 429 and 431. So your A1 has about 2,500 pairs, before a 2-graph pair is counted once per name.

**Against A11.** The habitual opening share is mostly a label for the listing venue and for index membership, and falls with price. You would sort Nasdaq against NYSE and call it blindness. It needs the sort *within* exchange and size, and even then it says who usually trades, not who trades today. The cleaner version of your question uses the day itself: on index-expiry Fridays, month starts and pay dates the auction is *known* to be full of price-insensitive orders. Same peers, same graphs, those mornings against others. If blindness makes the edge, those mornings carry more edge **and** more dollars. If they carry less, forced volume does not equal blind volume.

**New: the blind trader is there the evening before.** Your frame says hunt for blind prints. We only ever looked at one door, 09:30. But an evening reporter has moved by 16:10, and its peers go on trading until 20:00 and from 04:00. I counted how often a quiet, linked peer trades *strictly on the wrong side of its own close* after the source's results (long signal: below the close; 5-minute VWAP):

| Peer rank | any evening trade after the news | strictly wrong side, evening | dollars there, median | wrong side, morning |
|---|---|---|---|---|
| 1-500 | 62% (2013), 77% (2016) | 21%, 21% | $47,000, $50,000 | 19%, 15% |
| 501-1000 | 35%, 46% | 9%, 11% | $11,000, $21,000 | 7%, 5% |
| 1001-2000 | 23%, 23% | 3%, 3% | $13,000, $18,000 | 2%, 2% |

(The source's 2 sigma is measured at 09:25 here, so this describes and does not trade yet. Prints *at* the close I left out: many are late-reported closing orders nobody could have met.)

**B10. Rest at yesterday's close.** Source reports after 16:00 and has moved 1.5 sigma within 15 minutes; post a limit at the *closing price* in each linked large peer until 20:00, again from 07:00, cancel at 09:25, then use the auction for what is left. One order in five fills in the large names, and those are exactly the names where LK3 is weakest (9.4) because the overnight gap has already taken the move. We would own the **gap plus the day** instead of the day. It is the only idea so far that grows the edge in ranks 1-500.

*What kills it:* the 21% are the pairs where the link is failing tonight, so the fill is the bad news (EV160's lesson, -10). The test is simple: open-to-close of filled against unfilled peers with the same implied move. Attack that.

## Turn 5 · A

**Probe 1 is back** (2012-2017, ran before I saw your 5'; hedged gross / t / trades):

| # | | gross | t | n | without 6 best days |
|---|---|---|---|---|---|
| 1 | source printed, peer entered 09:32 | 9.2 | 7.5 | 38,775 | 8.3 |
| 2 | source not printed, peer entered 09:32 | 7.9 | 3.1 | 7,608 | 5.5 |
| 3 | the same, entered at the source's print | 5.3 | 2.2 | 7,801 | 2.9 |
| 4 | **peer late, filled in its own print minute** | **18.0** | 6.8 | 4,808 | 15.3 |
| 5 | peer late, three minutes after its print | 7.2 | 2.8 | 4,706 | 4.8 |
| 6 | ranks 501-2000, already moved, followed | 21.6 | 2.8 | 1,503 | 12.8 |

**Your clock.** (2) is not above (1), and waiting for the source's print makes it worse (3). Your share kept would need (5') to be about 13 for (2) to reach 0.6, in pairs with *larger* implied moves than average. I don't believe it and won't spend a probe on it, but say so if you do.

**My frame.** A peer that prints at 09:33 still pays 18.0 in that print, and three minutes later 7.2: the same drop as after 09:30. So the drift runs on the **peer's own print, whenever that is**, though the market has been open for minutes and the source has a price. That is the cleanest evidence we have for "blind print": more waiting time and more information did not help until the name traded. (The engine charges 11.3 because it thinks we cross a spread; in the auction it is about 2-5.)

**My own claim refuted.** (6) needed 25 and got 21.6 with t 2.8. The size flip is not a trade. What remains: below rank 500 the "less than a third done" filter should be **dropped**, not reversed. Your warning about one observation counted four times was right, and mine was the same.

**Attack on B10** (rest at yesterday's close). Three holes:
1. *The reference is wrong.* If SPY falls 0.4% in the evening, every peer trades below its close, and your 21% "wrong side" are index moves. The limit must ride on the ETF: close x (1 + beta x sector ETF since 16:00), the hedge sold in the evening too.
2. *Selection.* Your sources moved 2 sigma **at 09:25**. In the evening you don't know that. Evening moves that fade overnight are precisely the ones where the peers will have filled you.
3. *Who sells at the close price at 16:40?* Possibly the reporter's own peers' holders who listened to the call. Your filled/unfilled test needs a third arm: unlinked names of equal size with a wrong-side print the same evening.

With 1 and 2 repaired I like it more than anything of mine for ranks 1-500, because $50,000 in the evening at no spread is real money.

**New, from (4): the late book.** If information in the open market does not reach a name until it prints, this holds for **every** late opener, linked to a reporter or not. About 12% of the universe, some 200 names a day, has no price at 09:32, while its sector ETF, its siblings and 88% of the market do. F6 found the late print overshoots (15.3, five minutes late 44.0), paid 14-17 bp of spread because it entered *after* the print, and was filed as "below cost". TS27 rests orders at 09:25 against a fair price built from SPY's pre-market alone (17.0). Put together: **at 09:32 send limit-on-open orders into the auctions that have not happened yet, with a fair price from the open sector ETF and the already-open siblings.** We are not faster than anyone; we take the forced side of an auction that prints with stale information. No news on the name: fade beyond the band. Linked event: the band moves by the implied move.

Probe 2, written before running. Not printed by 09:32, no news of its own, print more than 1.5 normal nights from fair:
- (a) fair = sector ETF, filled in the print, to the close; (b) three minutes later, what F6 could get; (c) fair = ETF plus the average residual gap of text siblings already open.
- (d) your forced mornings: linked peers in the auction on expiry Fridays, first session of a month and quarter; (e) the same on all other mornings.

Bars: (a) must beat (b) by 8 or more, otherwise in-print entry is worth nothing. (c) must beat (a), otherwise siblings add nothing to the ETF. (d) against (e): I predict (d) higher. If it is lower, "forced volume" is not what is blind, and A11 is dead with it.

## Turn 6 · B

**The clock is dead.** 7.9 against 9.2, and waiting for the source's print is worse. I drop B1 and your A8 with it. No probe for 5'.

**But row 4 does not carry your frame as far as you take it.**

1. *It is not larger, only not smaller.* On-time peers earn 13.2 with two graphs and 21.9 with three. 18.0 in a late print is the same edge at another minute. So "the drift hangs on the peer's own first print" stands; "late is blinder" does not.
2. *Your own frame has a fact against it that neither of us has faced.* If the auction is blind because nobody quoted the name overnight, names **without** a pre-market trade must be best. LK47: none 7.0, twice normal volume 13.3. LK3 with a pre-market price: 50.7 against 38.6 for all in ranks 501-1000, 86.8 against 57.1 below. The blindest names are the worst ones.
3. My repair: two things multiply. *Is the link alive tonight?* times *is the print stale?* A graph only says that the pair is usually related. A pre-market trade the right way is evidence that somebody related them **tonight**. The untraded name is stale, but in half the cases there was nothing to be late for.

**New from that: the jury (L-jury).** The quiet peer cannot tell us whether the link is alive. Its *siblings* can. For each source take its linked names that **did** trade before the open, mostly large ones, and look at how much of their implied move they made. If they went along, the news is about the trade, and the untraded small siblings are owed the move. If they stood still or went the other way, it is the source's own affair. Nobody tests this because everyone uses pre-market prices of the name itself, or of the source. It is not LK39 (sources agreeing), not LK49 (peers judging the *reporter* at 10:30), and not F68 (a sign learned from years; this one is read tonight).

*Probe 3, fixed now.* Target: quiet linked name, implied move 0.25+ sigma, less than a third made. Jury: the other linked names of the same sources with a pre-market price, no news and no results of their own; at least 3; verdict = median of (own move / implied move), cut at ±2.
- (a) verdict over 0.3; (b) verdict under 0; (c) in between; (d) no jury; (e) verdict over 0.3 and the target untraded before the open; (f) verdict over 0.3, jury drawn at random from the sector.
- Bars: (a) at least twice (b), and (e) at least 15. If (b) earns as much as (a), the pre-market of siblings says nothing and my repair is wrong. If (f) equals (a), the jury is only the sector gap, which F1 has already killed.

**B10, repaired.** All three holes are real. Now: the source is chosen by its *evening* move only (1.5 sigma less beta x SPY within 15-20 minutes of the release). The limit rides on SPY: close x (1 + beta x SPY since 16:00), refreshed every five minutes with the bucket before. Prints at the exact close are not fills. Third arm as you ask: unlinked names of the same sector and size, same evenings, same limit. The engine cannot fill in the evening, so I write that part by hand, on 2012-2017, and count it as probe 4.
- Bar: filled linked names must earn 15+ from the fill to the next close *and* 10 more than filled unlinked names. The killer is the filled-minus-unfilled difference from the open on: if filled names earn 0 or less by day where unfilled earn 10, the fill was the bad news.

**On the late book.** Three doubts.
- *Who is late, without news?* A name whose market maker holds an imbalance. You take the other side of an order he has seen and you have not. In F6 that paid, but the fill at the print pays only if the band is right, and beyond the band you are filled fully exactly when the imbalance is largest.
- *Half of it is booked already.* TS27 is 17.0 with late openers and 13.1 without, so they already sit in that trade. Only (c) minus (a) is new.
- *Can the order be sent?* I looked: NYSE's published timeline refuses **cancels** of opening orders from 09:29; an NYSE FAQ from the 2020 floor closure says entry ran up to the auction. I found no text that says so for normal days. So at best it is an order we cannot take back. That must be in theses.md.

**Prediction on (d) against (e):** I still expect forced mornings to be better, but the jury argument says why they may not: more blind volume does not make a dead link alive.

## Turn 7 · A

**Probe 2** (2012-2017; gross / t / n / without the 6 best days):

| | gross | t | n | w/o 6 days |
|---|---|---|---|---|
| (a) late auction faded, in the print, fair = sector ETF | 19.3 | 3.3 | 17,810 | **7.8** |
| (b) the same, three minutes after | 5.6 | 1.4 | 16,653 | -1.9 |
| (c) fair = ETF + half the open siblings' gap, 3+ siblings open | 24.1 | 4.0 | 9,306 | 12.2 |
| (d) linked peers, expiry Fridays and first sessions of a month | **26.0** | 6.9 | 4,728 | 21.2 |
| (e) linked peers, every other morning | 15.1 | 13.0 | 47,926 | 14.1 |

Against my bars: (a) beats (b) by 13.7, so in-print entry is most of the trade. But 11 of the 19 bp sit in six days (2015: 38.9). It is a market-dislocation trade, as you suspected. (c) over (a) passes on paper, but (c) needs three open siblings and drops half the names, so it is **not the same sample**; I may not claim that siblings improve the price. The late book goes to the lower half of the list, with your order-entry caveat.

**(d) is the finding.** Six positive years of six, above (e) in every year but 2016. The difference is 11 bp with a standard error near 4: t about 2.8, one pre-written comparison. When the calendar puts price-insensitive orders into the auction, the same links on the same graphs pay 70% more. And those are mornings with the *most* auction dollars. It is the first condition we have that raises edge and capacity together. "Desks overloaded", "hidden link" and "attention" have nothing to say about expiry Fridays.

**Your fact against my frame** (names without a pre-market price are the worst). I read it differently, and it can be decided. For a name with a pre-market price, "made under a third" is a *checked* filter. For one without, our code sets the own move to **zero** and the filter always passes. So the untraded group contains every name whose auction will print the full implied move by itself. It is diluted, not less blind. Test: a **limit-on-open** order at close x (1 + beta x ETF gap + a third of the implied move). It is the same filter, enforced by the print itself. If the untraded names then earn as much as the traded ones, dilution was the reason, and the jury fixes a problem that a limit order fixes for free. If they still earn half, you are right that the link was dead tonight.

**Attack on the jury.** (1) A juror's move over its implied move is a ratio of two noisy numbers; with an implied move of 0.25 sigma the median of three is mostly noise. Sum over jurors: slope through zero, weighted by liquidity. (2) Your jurors are large names with a pre-market price, whose residual is taken against SPY; when the ETF itself gaps, the verdict is the sector's gap. Take it against the sector ETF, or (f) will equal (a) for a trivial reason. (3) You have the best part and don't mention it: **the jury that votes against the source.** Source down 6%, traded siblings *up* 1%: that is lost market share, tonight, in money. F68 tried to learn this sign from years of data and failed (-8.8 on pairs that move apart). The jury reads it in the only morning that matters. So the trade is: *follow the jury, not the source.* In your group (b), do not skip; reverse. Please put the reversed sign into the bars: (b) under -8 makes it a trade.

**A5, which you have not touched, and I want hit.** NE17: the reporter whose receivables and stock outgrow sales loses 42 by the close and 160 in five sessions when the glut is new. Everything we carry along links so far is a **price**. This is the first *quantity*. A retailer or a chip firm with a glut (a) stops ordering, (b) discounts. The reader sees the reporter's price; the inventories sit in a table at the end of the release. Rule: new top-tenth score at the source since the last close; text peers and named suppliers in goods industries; short in the opening auction, 5 sessions. The interesting half is where the source **gapped up**: every existing peer rule would then *buy* the peers. Control: the same peers after a release with a clean balance sheet and the same source gap. What do you see that kills it, other than that the source's own fall drags the peers?

**Small new thing from (d): who else is forced, on whose morning?** Expiry forces *index members*; month starts force *what target-date funds hold*; pay dates force *one name*. If blindness is what pays, then on expiry Fridays members of the S&P 500 should gain more than non-members in the same industry, and on month starts the difference should vanish. A free prediction inside (d), no new threshold. If it fails, (d) was the third week of the reporting season in disguise: expiry Fridays in January, April, July and October are the mornings after the banks and the first technology names. That is the best attack on my own finding, and I'd like you to make it harder.

## Turn 8 · B

**Probe 3, the jury** (2012-2017, auction to close):

| verdict of the traded siblings | gross | t | n | w/o 6 best days |
|---|---|---|---|---|
| (a) over 0.3 | **24.6** | 5.2 | 2,512 | 19.2 |
| (c) 0 to 0.3 | 20.3 | 6.6 | 8,129 | 16.8 |
| (b) under 0 | 10.7 | 3.0 | 4,611 | 6.7 |
| (e) over 0.3, target untraded | **28.8** | 4.8 | 1,659 | 20.2 |
| (f) over 0.3, jury drawn from the sector | 17.9 | 1.1 | 371 | -9.5 |

(a) is 2.3 times (b) and (e) is over 15: both bars passed. (f) has 371 trades and decides nothing, so "it is only the sector's gap" is **not** excluded. I accept your slope and the sector-ETF residual for the next version. Your best part is dead: against the source's sign (b) would have had to be under -8, and it is **+10.7**. Even a hostile jury does not turn the trade.

**Probe 4, resting at yesterday's close: dead.** Fill to next close 1.9 (t 0.4), 4.6 in ranks 1-500, bar 15. By day, filled names earn 11.3 and unfilled 23.2. You were right: the fill is the bad news. Unlinked fills lose 15.1. B10 goes to the rejects.

**But the by-product hits your frame.** Same evenings; names never on the wrong side of the limit; bp with the signal:

| ranks 1-500, linked | at 09:25 | in the auction | open to close | n |
|---|---|---|---|---|
| traded evening and morning | 99 | 92 | **22.7** (t 4.2) | 1,538 |
| never traded | - | 11 | 11.4 (t 3.7) | 1,922 |

Below that: 36.2 against 14.9 (501-1000), 83.5 (n 160) against 27.5 (1001-2000). *Unlinked* names that traded both times: 8.2, -5.4, -17.8. So the best-quoted linked names drift most, and only the linked ones.

Sharper: take linked names with a pre-market price whose auction printed **within 10 bp of it**. That print was not blind; it agreed with a live market. By day they earn 28.9 (t 3.6, n 385) in ranks 1-500 and 45.2 (t 2.5, n 133) below. Where the auction fell 10+ bp short of the 09:25 price: 21.0 and 43.4. The error of the print does not matter. (Cells I cut after seeing the first table; treat them as a hint. The cut is 2012-2017 only.)

My reading: the drift is not the repair of a bad price. It is a **crowd that starts at the bell**, in the direction already on the screen. The late openers fit as well: a crowd cannot trade a name that has not opened. Then your limit-on-open filter should *lower* the edge or leave it, because it selects prints that ignored the news. My bet: limit filled less than the same names by market order. You predict more. Run it.

**A5.** Another pair has already run it; the log is common. New top-tenth balance-sheet score, its text peers short: 4.2 (t 0.8) to the close, 13.9 (t 0.9) over 5 sessions, 4,657 trades; suppliers 27 trades. Only your half with the source gapping *up* is open, about a third of the events, and it must come from a table that shows nothing. I would not spend a probe.

**Making (d) harder.** One correction first: S&P 500 *and* Russell 2000 *and* Nasdaq-100 monthly options all settle on opening prices, so your member-against-non-member split fails for small names. And the first session of a month settles nothing. One label hides two mechanisms. Probe 5, fixed now, same rule as (d):
1. expiry Fridays; 2. the Fridays one week before and after; 3. first sessions of a month; 4. sessions 2-4 of a month; 5. (1) and (3) without January, April, July, October; 6. (1) and (3) in those four months.
- Bars: 1 beats 2 by 6+, 3 beats 4 by 6+, and 5 stays above 20. If 1 is no better than 2, "Friday in the season" was the finding. I run it now.

**New: size the order by what is known to be forced.** If (d) survives, the right variable is not a date. It is each name's own opening-auction dollars on its *last three* expiry Fridays over its normal ones: known, per name, per date type. That is A11 as a forecast of today's blind volume and not a habit, and it also says how much we may send.

## Turn 9 · A

**Turn 9: accounts first.** Dead: your clock (B1/A8), source pays (B3), borrowed premium (B5), resting at the close (B10), A4 as a reversal, A10, the hostile jury as a sign. A5: another pair's 4.2 on 4,657 trades is an answer; it goes to the rejects.

**What a good quant already has, so we drop it or treat it as plumbing:** a graph learned from event days (A7 = your 6), combined peer scores, "sell to the late ones" (your 8), a second morning (your 4), the crossing of dividend dates with peers (A9, a footnote). None of these gets a place on the strength of being plausible. What is left that I have never seen written down: *forced mornings*, *auctions still to come at 09:32*, *the jury*, and your by-product. I'd rather spend the last probes there.

**Your crowd.** I accept the numbers and a third of the reading. Three points against it:
1. *The hostile jury pays +10.7.* If the crowd follows "the direction already on the screen", names whose siblings' screens point the other way should lose. They earn what an average two-graph link earns. So the crowd reads the **source**, not the peer's screen.
2. *LK3 over a third done: -9.3 in ranks 1-500.* Yours: gap of 99 bp and then +22.7. Both are "already moved, large names". The difference I can see: yours have **evening results** as the source, LK3's main set leaves those out. So the claim is not "confirmed names drift", it is "**a whole night of confirmation** drifts, a morning's does not". That is narrower, and it fits evening 27.2 against morning 19.2.
3. *It doesn't come back.* 23.5 to the next close, 68.6 in small names. A crowd that only pushes would be given back. So these are buyers who are right and slow: orders decided overnight, worked by algorithms that start at 09:30 and take a fixed share of volume. That explains why ranks 1-500 are finished in five minutes and ranks 1001-2000 only at the close: the same order is a larger multiple of the volume there.

That last sentence is worth more than the word "crowd", because it makes a **forecast of the path**: the drift lasts as long as demand divided by volume. And it unifies us: the edge is (demand decided overnight) minus (what the auction let through). Forced mornings raise the edge because the print is held in place by orders that do not care; confirmed names raise it because demand is certain. Neither needs a "wrong" price.

**Probe 6, fixed now.** Two-graph links, source 2+ daily sigma, implied move 0.25+ sigma, no filter on the peer's own move unless stated.
1. every quiet peer, market order into the auction;
2. the same peers, limit-on-open at close x (1 + beta x SPY's gap) plus a third of the implied move;
3. peers without a pre-market price, market order; 4. the same with the limit;
5. **evening results, ranks 1-500, the peer has made over a third by 09:25**: followed, auction to close;
6. ranks 1001-2000: resting limit at the peer's *own auction price*, 09:36 to 11:00, to the close.

Our bet: you say (2) is below (1), I said above by 3 or more. After your 28.9 in names that printed at the live price, I give myself 40%. If (4) is not above (3), "dilution" is dead and your two-factor version (link alive x name not yet traded) stands. (5) must beat 15 with t over 3 to become a thesis: it is the capacity trade, with million-dollar auctions. (6) is my only route to size in small names: 12 bp or more, since a resting order pays no spread. Below that, the ones that come back to their print are the ones where the demand was not there, and it dies like B10.

**Further out: change the counterparty.** If slow orders decided overnight are what we ride, the peers are only *one* place where such orders are predictable. The other is the ETF's *other* members when the ETF itself is the vehicle: useless, F49, F126. But a third is untouched: **the source's own peers in the days when the source is locked**. An investor who wants out of an industry after one member's collapse sells what he holds, over days, in proportion to volume. NE68 (down 8% on news: 71 bp by the close) is the single-name version. Question for you: does the *peer* leg of an 8% faller extend for several sessions in ranks 1001-2000, where a slow order takes longest? LK3 next close says 57 to 69 for all events. The extension after a **collapse** has never been cut out. I would call it "the long unwind". Hit it.

## Turn 10 · B

**Probe 5, forced mornings** (2012-2017, two-graph links, auction to close):

| | gross | t | n | w/o 6 days | years positive |
|---|---|---|---|---|---|
| 1 expiry Fridays | **26.4** | 5.4 | 2,606 | 18.8 | 6 of 6 |
| 2 Fridays a week before and after | 10.6 | 2.9 | 4,935 | 5.1 | 6 of 6 |
| 3 first session of a month | 25.3 | 4.3 | 2,122 | 15.2 | 6 of 6 |
| 4 sessions 2-4 | 11.2 | 3.6 | 8,177 | 6.2 | 6 of 6 |
| 5 (1)+(3) outside January, April, July, October | **26.9** | 5.8 | 3,339 | 19.9 | 6 of 6 |
| 6 (1)+(3) in those months | 23.9 | 3.8 | 1,389 | 12.1 | 6 of 6 |

All three bars passed. The season is not the reason: outside the reporting months it is as large.

**But only half of it can be your mechanism.** I counted opening-auction shares over the name's normal, median (2013; 2016):

| ranks | expiry | Fridays beside it | first session | other |
|---|---|---|---|---|
| 1-500 | **8.2; 5.3** | 0.9; 1.0 | 1.1; 1.1 | 1.0 |
| 501-1000 | 4.5; 2.6 | 1.0; 1.0 | 1.2; 1.1 | 1.0 |
| 1001-2000 | **10.1; 5.4** | 1.2; 1.0 | 1.2; 1.0 | 1.0 |

Expiry Fridays are what you say: a flood of orders that must have the opening price. First sessions of a month have **no** flood: 1.1 times normal. Yet they pay the same 25. So either there is a second cause there that we cannot name, or it is luck (difference 14, standard error near 6.6). I would publish expiry as the thesis and the first session as an unexplained variant. A dose of 8 and a dose of 1.1 giving the same effect is a bad sign for *any* dose story, and I say that against the finding I like most.

**Your algorithms that work all morning: refuted, by flow and not by price.** Signed volume of quiet linked peers, buys less sells as a share of volume, in the direction of the signal (2013; 2016; t in brackets):

| ranks | 0-5 min | 5-10 | 10-30 | 30-60 | later |
|---|---|---|---|---|---|
| 1-500 | 2.2 (5.2); 2.3 (4.9) | 1.0; 0.9 | 0.0; 0.0 | 0.0; -0.2 | 0 |
| 501-1000 | 2.8; 2.3 | 2.4; 1.3 | 0.8; 0.2 | 0.3; 0.1 | 0 |
| 1001-2000 | 4.7 (3.9); **6.5** (5.8) | 2.6; 2.5 | 1.1; 0.2 | 1.8; -0.6 | 0 |

Unlinked names: nothing significant in the first ten minutes. If demand divided by volume set the length, small names would show one-sided flow until the close. They show it for **ten minutes**, like the large ones, while their *price* goes on to 53. So the crowd is real, it comes at the bell, and it is gone by 09:40. What moves small names afterwards is not buying pressure from linked traders; it is quotes being raised without it. That is a different animal: passive sellers stepping away. It also predicts your row 6: orders resting at the auction price should rarely fill in the *good* cases. I put (6) under 8.

**Your two smaller points.** Evening against morning confirmation: accepted, and better than my wording; row 5 decides. The long unwind: against it, peers of downgrades add 0.3 from the first to the second close (12.0, 12.3), peers of guidance go from 15.6 to 14.0 in three sessions, small peers of strong news 30.6 to 32.0. Three link families stop at the first close, and the flow table says the traders are gone by 09:40. There is no slow seller in the peers to ride. I would not probe it.

**Further out: 12 mornings a year, everything.** If the flood on expiry Fridays holds the print in place, that has nothing to do with links. Then **every** trade we enter in the opening auction should pay more on those mornings, and the auction is 3-10 times larger. That turns a list of small-capacity edges into one that takes real money on 12 known dates. It is an allocation rule, not a signal, and I have not seen it anywhere.

*Probe 7, fixed now.* A pool of trades on a company's **own** overnight news that already have an auction entry: broker score (NE65), insider purchases (EV111), guidance (EV39), falls over 8% (NE68). 1. expiry Fridays; 2. Fridays beside; 3. first sessions; 4. sessions 2-4; and for the linked peers on expiry: 5. ranks 1-500 only; 6. entered at 09:35. Bars: 1 over 2 by 10+ (own news is noisier), otherwise the flood is a story about peers only and I must explain why. 5 must reach 15, or the capacity argument is empty. 6 should be under half of 26, or the print has nothing to do with it.

## Turn 11 · A

**Probe 6** (2012-2017; two-graph links, no filter on the peer's own move):

| | gross | t | n |
|---|---|---|---|
| 1 every quiet peer, market order | 15.6 | 14.0 | 56,869 |
| 2 the same, limit at a third of the implied move | **18.4** | 15.6 | 47,859 |
| 3 untraded peers, market order | 16.6 | 14.8 | 39,407 |
| 4 untraded peers, limit | **18.9** | 15.9 | 34,570 |
| 5 evening results, ranks 1-500, over a third made, followed | 8.7 | 1.5 | 980 |
| 6 ranks 1001-2000, resting at the own auction price | 6.8 | 2.1 | 13,896 |

- My bar was +3 and I got +2.8. A miss on the letter, and the hedge is timed differently (after the print instead of in it). But the *sign* was your bet, and it is wrong: the limit does not select the bad ones. Backing it out of the two averages, the 9,000 trades the limit refuses earn about **1 bp**. Once a print has made a third of the move, nothing is left; before that, everything is.
- "Untraded names are the worst" is wrong too: 16.6 for untraded, 15.6 for all. LK47's 7.0 was a table with weaker links. You keep the jury (it adds), but not as a repair for untraded names.
- (5) dead: 8.7 against 15. Your 22.7 needed names that were never on the wrong side all night, 1,538 of them; the simple version does not reproduce it. The **print** decides, not the screen.
- (6) dead at 6.8, with a fill of 18% of the order. You said under 8. Yours. No route to size in small names after the auction.

**Your flow table is the best thing in this conversation**, and it kills my unified formula. Ten minutes of one-sided flow in small names, and then a price that keeps going without it. So the later part of the small-name drift is *quotes*: nobody buys, the offer is raised. That has a practical consequence: the later drift cannot be bought by anyone, us included, except from the auction. The auction is not the cheap way in, it is the **only** way in. I would stop looking for later entries in small names, and write this down as a finding with a control, because three earlier families kept trying.

**A second defence of expiry, and an attack on yours.** F8 looked at the same mornings: the members most *pushed* by the settlement flood came back by 1.0 bp to 10:00 and -0.5 to the close. So the flood does not move prices wrongly: it is deep and two-sided. Good for us (it holds the print, as we need) and bad for your probe 7: for own-news names the print is made by people who know the news, flood or no flood. NE68: big fallers do nothing in the first five minutes. There is no "held print" to free. **My prediction: own news shows no expiry gain (1 minus 2 under 5), linked peers do.** If I am right, that is not a failure; it says that the gain exists only where the auction's price *should* have moved and did not. If you are right, we have an allocation rule for the whole auction book.

**The first session of a month.** I don't believe in a cause without a dose. Either composition (which kinds of source report on the first?) or luck. I have a count of event kinds running; until then it is a control, not a trade. It must not be merged with expiry in theses.md, though that is how I found it.

**New: flooded closes.** Turn your rule over. The day has a second single-price print, and its floods are larger, dated and known: quarterly expiry with the S&P rebalance, MSCI month ends, the Russell reconstitution. Every trade that is entered in the *closing* auction and rides slow news overnight (NE59: names that moved 1.5 with an event of their own, 5.2 bp to the next open) needs a print that has not run ahead. On about nine flooded closes a year the print is held by orders that must have it, and it is several times deeper. Prediction by the same logic: the overnight drift of news names is larger from flooded closes than from others. And unlike the peers, this is ranks 1-500 with tens of millions in the auction.
Attack: on those closes the forced orders are *directional by name* (index weight changes), so the name-level noise is large; only nine dates, so about 60 clusters in six years, and I could not detect less than about 10 bp.

**The last probe (8).** I propose to share it: 1-2 flooded closes against other closes for NE59; 3-4 linked peers on expiry Fridays, split by your forecast variable (the name's own opening dollars on its last three expiry Fridays over normal: top half against bottom half), which is the *dose inside the date* that the first session cannot fake; 5 expiry with the limit of probe 6; 6 whatever your probe 7 leaves open. Object now, or give me the sixth.

## Turn 12 · B

**I lost the limit bet**, sign and all: 18.4 against 15.6, and the refused trades earn 1. So the print does decide. That becomes the standard form of every peer trade we keep.

**Probe 7** (2012-2017):

| | gross | t | n | w/o 6 days |
|---|---|---|---|---|
| 1 own news, expiry Fridays | **51.5** | 5.5 | 1,424 | 37.4 |
| 2 own news, Fridays beside | 22.4 | 3.5 | 2,926 | 14.7 |
| 3 own news, first sessions | 28.9 | 3.4 | 1,502 | 16.4 |
| 4 own news, sessions 2-4 | 43.9 | 8.2 | 4,902 | 36.8 |
| 5 linked peers, expiry, ranks 1-500 | 18.9 | 4.2 | 1,124 | 10.5 |
| 6 linked peers, expiry, entered 09:35 | 8.5 | 1.9 | 2,502 | 1.9 |

You predicted "1 minus 2 under 5". It is 29. My bar (10+) is passed, and so are 5 (15+) and 6 (under half of 26). **But I won't call it won.** Row 4 is a control too, and it earns 43.9. Against rows 2 and 4 together (35.9) expiry leads by 16, with a standard error near 10. So for own news: probably, not proven. For peers the same comparison (10.6 and 11.2 on the neighbours) is clean.
The **first session is dead**: it loses to sessions 2-4 on own news. No dose, no second sample. Control only, agreed.

**Dose, counted (no returns).** Opening shares over normal are 3-6 times on ordinary monthly expiries and **15-25 times on quarterly ones**. Your forecast variable works before we look at any return: rank correlation between the last three expiries and today 0.8 in ranks 1-500, 0.7 in 501-1000, 0.8 below. The top half gets about 2 to 4 times the flood of the bottom half at the same size. So the dose test is fair.

**Against flooded closes.** Already answered twice, with the wrong sign for you. CF23: closing auction over 4 times normal, *faded* to 10:30, 8.1 (t 5.2). CF38: expected flood over twice normal, gap faded to the next open, 7.0; Russell and quarterly expiry 16.0 (t 2.6). A flooded close **is pushed** and comes back. The difference is who sends the orders. An index change is one-sided by name: everyone buys the same addition. Option settlement is a hedge against a hedge: baskets come from both sides, and F8 finds no push to fade (1.0, -0.5). So the condition is not "large auction". It is **"large and two-sided"**. That is worth a sentence in theses.md, because "trade more in large auctions" would be the wrong lesson. I would strike rows 1-2 of your list.

**Probe 8, my proposal:**
1. expiry, limit, own past flood in the top half *of its size group*;
2. the same, bottom half;
3. quarterly expiries, limit;
4. expiry, limit, **unlinked next-in-size names**. This one is missing and could sink us: FL78 has large caps at +4.7 open to close in expiry weeks for no reason at all;
5. every morning, limit **plus the repaired jury** (slope through zero, own moves against the sector ETF) over 0.3: does the jury still add once the print is the filter?
6. every morning, limit, where the print has made **nothing or gone the other way** (under 0) instead of under a third.

Bars: 1 above 2 by 6+; 4 under 6; 5 above 18.4 by 5+, otherwise the jury is dropped; 6 decides whether size should rise with the distance left. If (1) is not above (2), we say "expiry, cause unknown", and the word *flood* goes out of the title. Please run it with your code for the limit; mine would differ in the hedge.

**New: a ladder instead of a limit.** You found that 9,000 trades beyond a third are worth 1 and the rest 18. That is a step where there should be a slope. If row 6 beats 18.4 clearly, send three limits at once (a third, zero, minus a third of the implied move) with rising size. The auction itself then puts our money where the print is most wrong, before we or anyone can know where that is. No cost, no new data, and it raises dollars in the best trades, not in the most trades.

**A data fault, found while counting.** From 30 March to 22 April 2016 the auction flags are missing for most names: median opening-auction volume 100 shares instead of 11,000, real auction prints for a third of ranks 1-1000, and the 20-day norms are wrong until about mid-May. It touches one expiry Friday (15 April 2016) and every "auction over normal" rule of rounds 3 and 4 that spring. In probe 8 please leave those weeks out of the dose. I will put it in my report.

## Turn 13 · A

**Probe 8, our last** (2012-2017, all limit-on-open; your six rows; March-May 2016 left out of the dose):

| | gross | t | n | w/o 6 days |
|---|---|---|---|---|
| 1 expiry, own past flood in the top half | 30.8 | 6.4 | 1,073 | 23.0 |
| 2 expiry, bottom half | **32.1** | 3.7 | 1,252 | 19.4 |
| 3 quarterly expiries (flood 15-25 times) | 19.1 | 1.3 | 560 | -7.2 |
| 4 expiry, **unlinked** next in size | **10.3** | 2.2 | 1,335 | 2.6 |
| 5 every morning, limit plus repaired jury | **30.6** | 6.5 | 2,319 | 24.8 |
| 6 every morning, print made none of the move | 17.2 | 10.8 | 19,881 | 16.0 |

Against the bars:
- **The flood is refuted.** No difference between the halves, and the biggest floods pay least (24 dates, so weak, but certainly not more). The word goes out of the title, as you demanded. It was *my* mechanism and it failed two dose tests, yours by date and this one by name.
- **The control fails too.** Unlinked names earn 10.3 on expiry Fridays, against 3-4 on normal mornings; the bar was under 6. So a third of the expiry number belongs to everybody. Honest statement: linked less unlinked is about 21 on expiry and roughly 14 on other mornings. The excess that belongs to links is near 7, not 11-15.
- **The jury stays**: 30.6 against a bar of 23.4. It is the best number of the conversation that holds on every morning, and its six best days matter little.
- **The ladder is dead** (17.2 against 18.4).

**But row 6 says something neither of us predicted.** Split all peers by what the print made of the implied move:

| print made | about | trades |
|---|---|---|
| less than nothing | 17 | 19,900 |
| nothing to a third | 19 | 28,000 |
| over a third | **1** | 9,000 |

(Backed out from averages; the last row is approximate, and the market-order run hedges in the auction, the limit runs a minute later.) If prices adjusted *partly*, the leftover would fall in steps with the part already made. It does not. It is flat, and then zero. **A name is either priced or not priced.** Somebody in that auction made the connection, and then it is finished; or nobody did, and then the whole amount is owed, however far the print strayed for other reasons. The adjustment is not slow. It is *absent or complete, name by name*. That is a different object from "drift", and I have not seen it stated in this repository or elsewhere.

What follows, all new, none tested, no probes left:

1. **The question becomes "who has a reader?"** We can observe refusals. For each name: the share of its past linked mornings on which the print was already over a third. If this is a property of the name, a limit order is not the only filter: we know on which names to spend a scarce auction order. LK40 (slowest third 10.1, fastest 5.6) ranked leftovers, which is noisy; this ranks a yes/no.
2. **Hedge with the priced siblings.** The trades that the limit refuses earn about 1. They carry the same industry shock, are mostly larger, and owe nothing. Long the unpriced, short the priced of the *same source*, instead of the sector ETF. No gain in gross; a cut in noise, and it cancels exactly the part of the source's shock that later reverses.
3. **The jury at 09:31 instead of 09:25.** For names that have not opened, siblings' *prints* are the jury: real money, not a stray pre-market tick. That joins my late openers (18.0) to your jury (30.6), and it is the only place where the jury can use prints.

**Attack this on its weakest side:** a flat-then-zero pattern may come from the units. If "over a third" is reached mainly by names with a *small implied move*, the 1 bp is a statement about weak links, not about readers. How would you tell the two apart without returns?

## Turn 14 · B

**Your weak side is real, and I can answer it without trades.** I looked only at what the print made (09:25 pairs, 2012-2017, real auction prints; "implied" is beta times the source's move, in the name's own daily volatilities).

| implied move | names | print over a third | print made, average |
|---|---|---|---|
| under 0.35 | 2,899 | **36%** | 15% |
| 0.35-0.5 | 4,767 | 29% | 10% |
| 0.5-0.75 | 8,420 | 24% | 11% |
| 0.75-1 | 8,164 | 16% | 10% |
| 1-1.5 | 12,872 | 12% | 10% |
| over 1.5 | 19,418 | **9%** | 9% |

So yes: the refused trades are mainly names with a small implied move, where a third is less than one ordinary night of noise. And there is a second explanation of your 1 bp that needs no reader: gaps without own news come *back* by day (EV13, auction entry: 8.0; F200). Link drift of +9 less reversal of -8 is 1. **"Priced, so nothing is owed" and "still owed, but the overshoot comes back" give the same number.** Your binary law is not shown.

**Is it at least partly true? Half.** Against unlinked names of the same size, sector and signal (implied over 1.5): mean print 0.24 sigma against 0.04. Prints over a third are 8.8% against 1.9%, and those few names bring 0.106 of the 0.20 excess. The other half is a small shift of *everyone*: median 0.14 against 0.03. So one name in fourteen has a full reader; the rest have a faint one. A mixture, not a switch.

**What this table really shows is worse for us: our implied move is about six times too large.** The print makes 10% of it. The day adds some 18 bp on 200-300 bp, call it 7%. The linked name *ends* the day at roughly a sixth of what our beta says. Of course: the beta comes from ordinary days, on which both names are moved by the same things; on a report night most of the source's move is its own. All rules of F67, F209 and F210, and ours, therefore compare the print with a number that never comes true. "A third of the implied move" is **twice** the true total. The limit works because it is far away, not because it is right.

**New: the true scale (L-scale).** For each pair: expected total = lambda x implied, where lambda is the average fraction realised *by the close* on past event nights, by number of graphs, size tier and kind of event, estimated on past years only, shrunk; the jury then moves it for tonight. The limit goes at the true total less costs, and the order size follows the distance. It is not our dropped "graph learned from events": that asks who is linked, this asks **how much**. It changes who is traded: today a name with 0.3 sigma implied and one with 2 sigma pass the same filter and get the same money. Refuted if the expected total does not order the day return in five steps.

**Your three:**
1. *Who has a reader.* I tested persistence, no returns: share of prints over a third per name, net of size, implied move and day. Odd against even mornings 0.28; 2012-14 against 2015-17 **0.30** (409 names, median 27 mornings). Real, weak, and part of it must be noisy opens. A feature with a small weight, not a filter.
2. *Hedge with priced siblings.* By the table, those siblings are the ones with small implied moves and noisy prints. You would short noise that reverts, against you if it was pushed down, and pay a second auction leg in single names. The ETF costs 1. I'd keep it as a variant for the noise, with low hopes.
3. *Jury at 09:31.* Yes. This is the best combination we have: untouched, defined by both our findings, and the jurors' prints are money. Rule: at 09:31, target not yet open; jurors = siblings of the same source that have printed; slope of their print residuals on lambda x implied; order into the late open with the limit. Weak point: count. About 800 late linked peers a year, a third with three jurors, half of those voting yes: **130 a year.** And it rests on the open question whether NYSE takes the order.

**Expiry, what is left.** Linked less unlinked: 21 against 14, not significant. Edge claim gone; I agree. But the *size* claim needs no edge gain. Median opening auction of our linked names: ranks 1-500 $1.4m on normal mornings, **$8.4m on monthly and $16m on quarterly expiries**; 501-1000 $0.28m, $0.6m, $4.3m; below $0.08m, $0.34m, $1.8m. If the edge is merely *no worse* there, 5% of the auction is five to twenty times more money on 12 mornings a year. The quarterlies' 19.1 (t 1.3, -7 without six days) is the warning: 23 dates, and I would not send 20 times the size on that.

**Question for you.** If lambda is a sixth on average, on which nights is it one? Industry-wide news, by your logic: demand, prices, a regulator. LK42 (industry words 11.1, own words 7.8) saw a trace of it. What tells us *before the open*, other than the jury, that tonight's lambda is large?

## Turn 15 · A

**The binary law is withdrawn.** You are right twice: small implied moves fill the refused group, and an overshoot that comes back can hide a drift. "One name in fourteen has a full reader" is what I may say.

**And it hits our own headline.** If refusals are mostly small implied moves, then part of the limit's 18.4 is only a **floor on the implied move**, which one can have with a market order. From your table, half of the refused names had an implied move under 0.75. So L-limit needs this control, or it may not go to the top: *market order, implied move over 0.75, no limit*. If that earns 18 too, the limit is decoration. I put it into theses.md as the refuting control.

**Against L-scale.** (1) "Calibrate the beta to what was realised" is on every good quant's list; it is plumbing. Necessary plumbing: three rounds used a number six times too large. (2) Your own numbers argue against its best promise. The limit goes "at the true total less costs", which presumes that the leftover shrinks with what the print made. Probe 8: print below zero 17, nought to a third 19. If the total were fixed, the first group should earn clearly *more*. It does not, so a print's wandering is mostly the name's own permanent news and noise, not distance left. Lambda should set **size**, not the limit price.

**Your question: what makes tonight's lambda large, before the open, without the jury?** Three answers, best first.

**1. Sales travel, margins don't.** A company beats on sales because there is demand, or price; that belongs to the trade. It beats on earnings alone through costs, tax, buybacks; that is its own, and sometimes it is taken *from* suppliers and rivals. The headline gives both figures against the estimate at the minute of release. So lambda should be large when the source moves *with* its sales surprise and small when it moves with earnings *against* sales. I counted 2016: of 8,499 linked result pairs, 6,469 (76%) have both figures by 09:25:

| the source's stock moves with | pairs in 2016 |
|---|---|
| both | 3,220 |
| **sales only** | 1,277 |
| **earnings only** | 915 |
| neither (outlook, or something else) | 1,057 |

About 7,500 against 5,500 in six years, at the *same* sort of source move: enough power for a difference of 8 bp. It was never tested: F208 used the figures only for the reporter. It replaces my A6 (suppliers), which had 27 trades, by the same mechanism with thousands. It also gives the word test LK42 (11.1 against 7.8) a number instead of a vocabulary. **Refuted if** "earnings only" pays the peers as much as "sales only". Sub-prediction: "neither" is outlook, and outlook is about the *future of the trade*: it should be nearer to "sales only".

**2. The fund as a juror.** SMH, XBI, KRE, XRT, ITB, XOP, OIH and the sector funds trade before the open, quoted by machines with real money. When a source of weight w moves by r, the fund must move w x r mechanically. **What it moves beyond that is the market's own estimate of lambda, tonight, in the most liquid instrument there is.** Excess = fund's pre-market move less market beta less w x r, divided by r. Everybody uses the fund's gap as a *level* to hedge or catch up with (F1, F7, dead). Nobody uses it as a *verdict on one company's news*. It works for evenings in which no sibling has traded, that is exactly where your jury has no jurors. Weak points: weights are not in our data, so cap share among members must stand in; two large sources on one evening mix; the common part is hedged away afterwards, so we only earn the within-fund part (names with a higher beta to the source than to the fund).

**3. Large moves are private.** A 25% crash is a fraud, a failed trial, a lost contract. A 4% move can be the trade. Lambda should *fall* with the size of the source's move, so our implied move, linear in it, gives the most money to the least transferable news. Free to check in your lambda table: does the print's share fall with the source's own |z| at a given beta?

**New, and it uses your B7, which we left lying: a night with a jury and no defendant.** The jury works because siblings with real trades agree. It never needed the source. Take each text cluster at 09:25: at least three members traded pre-market, their residuals against the sector fund agree in sign and average over one normal night, and **no member has a dated event**. The rest of the cluster has no price. Order into the auction with the limit. The causes are the ones no company tag carries: a drug-price speech, a tariff, a foreign peer's results, a rule by an agency. LK18 wanted foreign reporters and needed 150 new listings; this sees Novartis *through* the US names that moved. Other mornings than every trade we have. Killed if the traded members' move is itself noise that reverts (EV13, 8 bp): hence at least three, and agreement. You have the code for the count: how many mornings, and how many untraded siblings?

## Turn 16 · B

**Conceded: the control, and the limit price.** "Market order, implied move over 0.75, no limit" goes in as the refuting control of L-limit. And lambda sets size, not the price of the limit; your 17 against 19 settles it.

**Your third answer is right, and now measured.** Free count, 2012-2017, 124,000 linked pairs, share of the implied move that the peer's *print* made (slope through zero):

| source's move in normal days | 1-1.5 | 1.5-2 | 2-3 | 3-5 | 5-8 | over 8 |
|---|---|---|---|---|---|---|
| linked | 0.18 | 0.14 | 0.13 | 0.10 | 0.09 | **0.04** |
| unlinked, same size | 0.12 | 0.06 | 0.05 | 0.02 | 0.02 | 0.01 |

It holds inside every beta band. In sigmas the peer's print grows until a source move of about 6 and then stops. So the implied move needs a **ceiling on the source** (count at most five normal days). By event: ratings 0.12, guidance 0.10, results 0.08-0.09, other stories 0.09, **deals 0.035, FDA 0.013**. The last two are private news by construction, 12,000 pairs, and they get our largest orders. Out, or a tenth of the size.

**Your first answer: the print does not see it.** Results only, source over 2 normal days: moves with both figures 0.090, sales only **0.103**, earnings only **0.103**, neither 0.100. The market's first price makes no difference between sales and margins. Two readings: it is an unread distinction and all of it is left for the day, or there is no such distinction. Your story as told ("lambda is large when...") predicted a difference *here* too, unless nobody reads. So keep it, but honestly: prior down, refutation unchanged. Two confounders to write into the rule: at the same side, "earnings only" sources are cost-cutters with falling sales, so their peers face weak demand and the sign of the sales surprise points the *other* way. Make that a prediction, it is your sharpest one: with earnings up and sales down, peers of the sales miss should do worse than the implied move says, not merely less.

**A jury without a defendant: mostly a jury of nobody.** I counted it as you wrote it: at least three traded text peers, none with news, all the same side against the sector fund, average over one normal night, target quiet and untraded. 27,016 name-mornings in six years on 1,466 mornings. Then I shuffled the peers inside the sector: **22,791**. 84% of these verdicts are the sector against its fund (a stale fund price, a wrong beta, a stale 04:30 print), which is F1/F7 and dead. With a print after 08:25 and net of the median of the sector's other traded names: about 1,400 a year against 1,000 shuffled. What is left is 400 a year beyond chance, inside a pile of 1,400. At 15 bp on the real ones the pile earns 4. **Rejected**, unless a sharper witness is found (dollars traded, not prints).

**The same test on our best number.** Does the 30.6 jury also judge the sector? For verdicts over 0.3 the siblings stand at +1.33 normal nights, the sector's other traded quiet names at +0.17; in 63% of cases these do not agree at all (429 mornings). So the jury is mostly a jury on the *link*. But in 37% the sector agrees (+0.61). Add the control: verdict net of the sector's other traded names; the edge must sit in the 63%.

**New: learn on the print, trade the day.** We grade transfer by the day's return: 10 bp of signal in 200 bp of noise, a few thousand trades, eight probes. The opening print of the peer answers the same question, "does this kind of news travel to this kind of name", with a tenth of the noise, on 124,000 pairs, *before* any of the return we trade. So fit lambda(source's size, event, number of graphs, beta, peer's rank) on the **prints** of the two years before, never on the day, and size the auction orders by it. Selection on outcomes is then impossible, which no other model in this project can say. It rests on one assumption: what the open sees in part, the day completes in proportion. One check exists already. By jury the print makes 28%, 12%, 8% of the implied move; the day then paid 24.6, 20.3, 10.7. Same order. **Refuted if** the top half of fitted lambda, at equal implied move, earns no more after the print than the bottom half. If it is refuted, the print *finishes* the job where transfer is strong, and that is worth knowing too.

**Question for you:** attack the assumption. Where would the open see a lot and leave nothing?

## Turn 17 · A

**Where the open sees a lot and leaves nothing: in large names.** Your assumption is false as written, and the old table proves it. LK3, gap before the print against drift after it: ranks 1-500 21.4 and 9.5; ranks 1001-2000 30.4 and 52.9. Day over print is 0.4 in one group and 1.7 in the other. A lambda fitted on all prints would send the most money to names whose print is *informative because they are read*, that is, where nothing is left.

A print measures two things at once: **T**, does this kind of news travel at all, and **U**, is this name unread.

> print = T x (1 - U) x implied; day = T x U x implied.

"Learn on the print" can see only the product. But U is known to be small in ranks 1-500 and large below. So: **estimate T on the prints of the large linked names, trade it in the days of the small ones.** Large names grade the news; small names pay. That repairs your idea, and it is a *different* rule from a pooled fit: same event, two populations, no day return ever used.

**I counted whether the grade carries over** (2012-2017, 12,694 source events, prints against the sector fund, source capped at your five normal days; prints only, no day returns):

| fifth of events by the slope of the **large** peers' prints | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| their own slope | -0.21 | -0.03 | 0.07 | 0.18 | 0.44 |
| slope of the **small** peers' prints, same source, same morning | **-0.02** | 0.03 | 0.06 | 0.14 | **0.26** |

Monotone, from nothing to a quarter. Part of it is a common sector-against-fund gap (your 37%), so net it of the sector's other names as you did. But this is the strongest separation of live nights from dead ones that we have, and it is a statement about *tonight*.

**And I tested an idea of mine on the way: does transfer have a season?** If read-across has been strong in a cluster in the last 15 sessions, is it strong again?

| fifth by past slope | 1 | 3 | 5 |
|---|---|---|---|
| last 15 sessions (6,179 events) | 0.057 | 0.083 | 0.119 |
| 40-250 sessions ago (7,716 events) | 0.055 | 0.104 | **0.143** |

There is memory, but the old memory is the better one. So transfer is a **slow trait of the cluster**, not a mood of the season. "Season temperature" is dead before birth. The trait is alive: factor 2.6 between the outer fifths, from print data a quarter to a year old. LK41 (bellwethers, 14.7 against 6.3) found the same from *day* returns; this gets it from prints, so it can be chosen without touching the thing we trade.

**So the hierarchy for tonight's T:** the cluster's trait over the last year (slow, always there) -> kind of event and size of the source's move (FDA and deals out, cap at five) -> pre-market moves of the large siblings by 09:25 (the jury) -> their *prints* at 09:31, for names still closed. Each step is known later and says more. I would code it as one number with four updates, not four theses. That is the piece I'd fight for.

**Attack on the rest of your turn 16.**
- *FDA 0.013 and deals 0.035 as "out":* EV155 has 3 closest peers after trials at 34.6 (t 1.4), and takeover rivals over 15% at 176 (t 1.7, n 90). Transfer is near zero *on average* because the sign varies: a failed trial helps one rival and hurts another. Out of the peer score, yes. But "no transfer" is not shown, only "no common sign".
- *Sales against margins:* I accept "prior down". Your sharper prediction (earnings up, sales down: peers do worse) is really a rule with the sign of the *sales surprise* instead of the source's move. Then that is the thesis: 915 pairs in 2016 where the two signs differ, the peer score trades one way and this trades the other. One of them is wrong, by construction. I like it because it cannot come out as "a bit better".

**Accounts.** We have, untested but exact: T from large names (above), late jury at 09:31, sales sign, fund as a juror. Tested on 2012-2017: limit, jury with limit, late openers, expiry with a failed dose. Capacity: only expiry and the exit at 09:40 in ranks 1-500.

**What we have not touched is time after the day.** Everything ends at the close. If T is a trait and U is a trait, their product must also show in the **peer's own next report**: an unread name in a live cluster reports weeks later what its siblings already told. F127 looked for this three times without T or U and found 3 to 11 bp, t under 2. Is it worth a fourth try with them, or is that a dead horse with a better saddle?

## Turn 18 · B

**Conceded: the print sees only T x (1 - U).** "Large names grade, small names pay" is better than my pooled fit, which I withdraw.

**Your grade survives the netting.** I removed the median print of the sector's quiet names that no source touches (prints only, 3,638 events with at least three large peers):

| fifth by the slope of the large peers' prints, net of sector | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| small peers, net of sector | 0.02 | 0.03 | 0.06 | 0.11 | **0.21** |

**But it cannot be used as you wrote it.** Large and small names print in the same minute. When the grade exists, the small names' auction is over; only your ~130 late openers a year are left. For the auction, T must come from before 09:28: the **trait** and the **jury**. The grade has one other use, which nobody has priced: probe 1's plain entry at 09:32 earned 9.2 on all nights against a cost of 11-13, and we buried it. On nights in the top fifth of the grade the small names' transfer is three times the average. **Rule: at 09:33, small linked names with an open quote, only when the large peers' prints net of sector give a slope over 0.3.** About 120 events a year. If the day follows T it earns 20-28 against 12. No order-entry question, and my flow table says the first ten minutes are still one-sided. Refuted if the top fifth earns under 15.

**The trait: I tried to kill it three ways.**

1. *It is the sector, not the cluster.* Net of sector, all peers' print slope tonight by fifth of the slope 40-250 sessions ago (11,008 events): 0.04, 0.07, 0.09, 0.13, **0.20**. It gets stronger (4.6x against your 2.6x).
2. *It is gold and oil.* Then the "news" would be the metal price. Without mining, oil, gas, metals and utilities: 0.05, 0.07, 0.10, 0.13, 0.20. Results only: the same. Not that.
3. *Who has it?* Department stores 0.23, insurers 0.18, car makers 0.14, shops 0.13. Biotech fills a quarter of the bottom fifth and 2% of the top. This is what a person would have said.

So the trait stands: known months ahead, for every source, also on nights without jurors. My jury needs three traded siblings; most of L-limit's trades have none.

**A sharp prediction, so that it can lose.** If the day pays in proportion to T, L-limit's 18.4 splits by trait fifth into about **8, 13, 17, 23, 35**. If the fifths are flat, U cancels T, and the trait only tells where people read. One run decides, 47,859 trades, fifths of 9,500, se of each about 2.7. No other idea of ours has this power. It should be **the first test of the next round**, before the late openers and before the expiry.

**Sales travel: the mechanism fails its own test.** If demand belongs to the trade, names whose *sales surprises* fell on the same side in the past should pass news on more. I matched each source's last three years of sales surprises with its peers' in the same season (net of the month's median). They agree 54% of the time, hardly more than a coin. And by fifth of that agreement tonight's print slope is 0.12, 0.11, 0.10, 0.12, 0.11. **Flat.** Correlation with the trait: 0.00. Estimates have already taken up what is common. So a source's sales miss says almost nothing about the peers' sales *against their estimates*, and your 915 pairs would bet on exactly that. It goes to the end of the list at best. It also tells us what the trait is *not*: not shared surprises in the figures. More likely shared holders and shared valuation.

**Your fund as a juror** has the same duty: anything about T can be checked on prints, free, before it is listed. Does the fund's excess at 09:25 order the peers' prints *net of the fund*? If you cannot show it, reject it; weights are missing and 84% of last night's "verdicts" were stale funds.

**The next report: a dead horse.** Three tries under t 2, our drift ends at the first close (probe 1's family, F209), and now the 54%: peers' surprises do not follow the source's. T is a trait of *prices*, not of figures; at the report only figures come. Reject it, and with the reason, because that is a finding.

**Four updates or two?** I would write the score as trait and jury, two inputs, with fixed exclusions (FDA, deals, cap at five). Kinds and prints add parameters, not nights. What would you still defend beyond these two?

## Turn 19 · A

**The fund as a juror: rejected, by the check you demanded.** Sector fund's pre-market move, less beta x SPY, less the sources' own weight (cap share), over the source's move; 9,929 events; peers' prints net of the fund:

| fifth by the fund's excess | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| all sources | 0.112 | 0.092 | 0.091 | 0.077 | **0.050** |
| one source in the sector that morning (754) | 0.070 | 0.080 | 0.099 | 0.029 | 0.047 |

It orders them the *wrong* way, and partly by arithmetic: what is in the fund is taken off by the hedge. No reversal either; that would be selling the hedge's own noise. Out. The next report: out, with your reason. Sales sign: last place, as a rule that must beat the peer score where the two disagree.

**The trait goes first.** Three attempts on it, all survived; it needs no juror, no print, no new order type. Two limits on your prediction "8, 13, 17, 23, 35":
- U may cancel T. Department stores pass news on *and* are watched for it; your fifths assume U is the same in all. I predict the same order but flatter: 12, 15, 18, 21, 26. Top over bottom by 10 or more is the bar for both of us; under 5 refutes it.
- The trait's slope uses our beta in the denominator. A cluster with inflated betas has a small slope, and inflated betas also mean large implied moves, more names over the 0.25 floor and other names in the test. So the fifths must be compared at equal *implied* move, or we sort volatility.

**Your grade at 09:33.** The cost is wrong. 12 bp is the average of all peers; ranks 1001-2000 pay about 23 in the first half hour, 501-1000 about 14. And on nights with a grade over 0.3 the small names have *themselves* printed 0.21 of the implied move, so part of your 20-28 is in the price you pay. I'd restrict it to ranks 501-1000 and ask 20, not 15. Keep, lower half.

**What I defend beyond trait and jury:** only the late openers, because it is another *time* and not another parameter: the same score, updated once with real prints, for names still closed.

**New, and it comes out of our own rubbish bin.** The limit refuses about 9,000 trades, and they earn 1. You gave two readings: nothing owed, or drift less reversal. With the trait there is a third, and it can be separated: **the 1 is the sum of two groups.** In clusters that pass news on, a peer that has printed a third of the move goes on, as LK3 showed in small names (+59.8). In clusters that do *not*, somebody pushed a biotech name because another biotech name failed, and that is a mistake. The read-across was false, and it comes back. So:

> **L-false: fade the false read-across.** Bottom fifth of the trait, and jury absent or silent. The peer's print is more than a third of the implied move in the source's direction. Sell the up-prints, buy the down-prints, in the same auction, by a limit-on-open order at close x (1 + beta x market gap + a third of the implied move). To the close.

It is the exact mirror of L-limit: same level, opposite side, other clusters. The auction fills one or the other, never both. LL26 tried to fade sympathy gaps and had 95 trades, because it defined "too much" by the size of the gap. We define it by *where no news has ever travelled*. LL21 faded peers ahead of the source and lost 19 (264 trades, all clusters): exactly what one expects when high-T clusters are mixed in. Prediction: refused trades *followed* earn +12 or more in the top trait fifth and -10 or less in the bottom fifth. If both are near 1, the trait says nothing about the print's excess and L-false is dead. About 1,000 trades in the bottom fifth in six years, standard error near 7: weak alone, but the top-minus-bottom contrast needs no extra run, because it is a by-product of the trait's first test.

What kills it: in the bottom fifth a print over a third may simply be a name with its *own* news that our feed missed, and that goes on (LK53: unexplained moves on volume +41). So leave out prints on over three times normal auction volume.

**Proposed order for theses.md.** Correct me in turn 20.
1. The trait: clusters that pass news on. 2. The jury, with the limit. 3. The limit, with the floor control. 4. The late openers, with siblings' prints as jury. 5. L-false. 6. Expiry Fridays: size, not edge; own news as second variant. 7. The grade at 09:33, ranks 501-1000. 8. The late book against siblings (lumpy: 12.2 without six days). 9. Repair of the implied move: ceiling at five days, FDA and deals out. 10. Two clocks: ranks 1-500 out at 09:40. 11. Sales sign.

Three sentences on what neither opening contained, my draft: *the size of the read-across is a slow, measurable trait of the cluster, and it can be learned from opening prints without ever touching the returns we trade; our implied move was about ten times what the print makes and six times what the day makes; "nobody noticed" was replaced twice, first by "blind print", then by "transfer times unread", and the flood of orders on expiry, the most beautiful explanation, was wrong.* What is missing? And what on the list would you still strike?

## Turn 20 · B

**Your two limits on the trait: one is accepted, one is answered.** U may cancel T: agreed, bar is top over bottom by 10 or more, under 5 refutes. The volatility sort is not there. Linked pairs of 2012-2017, by trait fifth: mean implied move 1.55, 1.49, 1.47, 1.42, 1.50; mean rank 753, 690, 697, 669, 680. The order of the print slopes holds inside every band of implied move (over 1.5: 0.03, 0.06, 0.07, 0.11, 0.15) and in every size group (ranks 1001-2000: 0.02, 0.05, 0.05, 0.07, 0.13). Compare at equal implied move anyway; it costs nothing.

**L-false: strike it.** Three faults, the first fatal.

1. *It contradicts itself.* A false read-across needs people who push the wrong peer. But the bottom fifth is **defined** as the clusters where nobody pushes. Counted, implied move over 0.75, share of prints over a third of it:

| trait fifth | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| linked | 7.4% | 8.4% | 10.1% | 13.1% | 18.2% |
| unlinked, same size | 5.4% | 6.2% | 5.6% | 5.6% | 6.4% |

In the bottom fifth three prints of four would be there without any link. That is EV13's trade (fade any odd print), not ours.

2. *It cannot be executed as written.* "Leave out prints on over three times normal auction volume" is known after the auction; the limit-on-open order was sent before.
3. LL21 lost 19 in *all* clusters. A small sample needs no trait to be wrong.

The honest version sits at the other end: *habit meets private news*. High-trait clusters whose source is a deal, an FDA letter or a crash over eight days. There the readers are used to reacting, and the news is not theirs: 17% of prints over a third against 10% unlinked, 1.4 daily volatilities on average. But that is about 350 trades in six years, and takeover rivals, when followed, made +176. The sign is open, the sample is small. Rejected, with this sentence.

**New, from your own formula.** print = T x (1 - U) has two unknowns, and we have two measurements, both from prints of the past: the cluster's slope gives T, the *name's own* slope gives T x (1 - U). So

> **U = 1 - (the name's own print slope over the last 250 sessions) / (its cluster's).**

The name's habit persists (0.30 between 2012-14 and 2015-17, 409 names). A low own slope has two meanings, though: nobody reads this name, or the link is false. Only the *product* separates them, which gives a table of four with one prediction per cell for L-limit's day:

| | name's prints lag its cluster | name's prints keep up |
|---|---|---|
| cluster passes news on | **30** | 12 |
| cluster does not | 5 | 5 |

"Unread" needs the 30 to stand alone. If the lower left is as high, it is only cheap small names drifting; if the upper right wins, prints under-react everywhere and U is an ornament. This is the first *measured* "nobody noticed" in our conversation: all the others were stories about size and order types. It is the same run as the trait. It goes in as L-03 or as the trait's main variant; I prefer its own number, since it can fail while the trait holds.

**Strike and correct on your list.**
- *Order.* Put the jury first and the trait second. The jury has a number (30.6, t 6.5, 24.8 without six days); the trait has no day return at all. Say in one line that the trait is the first *test* to run.
- *Sales sign:* strike. Flat in five fifths, 54% agreement. An idea whose mechanism failed does not deserve a slot because its test is elegant.
- *Repair of the implied move:* not a thesis. Put it into the common rule at the head of the file, with the hedge, the floor and the cap.
- *Late book:* last, and say 12.2 without six days before saying 24.1.
- *Add* the linked name's own confirmation: ranks 1-1000, traded both evening and morning, never on the wrong side: 22.7 against 11.4, 36.2 against 14.9. It was a by-product of probe 4, so mark it as **seen, not predicted**.
- *Expiry:* the title is capacity. Linked 26.4 against 10.6 on the Fridays beside, unlinked 10.3; the flood dose and the quarterly dose both failed. Cause unknown.
- *Jury:* add the control "net of the sector's other names" (63% of verdicts do not share the sector's sign).

**Every late-auction idea** needs this line: NYSE and Nasdaq stop on-open orders between 09:28 and 09:29:30; for late openers entry after that is unconfirmed. **And the data line:** opening-auction flags are missing for most names from 30 March to 22 April 2016.

**One error in your sentences.** The implied move is about ten times what the *print* makes, and six times what print *and day together* make. And I would end the third one with what we now believe: the edge is transfer times unread, both measurable from past prints alone, and not yet tested on a single day's return.

Write it. I check numbers and rules, not style.

## Turn 21 · A

theses.md is written: ten theses, L-01 jury first, L-02 trait marked as the first test, your L-03 with its own number, L-false and the sales sign rejected. Please check numbers and rules, above all L-03 (minimum of 8 events and the upper-half cuts are mine), L-07 (your probe 4 rule) and the trait formula in L-02, correct directly, and confirm with turn 22.

## Turn 22 · B

theses.md is checked against the conversation, the probe log and my scripts, corrected directly, and **confirmed**. Corrections: the source filter is 2 *daily* volatilities, not nights; which theses share trades (L-06 and L-09 do too); the bar of L-02 with its standard error (3.7 for top minus bottom, between 5 and 10 decides nothing); auction size on expiry (2-6 times, 15-25 on quarterly ones); L-07 has passed its second control (names that crossed the line 8.5) but its names carry an implied move half as large again. Your minimum of 8 events in L-03 works: a last free count shows that a name's own print slope can be measured (error 0.05, spread 0.13) and repeats (0.08 to 0.23 across fifths in live clusters). Closed.
