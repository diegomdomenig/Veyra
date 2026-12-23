# Intraday round 5: the ideas of the eight pairs

*Collected 2026-12-22. Eight pairs of agents each discussed one area for about 20 turns and closed with a list. This page merges
the eight lists. **Nothing here has been tested by the project yet**: the owner decides what is tested next. Full rules, controls and
rejected ideas are in `talks/<pair>/theses.md`, the discussions in `conversation.md` beside them.*

## In short

- **77 ideas.** 59 are trades, 12 are weights or execution rules for existing trades, 3 are events too rare for a book, 3 are tests of
  an explanation.
- **They are about ten separate bets, not 77.** Fifteen ideas trade the same quiet peers, thirteen the same noticed stocks.
- **33 rest on the pair's own quick check, 10 on older result tables, 34 have never seen a return.**
- **Quick checks:** 378 variants logged with a result, plus 8 rows computed by hand, all on 2012-2017. The best numbers were chosen
  from those, so expect roughly half of what the tables show. 2018-2021 was not looked at for any new idea and is the judge, except
  for the 12 ideas marked "no clean years", which were read from tables that already contain it.
- The look-ahead test ran on every variant; in 3 of the 378 (two about suppliers, one dividend control) it found no trade to compare,
  so it shows nothing there. None of the three supports an idea on this page.
- The pairs rejected about 200 further ideas, with reasons, at the end of each list.

## How to read the tables

Gross in basis points (0.01%) per trade, hedged; then t and number of trades. "Cost" is modelled at $25,000 a trade. "Nearest" names
the closest thesis of rounds 3 and 4.

| Note | Meaning |
|---|---|
| needs orders after 09:28 | An opening order that must be sent after our planned broker (Alpaca) stops taking them. Not tradable there |
| sells through zero | One auction has to close a long and open a short. Ask the broker whether both orders can stand at once |
| parent already checked | The nearest trade has used its one look at 2022-2023, so a variant of it can't get a fresh one there |
| tick pilot | Uses retail marks, which many small stocks lost from October 2016 to September 2018 (fault 3, flagged) |
| auction size | Uses normal opening volume, which was wrong in spring 2016 (fault 4, repaired since) |
| ownership data | Used the holdings table with the missing managers (fault 1, repaired since) |

## All ideas

### A. Linked companies (one bet: the quiet peer of a stock that moved overnight)

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| L-04 | Limit-on-open at a third of the implied move, in place of a market order | **Checked:** 18.4, t 15.6, 47,859 (market order 15.6) | 4.4 | LK3, LK48 |  |
| L-01 | The jury: trade only if at least three peers that already trade have followed the news | **Checked:** 30.6, t 6.5, 2,319 | 5.2 | LK3 | part of L-04 |
| L-02 | The trait: some clusters pass news on every time, others never; learned from past opening prints, not returns | Untested: print slope 0.055 to 0.143 from lowest to highest fifth | 4-5 | LK41 | part of L-04 |
| L-03 | Unread names: the peer whose opening prints habitually lag those of its cluster | Untested: the habit repeats; no return seen | 5-7 | LK2 | part of L-04 |
| L-07 | Confirmed all night: the peer traded in the evening and the morning, never on the wrong side | **Checked:** 22.7, t 4.2, 1,538 (ranks 1-500) | 4-5 | LK3 | found by looking, in a hand-made cut outside the log; a simpler version failed (8.7, t 1.5) |
| L-08 | Large peers' prints grade the news, smaller peers are entered at 09:33 | Untested: base without the grade 9.2, t 7.5 | ~14 | LK3 |  |
| L-09 | Two clocks: large peers out at 09:40, small ones at the close | *Older table:* ranks 1-500 earn 11.4 in 5 minutes, 9.5 to the close | 4-6 | LK3 | weight, not a trade; no clean years; part of L-04 |
| W-01 | Nameless movers: the neighbour moved before the bell and nobody knows why | **Checked:** 9.4, t 6.4, 38,039 | 4.6 | LK3, LK48, NE60 | its no-link control has not been run |
| W-02 | Signed prices: peers of a takeover bid or an offering go on for a second day | **Checked:** 12.5, t 2.5, 4,062 | 5.6 | LK69, LL49 | found by looking |
| W-03 | One expected price for every quiet stock from all movers together (covariance matrix) | Untested: falls if W-01's control fails | 4.5 | NE60 | build, 2-3 days |
| R-04 | Follow the reporter into its peers only if a broker wrote about the reporter overnight | **Checked:** 22, t 6, 9,939 (nobody wrote: 11.3) | 4-5 | LK45 | control for size missing |
| W-07 | Peers of a move on results may be held longer, peers of a nameless move not | Untested: the peer's own next report agrees after results (t 4.5), not after nameless moves (0.9) | 0 | LK3 | weight, not a trade |
| W-08 | Weight peers by exchange (Nasdaq over NYSE) | **Checked:** 11.3 against 6.5; 1.9 standard errors after scaling | 0 | LK3 | weight, not a trade; weak |
| W-09 | Weight peers by how many unseen months the neighbour's report covers | **Checked:** 16.5 against 12.3; missed its own bar | 0 | LK43 | weight, not a trade; weak |
| S-11 | Yesterday's unexplained short selling as a small vote on peer and insider trades | **Checked:** 21.2 against 16.4 on LK48 | 0 | LK48, LK39, EV110 | weight, not a trade; parent already checked |

### B. The noticed stock: bought at the close, sold at the open (one family)

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| P5-01 | The night list by limit-on-close at the 15:40 price | **Checked:** 7.9, t 15.5, 98,574 (market 5.3, shuffled 1.2) | 3.6 | PF36 | hedge after hours |
| P5-02 | The same names turned round at the open: short last night's longs, by limit | **Checked:** 13.1, t 7.3, 42,335 (market 6.7, shuffled 2.0) | 3.2 | PF36, PF37 | sells through zero; tick pilot |
| S-03 | Short last night's longs that trade before the open and had heavy short selling | **Checked:** 25.6, t 6.9, 13,092 | 6.1 | PF36 | subset of P5-02; unexplained |
| P5-03 | Repeaters: names on the list two evenings in a row | Untested: forecast 9 | 3 | PF38 | subset of P5-02 |
| S-01 | Short yesterday's most noticed stocks only if net bought, up, and shorted heavily | **Checked:** 22.8, t 6.0, 8,082 (not up: -4.6) | 4.8 | FL26, FT21 | parent already checked; tick pilot |
| S-02 | Who bought the rise: short only the part of a rise made while retail was buying | Untested: no return seen | 4.8 | PF39, TS68 | tick pilot |
| S-04 | S-02 with its own control as the hedge (same rise, not bought by retail) | Untested | 2.5-3.3 | PF39 | only after S-02; tick pilot |
| P5-07 | The frenzy's round trip: long one night, short the next day | **Checked:** night 14.5, t 5.0, 6,977; the day leg is from a table | 5.4 + 3 | PF39 | same trade as S-05; no clean years; sells through zero; tick pilot |
| S-05 | The same round trip, going short only when S-01's conditions hold | *Older table:* night 19.8, day -12.9 (PF39) | 5.4 + 4.8 | PF39, FL26 | same trade as P5-07; no clean years; parent already checked; sells through zero; tick pilot |
| S-06 | Buy fallers in which dealers had to buy (low short share, retail heavy) | *Older table:* 6.7 in FT21's long side | 4.8 | FT21 | no clean years; tick pilot |
| S-07 | Stand aside on mornings when the whole short list gaps up together | Untested: fewer bad days, no new gross | 0 | PF31, PF6 | weight, not a trade; parent already checked |
| P5-05 | Label: how much of a stock's opening belongs to households (off-exchange prints just after 09:30) | Untested: the label repeats at 0.48-0.67 | 0 | PF36 | weight, not a trade |
| P5-10 | The same label measured from the trade files | Untested | 3 | new | weight, not a trade; data to build |

### C. Big falls and moves within the day

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| M-01 | The gate: after a Rule 201 lock with normal or high short share, short the first free open | **Checked:** 51.2, t 5.9, 4,409 (never locked 17.4) | 5.6 | FL67 (never run) | small auctions, $6,500-9,500 a name |
| M-02 | News falls of 4-8% go on in stocks that retail trades, and come back in the others | **Checked:** 69.3, t 6.0, 2,250 against -28.4 | 5.5 | NE68 | tick pilot |
| M-03 | Short-exempt volume on the locked day as a second meter for M-01 | Untested: counts only | 5.6 | M-01 | check the marking rule first |
| M-05 | Own bad news by crowd: offerings short in retail stocks, downgrades bought in the others | Untested: counts only | 4.8 | NE57, CF11, EV122 | parent already checked; tick pilot |
| M-06 | Falls within the session by crowd: buy only those in stocks with little retail | **Checked:** 60.9, t 3.0, 318 against 32.2 | 11 | PF45 | thin; tick pilot |
| M-08 | Buy 4-8% news falls in low-retail stocks by limit | **Checked:** 28.4, t 2.2, 1,067 without the limit | 4-5 | TS27 | parent already checked; the pair calls it its weakest |
| F-02 | Fade 3-deviation moves without news where retail chases the price | **Checked:** 22.0, t 5.1, 3,129 (leaning crowds 11.7) | 8.2 | PF45, TS66 | 6 in 2017; tick pilot |
| F-07 | Session fallers: more weight where retail is selling | **Checked:** the gap shrinks from 38 to 6 as the sample gets cleaner | 8-12 | PF45 | weight, not a trade; tick pilot |
| W-10 | Session fallers by a waiting order 9% down | **Checked:** 27.1, t 3.6, 10,571 | 4.1 | PF45, F98 | less in total than PF45 |
| S-10 | Buy breaks of old lows while the index falls too | **Checked:** 18.2 long side of 13.2, t 5.4, 4,821 | 7.3 | PF33 | missed its own bar |
| S-09 | Short names indicated more than 10% down: the last order free of Rule 201 | *Older table:* bought at 09:35 they lose 56.2 (TS60) | 7-10 | TS60, NE68 | no clean years; overlaps M-02 |

### D. Results, filings and analysts

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| R-01 | Newly bad cash flow, shorted when the row is first printed (release, or a later 10-Q) | **Checked:** 78.0, t 3.0, 576; later 10-Q 43.9, t 2.1, 443; already printed -6.8 | 5 | NE17 | control missing; expect half |
| R-02 | Stock and receivables: short the newly sick, buy the healed that fall | **Checked:** 51.3 by 09:45, t 3.4, 715; healed 74.6, t 2.1, 266 | 17; 5 | NE17 | no clean years for five sessions |
| R-03 | Live call against dead call: follow the first, fade the second | *Older table:* 28 to the next close, both halves of the decade | ~21 | NE1 | no clean years |
| R-05 | Staff up, sales not: headcount in the 10-K where there is no inventory | Untested: 1,184 filings | 5 | NE17, F131 | data to build 2018-21 |
| R-06 | The release that comes 15-120 minutes later than its own habit | Untested: up to 250 a year | 5 | EV70, NE18 |  |
| R-07 | Unfair comparison: last year's quarter held a one-off, no analysts | Untested: 4,878 headlines | 5-9 | NE13 | NE13 points the other way |
| R-09 | Calls that are running while the opening auction prints | Untested: 10,573 calls | 5-9 | NE4, NE1 | NE4's half lost 16 |
| R-10 | Buy repeated after a fall, target cut: short | *Older table:* about 52 less a control of 13-19 | 5.6 | LK26 | no clean years; weaker in 2018-21 |
| W-04 | The rehearsed filing: skipped EDGAR numbers before an 8-K | Untested: about 100 usable a year | 5 | new |  |
| M-04 | Upgrades in retail stocks are an exit: short; long in the others | Untested: counts only | 4.8 | EV122, LK22 | parent already checked; tick pilot |

### E. Dividends and other dated company events

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| E-01 | The dividend's tent: long six sessions into the pay date, then short three | **Checked:** 27.1, t 4.7, 2,789 (fading, 16 in 2017); 17.4, t 3.9, 2,797 | 6.0; 5.4 | FL59, CF1 | sells through zero; auction size; tick pilot |
| E-02 | Dividend hunters stop buying: short the ex-day where retail had bought most | **Checked:** 23.4, t 4.6, 1,266 (least bought -4.3) | 4.8 | FL61, CF4 | 2 in 2017; tick pilot |
| E-03 | Mechanical price cuts over 3% after retail buying | **Checked:** 56.4, t 3.5, 291 (all cuts 49.2) | 4.8 | CF2 | adds little to CF2; tick pilot |
| E-04 | Convertible: short the launch, turn long when it is priced | *Older table:* 22.6 and 42.4 in 2012-17 | 10 | CF11 | no clean years; data to build small |
| E-05 | The insider's first legal day, six months after the opposite trade | Untested: 45 a year | 6 | IN17 | rare event |
| E-06 | The acquirer may buy back its own shares again after the vote | Untested: about 30 in all | 6 | FL49 | rare event |
| E-07 | The bank exercised its whole share option: selling is over | Untested: 70 a year | 6.8 | CF10 | rare event |
| E-08 | Ex-dates with few others on the list draw more hunters | Untested: volume only | 4.8 | FL61 | test, not a trade; a test of E-02 |
| W-05 | Convertible settlement and warrant windows: forced buying day after day | Untested: 34 companies | 5 | CF11, PF18 | data to build |
| W-06 | Insider buys in round numbers are gestures; trade the others | Untested: 49% are multiples of 1,000 shares | 4.8 | EV111 | weight, not a trade; parent already checked |
| M-07 | Pledged insider shares: the lender sells below a price | Untested: perhaps 40-80 a year | ? | CF25 | data to build |
| R-08 | Share counts on the 10-Q cover, traded from May into the June rebalance | *Older table:* 109 in June (F161) | 5 | F161, F216 | no clean years; ownership data for one part |

### F. Runs of retail and dealer flow

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| F-01 | After eight days of one-sided retail trading stops, go with the old side for three sessions | **Checked:** 12.6, t 2.9, 7,788 (unbroken runs 0.2) | 4.0 | PF12, TS67 | sign opposite to the forecast; tick pilot |
| F-03 | The same for runs of off-exchange short selling | Untested | 4 | FT21, PF40 |  |
| F-04 | Retail nights signed by number of orders, not by volume | Untested: counts only | 2.9 | PF49 | tick pilot |
| F-05 | Silence at the high: everybody came, then trading stops and the price stays up | *Older table:* 9.2, t 3.8 (PF14's control, turned) | 6-7 | PF14 | no clean years |
| F-06 | A few large retail tickets without a crowd: follow for three sessions | Untested: counts only | 4 | TS76, PF49 | tick pilot |
| F-08 | Against a live retail run by day, with it by night | Untested: 3.9 by day in PF12's control | 3 a leg | PF12, PF49 | same table as F-01's control; tick pilot |
| F-09 | The wholesaler's price improvement as a quote of his inventory | Untested | 2.9 | new | data to build |

### G. Auctions and execution

| Id | Idea | Evidence, 2012-17 | Cost | Nearest | Notes |
|---|---|---|---|---|---|
| L-06 | Expiry Fridays: openings two to six times larger, so more money in the peer trade | **Checked:** 26.4, t 5.4, 2,606 | 4-5 | FL33, L-04 | auction size; 12 mornings a year |
| L-05 | Peers that open late: order into their own auction at 09:31 | **Checked:** 18.0, t 6.8, 4,808 (three minutes later 7.2) | 5-11 | FL30, TS34 | **needs orders after 09:28** |
| L-10 | Any quiet name that opens late, priced from its siblings | **Checked:** 24.1, t 4.0, 9,306 (12.2 without six days) | 5-16 | FL30, TS34, EV13 | **needs orders after 09:28** |
| P5-08 | NYSE names still shut at 09:33, by limit | **Checked:** 35.0, t 4.3, 10,989 (21.0 without six days) | 4.5 | FL30, TS34 | **needs orders after 09:28**; dying out |
| P5-04 | Auction map: who is always there decides which side pays | **Checked:** sales in index names 8.7, purchases outside 9.8 | 4.5 | FL12, CF38 | weight, not a trade; ownership data |
| P5-06 | The night that costs three days of borrow: buy tight names before it | Untested: forecast 6 | 5.5 | FL35, CF28 | test, not a trade; ownership data |
| P5-09 | Closing auctions larger than expected, not just large | Untested: forecast 12-20 | 4.5 | FL95, CF38 | parent already checked; auction size |
| S-08 | Hedge limit-on-close fills at the close, not at the next open | *Older table:* 7-41 with t about 2 today | 5-6 | TS88, PF25 | test, not a trade; engine change; no clean years |
| S-12 | Report the first five minutes of every trade; rest a limit before the auction | Untested: 0-5 | 0 | TS102 | weight, not a trade |

## Where the lists overlap

| Ideas | Verdict |
|---|---|
| L-01 to L-04, L-09 with W-01, W-03 | One trade on the same peers. L-04 is the entry, L-01 to L-03 choose the nights, W-01 adds new source stocks, W-03 replaces the average. Test as one family; results don't add up |
| P5-02 and S-03 | S-03 is a part of P5-02. Both pairs ran the same base (198,262 trades, 6.7) without knowing it |
| P5-07 and S-05 | The same round trip, written twice. Keep one, with S-05's morning condition as a variant |
| L-05, L-10, P5-08 | Three versions of "opens late". All need an order after 09:28 |
| M-06, F-02, F-07, W-10 | Four ways to choose or enter PF45's session fallers. M-06 buys where retail is absent, F-02 fades where retail chases, F-07 prefers retail sellers: compare them in one table |
| M-02 and S-09 | A stock down over 10% on news is in both |
| P5-05 and P5-10 | One label, two measurements. P5-05 first, it needs no data |
| F-01's control and F-08 | The same table |
| P5-10 and F-09 | Both need one more pass over the trade files; one pass serves both and also repairs fault 3 |
| E-05 | Pair 8 dropped the six-month rule as too well known, so there is no duplicate |

## How new they are

- **Clearly new, no forerunner in the 847 earlier intraday theses:** L-02 and L-03 (learning from past opening prints how far news travels), M-03 (short-exempt
  volume as a meter), R-05, R-06, R-07, W-04, W-05, W-06, M-07, E-06, F-09, P5-05, P5-10, S-02.
- **New condition on a known trade:** most of the rest, and nearly everything with a strong number: M-02 splits NE68, E-02 splits FL61, S-01
  splits FL26, L-01 and L-04 refine LK3, P5-01 changes the order of PF36.
- **Proposed before but never run:** M-01 (FL67's second leg), W-01 in part (LL22), E-05 (daily idea IN17).
- **From the conversation and not from an opening:** about half, by the pairs' own account. Several came from a failed test that the partner read the
  other way round (M-01, M-02, F-01).
- Whether pairs beat single agents can't be said yet. Six single agents gave 364 ideas in round 4, sixteen agents in pairs 77 here, but these come
  with controls and rejected rivals. Only tests on 2018-2021 can compare them.

## Data faults the pairs reported, and their repair (2026-12-22)

No idea, trade, alpha or strategy has been run again since the repair: every figure on this page and in the earlier summaries is from before it.

1. **Ownership: repaired.** The filter for impossible filing totals threw out correct 13F filings. It compared a filing with all the manager's earlier
   ones, small additions included, so a manager who files many additions looked a hundred times too large (Citadel, 13 quarters; before 2013 also
   T. Rowe Price, Credit Suisse and Lehman). It also refused real mergers of reports (BlackRock, all of 2017). It now compares with full reports only, and
   accepts a jump of 20 to 100 times when the positions fit inside their companies at the right prices. 1,446 filings came back, 23 more are
   rejected. Common-owner links, manager classes and holder tables are rebuilt; about 99% of the links are the same. The daily ownership alphas
   (two of them, OW23 and OW38, are inputs of strategy 1) have not been scored again.
2. **Limit-on-close trades: engine repaired.** They are now hedged at the fund's close, at the cost of a spread (`Spec.loc_hedge`; "open" gives the old
   behaviour). The published figures of FL12, TS88, PF4, PF25 and CF38 still carry the market's own night. Pair 5's version of the
   repaired hedge gave FL12 6.8 (2012-17; the table shows 18.4 for 2012-21) and CF38 3.6-4.4. Running all five again is idea S-08.
   **Done on 2026-12-22:** see `rerun_after_repair.md`. The effect sits in closes with forced volume (CF38, FL12's event days).
3. **Retail marks: flagged, not repairable.** (a) In ranks 1501-2000, 20% of names lost over 70% of their usual retail share in late 2016 (10% in ranks
   1001-1500, about 1% above). `Data.retail_ok` says where the marks can be used; no rule uses it yet. (b) Flow and retail signs are wrong
   while a stock is under Rule 201: `Data.locked(t)`. (c) **Open:** "all flow less retail" mixes two ways of signing trades and leans against retail by
   arithmetic. It sits in PF12's main variant, PF16 and one variant of the session-fallers rule (not in PF49, TS76 or LL104, as the pair
   thought) and is noted in the code. A clean measure needs another pass over the trade files, the one that F-09 and P5-10 need too.
4. **Auction records, 28 March to 22 April 2016: repaired.** Arca sent the official closes of NYSE stocks several times; the code added them up and took
   Arca for the home exchange of about 1,100 names, so opening and closing auction prices and volumes were wrong. The 20 days were read again
   from the trade files, and the panel and the intraday reference tables rebuilt. A smaller version of the same misreading remains before 2010, outside the intraday window.

## A possible order of testing (a proposal, not decided)

Each row is one run on 2018-2021 with the rule as written, and each starts with the control that could kill it.

| Step | Ideas | Why first |
|---|---|---|
| 0 | Repair faults 1 to 3 and the hedge (S-08) | Twenty ideas use the retail marks; four older families are misjudged today |
| 1 | L-04, L-02, L-03, L-01; W-01's no-link control | Largest number of trades, one run for the family. L-02 has its forecast written down before any return was seen |
| 2 | M-02, M-01 | Largest gains per trade with a clean split. M-02 also has room: about $57,000 a name |
| 3 | P5-01, P5-02 with S-03 and P5-03 | Highest t; small per trade but every day |
| 4 | E-01, E-02 | Dates known weeks ahead; E-01 has been fading |
| 5 | S-01, S-02 | S-02 can show whether retail buying is the cause |
| 6 | F-01, F-02, R-01 | Interesting, thinner evidence |
| Later | The 34 without any return, cheapest first; then the ones that need data | |

The pairs' code is kept locally in `data/research/intraday/r5_pairs/` (not in the repository); every quick check is a line in `probes.jsonl`.
