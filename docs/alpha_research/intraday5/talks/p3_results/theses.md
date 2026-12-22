# Pair p3_results: earnings, calls, guidance and analysts. Ten theses

Probe numbers are 2012-2017, gross basis points per trade, hedged with the sector fund: gross / t / number of trades.
"w/o 6" is the mean without the six best days. All 8 probes are used (48 variants in all). No return of 2018-2021 was looked at for a new idea;
numbers of rounds 3 and 4 (2012-2021) are quoted by thesis id. Counts carry no returns.

**Read this first.**
- R-01 and R-02 have probe numbers. R-03 rests on existing tables. R-04 has a number but lacks its decisive control.
  R-05 to R-10 have counts only (R-08 and R-10: numbers taken or inferred from existing tables, F161 and LK26).
- 78, 133 and 44 in R-01 each come from a probe of six variants. 133 was the best row of its probe. Use **78** and **44**, and
  expect **half** of each in 2018-21.
- R-01 and R-02 share a mechanism but hardly any names: of 1,014 cash flags and 1,176 stock flags, 55 are the same release.
- Costs: opening auction to close 4.8, to the next close 5.0, three sessions 5.4, five sessions 5.8, out at 09:45 about 17.
- Short trades drop names already 10% down after the open (Rule 201), as in round 4.

## Definitions used below

- **Cash score.** (Net income less operating cash flow) less the same a year ago, over total assets. Two versions: *printed*
  (year to date, as in the release's table) and *single quarter* (year to date less the previous filing).
- **Stock score.** Growth of receivables plus inventory less growth of sales, year on year (NE17).
- **Sick / newly sick.** Percentile of the score among all filings of the past year is 0.9 or more, and was under 0.9 in the
  company's previous quarter. **Healed:** was 0.9 or more, now lower. **Ordinary:** percentile 0.2 to 0.8.
- **Echo / deed.** Newly sick, and the company's score in the same quarter a year ago was in the lowest tenth (echo) or not (deed).
- **Known by 09:25** means accepted by the SEC, or on the newswire, before 09:25 New York time.

---

## R-01 One score, four doors: a bad row at its first print, where nobody points at it

**Story.** The auction after a release is priced by people who trade the headline. A cash flow far below profit is in no
headline, and nobody who has read it stands on the other side of the buyer. The trade-type table shows no crowd of sellers
afterwards (746 sick releases, cash or stock, 2014-17; volume, blocks, slices, retail: all t under 1.5 against the company's other
releases). Our reading, not a finding: the auction price is wrong by itself and quotes walk back. It should last while the release
is untagged HTML. The same row pays again only if it was *not* printed
before: a first level, bad, that nobody points at. Corrections and good news do not pay (A12, FT8, FT9).

**Rule.** Top 2000. Newly sick on the cash score. Four doors, by where the row is first public:

| Door | Newly sick, 2012-17 | Trade | Probe |
|---|---|---|---|
| 1. printed in the results release | 1,014 | short in the next opening auction, out at the close | **78.0 / 3.0 / 576**, w/o 6: 50.0 |
| 2. not in the release, 10-Q the same evening | 499 (403 overnight) | the same | none |
| 3. not in the release, 10-Q or 10-K half a day or more later | 1,210 | short in the auction after the filing, out at the **next** close | **43.9 / 2.1 / 443**, w/o 6: 22.4 |
| 4. nothing issued (no 2.02 8-K in 80 days, no headline figures in 45 days, no 7.01/8.01/9.01 8-K in 20 days) | 335 (stock or cash score) | as door 3, three sessions | none; EV75 88.2 on large surprises, 446 trades |

The probe of door 3 and its two controls below pooled the cash score with the stock score (1,301 newly sick, about 90% of them cash).

Hedge: the sector fund; for doors 3 and 4 better the *ordinary* rows of the same evening and door, because every 10-Q is
followed by a rise.

**Control.** Door 3: the same rows when the release had already printed them earned **-6.8 / -0.4 / 833**; the
difference of 51 has a t of about 1.9. Ordinary withheld
rows -18.5 / -3.4 / 5,188 as a short (they rise). Sick less ordinary is 62, standard error about 22. Tests that decide, in order:
1. *Ordinary and already printed* at the 10-Q (never run). It gives the true baseline of the filing evening.
2. *Lag groups* at door 3. Forecast written down before any return: it pays at 2 to 14 days and is gone after 14. The withheld
   statement draws extra volume only while the quarter is warm (log volume, withheld less printed: 0.127 at 2-7 days, 0.058
   at 7-14, 0.009 later). If the late group pays most, the mechanism is wrong.
3. *All four doors on one score.* Door 1 was run on the printed score, door 3 on the single quarter. Rebuild door 1 first.
4. *Echo against deed.* If only the deed pays, remove last year's quarter from the score.
5. *The -6.8 split by row.* The stock score drifts for five sessions after a release (R-02), the cash score does not. In the stock part
   the -6.8 may only mean that the drift had run out.

**Variants.** (a) Door 1, gap within one normal night: 133.1 / 3.5 / 297, w/o 6 85.3, 6 of 6 years. (b) Door 1 out at 09:45:
50.0 / 3.1, cost 17; five sessions 89.7 / 2.5. (c) Printed or to be computed: in quarters two to four the single quarter stands
nowhere in the 10-Q (855 of 1,176 newly sick rows that arrive later); run both scores. (d) Level of accruals in the top tenth against below the
70th percentile (44% and 38% of the sick): if only the first pays, it is the accruals anomaly with a clock.

**Expected.** Door 1: 78 (160, 24, 54, -2, 74, 178 by year), half of it in 2018-21. Door 3: 44, weak recently (85, 49, 72, -9, 47, -15 by year), probably fading,
since machines read tagged 10-Qs. Cost 5.
**Capacity.** The probes made 96 trades a year at door 1 and 74 at door 3 (not every case is in the top 2000 and tradable). Of $25k a
trade, 64% and 46% could be filled at 10% of the auction. At 5% of the auction: about $90k in ranks 1-500, $18k in 501-1000,
$6k below.
**Data.** Have: `ft_release`, `fundamentals`, `filings`. "Withheld" is clean: the figure stands in a sentence of the release in
8.5% of the sick cases (chance 1.9%). Dropping releases with any cash-flow phrase (22%) is a further variant.
**Practical list.** On the printed score, the two lowest tenths of a year ago supply half of the newly sick: locate the borrow
and parse those twice. It is a list, not a trade.
**From.** Cash row: B, turn 6. Door 3: A's opening (A10), made testable by B, turn 12. The law: the talk, turns 14 to 18.
Door 2: B, turn 18. Door 4: B, turn 16, cut from 699 to 335 by A, turn 17. Echo and printed/computed: A, turn 19.
**Nearest.** NE17 (stock and receivables only, results morning only); FT6 (shorts the *omission*, -37, wrong sign); FC10 (daily).

## R-02 Healed and sick: one book on the change of stock and receivables

**Story.** The chronic case is in every database. The *change of state* is not, in either direction. Management does not announce
that the warehouse has emptied, and the buyer of a good headline does not see that it has filled.

**Rule.** Release known by 09:25. Short the newly sick on the stock score, hold **five sessions**. Buy the healed that fall below the
median, out at the **close**. Entry in the opening auction, sector fund as hedge.

**Control.** Sick in both quarters: -9 (NE17). Echo against deed (28% of the newly sick had a score in the lowest tenth a year
ago). For the healed: the same gap and size without a change of state.

**Probe.** Newly sick, auction to 09:45: **51.3 / 3.4 / 715**, w/o 6 36.8, cost 17 (they earn 89 to the close);
nothing in 2012 and 2013 (0, -32). Healed below the
median, to the close: **74.6 / 2.1 / 266**, w/o 6 27.6, and uneven: 354, -139, 154, 160, 49, -25 by year. Any exit from the top tenth, five sessions: 62.3 / 1.7 / 724.
**Variants.** (a) Out at the close, both legs. (b) Out at 09:45: only for names with a cheap spread. (c) Gap within one night.
(d) Any exit from the top tenth, five sessions.
**Expected.** Sick 164 over five sessions in the existing table (t 5.8, 10 of 10 years, 2012-21), cost 6.5. Healed 40 to the close
(NE17's control reads -41 / -2.5 / 1,290 as a short), 64 in 2012-17 and 16 in 2018-21: three quarters of the long leg may be gone.
**Capacity.** About 120 sick and 45 healed trades a year (healed below the median), 68% of $25k filled; strongest in ranks 1001-2000
(new top tenth to the close: 57 in ranks 1-500, 17 in 501-1000, 111 in 1001-2000).
**Data.** Have. **From.** Both openings independently (A4, B3), so it is the floor and not a discovery; the clock is B, turn 4.
**Nearest.** NE17. New: the planned long leg, and that half of the day's gain is there by 09:45 on equal samples.

## R-03 Live call against dead call

**Story.** Mid-morning moves on results days revert more than they used to. A call that is *running* cancels that: new
information is still coming out. NE1 was set aside because its leg faded from 16.4 to 4.8. Its control fell as much.

**Rule.** Reporters of the last evening or this morning. Take the move of the first 45 minutes of the call. Follow it if the call is
live, fade the same clock's move if the call was over before 09:25, one book netted by sector. Next close.

**Control.** Built in: live less dead is 15.3 (2012-17) and 16.5 (2018-21) to the close; **27.9 and 28.2** to the next close. It must
not come from company size or release time: match both. Rival (A, turn 3): the dead leg is only a results-day reversal factor.
Then an index of results-day movers hedges as well, at no extra cost.

**Variants.** (a) Live leg hedged with that index. (b) Entry in the closing auction to the next close (NE1: 7.8 at a cost of 4.3).
(c) Ranks 1001-2000 (NE1: 17.5). (d) Only calls with a question session still ahead at entry.
**Expected.** 28 to the next close for the pair, but two legs cost about 21. Variant (a) decides whether it is a trade.
**Capacity.** Good: mid-session entry, about 580 live and 780 dead calls a year. **Data.** Have: `call_clock`.
**From.** B's opening, fact 3; the factor objection A, turn 3. **Nearest.** NE1 and its own control.

## R-04 The note is a certificate

**Story.** A broker who writes overnight about a reporter tells that the move is a story and not noise. He does not carry it to
the peer: a broker who also covers the peer adds nothing. Peer desks see only the price and trade both kinds alike.

**Rule.** Peers of evening reporters whose move exceeds one daily volatility. Follow the reporter's move in the peer at the opening
auction, to the close, only if *any* broker published on the reporter between the release and 09:25. Or: double weight in the
peer score.

**Control.** Match on the size of the reporter's own gap **and** on its dollar volume: brokers write about large reporters with
large moves, which FT39 has in its links. Line fixed now: at least 5 of the 11 bp must survive, or it is dropped.

**Probe.** Any note: 21.5 to 22.5 (t 6) on 9,939 trades. Nobody wrote: 11.3 / 5.5 / 18,327. To 10:00: 14.9 with a note, at a cost of 9 to 12.
**Variants.** (a) Two or more notes. (b) The note agrees with the move: 24.2 / 5.7 / 3,536. (c) As a weight in FT39.
**Expected.** 22 gross, cost 4 to 5, before the missing control. **Capacity.** Largest here: about 1,650 peer trades a year.
**Data.** Have: broker actions, graphs. Only *presence* of a note may be used: absence is noise (habitual pairs write again in 14%).
**From.** The talk: A's messenger (turn 7) failed and left this (turn 9). **Nearest.** LK45 (brokers free 13.6, busy 6.5).

## R-05 The other warehouse: people hired for sales that did not come

**Story.** NE17 is blind where there is no inventory: software, services, health care. The same mistake shows there as headcount.
The number stands once a year in Item 1 of the 10-K, in a sentence, without a tag, in no release.

**Rule.** 10-K filed at least half a day after the release. Employees up 5% or more on the year and sales growth at least 10
points lower. No item 2.01 in the year, no jump of goodwill. Short in the next opening auction, next close and five sessions.

**Control.** Sales down 10% or more with flat staff (183 cases): must earn zero, since the fall in sales was in the release. If it
earns the same, this is last quarter's bad sales. Second: more in companies without inventories than with.

**Variants.** (a) Staff *cut* by 5% with sales 10 points better, long (640). (b) Dollar backlog falling while sales rise (1,881
pairs). (c) Services and software only.
**Expected.** Unknown; line 20 to the next close. 1,184 filings before the universe filter; if half are tradable, the standard error is
16 to 18, so 20 cannot be proved in six years alone. Cost 5.
**Capacity.** At most 200 a year, most of them in February and March. **Data.** Built for 2011-17 (staff found in 84% of 19,497
10-Ks); to extend to 2018-21. **From.** A, turn 15; the staff condition and the control B, turn 16. **Nearest.** NE17, F131.

## R-06 Twenty minutes late

**Story.** A wire release is scheduled. One that misses its own minute by half an hour was still being edited. No alert fires for it.

**Rule.** Company whose release minute is a habit (middle of the last six within ten minutes). This release 15 to 120 minutes
late on **both** clocks, newswire and 8-K, and **no extra item** in the 8-K (a deal or buyback also delays). Short in the next
opening auction, whatever the gap, to the close.

**Control.** Newswire late, 8-K on time (a slow newsroom). Refuted if both clocks late earns under 15 bp more than one.
**Variants.** (a) Three sessions. (b) As much too early, long (990 on the newswire clock). (c) Gap up only.
**Expected.** Unknown. **Counts.** 22,208 punctual habits, 2,301 late (newswire); 20,222 and 1,564 (8-K). 58% return to the old
minute next quarter, so lateness is mostly an accident of that day. The overlap of both clocks is not counted yet.
**Capacity.** At most 250 a year. **Data.** Have. **From.** B, turn 6; conditions A, turn 7. **Nearest.** EV70 (wrong *day*), NE18.

## R-07 The unfair comparison

**Story.** For a company without analysts the headline compares with last year. If last year's quarter held a one-off gain,
tonight's "down 40%" was certain a year ago. Whoever trades it trades a comparison, not a result.

**Rule.** Headline with a year-on-year figure and no estimate. Last year's quarter more than double the mean of its two neighbours.
Fade a gap in the headline's direction at the opening auction, to the close and three sessions.
**Control.** Same headline change and same gap with an ordinary base. Line: 15 bp better than the control.
**Variants.** (a) Base was a loss through a write-down: fade the rise. (b) Sales instead of earnings. (c) Two-sided score:
headline growth less growth against the neighbours' mean.
**Expected.** Unknown. **Counts.** 4,878 such headlines, 2,100 names; the distorted ones are not counted yet.
**Capacity.** Small names, $6k to $18k a trade. **Data.** Have: `headline_numbers`, `facts`.
**From.** A, turn 9. **Nearest.** NE13 (gaps on results marked not comparable must be *followed*): the risk to this idea.

## R-08 The cover page in May

**Story.** The share count on the cover of a 10-Q is dated a median 32 days after quarter end, and the index providers take their
share updates from it. So the filings of February to May say what index funds must buy or sell at the June update.

**Rule.** Cover count against the index's last update: change over 2%, one share class, adjusted for splits. Trade its direction from
the opening auction after the filing in May to the June rebalance close.
**Control.** The same change already visible in the previous balance sheet; the same filing date for non-members.
**Variants.** (a) Five sessions before the close, as F161. (b) Falls over 0.5%, long for the first five sessions, then reversed.
(c) Without falls that have an 8-K under 1.01 or 8.01 (826 of 2,192).
**Expected.** F161 made 109 in June (t 3.8, 10 of 10 years), but 28.6 / 1.3 over all quarters. Only the early entry is new.
**Counts.** 35,852 filings with both counts; 2,197 fell over 0.5%, but in about half the balance count had fallen before.
**Capacity.** Good. **Data.** Have. **From.** B, turn 14; the index leg A, turn 15. **Nearest.** F161, F216. Both rank it low.

## R-09 The bell in the middle of the call

**Story.** Calls that start between 08:25 and 09:20 are running when the opening auction prints: the people who would set the price
are listening.

**Rule.** **Same-morning reporters only.** Follow the move from call start to 09:25 through the opening auction, to 10:30 and the close.
**Control.** Calls at 07:00 to 08:15, same clock. **Variants.** (a) Exit 45 minutes after the call begins. (b) Newly sick or
healed names only. (c) Fade instead, if the pre-market overshoots.
**Expected.** Unproved. NE4 tested the evening reporters' half and lost 16. Line: 15 above the control.
**Counts.** 10,573 calls in the slot, both kinds together. **Capacity.** Good. **Data.** Have: `call_clock`, minute bars.
**From.** B, turn 10; restriction A, turn 11. **Nearest.** NE4, NE1, NE3.

## R-10 Defending the call: his number fell and his pride did not

**Story.** An analyst repeats a buy after a fall and cuts the target in the same note. Holders who wanted to leave are told they need not.

**Rule.** Fall over the threshold of LK26, buy repeated, target cut. Short in the next opening auction, three sessions.
**Control.** Covered names that fell while nobody spoke: they lose 13 to 19 as well, so only the excess counts.
**Variants.** (a) Without results. (b) Target cut below the price. (c) Downgrade with the target *kept or raised* (valuation)
faded against downgrade with a *cut* target followed; 33% of 29,331 downgrades carry a target.
**Expected.** About 35. LK26 as a long: -34.4 / -2.1 / 2,100; without a target cut -7.2 / 818; so with a cut about -52, less the 13 to 19.
Weaker in 2018-21 (-25 against -48), and with two brokers it is gone (1.5 on 459). Cost 5.6.
**Capacity.** About 130 a year. **Data.** Have. **From.** A's opening (A8), size B, turn 4; (c) B's opening. **Nearest.** LK26, EV128.

---

## Rejected

**By a probe**
- *Hidden cut* (raise smaller than the beat): short 3.9 / 0.2 / 937; both legs over three sessions 1.5. Priced to the basis point.
- *Year repeated after a beat, short; miss with the year kept, long*: 15.9 and 14.8, t under 1.
- *The figure travels*: suppliers 2.0 on 27 trades; text peers 4.2 / 0.8 / 4,657; next in size (control) 1.7. Sickness is not contagious
  (rank correlation with peers 0.06).
- *The wrong message is passed on*: its cause, the hidden cut, does not exist.
- *The messenger* (a common broker carries the news to the peer): 22.5 with, 21.5 without.
- *Payables, deferred revenue*: 23.6 and 28.7, nothing left without six days. *Below the line*: -24.7, wrong sign.
- *Gross margin*: 46.3, but 20.8 / 0.5 with a small gap: NE68 seen through a parser.
- *The unexplained row*: no sentence names it 66.3, all mentioned 75.1.
- *A note means somebody has read the table*: sick with a note 81.8 (170 trades), without 85.7.
- *A figure changed between release and 10-Q (A12)*: lower figure, short: -23.7 / -2.3 / 397; three sessions -44.9 / -3.0. The sign turned
  after looking. *The case is closed* as its reason: settlement words 88.1% (lower) against 88.0% (higher). An open question, not a thesis.
- *Relief* (the withheld statement arrives and is ordinary): 18.5 / 3.4, but identical 10-Qs also rise 12.2 / 3.5 / 13,644. What belongs to
  the withheld statement is about 8, standard error 6 to 7. And silence says nothing: 6.9% newly sick when withheld, 6.7% when printed.
- *The third reader* (sick names again at the 10-Q): 43.0 / 1.5 / 192, nothing left without six days.

**By a count or by arithmetic**
- *The echo as a trade*: 16.6% newly sick on the printed score, times 78, is 13 bp. *The due date* (hold through the expected 10-Q): lives on
  relief; 3% late notices take the rest.
- *Queue at 09:30*: no extra volume, slices or blocks. *Cell against plug*: gross margin has a cell and paid.
- *Learned reading list*: R² near 0.25%; it also fits a model to vendor prices, which is an open licence question.
- *Silent desk, double-booked calls, out of hours*: absence of a note is noise; notes within 24 hours 21.5% against 21.8%; the broker
  explains 11% of the variance of the hour.
- *Still silent at 09:25*: 36 real cases of 447. *The door to the S&P*: full pricing is worth 12 to 18 bp, error 17 to 25.
- *Nobody has asked yet*: no second leg on average, thin. *Fire in the other room*: 415 cases, and an absent holder does not set the price.
- *Bonus certified before results*: 361 cases. *The last note* (dated amounts first in the 10-Q): 80 a year, signed by a noun.
- *The rounded cent*: 685 cases in six years, hardly provable.
- *The officer who knew* (never raised in the talk): officers and directors of companies newly sick on the stock score sell *less* in the
  45 days before the release, 10.2% against 12.1% for ordinary ones.

**Never tested, dropped for better ones:** the moved goalpost (last year's base restated), the add-back beat, the target that must be raised,
the quarter that is not in the table, too good to wait.

## What the conversation found that neither opening contained

A bad row pays on the day it is *first printed* where nobody points at it, and not when it is seen again: 44 against -7 for the same kind of
row in the same kind of filing (t of the difference about 1.9). It was derived from two failures (cell against plug, the unexplained row), survived the probe written
to kill it, and then lost its second half, relief, to our own arithmetic. The second find is that cash and stock flags are two nearly
disjoint sets, and that no seller can be identified behind either: what is missing is the informed counterpart in the auction.
