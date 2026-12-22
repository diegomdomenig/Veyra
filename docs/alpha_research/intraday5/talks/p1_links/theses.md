# Pair p1_links: linked companies. Ten theses

All probe numbers are 2012-2017, gross basis points per trade / t / number of trades. "w/o 6" is the mean without the six
best days. The 8 probes are used up. No return of 2018-2021 was looked at for any new idea. Tables of rounds 3 and 4
(2012-2021) are quoted by thesis id.

**L-01 to L-05 are one trade, not five.** They are choices inside the same 47,859 trades (L-05: the names that open late),
so their results must not be added up. L-06 is the same trade on 12 mornings a year and L-09 the same entries with another
exit. Only L-07 (evening sources, wider rule), L-08 (after the open) and L-10 (no source at all) hold trades of their own.

**The first test to run is L-02**, because it is decided in one run and nothing in it was chosen on a return. L-01 stands
first in the list because it has a number and L-02 does not.

## The common rule (used by L-01 to L-06, L-08 and L-09)

- **Source.** Overnight event, residual move against SPY by 09:25 of at least 2 *daily* volatilities (`_night4.pairs`, `|zd| >= 2`;
  the function itself asks for 1.5 normal nights, `zn`).
- **Peer.** Top 2000, linked by at least two of the eight graphs (`n >= 2`), quiet itself (`ok`: no news, no results).
- **Implied move.** `y` = 60-session beta x source's residual move, in the peer's daily sigmas, averaged over the sources
  with weight `n` (`N.total`). Trade when `|y| >= 0.25`, side = sign of `y`.
- **No filter on the peer's own move.** The limit does that work (probe 6 was run without the filter).
- **Hedge.** Sector fund, beta clipped to 0-3, entered in its opening auction, closed with the peer.
- **Exit.** Closing auction of the same day, unless stated.
- **Repairs of the implied move, not yet in any probe:** count at most 5 normal days of the source's move; leave out deals
  and FDA letters. Reason: the share of the implied move that the peer's *print* makes falls from 0.18 (source 1-1.5) to 0.10
  (3-5) and 0.04 (over 8); by event it is 0.08-0.12, but 0.035 for deals and 0.013 for FDA. That is no *common sign*, not proof
  of no transfer (turns 15-17). Run the common rule once with and once without them. If the excluded trades earn as much as
  the rest, take the repairs out.
- **Data fault.** Opening-auction flags are missing for most names from 30 March to 22 April 2016, and 20-day auction norms
  are wrong until mid-May 2016. Leave those days out wherever a print or a norm is used as a signal. The probes were run
  before this was known, except the flood dose of probe 8.
- **Order times.** NYSE and Nasdaq stop on-open orders between 09:28 and 09:29:30, so signals are taken at 09:25. For names
  that open late, entry of an on-open order after that time is **unconfirmed** (see L-05).

**Capacity, used below.** Median opening auction of linked names: ranks 1-500 $1.4m, 501-1000 $0.28m, 1001-2000 $0.08m. The mix
of trades is about 45 / 25 / 30%. At 5% of the auction, 32 trades a day carry roughly $1.1m a day. This is an estimate.

---

## L-01 The jury: siblings that already trade say whether tonight's news travels

**Story.** A source reports overnight. Some linked names trade before the open, most do not. If those that trade have moved
with the source, the read-across is real tonight; the closed ones open too close to yesterday's price. On the other side are
holders and market orders in a small auction who look at their own name and see no news. It lasts because the evidence is
spread over other tickers and because each auction is small.

**Rule.** Common rule. Jurors: other linked peers of the same sources, quiet, with a pre-market trade by 09:25, at least
three. Verdict = slope through zero of the jurors' moves (against the sector fund, in sigmas, clipped at 5) on their implied
moves. Trade when verdict > 0.3. Order: limit-on-open at `close x (1 + beta x SPY's pre-market gap + y x sigma / 3)`. Exit close.

**Refuted by.** The verdict net of the sector. In 63% of the verdicts over 0.3 the sector's other traded names do not agree;
on average the siblings stand at +1.33 normal nights and the others at +0.17. Take the mean of those other names (quiet, traded,
at least five) off the jurors' moves. The edge must sit in the 63%. If the 37% where the whole sector moved earn as much, this is a sector trade.

**Variants.** (a) verdict net of the sector's other traded names; (b) target itself untraded by 09:25; (c) verdict 0-0.3 at
half size, below 0 none; (d) jury and trait (L-02) together.

**Probes.** With the limit and the slope: **30.6 / 6.5 / 2,319, w/o 6 24.8**, cost 5.2; long 22.5, short 38.6. First version
(median, market order): over 0.3 24.6 / 5.2 / 2,512; 0-0.3 20.3 / 6.6 / 8,129; below 0 10.7 / 3.0 / 4,611; target untraded
28.8 / 4.8 / 1,659. A jury drawn from the sector: 17.9 / 1.1 / 371, too few to decide. The repair was made after the first
version had been seen.

**Expected.** 20-28 gross, cost about 5. **Capacity.** About 390 trades a year; $50,000 to $60,000 a day on average.
**Data.** Have. **From.** B turn 6; slope, fund and limit by A turns 7 and 13; sector control B turn 16.
**Nearest.** LK3 (three graphs, 21.9) counts links; this asks the linked names. LK42 and LK41 select by words and by source.

## L-02 The trait: clusters that pass news on. FIRST TEST

**Story.** In some clusters one company's news moves the others every time (department stores, insurers, car makers), in others
hardly ever (biotech). This is a slow property of who holds and who values the group. It can be learned from **opening prints**,
never from the returns we trade. The other side is the same as in L-01. It lasts because nobody sees a cluster's history of
read-across in one name's chart.

**Rule.** For tonight's source: the cluster is the source and tonight's linked peers. Take all events of these names as sources
40 to 250 sessions ago, at least five. Trait = sum(print x y) / sum(y^2) over their linked peers, where print = the peer's
opening gap against the sector fund in sigmas (clip 5), less the median print of the sector's quiet unlinked names, and `y` is
capped at 5 normal days. Events count from 1.5 daily volatilities, without deals and FDA; peers with `n >= 2`. No day return enters. Rank the sources by the trait over the past year. Trade L-04 in every fifth.

**Prediction, written before the test.** B: about 8, 13, 17, 23, 35 bp by fifth. A: 12, 15, 18, 21, 26, because the trait may also
mean that these names are watched. **Top minus bottom of 10 or more confirms it, under 5 refutes it.** Fifths hold about 9,500
trades, standard error about 2.7 each and 3.7 for the difference, so 10 is 2.7 standard errors and a result between 5 and 10
decides nothing. Cut the fifths at the quantiles of the year before, not of the whole sample.

**Refuted by.** Flat fifths: then transfer is cancelled by attention (L-03), and the trait only tells where people read. Compare
at equal implied move as well.

**Variants.** (a) size in proportion to the trait instead of a cut; (b) results only; (c) without mining, oil, gas and utilities;
(d) with the jury of L-01 where there is one.

**Evidence: prints only, no returns.** Tonight's print slope by fifth of the old trait: 0.055, 0.079, 0.104, 0.118, 0.143 (7,716 events);
net of the sector 0.04, 0.07, 0.09, 0.13, **0.20** (11,008 events). The same without commodity sectors (0.05 to 0.20) and for results
only. The order holds in every size group and, with two small inversions, in every band of implied move. Mean implied move by fifth is even (1.42 to 1.55).
Department stores 0.23, insurers 0.18, car makers 0.14, shops 0.13. The last 15 sessions order it less well (0.057 to 0.119).

**Expected.** Top fifth 26-35 gross, cost 4-5. **Capacity.** About 1,600 trades a year in the top fifth, $0.2m a day.
**Data.** Have; build one table of cluster slopes (the code of the count, `Btrait.py`, is in a temporary folder; the rule above is complete).
**From.** The talk: A turn 17 (found while testing something else), B turn 18 (three attempts to kill it), turns 19 and 20.
**Nearest.** LK41 (bellwethers 14.7 against 6.3) learns the source's influence from *day* returns; this uses prints and the whole cluster.

## L-03 Unread names in live clusters: the name's prints lag its cluster's

**Story.** A print shows transfer x (1 - unread). The cluster's slope measures transfer. The name's own slope measures the product.
So "nobody reads this name" can be **measured**: its prints lag those of its cluster. The other side is the few holders in that
auction. It lasts as long as the name has no reader: a name's habit of making over a third of the implied move in the print has
a correlation of 0.30 between 2012-14 and 2015-17 (409 names).

**Rule.** L-04, plus: own slope of the name as a peer over the last 250 sessions, up to 5 sessions ago, at least 8 events, print
measured as in L-02. Unread = 1 - own slope / cluster trait, clipped to 0-1. It is defined only where the trait is in its upper
half. Trade upper half of the trait and upper half of unread.

**Prediction for the table of four:** cluster passes news on and the name lags **30**; passes on and the name keeps up 12; does
not pass on 5 and 5.

**Refuted by.** The other cells. If lagging names in *dead* clusters earn as much, these are only thin small names that drift. If
names that keep up earn more, prints under-react everywhere and "unread" is an ornament. L-02 can hold while this fails.

**Variants.** (a) within ranks 1-500, 501-1000 and 1001-2000 separately, since lag and size go together; (b) own slope shrunk
towards that of its size group; (c) product trait x unread as size.

**Evidence: prints only, counted after the talk (B).** The slope can be measured: 69% of the trades have at least 8 past events (median
16; 86% with 500 sessions), its error is 0.05 against a spread of 0.13 between names. And it repeats: tonight's print slope by fifth of the name's own
past slope is 0.08, 0.11, 0.12, 0.17, 0.23 in clusters above the median trait and 0.04, 0.05, 0.07, 0.07, 0.10 below it. So "keeps up"
and "lags" are lasting habits. Whether the laggard is *paid* for it during the day is not known. Two warnings: laggards are smaller (mean rank
700 against 502 in the outer fifths), hence variant (a); and 35% of the names in live clusters have unread = 0, so the upper half begins
just above that. Names whose print makes over a third also tend to have a small implied move (36% under 0.35 sigma, 9% over 1.5): measure
at equal implied move. **Probes.** None.
**Expected.** 20-30 gross if it holds, cost 5-7. **Capacity.** Lower than L-02, tilted to small names; perhaps $0.1m a day.
**Data.** Have; same run and same table as L-02. **From.** The talk: A turn 17 (formula), B turn 20 (how to measure it).
**Nearest.** LK2 (hidden links 3.4 against obvious 11.6) looked for the unread *link*; this looks for the unread *name*.

## L-04 Limit-on-open at a third of the implied move

**Story.** Most linked peers open close to yesterday's price. A market order also buys those that have opened where they belong.
A limit takes the first and refuses the second, although nobody knows the print in advance. The other side is the opening
auction's market orders.

**Rule.** Common rule. Order at 09:25: limit-on-open at `close x (1 + beta x SPY's pre-market gap + y x sigma / 3)`. Exit close.
The size of the fund's hedge has to follow the fills, seconds after the open; the probe assumes the opening price.

**Refuted by.** Market order, only names with `|y| > 0.75`, no limit. The refused trades have mostly small implied moves. If this
control earns the same per trade at the same number of trades, the limit is only a filter on size.

**Variants.** (a) the control; (b) level at half; (c) without deals and FDA, source capped at 5; (d) peers with no trade by 09:25.

**Probes.** Limit **18.4 / 15.6 / 47,859, w/o 6 17.5**, cost 4.4, long 16.4, short 20.6. Market order 15.6 / 14.0 / 56,869. Untraded
peers: limit 18.9 / 15.9 / 34,570, market 16.6 / 14.8 / 39,407. The 9,000 refused trades earn about 1. Level at none of the implied
move: 17.2 / 10.8 / 19,881, so a ladder of levels adds nothing.

**Expected.** 15-18 gross, cost 4-5. **Capacity.** About $1.1m a day, estimated above.
**Data.** Have. **From.** A turn 1 (opening) and turn 9; control and level from the talk, turns 14 to 16.
**Nearest.** LK3 and LK48 (24.3) enter with market orders and drop names by their pre-market move.

## L-05 Late openers: the same trade in auctions that have not happened yet

**Story.** 12-16% of linked peers in ranks 1-500, 9-11% in 501-1000 and 7-8% below have no opening print by 09:31. By then their
siblings have printed and nothing about the source is a secret. Whoever trades in the late auction gives a price from before
the open. The effect sits **in the print**: three minutes later most of it is gone.

**Rule.** Common rule without the order at 09:25. At 09:31:00: linked peer without a print, not halted for news. Jury = its linked
siblings' **opening prints** of the first minute against the sector fund, at least three, slope > 0.3. Order into the peer's
own opening auction, limit as in L-04 with SPY's opening gap. No print by 10:30: cancel. Exit close.

**Order entry is unconfirmed.** We found an NYSE text from the floor closure of 2020 that says orders are taken up to the auction,
and none for normal days; cancels are refused from 09:29. **Ask the broker first.** If entry is not possible, the order has to be
in by 09:28 without knowing who will be late. That is L-04, and L-05 is dead.

**Refuted by.** The same names three minutes after the print, which must earn much less; and late *unlinked* peers of the same size,
filled in their print, which must earn under 8. If these earn the same, late prints are wrong for everybody and it is L-10.

**Variants.** (a) all late linked peers, no jury; (b) jury over 0.3; (c) print after 09:35 only; (d) with the trait, upper half.

**Probes.** Filled in the print's minute **18.0 / 6.8 / 4,808, w/o 6 15.3**; three minutes later 7.2 / 2.8 / 4,706. The jury version
has not been run. **Expected.** (a) 15-18, (b) 25-30. The engine charges 11.3; if the auction can be reached, about 5.
**Capacity.** (a) 800, (b) 130 trades a year. Small. **Data.** Have; the fill needs live confirmation.
**From.** A turns 1 and 3; sibling prints as jury from the talk, turns 13 and 14.
**Nearest.** F6 fades late prints after they happened (15.3 / 44.0 at cost 14-17); this trades with the source's news and in the print.

## L-06 Expiry Fridays: the mornings that carry size

**Story.** Claimed: capacity, not a better edge. On monthly expiry Fridays the opening auction is 2-6 times as large (15-25 times on the
four quarterly ones), because index options settle on opening prices. If the linked trade earns no less there, it can be done at several times the size on
12 mornings a year. The other side: settlement orders that must trade and have no view. **The cause of the edge is unknown;
both tests of the settlement story failed.**

**Rule.** L-04 on the third Friday of the month, at up to five times normal size, at 5% of the *expected* auction (mean of the name's
last three expiry auctions; the rank correlation with today's is 0.7-0.8). Exit close.

**Refuted by.** Gross in names where we would be over 5% of a *normal* auction. Capacity holds only if these earn at least the
15 of ordinary mornings. Also the Fridays a week before and after.

**Variants.** (a) ranks 1-1000 only; (b) without the four quarterly expiries; (c) **own overnight news** instead of linked news (pool of
NE65, EV111, EV39, NE68), also at larger size.

**Probes.** Market order: 26.4 / 5.4 / 2,606, neighbouring Fridays 10.6 / 2.9 / 4,935. Ranks 1-500: 18.9 / 4.2 / 1,124. Entered at 09:35:
8.5 / 1.9 / 2,502. Limit, **unlinked** names of the same size: 10.3 / 2.2 / 1,335, over our bar of 6, so part of it is not about links.
No dose: names with a large flood in the past 30.8 / 6.4 / 1,073, with a small one 32.1 / 3.7 / 1,252. Quarterly expiries, the largest
floods: 19.1 / 1.3 / 560, w/o 6 -7.2. Own news 51.5 / 5.5 / 1,424, Fridays beside 22.4 / 3.5 / 2,926, sessions 2-4 of a month 43.9 / 8.2 /
4,902: about +16 over the two together, standard error about 10, not proven.

**Expected.** 15-26 gross, cost 4-5. **Capacity.** Median auction on expiry $8.4m / $0.6m / $0.34m by size group: about $6m on such a morning.
**Data.** Have. **From.** A turn 5 (idea), B turn 8 (split by date), the talk to turn 14 (failed dose, capacity).
**Nearest.** CF23 and CF38 fade heavy *closing* auctions (8.1, 7.0); there large auctions are one-sided.

## L-07 Confirmed all night: the linked name itself never traded on the wrong side

**SEEN, NOT PREDICTED.** This is a by-product of probe 4, found when we looked at orders that were not filled.

**Story.** After evening results of a source a linked, well-quoted name trades in the evening and again in the morning, always on
the right side of yesterday's close. A whole night has agreed, yet the auction is met by holders who take the first gain.

**Rule.** Source: results released 16:00 to 17:59, evening move of at least 1.5 daily sigmas against SPY a few minutes later. Peer: quiet, linked
in at least two of the graphs tnic3, cover, news_bz, own13f, corr, `|y| >= 0.25` (this differs from the common rule), ranks 1-1000. It has traded between the source's news and 20:00 and again
between 04:00 and 09:25, and no trade was more than 3 bp on the wrong side of `close x (1 + beta x SPY's move since the close)`. Follow, market-on-open. Exit close, hedge
sector fund. Code: scratchpad `probe4.py`, `p4b.py`.

**Refuted by.** Unlinked names of the same size with the same record of the night (probe 4: 8.2, -5.4, -17.8 by size group; n 723, 105, 60).
Linked names that *did* cross the line earned 8.5 / 2.4 / 3,031 and 13.1 / 1.3 / 627, so this control is passed so far. Open: the confirmed names have
an implied move half as large again (308 bp against 192). Compare at equal implied move; if the gap closes, this is only size of the signal.

**Variants.** (a) line = close without the market; (b) at least 3 separate half hours with trades; (c) morning results as the source.

**Probes.** Ranks 1-500: **22.7 / 4.2 / 1,538** against 11.4 for linked names that never traded that night; ranks 501-1000: 36.2 / 2.8 / 376 against 14.9; ranks 1001-2000: 83.5
with only 160 trades. **A simple version failed**: evening results, ranks 1-500, over a third of the move made by 09:25: 8.7 / 1.5 / 980.
Everything hangs on "never on the wrong side", which was found by looking. So half of it should be expected to vanish.

**Expected.** 10-15 gross, cost 4-5. **Capacity.** 250 trades a year in ranks 1-500, about $70,000 each. **Data.** Have.
**From.** B turn 10 (probe 4). A doubted it in turns 11 and 13.
**Nearest.** LK3 "over a third done": -9.3 in ranks 1-500, with morning sources.

## L-08 Large names grade the news, smaller names pay, at 09:33

**Story.** Large linked names print at 09:30 and are read by everybody. Their prints say whether tonight's news travels. Smaller
linked names have printed in the same minute, less well informed, and go on for some minutes. The other side is
liquidity providers who quote each name by itself.

**Rule.** Common rule for source and peers, no order at the open. At 09:32: slope through zero of the prints of linked names in ranks 1-500 (at
least three) on their implied moves, net of the median print of the sector's quiet unlinked names. If slope > 0.3: at 09:33 enter the
linked names of ranks 501-1000 that have printed and have made less than a third of their implied move. Exit close.

**Refuted by.** Fifths of the slope. The top fifth must earn 20 or more, against about 9 for all nights; under 15 it is dead.

**Variants.** (a) ranks 1001-2000, where the cost is about 23; (b) exit after 30 minutes; (c) with the trait known before the open.

**Evidence.** Prints only: by fifth of the large names' slope the *small* names' (rank over 1000) print slope is -0.02, 0.03, 0.06, 0.14, 0.26 (4,472
events), net of the sector 0.02, 0.03, 0.06, 0.11, 0.21 (3,638). Probe 1, all nights, entered 09:32: 9.2 / 7.5 / 38,775, cost 11.7.
Against it: the small names have already printed part of the move, and signed volume follows the signal only for about ten minutes.

**Expected.** 15-25 gross, cost about 14 in this size group. Likely thin. **Capacity.** About 120 events a year; continuous market, so not bound to the auction.
**Data.** Have. **From.** The talk: A turn 17 (grade), B turn 18 (clock), A turn 19 (size group and bar).
**Nearest.** LK3 at 09:35 (5.4 at cost 11.6), on all nights.

## L-09 Two clocks: large names out at 09:40, small names to the close

**Story.** In ranks 1-500 the whole linked move is made in five minutes; what follows is market risk. In small names the quote goes on
rising all day without signed volume. One exit for both is wrong for one of them.

**Rule.** L-04. Ranks 1-500: exit at 09:40, peer and fund. Ranks 501-2000: exit close.

**Refuted by.** The same early exit in ranks 1001-2000, which must lose half or more of the gross. And the return per unit of
*daily* risk of the large names must rise by a third, after the higher cost of an exit outside the auction.

**Variants.** (a) exit 09:35; (b) 10:00; (c) half at 09:40, half at the close.

**Evidence.** Old table of LK3, 2012-2021: ranks 1-500 11.4 after 5 minutes, 10.3 after 30, 9.5 at the close; ranks 1001-2000 16.8, 33.8, 52.9. So it is
derived from a table that already contains 2018-2021 and cannot be judged on those years as if new. No probe.
**Expected.** Gross unchanged at 10-11 in ranks 1-500, volatility much lower, cost some bp higher because the exit crosses a spread.
**Capacity.** Money is free again at 09:40 for other trades. **Data.** Have. **From.** A turn 1 (opening).
**Nearest.** LK3 itself; only the exit differs.

## L-10 The late book against its open siblings

**Story.** A name without news that opens minutes late opens at a price made by a few leftover orders. Its fair value can be read from the
fund and from its siblings, which are open. We are the other side of a one-sided small auction.

**Rule.** Top 2000, no print by 09:32, no news or release up to then, print by 10:30. Fair gap = beta x sector fund's gap + half of the mean residual gap of the open names
among its ten nearest text peers (at least three open). If the print is off by 1.5 normal nights or more: trade against it **in the print**, i.e. a
limit-on-open order on each side at fair -/+ 1.5. Exit close, hedge sector fund. Same order-entry caveat as L-05, and here everything depends on it.

**Refuted by.** The same without siblings on the *same* names. And three minutes after the print, which must earn little.

**Variants.** (a) fair value from the fund only; (b) 2.5 normal nights; (c) long side only, as the short side was weaker.

**Probes.** **Without the six best days 12.2**; with them 24.1 / 4.0 / 9,306 (long 32.5, short 14.4), modelled cost 16. Fund only: w/o 6 7.8, all 19.3 / 3.3 / 17,810; the
two samples differ, so the gain from siblings is not shown. Three minutes later 5.6 / 1.4 / 16,653.
**Expected.** 10-15 gross, cost 5 (auction) to 16 (modelled). It pays on a few wild mornings. **Capacity.** 1,500 trades a year in thin auctions, a few thousand dollars each.
**Data.** Have. **From.** A turn 5. **Nearest.** F6 (enters after the print) and EV13 (fades any odd print).

---

## Rejected, with reasons

| idea | from | why |
|---|---|---|
| Wait for the source's own print | B1, A | not printed 7.9, printed 9.2; entered at the source's print 5.3 (t 2.2) |
| Source pays for its peers | B | contradicted by NE68 |
| Borrowed announcement premium | B | EV76: 2.8, t 1.1 |
| Second morning; sell to the late; graph learned from events | both | known to any good quant, no edge of ours |
| Rest in the evening at yesterday's close | B | 1.9, t 0.4; the filled earn 11.3, the unfilled 23.2 |
| Follow small peers that already moved | A | 21.6 / 2.8 / 1,503, under the bar of 25 set before; only the filter goes |
| Desk that carries the news holds it back | A | confounded with the size of the event |
| Hostile jury as a signal to sell | B | verdict below 0 still earns +10.7 |
| Evening-confirmed large names, simple version | both | 8.7, t 1.5 |
| Rest at the peer's own print, 09:36-11:00 | A | 6.8 / 2.1, 18% filled, cost 10 |
| Ladder of limits | A | level at zero earns 17.2, not more |
| Dose of blind volume in the auction | A | no dose twice: names 30.8 against 32.1, quarterly expiries 19.1 (w/o 6 -7.2) |
| First session of the month | A | 25.3 for linked names, but auctions only 1.1 times normal, and not repeated in own news (28.9 against 43.9) |
| Flooded closing auctions for linked names | B | CF23 and CF38: heavy closes are one-sided and fade |
| Balance sheet travels to peers | A | another pair's count: 4.2, t 0.8 |
| Customer's sales for suppliers | A | far too few events (27 trades in another pair's count) |
| Sales surprises travel, margins do not | A | print slope 0.103 for both; sales surprises agree 54%; agreement orders nothing (flat fifths) |
| Priced or not priced, a law of two states | B | withdrawn: a mixture; about 1 in 14 names has a full reader |
| Season's temperature | A | last 15 sessions order prints less well than the year before |
| Jury without a source | A | 27,016 verdicts, 22,791 after shuffling the peers |
| Transfer learned on all prints, pooled | B | a print sees transfer x (1 - unread); replaced by L-02 and L-03 |
| Sector fund as a juror | A | wrong sign: peers' prints net of the fund 0.112, 0.092, 0.091, 0.077, 0.050 by the fund's excess (9,929 events) |
| Peer's own next report | A | three tries in F127 under t 2; surprises agree 54%; the drift ends at the first close |
| Fade the false read-across (dead clusters, print over a third) | A | contradicts itself: in the bottom fifth 7.4% of prints are over a third, 5.4% without any link; its volume filter is known only after the auction |
| Habit meets private news (live cluster, source is a deal or FDA) | B | sign open, about 350 trades in six years |
| Long unwind; dividend dates of peers; hedge with priced siblings | both | no evidence and small samples; the last may serve as a variant of the hedge |

## What the conversation found that neither opening contained

How far news travels is a slow, measurable trait of the cluster, and it can be learned from past opening prints without touching the
returns we trade. Our implied move is about ten times what the peer's print makes and about six times what print and day together make, so the implied move must be
capped and scaled, and beautiful explanations must be tested by their dose: the flood of settlement orders on expiry Fridays was one, and its dose failed twice.
"Nobody noticed" was replaced twice, first by "blind print" and then by **transfer times unread**; both can be measured from past prints
alone, and neither has yet been tested on a single day's return.
