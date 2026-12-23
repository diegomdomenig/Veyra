# Round 6: results

**Idea and test agents must not open this page.** It shows 2018-2021.

**Update, 2026-12-23:** the check on 2022-2023 has been run since; see `check_2022_2023.md`. This page stays as it was before that look.

Each idea was tested on 2012-2017 first. Its rules and a bar for later years were then fixed and committed, and only then was
2018-2021 priced, once. 2022-2023 has not been looked at for any of these trades. Numbers are basis points per trade before
costs (gross), the t-statistic, and the modelled cost. "Ex-6" is the gross result without the six best days.

## Falls and jumps within the day

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| FA-04: down 8%, no news, bought a minute later, sold at the close | 42.9 / 3.5 | **55.5 / 3.9** | 4,341 | 28.0 | 13.5 | **passes** (30; 17 ex-6; no worse than PF45) |
| FA-04 marks: only falls with two or three marks of a forced seller | 48.8 / 3.5 | 46.0 / 3.3 | 2,626 | 19.7 | 11.8 | trade earns; the marks add nothing (-4.6 against the other falls, bar +10) |
| OF-03: down 8% while shorts are locked out | 72.9 / 4.0 | 34.3 / 1.7 | 1,487 | 3.5 | 21.7 | **fails** (45; 15 over control: -11.4) |
| PF45 on days with five or more earlier fallers | 62.9 / 2.8 | **65.4 / 3.0** | 2,502 | 23.8 | 12.4 | **passes** (35; 10 over the other falls: +42.2, t 2.1; 16 ex-6). About 75 against 19 without March 2020 |
| SH-02: fourth or later stock of a sector to fall 8% that day, hedged with the sector fund | 57.5 / 2.9 | **92.2 / 4.1** | 966 | 48.8 | 12.5 | **passes** (40; 18 ex-6; over the first three: +57.1, t 3.2) |
| PX-06 repair: resting bids below fair value after a fall of 8.5%, to the close | 47.2 / 3.7 | **35.9 / 1.7** | 5,103 | 12.3 | 4.8 | **passes, just** (25; 12 ex-6; net per dollar traded 31.1 against 9.3 for buying at the market) |
| WC-01: unexplained fall yesterday, sold short at the open | 19.6 / 1.4 | 4.5 / 0.3 | 303 | - | 4.4 | **fails** (10; over its control: -13.9) |
| SH-10 repaired: up 8% yesterday, gaps up 2% or more, sold short from the open to the close | 93.8 / 3.6 | **62.1 / 1.9** | 934 | 20.2 | 5.5 | **passes** (40; 30 over control: +51.5; ex-6 above 0) |
| LD-12: up 5% and three daily deviations since the open without news, sold short until the close | 34.2 / 5.2 | **29.2 / 2.9** | 901 | 17.8 | 13.1 | **passes** (20; ex-6 above cost) |
| SH-04: still down after the market has recovered, though sold with it | 20.5 / 2.8 | 1.4 / 0.3 | 1,052 | -5.6 | 8.8 | **fails** (12) |

- FA-04 is PF45 with a cleaner entry, not a new trade: +7.7 over PF45 (t 3.8). PF45's own 2018-2021 had been seen in earlier rounds.
- For stocks that have just fallen 6-8%, real spreads are 1.7-2 times the model's: add 1-5 bp to the cost of every fall trade.
- SH-10 as first written (no news, no limit on names per day) fell from 129.4 to 7.0 (t 0.2, ex-6 -34.3). The repair was made on
  2012-2017 only, but the pass is thin (t 1.9), and shares to borrow after such jumps can be scarce or dear: not in the cost.
- SH-10's follow-ups all met their lines in 2018-2021: without the names of S-01 73.6 (t 2.2); only names that can be borrowed, over $10,
  ranks 1-1000 62.6 (t 1.7, 269 trades, ex-6 10.1); and the dose by the size of the gap, 5.7 / 18.7 / 55.0 for 0-2, 2-5 and over 5%.
  So it is a fade of the opening gap after a strong day. It is not S-01, which earned 28.0 (t 4.5) again.
- LD-12: the lone risers, whose text peers did not rise, made 42.5 (t 4.4), those rising in a herd -0.7. That was the thesis, but on
  2012-2017 it was the other way round (29.9 against 43.9), so the split is not to be used. Spreads of risers were not measured.
- The count of fallers is a cut of the same trades as FA-04, not a second trade. Its 2,502 trades fall on 163 days, so it is
  a few large days a month: position limits for the day matter more than the average per trade. The condition was suggested by
  three days of 2015-2016.
- PX-06's own story (short sellers are locked out, so only owners sell to us) failed on 2012-2017. What passed is the saving on
  the spread. Its bids are filled in the weaker names, so it earns more per dollar used, not more in total.
- **All of these fall trades are one bet**: stocks that dropped hard in the session and are bought until the close. Many of their
  trades are the same trades. The most promising form is the one that asks for company: several stocks, best of one
  sector, falling together.

## Reopenings, filings, results, pairs and the open

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| NW-01: insider purchase filed during the session, bought a minute later, ranks 1-1000, sold at the close | 21.0 / 5.5 | **35.2 / 2.9** | 606 | 20.5 | 9.1 | **passes** (10; 6 over control: +38.1, t 3.1; ex-6 above 0) |
| - the same in ranks 1001-2000 (no bar) | 32.2 / 4.9 | 53.9 / 4.3 | 647 | 31.8 | 18.0 | reported beside it |
| FI-02: the same forms, all ranks, bought in that day's closing auction, sold in the next one | 22.6 / 4.8 | **42.7 / 2.6** | 1,332 | 16.9 | 5.0 | **passes** (10; 8 over twins: +49.6, t 4.0) |
| - the same, sold at the next open (no bar) | 10.8 / 5.9 | 20.4 / 6.6 | 1,332 | 15.7 | 5.0 | half the gain, much steadier |
| UD-02: takeover morning (opens 10% up, then moves under 0.6% from 10:00 to 10:30), bought at 10:30, sold at the close | 17.2 / 4.6 | **31.1 / 3.9** | 83 | 17.1 | 14.9 | **passes** (8; 6 over the same names 20 sessions later: +32.6, t 3.8) |
| - the same, held to the third close | 27.2 / 2.4 | 50.9 / 4.4 | 83 | 32.7 | 14.9 | meets its line (median 34.2 against 7.0) |
| UD-04: customer jumps on news, supplier has not moved, three sessions, equal weights | 23.2 / 2.1 | **126.0 / 2.2** | 707 | 45.5 | 11.4 | **misses one part** (15 and 5 over the auction entry are met; 3 deviations should beat 2: 74.6 against 83.0) |
| - the same bought in that day's closing auction | 17.3 / 2.0 | 94.3 / 2.6 | 760 | 42.5 | 5.6 | the cheaper way in; the early entry's lead (31.7) has t 1.2 |
| FA-06 repaired: a stock parted from two of its twins, traded back to both | 14.5 / 3.3 | -2.0 / -0.1 | 7,955 | -22.9 | 6.8 | **fails** (10; 3 over its control: -13.3) |
| LK64: parted pairs, both legs, own 10-K lists (yardstick) | 11.8 / 5.3 | 6.6 / 0.7 | 17,539 | -6.9 | 6.7 | **fails** (8) |
| LD-03: noon, pairs whose slope has a t of 2 | 6.6 / 3.7 | 2.4 / 1.4 | 3,340 | 0.9 | 7.7 | **fails** (5) |
| FA-03: jump of 3% after a trading halt, faded for 30 minutes | 104.1 / 2.1 | **92.5 / 3.1** | 403 | 16.7 | 29.1 | **passes** (45; 25 over control: +77.5, t 2.7; ex-6 above 0) |
| EA-04 repaired: the company held its results call during the session; the day's move followed from the closing auction to the next open | 13.2 / 10.7 | **12.9 / 5.2** | 3,395 | 10.9 | 4.2 | **passes** (7; 6 over control: +11.6, t 4.0; ranks 1-1000 over cost: 9.7 and 11.9) |
| EA-07 with TR-04: resting order against the drift before a call, kept to the close if the call agrees | 24.7 / 5.1 | 6.7 / 1.0 | 1,828 | -0.4 | 10.1 | **fails** (13; ranks 1-1000 over 12: -0.5 and -5.6) |
| EA-01: the results call confirms the day, followed from minute 30 | 32.7 / 5.2 | 5.3 / 0.7 | 1,055 | -3.0 | 10.5 | **fails** (14; ranks 1-1000 over 8) |
| BG-02: limit order in the opening auction far from the fair price, quiet stocks of ranks 1-200, out at 10:15 | 14.6 / 3.6 | **14.0 / 2.3** | 1,151 | 5.4 | 6.3 | **trade passes** (8; t over 2); its story fails (busy stocks 15.5) |
| - the same, nearer the fair price (1.5 deviations) | 9.2 / 5.6 | **8.0 / 3.6** | 4,795 | 5.4 | 5.9 | passes (6.5; t over 2.5), but leaves 2 after costs |
| UD-03: takeover targets bought in the opening auction, 12 bp under fair, sold at the close | 13.2 / 9.7 | **11.5 / 4.8** | 1,035 | 8.7 | 2.4 | **passes** (7; t over 3); calm stocks without a deal 4.7, now under half |
| EV60 turned round: evening results move followed to 10:00 | 47.3 / 6.7 | 17.8 / 1.6 | 1,453 | 5.5 | 10.9 | **fails** (25; t over 2.5) |
| FH-06r: heavy closing auction not yet repaid, faded from the open to 10:30 | 13.4 / 4.2 | 6.2 / 1.3 | 1,551 | -1.4 | 6.9 | **fails** (8; t over 2) |

- NW-01 is the cleanest result of the round so far: every year positive, both size groups, far above the same bursts without a form.
  13Ds don't do it (22 trades, -74.3).
- NW-01 and FI-02 trade the same forms one after the other: 606 shared name-days, daily results correlated 0.32. Together they
  hold the stock from the minute after the form to the next close.
- UD-02 is new, small and steady: every year positive in both periods, but only 20 to 30 mornings a year. The model's cost is that of
  the stock before the deal; ten such mornings with quotes suggest about 4.
- UD-03 is steady but tiny: about $8,400 a fill, 220 a year.
- BG-02 held to the closing auction made 17.9 at 3.7 (t 2.1): cheaper than leaving at 10:15. It is a cousin of TS27, which is in the book.
- **NW-01 and FI-02 are not new trades.** They trade the forms of EV110, which is in the book and had its 2022-2023 check
  (bought a minute after the form: to the close, and three sessions). New are the cleaner list of forms (no plans, late forms,
  off-market prices or duplicates), the size limit that lets the trade pay its cost, and the entry in the closing auction, which
  saves the spread. They would replace EV110's rules, not stand beside them.
- **EV60 turned round (f424) is settled already:** it had its one look at 2022-2023 in the second batch and did not hold
  (3.3, t 0.2). Whatever f424 shows for 2018-2021, it is not a candidate.
- UD-04 is a second look at LL29 (customer and supplier); shared trades are being counted. 2020 and 2021 carry much of it.
- Pairs within the day are finished as a family: gross fell to the cost, and a few days of 2020 can take a year's gain. Our own 10-K lists did
  as well as TNIC-3 again (6.6 against 7.3).
- FA-03: the model's cost is too low here. The tester put the true one near 40, which leaves about 50. It is 100 trades a year.
- EA-04 is steady, frequent (850 a year) and trades only in the two auctions. But in 2018-2021 all of it came from stocks that had
  risen (long 21.4, short 0.6), so it may have to be long only, hedged. It is a cut of EV61, which is not in the book.
- Everything that trades *during* the hours around a call failed in 2018-2021 (EA-01, EA-07, TR-04, and their older parents LK50 and NE6).
- EA-01 is a warning: t 5.2 on 1,789 trades and a control at -3.8 did not save it. The entry at minute 30 had been chosen from
  several after the first look.

## The deepest gaps, and who trades the stock

DG: the five stocks that open furthest down (2% or more, ranks 1-1500, shares to borrow), sold short in the opening auction, bought back in
the closing one. 2012-17: 36.0 / 5.5 at 5.1. **2018-21: 43.8 / 4.6 at 4.9** (4,660 trades, ex-6 36.8, every year positive), twins without a gap
2.0. It meets its bar (18; 12 over the twins; ex-6 above cost). Two warnings: it is mostly CF11b, NE68 and FT1 again (64% of the trades, and nearly all
of the gain), and CF11b was found on 2012-2021, so these years are no clean judge of the trade.

The split by the share of retail trades in the 20 sessions before was found on 2012-2017 only and fixed before this look:

| Retail share of the stock | 2012-17 | 2018-21 |
|---|---|---|
| lowest third | -2.2 / -0.2 | -3.9 / -0.2 |
| middle | 11.1 / 1.1 | 33.8 / 2.2 |
| highest third | **67.7 / 6.5** | **65.9 / 4.6** |

It met its line (30 between top and bottom, bottom under 15). Twins without a gap show nothing of the kind. Open: the reason (the tester's story failed), the
borrow fee, which may be highest in exactly these stocks, and jumps against a short position (worst trade -40%).

## The company's last word came today (LW-01)

Results came out or the results call was held between the late evening before and 15:40, and the stock moved more than one normal day (sector taken
off): the move is followed from the closing auction to the next opening auction. **2012-17: 12.0 / 15.4 at 3.7. 2018-21: 14.7 / 11.3 at 3.8**
(11,000 trades, ex-6 13.6, every year of ten positive). It meets every part of its bar: 7 gross; 5 over names of which only others spoke (+7.4, t 3.1);
ranks 1-1000 over cost (9.8, t 5.3); results of the evening before not above zero (-5.1). It is the best result of the round.

| | 2012-17 long | short | 2018-21 long | short |
|---|---|---|---|---|
| Results or a call today | 10.3 / 8.5 | 14.4 / 11.8 | 22.3 / 10.3 | 3.0 / 1.0 |
| Results the evening before, no call today | -10.0 / -6.6 | 5.7 / 4.0 | -10.2 / -3.6 | 4.9 / 1.6 |
| Somebody else's word only | 2.1 / 1.8 | 4.1 / 3.2 | 9.7 / 3.5 | 3.7 / 1.7 |
| No word at all | -0.3 / -0.4 | 1.3 / 2.2 | not priced | |

- It is not the general rise of stocks over night: risers without news earned nothing on 2012-2017.
- The short side stopped working in 2020 and 2021 (-15.2, -4.3). Whether to trade it is a decision, not a finding.
- The bigger the day's move, the more: 6.0 / 15.3 / 19.2 / 21.3 for 1-1.5, 1.5-3, 3-5 and over 5 deviations.
- Winners whose results came the evening *before* fall back over the next night, about 10 in both periods. That side was read only after
  both periods had been seen, so it needs its own check.
- It contains EA-04 repaired and would replace it. It shares 69% of its trades with NE59, an older and wider trade that is not in the book.

## Funds in the last half hour, and blocks in bond funds

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| AF-03: six volatile funds with large 3x products, a move over 1.5% followed from 15:30 to the close | 8.5 / 5.2 | 5.0 / 1.6 | 866 | 1.3 | 3.0 | **misses** (6 at t 2; ex-6 above cost). High less low ratio 7.3 (t 3.0; 3 asked) and the funds without GDX, 8.7 (t 2.6), meet theirs |
| - the dose: move over 1 deviation, 3x products large for the fund's own past | 8.2 / 5.3 | **8.0 / 3.4** | 634 | 4.9 | 2.7 | control form, had no bar of its own |
| - the same, 3x products small for the fund's own past | 3.6 / 3.9 | 0.7 / 0.3 | 1,023 | -2.8 | 2.8 | the control |
| CO-03: SPY, QQQ, IWM after a day over 1 deviation, last half hour, out at the market | 3.3 / 3.7 | 1.5 / 0.5 | 824 | -2.7 | 1.2 | **fails** (2 at t 2) |
| ET-01 repaired: HYG after a dealer's block with a step over 3 bp, one hour | 3.6 / 4.9 | 2.4 / 1.5 | 52 | -0.7 | 1.5 | **misses** t 2 with 52 trades; 3.4 over no block (1.5 asked) |

- AF-03's cause holds up better than the rule built on it: in both periods the last half hour goes on where 3x products are large for that
  fund, and hardly where they are small. GDX broke the main rule (-8.9 on 187 trades); its products cut their leverage in 2020. The dose form
  was a control, so making it the trade is a choice made after both periods were seen. It needs its own check, and it overlaps TS2.
- Leaving cheap funds at the market instead of in the closing auction is a **loss**: 0.2-0.4 of gross in 2012-17, 0.3-1.0 in 2018-21, for
  0.3-0.6 of cost. All old rules for the last half hour of cheap funds (TS1, FL1, FL4) made 0-2 bp in 2018-21, about their cost.

## The night list in stocks with wide spreads (MS-06)

The night list (P5-01) by limit order, in the third of stocks whose spread is widest for their volatility: 10.1 / 11.5 in 2012-17,
**7.5 / 4.9 at 3.5 in 2018-21** (19,200 trades). The trade earns, but the idea **fails**: the cheapest third made 5.4 and the gap of 2.1 is under
the 3 asked for; at the market the two thirds are equal (5.8 each). As a general law for eight of our trades it had already failed on
2012-17. So: no reason to choose stocks by their spread.

## Orders on both sides of the closing auction (RG-01, AF-09)

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| RG-01: rest on both sides only when the index stands still | 6.0 / 5.6 | 4.5 / 3.7 | 41,069 | 3.3 | 3.8 | **on the line** (4.5; above both other bands: +3.6 and +0.1). Nothing left after costs |
| - 80 orders on the side of the night score, still | 8.8 / 1.8 | 16.2 / 2.2 | 1,114 | 4.0 | 3.8 | reported, not judged (6) |
| AF-09 (a): days 4 and 5 of a five-day index change | not priced | -2.6 / -0.3 | 395 | -18.0 | 3.8 | **fails** (6) |
| AF-09 (c): Russell and quarterly expiry, auctions swollen the last two times | 14.7 / 3.5 | 27.2 / 2.1 | 278 | -1.3 | 3.7 | **passes** its bar (8; 3 over the others: +18.9, t 1.4), but it hangs on a few days |

- RG-01's story isn't supported: in 2018-2021 the days on which the index had moved most did as well (4.4), and only the band in between lost.
- AF-09 (c) is a cut of FL12's event days, which are already on the list for a check, on four to eight days a year. Take it as a possible sharpening, not a trade.

## Bonds within the day (TR-13, ET-02)

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| TR-13: TLT follows its own move from 11:00 to the close | 5.2 / 2.6 | -1.6 / -0.5 | 319 | -5.2 | 1.5 | **fails** (3) |

ET-02 (bond deals of the morning) had failed on 2012-2017 already and did again (-0.7).

TR-10, following the 14:00-14:30 move of seven funds through the Chair's press conference: 9.7 / 0.8 on 93 trades (28 days at most) in 2018-21, -15 without the six
best days. **Fails** (10; above cost without its best days). ET-10 (large stocks outside the index as a jury on SPY) had failed on 2012-2017; 3.6 / 1.8 in
2018-21, with index members doing the same (3.2).

## The neighbour's evening at the giant's price (BG-03)

Silent stocks of ranks 1-200 beside a company with results or another strong overnight event, bought or sold its way in the opening auction, against SPY.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| Out in the closing auction (decides) | 7.7 / 3.0 | **7.5 / 2.0** | 2,814 | 4.2 | 3.7 | **passes** (4.5 at t 1.5; 3 over its control: +11.5, t 2.6) |
| Out at 10:30 | 6.4 / 3.5 | **8.8 / 3.3** | 2,814 | 6.5 | 5.3 | **passes** (above 0 and above its control: +8.9, t 2.8) |
| Control: giants of the sector without a link, to the close | -1.3 / -0.7 | -3.9 / -1.2 | 11,297 | -6.9 | 4.0 | |

It adds little to NE60: on the 1,701 trades NE60 doesn't hold on the same side it made 4.3 (t 0.9) at 3.6 to the close and 6.6 (t 2.0) at 5.3 to 10:30 in 2018-21, just
above cost; on the 1,113 shared ones 12.5 and 12.3. Its use: both signals agreeing is better than either alone. The other four ideas of that batch (FH-05, OF-09, FH-08, FH-09) died on 2012-2017.

## Filings nobody has read yet (FI-13, FI-07)

**FI-13, the missing cash flow table.** The earnings release had no cash flow statement; the 10-Q or 10-K brings it 10 to 75 days later, during the session. C is the quarter's
operating cash flow less net income, less the same a year before, over assets. Worst fifth of the last 250 reports: short in that day's closing auction; best fifth: long;
three sessions, sector hedge.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| Both fifths, no table in the release | 61.4 / 5.0 | **55.1 / 2.3** | 130 | 22.7 | 5.4 | **passes** (20; each side above 0; 10 over its control: +57.7, t 2.2) |
| - worst fifth, short | 46.2 / 3.4 | 49.2 / 1.5 | 74 | -5.5 | 5.8 | above 0 |
| - best fifth, long | 77.8 / 3.3 | 62.9 / 1.8 | 56 | 10.9 | 5.4 | above 0 |
| Control: the release had the table | 14.5 / 1.2 | -2.6 / -0.1 | 247 | -25.2 | 5.4 | |

All ten years are positive (2012-21: 59.6, t 5.3, 544 trades). It is the clearest case so far of "known, but nobody has looked". It is small: about 30 trades a year now, as more
companies print the table in the release. Ranks 501-1000 lost in 2018-21 (-35.5), the rest didn't. The form with both fifths was added after the first look at 2012-2017.

**FI-07, an officer's sale of $5m or more outside a plan**, short from the next opening auction, three sessions, ranks 1-1000: 15.4 / 2.8, then **18.1 / 1.8 at 5.3** (906 trades, ex-6 7.5;
2018 -7.0). It **passes** its bar (10; 8 above sales under a plan: +41.2, t 2.5). Sales under a plan are the wrong side to short (0.8, then -23.1). It is EV117 with a cheaper entry, so it
would replace that entry. Forms of the session, from the closing auction: 11.3 / 1.4, then 29.3 / 2.1 (181 trades), reported only.

NW-02 and CO-10 weren't sent on, FI-06 can't be tested.

## Twins, second batch (F455)

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| A name parted from two of its twins or more, against the sector fund, to the close | 19.9 / 4.5 | 10.4 / 1.7 | 1,819 | 0.0 | 8.3 | **fails** (12; 6 over one twin: +1.0; ex-6 above cost) |
| - parted from one twin | 4.6 / 4.7 | 9.4 / 4.0 | 9,066 | 5.2 | 7.3 | control |
| LD-13: the loud leg, if it is the one that usually gives way | 16.4 / 9.2 | 6.6 / 1.6 | 4,064 | 0.5 | 8.7 | **fails** (10; 4 over its control: -5.2) |

- LD-13 is a lesson: t 9.2 and no year under 10 bp, but its own precondition (the habit persists) had failed, and it didn't hold. A cut whose cause has been refuted isn't to be believed, whatever its t.
- Pairs within the day are closed as a family. Dead on 2012-2017: LD-09, BG-01, MX-03.
- **UD-04 is LL29.** On 2012-2017, the trades it doesn't share with LL29 make -0.4 in the closing auction (921 trades) and 7.1 at 10.0 at once. Its good 2018-21 is
  LL29 seen again; it is off the list as a trade of its own.

## Earlier doors into the night (F445)

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| RG-03: stretched at 13:00 against the night's side, held to the next open | 9.7 / 7.7 | 2.5 / 1.2 | 5,789 | 0.8 | 6.0 | **fails** (7.5; 3 over both controls: +3.7 and -0.9) |
| CO-01: names lifted into every close our way, bought 15:41 instead of in the auction, to the open | 6.4 / 5.9 | 12.2 / 3.5 | 13,448 | 7.9 | 6.6 | the *door* is judged: |
| - the door's gain over the auction, same names | +2.0 (t 7.2) | **+5.6 (t 7.2)** | | | +2.5 | **passes** (1.2; another name's habit under half of it: +1.8) |
| - only where the door is nearly free | +0.7 (t 2.5) | +2.7 (t 3.9) | 1,425 | | -0.3 | gain passes (0.7), but another name's habit gains 0.7 as well (under 0.3 asked): **misses** |

- CO-01 is a way in, not a trade: when a stock has been lifted between 15:40 and the close on most of the last 20 days, and we want to buy it for the night, buy at 15:41. It
  gained 5.6 for 2.5 of extra cost in 2018-21, but only 2.0 for 2.2 in 2012-17. The level of the night trade itself comes from 2020 (37.3) and was negative in 2019.
- RG-03 is the round's plainest reminder: t 7.7 and every year above 5.5 in 2012-17, nothing afterwards.
- CO-05 had failed on 2012-2017 and stays out.

## Only where they live (F456): older trades restricted to some names

Small names (lowest third by dollar volume) for news trades, high retail share for the two gap trades. Difference to the same trade in the rest of the names:

| Trade | 2012-17 | 2018-21 | restricted 2018-21 | the rest 2018-21 |
|---|---|---|---|---|
| EV122 rating changes, small | +71 (t 6.1) | **+46 (t 3.3)** | 45.4 / 3.3 | -1.1 / -0.4 |
| EV111 insiders' purchases, small | +52 (t 2.8) | +39 (t 1.6) | 29.4 / 0.7 | -9.7 / -0.3 |
| EV39 guidance, small | +95 (t 2.7) | +13 (t 0.1) | 57.2 / 0.6 | 44.6 / 2.0 |
| NE49 over 5% of sales, small | +39 (t 1.4) | -11 (t -0.4) | 18.1 / 0.6 | 29.5 / 3.1 |
| NE18 results with extras, small | +49 (t 2.0) | -20 (t -0.6) | -19.8 / -0.7 | 0.5 / 0.0 |
| CF11b 3% down with news, high retail | +77 (t 3.4) | +20 (t 0.6) | 74.2 / 3.1 | 54.0 / 2.6 |
| NE68 8% down with news, high retail | +77 (t 2.6) | +42 (t 1.2) | 82.9 / 3.3 | 41.2 / 1.7 |

**Both restrictions miss their bars.** Small names pooled +27.0 (t 2.4; 20 at t 2 asked), but only three of five are above 0 (four asked), and it hangs on EV122. Retail pooled +30.3 (t 1.1; 30 at t 2 asked).
So neither is a rule for our trades. EV122 in small names is real, and isn't news: the book holds it in ranks 1001-2000 already. NE18 made nothing in either part in 2018-21.

The retail split was much clearer inside DG's five deepest gaps (65.9 against -3.9) than here. Why, is being tested (ST-02: public, holders, turnover or the cost of borrowing).

## Second wave: dead on 2012-2017, not sent on

- **F461.** ST-03: the number of names freed that morning says nothing about M-01 (locked less never locked 27.5 on quiet mornings, 33.4 on crowded ones). ST-04: no step at -10% (T+2 -7.2 for the short, error 21).
  BL-01: two companies of one industry with the same gap and different owners differ by 3.5 (t 0.8). ST-01: 136 fills in six years, not priced.
- **F459.** NI-11: brokers' notes aren't the cause of the night drift after results (LW-01): names without any note for two years go on just as far (9.5 / 2.3 against 8.9 / 6.9). NI-03: how many of the industry
  report that day changes nothing. CR-02: LW-01 pays least where the last sixteen minutes ran furthest with the move (8.3 against 13.8, t -3.1), still above its cost, so the rule stays as it is.
- **F458.** CR-04 (gap up on heavy volume without a reason): the crowd isn't what matters. BL-03 (companies selling shares at the market): 2.5 at 4.9.
- **F457.** CH-01: a resting bid that moves with the biotech or oil fund instead of the sector's earns no more at the same number of fills (38.9 against 39.4). Its by-product counts: hedged with
  its own fund, PX-06's repair is 37.5 / 3.5 on 2012-2017, not 47.2. CH-02: silent risers held short over night lose 1.0. ST-08: falls after many earlier falls earn more mainly because the market
  bounces on such days (a better hedge takes 10.5 from them and 1.9 from lonely falls; borderline), so there is no case for bigger positions in crowds.

## Why deep gaps go on falling: the public's names (ST-02)

Of the twenty stocks that open furthest down (2% or more, ranks 1-1500), those in the top 15% of their size group by retail share, sold in the opening auction, bought back in the closing one.
On 2012-2017 the retail share beat every rival mark (few or small 13F holders, turnover, fails to deliver, off-exchange short share), each compared at equal levels of the other.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| All twenty places | 49.9 / 6.8 | **36.5 / 3.4** | 4,406 | 26.3 | 5.3 | **passes** (25) |
| Places 6 to 20 (not in DG) | 30.9 / 4.2 | **24.4 / 2.2** | 3,076 | 14.8 | 5.3 | **passes** (18 at t 2; 15 over the other names: +24.8, t 2.1) |
| Control: places 6 to 20, other names | -3.3 / -0.8 | -0.4 / -0.1 | 5,757 | -5.6 | 4.8 | |

- **Borrow.** Names without crowded short interest (two thirds of the trades, the ones a retail broker lends freely) made 33.0 on all twenty places and 17.5 on places 6 to 20; the crowded third 43.9 and 41.0.
  A day's fee at the model's flat 4% a year is about 1 bp. We have no true rates, so this is an estimate, but the trade doesn't live on names that can't be borrowed.
- Every year is positive (2018 and 2019 weak: 12.7 and 9.6), the median trade only 8.6: it is made by large falls. The largest 200 names make 18.3, ranks 1001-1500 67.7.
- It replaces DG as the wider form of the same trade, and overlaps CF11b and NE68 (gaps down with news). Take one of them, not all.
- The cause is still unknown: only that the retail share isn't a stand-in for something else we can measure.

**NI-01**, the same names sold at 09:41 if the public bought the first ten minutes: 22.1 / 3.3, then 4.6 / 0.5 at 17.3. **Fails.** The opening auction is the way in.

**NI-02**, late falls bought by limit-on-close on days when the public came: 12.5 / 2.2, then -5.8 / -0.9 at 4.6 (2,035 trades). **Fails** every part of its bar (8; 6 over ordinary nights: -3.9; 4 over all classes: -5.7).

## Were the simulated prices really there? (a check of our own engine)

A tester found resting orders filled at minute lows and highs that the cleaned tape (`trade_buckets`: no late, average-price or out-of-sequence prints) never showed. In LL77's volatile fifth these were 6% of
the fills, earned 119 bp each, and were all of its gain. So every judged trade of rounds 5 and 6 with a fill inside the session was checked against that tape (7.2 million fills, 2012-2021):

- **Orders at the market:** at most 0.1% of the entries of the trades named on this page lie outside the clean range, and no result moves by more than 0.1 bp.
- **Resting orders:** PX-06's repair 0.2-0.3% of the fills; without them 46.4 and 32.8 instead of 46.5 and 33.1. It stands. EA-07 falls by 1.5 on 2012-2017; it had failed already.
- **LL77** (rounds 3 and 4) is flattered: 12.3 falls to 4.2 in its volatile fifth on 2012-2017. It isn't in the book (it failed in 2022-2023). Other resting trades of rounds 3 and 4 haven't been checked.
- From now on every rule with a resting entry or target inside the session gets this check (`r6/tools/tape_check.py`) before it is believed. Auction prices aren't on that tape and can't be checked this way.

## How many different trades are these? (rounds 5 and 6, 2012-2021)

Correlation of daily profit / share of name-days on the same side. Everything not listed is below 0.15 and 10% with every other survivor and with the book.

| Family | Members | Overlap |
|---|---|---|
| Falls bought within the day | FA-04, SH-02, PF45 in a crowd, PX-06 | 0.51-0.82; SH-02 lies wholly inside FA-04. One trade |
| Deep gaps sold | ST-02, DG (FL26 in the older set: 0.32 and 0.23) | 0.56. One trade |
| Noticed yesterday, sold today | S-01, S-03, SH-10 | 0.26-0.39 with each other, 0.33-0.54 with FL26, which failed its check in 2022-2023 |
| Insiders' forms | NW-01, FI-02 | wholly inside EV110, which is in the book |
| Neighbours of the news | L-04, BG-03 | 0.22; L-04 0.32 with LL25, 0.18 with LL21 |
| Alone | LW-01, FI-13, FI-07 (cousin of EV117), LD-12, UD-02, UD-03, BG-02 (0.20 with TS27), AF-03 by dose, E-01, P5-01 | |

So two dozen passes are about fourteen different trades. A check on 2022-2023 should take one version per family. (Script: `r6/tools/overlap.py`; FA-03 and the event-day cuts aren't in it.)

## The first night of a ticket opened in the session (BL-02)

Trades opened during the day on a results call or an insider's form, kept over night instead of sold at the close. Only the added night is priced.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| Tickets that still stand at 15:40 | 11.2 / 5.7 | **20.1 / 5.4** | 1,291 | 15.8 | 4.8 | **meets** 6 gross and 5 over calls that ended by the open (+19.8, t 3.5); every year positive |
| - its shorts, counted as a gain | 19.3 / 3.7 | 3.2 / 0.5 | 392 | | 5.0 | **misses** 8 |
| Tickets that fail the test | 6.5 / 2.3 | 12.9 / 3.2 | 670 | 9.1 | 4.8 | the test itself isn't shown (+7.2, t 1.3) |
| Calls over by the open | -0.2 / -0.1 | 0.3 / 0.1 | 1,430 | -5.6 | 4.6 | control |

One part of three is missed, and it is the part LW-01 is weak in as well: shorts made nothing in 2020 and 2021. It isn't a new trade (every call ticket has LW-01's signal, the insiders' night is FI-02's), but it says
again, on trades chosen in another way, that the night after a call goes on and the night after an early-morning one doesn't. In practice: don't sell at the close what LW-01 or FI-02 buys that evening.

**Triggers of the fall trades.** A stray print could also fake the touch that sets a trade off. For FA-04, SH-02, PF45 in a crowd and PX-06's repair, the clean tape reached the level in all but 0.1% of 19,700 trades. They stand.

## Resting orders, minute by minute (F414-F418)

New fill rule: the minute *and* the clean tape must trade through the limit by a cent and 2 bp, on entry and on exit. On 2012-2017 it takes LL77 from 7.1 to 2.6 in ranks 1-200 and from 3.8 to 0.2 in ranks 201-1000. So most of what
resting orders seemed to earn in earlier rounds was the simulation. Nine ideas under this rule (gross / t / cost, 2012-2017):

| Idea | Trade | Control | |
|---|---|---|---|
| PX-05: rest in the busy one of two look-alikes, at the quiet one's price | 11.0 / 3.7 / 4.0 | 5.8 and 6.7 | sent on; **fails** in 2018-2021 |
| PX-15: rest where one cent is small | 3.7 / 3.7 / 3.4 | 0.7 | dead (its repair, 5.2 at 2.3, lost in 2015-17) |
| PX-10: no order when the closest stocks move the same way | 1.6 / 2.7 / 3.5 | vetoed -1.1 | the veto works (t 3.7), the trade is below its cost |
| WC-04: stocks with a hole and a spike today, both refilled | 2.4 / 1.2 / 3.7 | 3.2 | dead |
| LD-01: only stocks well explained by their neighbours | -3.1 / -1.9 / 3.8 | 5.3 | dead, wrong sign |
| FA-05: only when the stock came to our order, not the order to the stock | -0.3 / -0.3 / 3.4 | -1.0 | dead |
| RG-05: only while the index stands still | 1.0 / 1.1 / 3.4 | 4.1 | dead, wrong sign |
| PX-07: the afternoon after a stormy morning | 0.5 / 0.5 / 3.6 | -0.5 | dead |

**PX-05 in 2018-2021:** 6.8 / 1.5 at 3.4 (1,267 trades, ex-6 1.8), under its bar (8 at t 2) and under the same distance measured from the sector fund (8.2 / 1.8), which was its kill line. So no resting
order inside the session has earned its cost under honest fills, apart from the bids after large falls (PX-06).

## Stretched stocks at one o'clock (F410, F413)

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| RG-02: fade the most stretched stocks at 13:00 on days when SPY has moved far since 10:00, to the next open | 11.7 / 6.6 | **7.7 / 2.7** | 4,613 | 4.2 | 4.9 | **passes, just** (7.5; 2.5 over other days: +5.7, t 1.9; 3 of 4 years) |
| - all other days | 5.6 / 9.7 | 2.0 / 2.2 | 30,466 | 1.3 | 5.1 | control |
| FA-08: only the side that fell or rose with SPY, to the close | 9.6 / 5.2 | 6.6 / 2.2 | 2,302 | 3.0 | 6.4 | **fails** (7; 3 over the other side: -0.2) |
| Two or three reasons to fade at once, to the next open | 14.7 / 5.0 | 6.3 / 1.4 | 2,968 | 1.4 | 6.5 | **fails** (10; 5 over no reason: +4.1) |
| - the same, to the close | 10.4 / 6.4 | 7.8 / 3.2 | 2,968 | 5.1 | 7.0 | had no bar; about its cost |
| - weighted by the number of reasons | 9.4 / 8.1 | 3.7 / 2.2 | 17,663 | 2.0 | 5.9 | **fails** (cost plus 1) |

- RG-02 is the one condition under which the old reversal score (PF23) pays its cost, on about 30 days a year: some 3 bp are left. 2020's calm days made 26, its jumpy ones -10, so don't read the split.
- The *reason* for RG-02 isn't shown: if full books were the cause, the crowded side would have to pay more, and it doesn't.

## Flow without retail, measured properly (F311, fault 3c of round 5)

The old "all flow less retail" signed the two parts by different rules, so it leaned against retail by arithmetic. The third pass over the trade files (2,517 days, 95 billion trades, no errors) signs both alike. Nothing else was changed.

| Trade | 2012-17 old | clean | 2018-21 old | clean | Cost |
|---|---|---|---|---|---|
| PF12: three days of one-sided flow, open to close | 3.2 / 5.4 | 2.8 / 4.7 | 0.8 / 0.7 | -0.6 / -0.5 | 2.7 |
| PF12: five days | 4.4 / 3.7 | 2.8 / 2.5 | -2.6 / -1.3 | **-6.3 / -2.9** | 3.0 |
| PF16: sector fund sold, member bought | -5.2 / -0.8 | 0.2 / 0.0 | 27.8 / 1.6 | 10.6 / 0.9 | 8.2 |
| CF25: others sell four times the normal, then calm | 7.1 / 1.1 | 8.7 / 1.4 | 22.9 / 1.1 | 23.2 / 1.2 | 16.3 |

**The fault is repaired and none of the three trades is worth keeping.** What was left of PF12 in 2018-21 came from the fault. Three days of *retail* buying still go before weak days (-3.7 / -5.4, then -3.8 / -2.1), so the information was in the retail part.

## The same rating in front of two crowds (CR-01, CR-06), and one o'clock before results (DO-04)

**CR-01.** Rating changes by 09:20, ranks 1-1500, no results, offering or 8-K. On mornings when one broker changes several ratings the same way: with the rating in names of the top third by retail share, against it in
names of the bottom third ("fund names"), equal dollars, opening to closing auction.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| The trade, per leg | 16.9 / 3.4 | **24.3 / 3.5** | 1,106 | 15.9 | 2.8 | **passes** (8; every one of ten years positive) |
| Labels shuffled inside the group | -8.2 / -1.5 | -3.7 / -0.5 | 1,102 | | 2.8 | **passes** (8 under the trade: 28.0, t 2.7) |
| Pair: same broker, direction, week, third of the gap | 35.6 / 3.4 | **48.4 / 2.9** | 486 | | | **passes** (12) |
| - downgrades | 50.7 / 3.8 | 75.9 / 3.1 | 241 | | | |
| - upgrades | 12.8 / 0.7 | 21.3 / 0.9 | 245 | | | nothing shown |
| - same morning and third of the gap | 3.7 / 0.3 | 74.1 / 3.2 | 185 | | | the weak spot of 2012-17 is gone |

It is a finding about **downgrades**: after the open they go on falling in names the public trades (legs 34.1, then 22.6) and come back in fund names (14.9, then 56.0). Ranks 1-500 made only 7.0 in 2018-21.

**CR-06, fund names after a downgrade, bought in the opening auction, sold in the closing one:** 20.8 / 4.0, then **36.9 / 4.2 at 4.8** (865 trades, ex-6 25.3, every year positive; equal gaps without a rating 3.7). By numbers it would
pass (8; 5 over its control: +33.2, t 3.6). **It was ruled dead before this look**, because a line written before any pricing had been crossed: target changes, the second family with the same cause, had the other sign (on 83 trades).
So it isn't counted as a pass. The owner may see it otherwise: it is long only, needs no borrow, and the same thing shows inside CR-01 and EV122. The cause as told (all clients' orders in one auction) isn't shown.

**What it means for EV122** (rating changes followed from the opening to the closing auction in ranks 1001-2000; in the book):

| EV122 | 2012-17 | 2018-21 | Trades 2018-21 |
|---|---|---|---|
| All | 44.2 / 6.2 | 19.9 / 2.4 | 2,463 |
| Downgrades in fund names | **-34.1 / -2.2** | **-87.1 / -4.5** | 252 |
| Everything else | 53.2 / 6.8 | 33.2 / 3.8 | 2,211 |
| Household names, down / up | 92.7 / 65.9 | 81.2 / 77.0 | 225 / 246 |

So EV122 should not short downgraded fund names. The condition comes from CR-01 (2012-2017), but reading EV122 this way was done after 2018-2021 had been seen. It is a new version of a trade that has had its look at 2022-2023.

**DO-04**, against the stretch at 13:00 in names that report tonight: 12.5 / 3.6, then 6.9 / 2.1 at 6.9 (687 trades). **Fails** every part: 8 gross; 5 over the same names ten sessions earlier (+3.1, t 0.5); and the gain no longer
rises with the usual size of the results move (11.3 / 4.4 / 6.2). DO-05 is only a netting rule, DO-10 changes nothing.

## Third wave: orders that waited for the bell (F462)

Ideas from the new retail details (`brief3.md`, `queue3.md`).

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| RB-06: ST-02's names the public has bought since the open, sold once more at 10:00, to the close | 18.5 / 3.1 | 1.2 / 0.1 | 1,662 | -6.5 | 14.2 | **fails** (17; 8 over names the public sold: -2.7) |
| RT-05: a rise with three times the usual retail buying, no item of its own, held over night; weighted by the surprise in the *number* of retail tickets | 18.5 / 5.4 | **26.5 / 2.5** | 4,359 | 11.0 | 5.3 | **passes** (10; above the unweighted nights: +5.5, t 1.9) |
| - weighted by odd lots only | 20.5 / 5.0 | **27.0 / 2.3** | 4,155 | 10.7 | 5.3 | **passes** (10; 2 above the unweighted: +6.0, t 1.6) |
| - unweighted (PF39 without news, round 4) | 16.6 / 5.1 | 21.0 / 2.3 | 4,749 | 7.4 | 5.3 | yardstick |

- RT-05 is PF39 with a weight, not a new trade, and PF39's own 2018-2021 had been seen in round 4. The median night makes 2; 2018 lost 7.6, 2020 made 60.9. Use one form: all tickets (all years, no dependence on odd lots on the tape).
- **The queue itself is closed** (RB-01, 2012-2017): after silent gaps up, a long line of waiting orders says nothing about the rest of the day (slope -0.5, t -0.1) or the night (5.6, t 0.7); gaps down show as much.
- **Not tradable, but telling:** the open-to-close shorts in noticed names (EV21) earn 8 / 9 / 70 by this morning's queue (slope t 4.5), and from 09:41 the same queue says nothing. So the crowd overpays *in the auction itself*. We see the queue only after it. A sign of it before 09:28 would be worth a lot; yesterday's queue isn't one.

## Third wave: the small public (F463)

**RT-02, the bell remembers.** Plans that reinvest dividends buy in the opening auction of the pay date. Where that auction swelled on the name's last three or four pay dates, it will again. Bought in the closing auction of the evening before, sold in the pay
date's opening auction; yields over 0.5%, ranks 1-1500, no expiries or index changes.

| | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| Top third by memory | 10.4 / 7.5 | **14.1 / 3.1** | 1,834 | 8.6 | 4.8 | **passes** (6 at t 2); every full year positive |
| Bottom third by memory | 1.0 / 0.7 | -4.6 / -1.9 | 1,079 | -7.8 | 4.9 | **passes** (4 under the main: 18.7, t 4.9) |
| Top third, the same names five sessions earlier | 0.1 / 0.1 | -0.3 / -0.2 | 1,824 | -2.4 | 4.8 | **passes** (4 under the main: 14.4, t 3.0) |
| By yield, top third: 0.5-0.75 / 0.75-1 / over 1% | 3.5 / 10.2 / 21.9 | 4.1 / 10.8 / 28.3 | 660 / 573 / 601 | | | under 0.75% it doesn't pay its cost |

- The cleanest result of the wave: a buyer who has to act on a known day, a mark known beforehand, and controls that make nothing. Ranks 501-1000 are weak in both periods (2.7, 1.8).
- Half its nights are also in the pay night of round 5's E-01 (1,731 of 3,498); the others made 17.0 (t 2.4) in 2018-21. E-01 holds the same stocks for the six sessions before. Take the memory as the mark for which stocks to hold, not as a second position.

**Dead on 2012-2017.** RT-01: the night after results does *not* pay more where the public leans against the move; it pays less (-6.1, t -3.5; it goes on further where the public runs along, 14.3 against 10.5). Found, not forecast, so no rule. RT-04: at 13:00 the lean means the same with
and without an item (-4.8, t -1.5). RT-03 and RT-07: the lean sorts neither deep gaps nor downgrades.
