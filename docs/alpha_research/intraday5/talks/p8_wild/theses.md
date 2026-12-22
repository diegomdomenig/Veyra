# p8 · The wild card: theses

Ten ideas: six new trades and four weights on trades that already exist. Gross and cost are in basis points (bp) per
trade, round trip. Turn numbers refer to `conversation.md`; ids such as LK3 or NE60 to the tables of rounds 3 and 4
(2012-2021).

**Probes.** All eight used, on 2012-2017 only. By the criteria written before each run, one passed (nameless movers, W-01) and
seven did not. W-02 was picked from the results of that same last probe, after seeing them. 2018-2021 has not been looked at for
any idea here and must judge them.

**The three lines worth keeping if nothing else is read**
1. Probe 8: a quiet linked stock drifts about 14 bp from the opening print to the close for every daily volatility of move that
   its neighbours imply. It is the same with a public reason (13.9) and without any (14.0).
2. A count without returns: after a neighbour's *results*, the peer's own next report agrees with the move. After a move
   *without a reason* it doesn't, as far as we can see.
3. Marks of machinery that anyone can see in the prices (orders waiting at whole dollars, the pile of lows at -10%) are
   real, and they pay nothing.

## Definitions

- **Implied move** (`y`): the peer's 60-session beta to the source x the source's pre-market move (net of SPY, 09:25), in daily
  volatilities of the peer; the mean over its sources (`_night4.join`, `_night4.total`). One **unit** is one daily volatility.
- **Quiet peer**: member of the top 2000, no news, filing or rating of its own since the last close, no results that night or
  a session before (`_night4.quiet`), less than a third of the implied move made by 09:25.
- **Two graphs**: source and peer are linked in at least two of five graphs: 10-K text (`tnic3`), shared analysts (`cover`),
  named together in news (`news_bz`), shared 13F holders (`own13f`), return correlation (`corr`); the source's fifteen closest in each (`N.K`).
- **Common trade**: decision 09:25, `|y|` at least 0.25, sign of `y`, market order in the opening auction, exit in the closing
  auction, hedge the peer's sector fund at beta. The code of probe 8 is `r8.py` in the pair's scratch folder; it is short
  and has to be copied before that folder is cleared.

---

# New trades

## W-01 · Nameless movers: the neighbour moved and nobody knows why

**Story.** Every peer trade of rounds 3 and 4 starts from an event: a report, a story, a rating. Our code throws away the stock that is
3% up before the bell with nothing on file. But the peer's price seems to follow the *size* of the neighbour's move and not
its reason, as if a rule of thumb (beta to the group) were applied late. Then moves without a reason must work as well.
On the other side are orders in the peer's opening auction from people who look at their own stock, see no news, and see
none on the neighbour either. It may last because there is no headline to trigger anyone.

**Rule.** *Source:* top 2000; pre-market move beyond 1.5 normal nights against SPY **and** against its sector; pre-market volume at
least normal; since the last close no story, release, 8-K, rating, offering, 13D or insider form; no ex-date. *Peers:* two graphs or more, quiet.
Common trade.

**Control that refutes it.**
1. *The row without a link, first of all.* Same sources, targets redrawn inside the sector (`_night4.redraw`), at equal implied move. If
   it also pays near 14 per unit, W-01 is struck out, and W-03 with it. For sources *with* a reason this row exists: 1.3 per unit
   for random names and 3.6 for the next in size, against 13.4 for linked ones (LK3, ten years; the implied move counted on 2013 and 2016 only).
2. *Days with fewer than 20 nameless sources,* equal weight per day (75% of the trades; 213 of 247 trading days in 2013, 221 of 244 in 2016). Under 5 bp there: it is sector funds hedging badly on macro mornings.

**Variants.** (a) as above; (b) a pre-market minimum of $250,000 for the source; (c) three graphs; (d) shorts and longs apart.

**Probe 8.** 9.4 (t 6.4, 38,039 trades, 6 of 6 years positive, 8.0 without the six best days), cost 4.6. Longs 6.3, shorts 12.9. By year: 0.1, 4.7,
10.8, 14.1, 15.6, 9.5. Next close to close: -0.8. The criterion was 8.

**Counts (2013, 2016).** About 6,300 trades a year; 8-10% of them are also in the list with reasons, 6-8% in NE60's, the rest are new. About 95% of the
sources never get a reason: 4.3% and 3.3% have an event later that day, against 2.8% and 2.4% for any member. **They come in crowds:** the
twenty busiest days hold 22% (2013) and 37% (2016) of the sources and 21% and 26% of the trades. So it is far fewer
bets than trades, and how far its daily profit correlates with NE60's isn't known.

**Weak spots.** Half of the sources trade under $50,000 before the bell, and one odd print can make a "mover". Almost nothing in 2012.

**Expected** 7-10, cost 4.6. **Capacity:** that of LK3's names, small per name, about 25 a day. **Data:** have.
**From:** the talk. A's sentence "the size, not the reason" (turn 11), the meaningless source (A 13), the source without event (B 14), alone against
its sector (A 15), result (B 16). **Nearest tested:** LK3, LK48 and NE60, all of which need an event. LL22 proposed pre-market leaders for 09:35; we found no
result for it.

## W-02 · Signed prices: the second day after a bid or an offering

**Story.** A normal neighbour's move is worked off by the close (next day 0.6). One kind went on for a second day: bids and offerings. Somebody
who knows the business has put a price on it: a buyer pays 30% more, a board sells its own shares at this level. That is an
opinion about the group, and whoever applies a beta doesn't read it.

**Rule.** *Source:* overnight, a takeover target that jumped over 10%, or a company that fell on an offering (424B or offering story), beyond 1.5 normal
nights. *Peers:* two graphs, quiet. **The thesis is day two:** enter in the closing auction of the first day, leave at the next close,
sector hedge. Day one is W-01's slope and belongs to the common trade.

**Control that refutes it.** Peers of *any other* source with an implied move over 1.5 units, same close to close. There are 1,537 (2013) and 2,575
(2016) such trades. The signed sources imply 1.99 units on average, the others 1.02, so "signed" may only mean "large". If large ones pay 12
on day two as well, the story is wrong and the rule becomes a rule on size.

**Variants.** (a) bids alone; (b) offerings alone (three quarters of the pairs); (c) both days, from the opening auction; (d) bids with a stated price or premium (411 of 907 merger
filings in 2012-21): sort by premium. A's bet: bids live, offerings die.

**Probe 8.** Day one 23.7 (t 4.6, 4,086 trades, 6 of 6 years; 11.9 per unit). **Day two 12.5 (t 2.5, 4,062, 5 of 6 years, 7.4 without the six
best days)**, cost 5.6. **Found after the fact, as one of three kinds.** We had predicted the opposite: that these peers would give the move back.

**Kill:** under 5 on day two in 2018-2021. **Expected** 5-10 on day two, cost 5.6. **Capacity:** about 700 trades a year. **Data:** have.
**From:** the talk (B 14 for the class, B 16 for the story, A 17 for the control, B 20 for the reduction to day two); it replaces A's IPO idea (turn 11).
**Nearest tested:** LK69 (three smaller rivals of a target: 152 trades, 34.4, t 0.4) and LL49 (offerings of cash burners).

## W-03 · What a quiet stock should be worth, given everything that moved

**Story.** If every unit of implied move pays the same whatever its source, we shouldn't pick the best link but combine *all* movers.
The average we use now is wrong: three drillers up 3% are one piece of news seen three times, and a bank and a driller are two. The
other side is the same as in W-01. A statistician has the formula (prices that are not quoted at the same time). What he may not have
is the measured fact that the opening auction makes only about 5% of the implied move, and a further 7% follows by the close.

**Rule.** 09:25. Movers `S`: all top-2000 names beyond 1.5 normal nights, with or without event. Quiet names `Q`. Covariance of daily
residuals over 250 sessions, kept only for pairs linked in at least one graph, shrunk by half to the diagonal. Expected move
`E = C(Q,S) x inverse(C(S,S)) x r(S)`, in daily volatilities. Trade `|E|` at least 0.25 where less than a third is made: common trade.

**Control that refutes it.** (1) bp per unit by number of sources (1, 2-3, 4-9, 10 or more). A right expectation has the same slope
everywhere. If it falls with the number, the extra terms are noise. (2) The same matrix with links redrawn in the sector. (3) It
must beat LK48 (24.3, best twenty a day) at the same number of trades. (4) If W-01 falls to its first control, this falls too.

**Variants.** (a) sources with a reason only; (b) all sources; (c) all covariances without the graphs; (d) shrinkage 0.25 and 0.75.

**Probe:** none. **Expected** 10-15 per unit, on more trades than any peer rule now; cost 4.5. **Capacity:** as LK48, more names.
**Data:** have; two or three days to build. **From:** the talk (B 16 the sum, A 17 the repair, B 20 the place in the list). **Nearest tested:**
NE60, which adds the moves of event sources with a crude weight. Pair 1 works on the same peers: merge.

## W-04 · The rehearsed filing

**Story.** The number of an EDGAR filing is a counter for each login. A company that files for itself leaves gaps, and the skipped numbers are
test submissions and letters that are not public. Many skips just before an 8-K mean it was practised: to the company this one matters.
Readers of the 8-K see an ordinary form. It lasts because the sign sits inside the key of the document and in no data field.

**Rule.** Companies that file under their own login (about 1,900 a year); 8-K without item 2.02, accepted between 16:00 and 09:20; at least 4
numbers skipped since the company's last filing *that was public then* (leave out letters released later); pre-market move over half a normal
night. Enter in the opening auction with the pre-market move, exit in the closing auction, sector hedge.

**Control that refutes it.** The same form, the same size of pre-market move, 0 or 1 skipped. Second: skips shuffled among the
company's own filings. **Kill:** not 10 bp better than the 0-1 group.

**Variants.** (a) as above; (b) skips over twice the company's own two-year median; (c) with results, apart: 20% of results 8-Ks have 4 or more
skips, about 6% of the others; (d) next close.

**Counts.** 591,815 self-filed filings 2012-21; gap 0 in 42%, 1 in 33%, 10 or more in 1%; 99.7% in time order. Overnight 8-Ks with a large gap: 4,564 in 2010-17, two
thirds with results. So about 200 a year without results, and half of those move enough.
**Expected** 0-20, wide open; standard error near 10 on ten years. Cost 5. **Capacity:** good, any rank. **Data:** have.
**From:** both openings had the counter (A1, B8); the split into letter and rehearsal is A 3, the rule B 20. **Nearest tested:** none;
the 8-K families of round 3 read the item and the reaction, never the number.

## W-05 · The hedge that has to be bought back: convertibles and their warrants

**Story.** (1) A convertible that settles in cash is paid by the average price over a printed window, usually 20 to 40 sessions before
maturity. Its holder is short the stock and buys back a slice each day at the day's average price. (2) If the company had bought a call spread, the bank
that holds the *warrants* is short stock too. They expire in daily slices for 60 to 100 sessions, starting about three months after the
note. In the first window the bank sells against the holder's buying, in the second nobody stands against it. The seller to both is an
ordinary market maker who sees a buyer that never stops and doesn't know the calendar. The dates are fixed years ahead.

**Rule.** *Window one:* notes **without** a call spread, stock 20% above the conversion price. *Window two:* notes **with** one, stock above the warrant
strike. On every session of the window: buy in the opening auction, sell in the closing auction, sector hedge.

**Control that refutes it.** The nights of the same dates must be empty; notes out of the money, too; and crosswise: notes with a call spread are
silent in window one and loud in window two.

**Variants.** (a) window two alone; (b) window one alone; (c) planned daily slice over 10% of normal volume; (d) entry 10:00.

**Counts (B 20).** The 8-Ks on disk begin in 2012, so five-year notes give windows from 2017 on. 618 issues found, 423 with terms, 176 usable, 45 in the money at window one, **20
of them without a call spread; 14 with warrants above the strike.** That is 800 and 1,100 stock-days on 34 notes, a standard
error of 6-7 bp before clustering by name. All of it is a crude reading: the month of maturity was not parsed (prices taken in April and October of
that year), and nobody has checked a single note by hand.
**Expected** 10-30 if it exists; only an effect above 15 can be seen. Cost 5. **Capacity:** not counted; few names, many days each.
**Data: partly missing** (from 2017 have; before, 8-Ks from EDGAR, free, still to be fetched; terms to be parsed). It is the only entry that lacks data.
**From:** the talk: window one A 9, window two B 10, counts B 20. **Nearest tested:** CF11 (the *issue* day). PF18 is daily hedging without a
date. Pair 4's E-04 is again the issue day.

## W-06 · The insider's round number

**Story.** Somebody who buys for show writes a round number: ten thousand shares, or up to the holding the board asks for. Somebody who wants the
stock buys what he can get. Both arrive as the same purchase on Form 4, and all our insider trades hold them as one.

**Rule.** EV111 (purchase filed overnight, market order at the opening, to the close). *Gesture:* the shares held **after** the trade are a multiple of 1,000,
or the amount is 0-1% above a multiple of $50,000. *Want:* all others. Buy the second group only.

**Control that refutes it.** Compare inside thirds of dollar size and of price: a $4 stock is bought by the thousand, a $400 stock isn't. The difference must
hold inside them.

**Variants.** (a) shares held after; (b) shares bought; (c) dollars; (d) directors and officers apart.

**Counts (2012-17, 25,036 purchases over $20,000).** Shares bought are a multiple of 1,000 in 49%, of 5,000 in 31%, of 10,000 in 19%. Round holdings not counted yet.
**It can only be seen if the difference is 20 bp or more** (standard error about 8 on ten years). Test it once, on all ten years, and don't
search. **Expected** want 35, gesture 20; cost 4.8. **Capacity:** as EV111. **Data:** have. **From:** the talk (A 13; shares held after, B 14).
**Nearest tested:** EV111 (28.1, t 7.0), sorted there by dollars and role only.

---

# Weights on trades that exist

## W-07 · True and untrue followers: an exit by kind of source

**Story.** Do the neighbours' moves say something true about the peer? Ask the peer's own next report. If the source moved on results, the peer
later beats more often after "up" than after "down". If the source moved without a reason, we can't see a difference. But both pay the same on the
day. The first looks like news, the second like pressure on the group, and pressure may have to be given back.

**Count (no returns; 2013, 2014, 2016, 2017; next report within 45 sessions; one vote per report):**

| kind of source | peer reports | beats after "up" | after "down" | difference | t |
|---|---|---|---|---|---|
| results | 10,451 | 70.2% | 66.1% | **4.1 points** | 4.5 (3.7 by whole mornings) |
| results, random name of the sector | 14,197 | 67.0 | 65.9 | 1.2 | 1.5 |
| rating, guidance, drug story | 8,381 | 68.6 | 69.1 | -0.5 | -0.5 |
| offering or bid | 1,481 | 66.6 | 63.9 | 2.7 | 1.0 |
| nameless | 9,496 | 68.1 | 67.3 | **0.8** | 0.9 |

*Not a matter of horizon (B 20):* with the next report within 15 sessions the difference is 3.3 points after results and -2.3 after nameless
moves; later than that, 4.4 and 1.5.

*Limits.* Results less nameless is 3.2 points, 2.5 standard errors. Nameless moves are also a third smaller (0.67 against 1.02 units), so at
the same truth per unit one would expect 2.7, not 4.1: 0.8 is about two errors below that. Estimates may have been
raised in the meantime, which hides truth.

**Rule.** Peers of nameless movers: always out at the close. Peers of results: may stay for the next close and up to ten sessions, if the book
wants to save trades. **Not a trade by itself:** the nameless morning took about 0.12 x 0.67 x 200 = 16 bp, so 16 is the most it can give back.

**Control that refutes it.** Sessions 2 to 10 of the two kinds, side by side. If nameless peers don't give back at least a third (5 bp) more, the
exit makes no difference. The standard error will be near 6, so only ten years can say anything.
**Variants.** (a) out at the close against held for 5 and for 10 sessions; (b) results split by the sign of the source's surprise.
**Expected:** 0-5 on the trades held. **Cost** none. **Capacity** as the trades it weights. **Data:** have. **From:** the talk (B 18's question, A 19's
count, B 20's ceiling). **Nearest tested:** LK3 "next close" (23.5 against 21.9), never by kind.

## W-08 · The machine that prints the opening

**Story.** Nasdaq computes all openings at 09:30:00. On the NYSE a person may wait and quote an indication. He should have the neighbours' news in the price
already; the computer has only the orders that were sent.

**Rule.** In every peer trade, weight by the listing exchange: Nasdaq 1, NYSE as estimated. Exchange as known that day.

**Control that refutes it.** bp **per unit of implied move** by exchange, inside thirds of rank and inside sectors, over the ~110,000 trades of probe 8. And the split
must sit *in the auction*: from 09:25 to the print the NYSE stock has to go further, and both must earn the same from 09:25 to the close. If its opening
step is no larger, it isn't the person at the post.

**Probe 5.** NE60 on NYSE names 6.5 (t 7.0, 48,770), Nasdaq 11.3 (t 7.8, 37,509); Nasdaq ahead in 5 of 6 years. **But** Nasdaq names move 1.27 times as much, so
3.1 of the 4.8 remain, about 1.9 standard errors. A hint, no more.
**Variants.** (a) all peer trades; (b) names that changed exchange (39-62 a year, some of them label noise: about 1,000 trades, too few to refute anything).
**Expected** +1 on the book. **Cost** none. **Capacity** unchanged. **Data:** have. **From:** the talk (B 12, B 14; units A 15).
**Nearest tested:** none splits by exchange. LK3 is split by rank, and it may be the same thing.

## W-09 · Months nobody has seen, only where two graphs agree

**Story.** A report that covers months the peer hasn't reported yet can tell something about the peer. One that covers the same months can't.

**Rule.** New months = source's quarter end less the peer's last reported quarter end. In LK3 and LK48 weight pairs with one or two new months 1.3 against 1 for none.

**Probe 3: not passed.** Two graphs: no new month 12.3 (t 6.9, 10,888), one or two 16.5 (t 7.9, 8,926); asked for 5 more, got 4.2. With the peer 25-60 days past its own
report: 11.7 (675 trades) against 16.7 (4,795). One graph: 4.3 against 3.7, nothing. By year the gain falls from 17 to -9.
**Control that refutes it.** The same comparison at equal days since the peer's report and equal implied move, on 2018-2021. Under 3: drop it.
**Variants.** (a) weight 1.3; (b) results of off-cycle companies only.
**Expected** +1. **Cost** none. **Capacity** unchanged. **Data:** have. **From:** B 8; clean cell and "times agreement" A 9.
**Nearest tested:** LK43 (order of the report in the season).

## W-10 · A waiting order for the session's fallers

**Story.** PF45 buys stocks that fell 8% in the session, at market, and pays 13 for it. Sellers in a hurry will also sell to an order that is already there.

**Rule.** Stock opened above -7% and is within 2.5 points of the level: buy limit at -9% from the last close, good until 15:30; out in the closing auction; sector hedge.

**Probe 2** (made for another idea, the pile of lows at -10%, which failed). Limit at -9.0%: **27.1 (t 3.6, 10,571), cost 4.1**, 17.9 without the six best days, 2012 negative. At -10.1%: 21.5. At
-11.2%: 17.2. At -12.5%: 6.1. PF45 at market: 44.6, cost 13.4 (without news, ten years, so not the same trades).
**Control that refutes it.** PF45's own events, no news, 2018-2021: net of cost, limit at -8% against market order. If the limit isn't better net, drop it.
It fills most when a fall is worst, so read the worst twenty days as well.
**Variants.** (a) -8%; (b) -9%; (c) only without news at the time of the order.
**Expected** 20-25, cost 4, against 31 net for PF45: **better per dollar of cost, not in total**. **Capacity** small, the fill is passive. **Data:** have.
**From:** A 7, by accident; the note is A 9. **Nearest tested:** PF45, F98.

---

# For the daily library (true, but not intraday)

- **The hidden letter.** A jump of the counter before a dull form (Form 4). The chance that a letter to the SEC, public only later, sits in the gap is 0.05% at 0-1 skipped and
  about 20% at five or more. Horizon: weeks. (A1 and B8; A 3)
- **The missing sale.** In companies whose insiders normally sell after results (6 of the last 8) and don't this time, a material agreement follows in days 18-60 in 15.2% against 10.4%
  (same company +3.8, SE 0.8), a merger agreement in 1.07% against 0.34%. But only 12 of 38 were targets: worth about 7 bp in six weeks. (A2; count B 20)
- **The loss that leaves the P/E.** Twelve-month earnings turn positive because a bad quarter drops out: 1,368 cases in 2012-21, 274 known a year ahead. Screens reload the next day. (A 9)

# Rejected

| idea | why |
|---|---|
| A whole dollar in the way of the print (A 3) | the pile is real (3.38% of opening prints end in .00, 0.85% in .37 or .63), the trade isn't: 12.5 against 11.9 |
| Caught on the dollar; levels untouched for 20 sessions (B 4, A 5) | 4.0 against 2.7; 12.4 against 13.6 for odd cents |
| Going with the break of an old dollar (A 5) | same wall, no reason why odd cents would differ |
| Bid under the -10% trigger (A 7) | 1,654 lows just below -10% against 1,117 just above, but 21.5 where neighbours average 22.2 |
| Short selling throttled at -10% (B 6) | the short share doesn't change across the line (41-42%) |
| Late openers follow their peers (B 12) | 8.7 against 6.8 for names that opened on time; 8 more were asked. A convenience at best, 1.4 and 1.6 in 2016-17. Pairs 1 and 5 have versions |
| Peers of a 14-week quarter (A5, B 8) | calendar explains the move 2.5, hides it 2.6, normal quarters 10.1; odd, may be the season |
| The IPO priced outside its range (A 11) | 4.2 on 2,077 trades, 15.3 *inside* the range; two forces against the sign (B 12) |
| The half cent (B 10, A 11) | -23.7 against the word, one good year of six; the control itself moves by 19 |
| Monthly reporters (B 10) | 13.3, but 3.3 without six days; drillers on moving oil |
| Fading peers of meaningless movers (A 13, B 14) | they go on (+12.5), see W-02 |
| Limit at a share of the implied move (B 18) | pair 1 has probed it, L-04 (a third of the implied move): 18.4 against 15.6 at market; limit at none of it 17.2. Use theirs |
| Selling the overshoot at 09:31 (A 17) | the auction makes 5% of the implied move, never 80% |
| Ghost peers, links that ended (A 15) | 500-670 faint pairs a year; without beta our own rule never picks them |
| Shape of a secret, own only at night (A2) | silence is informative but worth 0.2 bp a night; two signs together 98 cases |
| Nameless mover in a company whose insiders are silent (B 20) | 355 upward cases in six years; an agreement within 30 days in 10%, against 8% where insiders sold: the move adds nothing to the silence |
| Employees locked in by a plan change, 8-K 5.04 (A 17) | 25-48 a year, can't be seen |
| Holders' clock (A3) | West Coast holders have 9% of the median stock; the fallers' volume shows no scheduled crowd |
| Volume echo after 21 sessions (A8) | 73,592 spikes, no step |
| Frenzy epidemics (A6) | 28 sessions with four cases in three years |
| Cash account's echo (B4) | the lag didn't move when settlement did |
| The insider's own print (B 6) | found in 3-5% of purchases |
| Filings prepared early; new agent announces a deal (B 2) | order follows time in over 95%; 14.8% against 12.8% |
| Density of old volume (B1) | a proxy for cost basis and volatility, replaced by the dollar test |
| Volatility window, 52-week high that ages out, ticker change, quiet period, holidays, CEO grants, six-month rule, buyback cap, 31st day (both openings, B 8) | a good quant has them (turns 9-10) |
| West Coast executive asleep (B10) | dropped with the holidays, never counted |

# What the conversation found that neither opening contained

A linked stock follows the size of its neighbour's move and not its reason, at about 14 bp per unit, and that opened a class of sources that all our peer rules had thrown away (W-01 to W-03). The same money comes from two different things: after results the peer's own next report bears the move out, after a reasonless move nothing we can measure does (W-07). And both openings looked for strange *places* in paper and rules, where six true facts about prices, words and calendars earned nothing: what moved results was a new question put to the peer trade we already had, so the wild card has mostly deepened one old bet and has found little that is independent of it.
