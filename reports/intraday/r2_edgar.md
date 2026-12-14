# Round 2, batch 3: SEC EDGAR as the primary news source

**Date:** 2026-12-13. **Window:** in-sample 2012-2019 only. Nothing from 2020 on was evaluated: the auction dataset ends on 2019-12-31, and the daily panel used for in-session costs was rebuilt to stop at that date (`r2_edgar.panel_is`).

**Ideas covered:** I6, I7, I8, I10, I11, I12, I13, I14 and I15 from `ideas_round2_information.md`, and M20 from `ideas_round2_mechanics.md`.

**Code:**
- `src/veyra/research/intraday/alphas/r2_edgar.py`: event timing, event builders, evaluators and Jev question sets.
- `src/veyra/sec/r2_overnight.py`: the EDGAR targets and fetching.
- `tests/test_r2_edgar.py`: 12 tests, including the acceptance-time rules.
- Scratch scripts: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\r2_edgar\`.
- Data: event tables and result JSONs in `data/research/r2_edgar/`; raw filings in `data/raw/sec/eightk_overnight/`; Jev caches in `data/research/news_jev/v1/8k_overnight/` and `data/research/news_jev/r2_edgar/{nt,typed}/`.

## Results first

**Candidates** (2012-2019; auction trades at 1 bp a side plus a SPY hedge, so 4 bp a round trip; continuous entries use quote-model costs; $25k a trade):

| candidate | events/yr | trades/day | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + | capped | top-5% days | move before acceptance | overlap with existing books |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **I11 insider purchase, overnight Form 4, MOO→MOC** | 310 | 1.23 | **37.8 (6.9)** | 4.0 | 33.8 | 25.8 | 0.55 | 2.77 / 2.49 | 8/8 | 0.10 | 0.89 | +1 bp (t 0.6) close→acceptance; +36 bp acceptance→09:25 | ≤ 3.5% of name-days, daily ρ ≤ 0.06 |
| **I11 insider purchase, in session, +1 min → close** | 80 | 0.32 | **36.0 (6.3)** | 10.6 | 25.4 | | 0.64 | 2.35 / 1.70 | 8/8 | 0.05 | 1.02 | +12 bp in the 30 minutes before, +28 bp at ±3 minutes | ≤ 2% |
| **I14 convertible issuance, short MOO→MOC** (day-0 leg) | 50 | 0.20 | **51.1 (3.2)** | 4.0 | 47.1 | 39.1 | 0.56 | 1.09 / 1.01 | 8/8 | 0.16 | 2.1 | −79 bp close→acceptance (t 6.8); 0 after | ≤ 5.8% |
| I8 typed distress 8-Ks, short MOO→MOC (pooled) | 112 | 0.44 | 17.4 (2.1) | 4.0 | 13.4 | 5.4 | 0.54 | 0.69 / 0.53 | 7/8 | 0.22 | 2.8 | +31 bp (t 3.0) before, +42 bp after, to 09:25 | ≤ 3.1%; ρ −0.12 to −0.19 with the liq fades |

**Verdicts against the pre-registered kill criteria:**
- **I11 passes** easily. Every gross dollar is outside the top 100 names (top 100: −0.4 bp). Legs: first purchase in 2 years 61.6 bp (t 4.7); after a 2σ drop 56.6 bp.
- **I14:** the reversal leg is **killed** (28 bp, t 0.4); the day-0 short is a candidate.
- **I8 passes marginally** (t 2.1). It is carried by rare non-reliance and acceleration filings; CFO exits make about 11 bp.
- **I15 is inconclusive:** 21 bp (t 0.8) on 49 trades; +2 days 44 bp (t 1.2).
- **Killed:** I6 (best variant t 1.4), I7 (no monotone score pattern; score ≥ 3 is 3.8 bp), I10 (−1.4 bp), I12 (+3 days 30 bp, t 0.8) and I13/M20 (about 0 bp).

**Leads, not pre-registered:**
- Shorting overnight ATM-programme prospectuses: +84 bp (t 2.6, 58 trades).
- Overnight 8-Ks that Jev calls down at conf ≥ 0.8, shorted: 58 bp (t 1.9, 275 trades). The longs reverse (−52 bp).
- Original 13Ds, MOO→MOC: 54 bp (t 2.6), all of it in names ranked 300+.

**Main pattern.** Where a filing follows a press release (confident 8-Ks, offerings, convertibles), the move is mostly done before acceptance. Where EDGAR is the only channel (Form 4s), there is no move before acceptance, and the open and the session both pay.

## I11. Insider purchases at Form 4 acceptance: **passes**

**Events** (`r2_edgar.insider_buys`, `insider_trades.parquet`):
- Form 4 originals, code P, non-derivative lines, summed per (filing, owner);
- $250k or more, or $100k or more when the owner's title is CEO or CFO;
- not flagged as a 10b5-1 plan (the footnote match; the checkbox only exists from 2023);
- 10% owners that are neither officers nor directors (funds) are dropped;
- mapped to securities through the CIK history (`insider.with_security`); one trade per company and session.

There are 2,743 overnight and 697 in-session member events in 2012-2019. The spec's counts (5,897 and 1,224) were taken before these filters and before dedup. Trades: 2,483 overnight and 640 in session.

| variant | trades | trades/day | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + | capped | top-5% days |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **overnight, MOO→MOC** | 2,483 | 1.23 | **37.8 (6.9)** | 4.0 | 33.8 | 25.8 | 0.55 | 2.77 / 2.49 | 8/8 | 0.10 | 0.89 |
| overnight, MOO→MOC d+1 | 2,482 | 1.23 | 44.2 (5.9) | 4.0 | 40.2 | 32.2 | 0.56 | 2.29 / 2.09 | 8/8 | 0.10 | 1.02 |
| overnight, MOO→MOC d+3 | 2,481 | 1.23 | 62.2 (5.1) | 4.0 | 58.2 | 50.2 | 0.56 | 2.20 / 2.07 | 8/8 | 0.10 | 1.07 |
| **in session, +1 min → close** | 640 | 0.32 | **36.0 (6.3)** | 10.6 | 25.4 | | 0.64 | 2.35 / 1.70 | 8/8 | 0.05 | 1.02 |
| in session, +5 min → close | 639 | 0.32 | 31.0 (5.9) | 10.6 | 20.4 | | | 2.16 / 1.46 | 8/8 | | |
| in session, +15 min → close | 640 | 0.32 | 22.5 (5.0) | 10.5 | 11.9 | | | 1.79 / 0.98 | 8/8 | | |
| leg: first purchase in 2 years, overnight | 285 | 0.14 | 61.6 (4.7) | 4.0 | 57.6 | 49.6 | 0.61 | 1.68 / 1.58 | 8/8 | 0.04 | 1.45 |
| leg: first purchase in 2 years, in session | 86 | 0.04 | 42.6 (3.8) | 9.7 | 32.9 | | 0.66 | 1.29 / 1.02 | 7/8 | 0.03 | 1.40 |
| leg: after a 2σ 5-day drop, overnight | 243 | 0.12 | 56.6 (3.5) | 4.0 | 52.6 | 44.6 | 0.56 | 1.22 / 1.14 | 7/8 | 0.03 | 1.88 |
| leg: after a 2σ 5-day drop, in session | 104 | 0.05 | 40.3 (2.3) | 11.4 | 28.9 | | 0.67 | 0.88 / 0.64 | 7/8 | 0.00 | 1.80 |
| leg: a second insider within 5 sessions, overnight | 476 | 0.24 | 11.8 (1.1) | 4.0 | 7.8 | −0.2 | 0.48 | 0.37 / 0.25 | 5/8 | 0.24 | 6.12 |
| leg: a second insider, in session | 68 | 0.03 | 16.3 (1.0) | 13.2 | 3.1 | | 0.53 | 0.37 / 0.07 | 5/8 | 0.15 | 3.25 |

Gross bp by year:

| variant | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| overnight, MOO→MOC | 37.6 | 54.4 | 27.4 | 44.9 | 58.4 | 18.9 | 34.7 | 31.3 |
| overnight, to d+3 | 74.8 | 114.4 | 24.9 | 71.1 | 125.4 | 30.8 | 40.4 | 38.5 |
| in session, +1 min → close | 58.6 | 28.9 | 45.6 | 29.7 | 14.9 | 34.1 | 20.4 | 62.1 |
| first purchase in 2 years, overnight | 44.1 | 131.1 | 88.4 | 32.9 | 106.6 | 1.9 | 33.4 | 77.6 |

Gross bp by liquidity group (rank of 21-day dollar volume; trades in brackets):

| variant | top 100 | 101-300 | 301-600 | 601+ |
|---|---|---|---|---|
| overnight, MOO→MOC | **−0.4** (357) | 46.3 (513) | 58.4 (612) | 34.5 (1,001) |
| in session, +1 min → close | 9.5 (95) | 32.0 (186) | 38.1 (179) | 52.2 (180) |

**Is the filing the first disclosure?** Mostly, yes.
- **Overnight.**
  - The side-signed, hedged return on the session before acceptance is −18 bp (t −4.3), and −169 bp over the four sessions before that (t −9.5). Insiders buy after falls, and the purchase is typically two days before the filing.
  - The pre-market move from the previous close to 09:25 is +55 bp (t 12.4, unhedged). That part of the reaction happens before the auction, so we do not get it.
  - Extended-hours bars (`r2_edgar.ext_move`, SPY-hedged) split that gap at the acceptance second. From the close to the last trade before acceptance: +1.3 bp (t 0.6); 86% of events had an after-hours trade in that window. From acceptance to 09:25: +36 bp (t 14.2). So nothing leaks before the filing: the whole pre-open move follows it.
- **In session** (minute bars, side-signed, SPY-hedged):
  - −63 to −33 minutes: −1.9 bp;
  - −33 to −3 minutes: +11.9 bp (t 3.7);
  - the 3 minutes either side of acceptance: +28.4 bp (t 16.4).

  The market reads EDGAR within a minute or two. The 36 bp to the close comes after that.

**Checks.**
- **Not an earnings effect.** Only 3 of the 2,483 overnight trades fall on an earnings session; without them the gross is 38.0 bp (logged).
- **Not a news effect.** Trades with a Benzinga article overnight make 54.9 bp (433 trades), those without 34.2 bp (2,050).
- **By buyer and size.**
  - CEO or CFO buyers: 44.5 bp (1,005 trades); others: 33.3 bp.
  - By purchase value: $250-500k 32.2 bp; $0.5-1M 46.1; $1-5M 43.5; over $5M 37.4.
- **By acceptance time.** 16:00-18:00: 39.0 bp (1,482 trades); after 18:00: 59.1 bp (494); pre-open: 13.7 bp (507). Pre-open filings have more of their move in the pre-market.
- **Opening print.**
  - Every trade had a valid auction print. On the daily open instead, the gross is 40.9 bp.
  - Entering at the 09:35-09:40 VWAP gives only 21.7 bp: about 16 bp of the day's move comes in the first minutes, so the opening auction matters.
- **Capacity.** Capped trades (over 10% of the smaller auction) make 29.7 bp, against 38.7 bp for the rest.

**Overlap with the existing candidates** (`r2_sharpen.overlap` against `r2_sharpen.reference_books`: J-B, the earnings open book, news C, the auction earnings gap, the tug of war, liq C1-C3):
- At most 3.5% of I11's name-days are also traded by any of them (the tug of war), and 0-0.2% by the news and earnings books.
- The correlation of daily gross P&L on common days is between −0.09 and +0.06.
- The overnight and in-session I11 books barely touch each other (0.5% of name-days, daily correlation 0.12).

**Reading.**
- This is the strongest result of the batch. It is mostly orthogonal to the news book: it is not about earnings, and 83% of trades have no overnight Benzinga article.
- The edge is entirely in names below the top 100 (−0.4 bp in the top 100). That fits slow attention to Form 4s in smaller names.
- Of the legs, "first purchase in two years" is stronger (61.6 bp, 8/8 years). "A second insider" is not (11.8 bp, t 1.1).
- The kill criterion (in-session gross below 8 bp and overnight below 6 bp) is nowhere near binding.

**Cost gap and levers.**
- Overnight, the net is already 34 bp at 1 bp a side (26 bp at 3 bp).
- In session, the cost is 10.6 bp, mostly half-spread. Exiting at the closing auction instead of a 15:5x VWAP would save about 2 bp.

## I12. The activist ladder: **killed** (pre-registered: below 30 bp to +3 days, or t below 2)

**Events** (`r2_edgar.activist_events`, `stakes_filings.parquet`; merger and voting-agreement 13Ds excluded):
- `orig`: an original 13D. It is `serial` when the filer had at least two earlier original 13Ds (counted point in time, from 2004).
- `switch`: a 13G→13D switch.
- `escalate`: a 13D/A that adds a demand flag (board, sale, strategic, engagement, management) or raises the stake by 1 point or more.
- `exit`: a 13D/A below 5%, traded short.
- New 13G by an active adviser: an original 13G whose filer is of type IA and is not on a list of large passive and bank complexes.

| rung | trades (MOO→MOC) | MOO→MOC bp (t) | to +3 days bp (t) | in session, +1 min → close: bp (t), trades | yrs + (MOC) |
|---|---|---|---|---|---|
| original 13D | 244 | 53.8 (2.6) | 30.4 (0.8) | 30.3 (1.3), 73 | 7/8 |
| original 13D, serial filer | 143 | 47.9 (1.9) | 43.4 (1.2) | 41.9 (1.5), 36 | 7/8 |
| 13G→13D switch | 51 | 96.9 (1.6) | 181.3 (1.5) | 15.1 (0.2), 13 | 5/8 |
| escalation | 494 | 15.5 (1.5) | 1.9 (0.0) | 13.3 (1.2), 100 | 6/8 |
| exit (short) | 391 | 10.1 (0.8) | 31.7 (1.4) | 21.3 (1.8), 75 | 4/8 |
| new 13G, active adviser | 1,029 | 20.9 (1.2) | 40.5 (1.7) | not run | 7/8 |

**Move before acceptance (original 13Ds).**
- **Overnight:** +58 bp on the session before (t 2.7) and +78 bp over the four before that. The pre-market gap after an overnight acceptance is +377 bp (t 9.8).
- **Extended hours (overnight):** +40 bp from the close to acceptance (t 3.9; 77% of events traded in that window), then +190 bp from acceptance to 09:25 (t 8.5). There is some leakage, but most of the move follows the filing and is gone by the open.
- **In session:** +40 bp in the 30 minutes before acceptance (t 2.8), and +100 bp in the 3 minutes around it (t 5.0).

As the spec warned, much of the information is out before the open. What is left at the MOO is 54 bp to the close and nothing reliable after it.

**Reading.**
- The originals have a real day-0 effect: 53.8 bp, t 2.6, 7/8 years. But at the pre-registered horizon of +3 days it is 30 bp with t 0.8, so the idea is killed.
- The switches look large (97 and 181 bp), but on 51 trades with t 1.5.
- The overnight "original 13D, MOO→MOC" is worth keeping as a feature. All of its gross is in names ranked 300+: 139 bp in 601+, against −140 bp in the top 100.

## I10. Late-filing notices: **killed** (pre-registered: below 20 bp)

- **Events:** NT 10-K and NT 10-Q originals (548 fetched). Jev classified the Part III narrative with a custom question set (`nt`: accounting, transaction or administrative reason; plus direction).
- **Counts:** 152 overnight member events and 14 in session in 2012-2019. Overnight, 93 give an accounting reason, 40 administrative and 19 transaction.

| variant (short) | trades | MOO→MOC bp (t) | to +5 sessions bp (t) |
|---|---|---|---|
| all | 151 | −1.4 (−0.4) | −49.3 (−1.4) |
| accounting reason | 93 | −6.0 (−0.1) | −50.4 (−1.1) |
| accounting or transaction | 111 | 7.5 (0.3) | −44.0 (−1.1) |
| administrative | 40 | −26.3 (−0.6) | −64.3 (−0.7) |
| all, in session +1 min → close | 14 | 129.6 (1.4) | |

**Reading.**
- The bad news is priced before the open: the pre-market gap is −136 bp, in the short's favour (t 2.6). After that the stock rebounds over five sessions.
- In extended hours, nothing moves before acceptance (−4.7 bp, t 0.0), and the move from acceptance to 09:25 is +109 bp in the short's favour (t 2.8). The filing is the news, but the pre-market prices it.
- There are too few events in a top-1000 universe: about 19 a year.

## I13 and M20. Overnight equity offerings, day-one support: **killed**

**Events.**
- Overnight 424B prospectuses of universe companies: `events.parquet` offering and resale_offering rows, without banks' note programmes.
- The first 60 kB of each submission was fetched, and the cover classified by regexes (`r2_edgar.offering_type`):
  - the security: common, convertible, preferred, debt or other;
  - whether it is an at-the-market (ATM) programme;
  - whether there are selling holders;
  - whether it is preliminary.
- **2012-2019 member events:** 931 common (60 of them ATM), 183 convertible, 138 preferred, 1,340 debt, 1,007 other.
- **Common, non-ATM:** 903 company-sessions. 310 had no pre-market trade (so no gap), 205 gapped −2% or worse, and 200 gapped below −2σ.

| variant (buy) | trades | gross bp (t) | net | yrs + |
|---|---|---|---|---|
| M20: gap ≤ −2%, MOO→MOC | 205 | 3.0 (0.2) | −1.0 | 4/8 |
| I13: gap z ≤ −2, MOO→MOC | 200 | −6.8 (0.0) | −10.8 | 3/8 |
| I13: gap z ≤ −2, to d+3 | 200 | 3.1 (0.0) | −0.9 | 4/8 |
| all common offerings, MOO→MOC | 903 | 0.0 (0.2) | −4.0 | 3/8 |
| gap z ≤ −2, secondary (selling holders) | 71 | 21.8 (0.8) | 17.8 | 6/8 |
| gap z ≤ −2, primary | 129 | −22.5 (−0.1) | −26.5 | 4/8 |
| ATM programme announcements | 58 | **−84.1 (−2.6)** | −88.1 | 1/8 |

**Move before acceptance** (extended hours, SPY-hedged, signed so that a fall is positive):
- all 424B events: −27.5 bp from the close to acceptance (t 11.2), then −11.8 bp more by 09:25 (t 5.1);
- ATM programmes: −20.2 bp before acceptance (t 2.5) and −7.1 bp after it.

The prospectus usually follows a launch press release and the pricing, so for offerings the 424B is not the first disclosure.

**Reading.**
- There is no day-one support after the discount gap. The average pre-market gap on the M20 set is −4.6%.
- Secondaries look better than primaries, but on only 71 trades.
- **The ATM result is the surprise.** Buying after an overnight ATM prospectus loses 84 bp by the close (t −2.6, 58 events), so shorting it makes 84 bp. It was not pre-registered and the sample is small: a lead, not a candidate.

## I7. The burial score: **killed** (pre-registered: below 4 bp and no monotone pattern)

**Events:**
- Every overnight non-2.02 8-K of a member, 2012-2019 (60,791 filings fetched), shorted MOO→MOC, one trade per company and session.
- Score = after 17:30 + before a weekend or holiday + on the Item deadline (report date + 4 business days) + a bad item (1.03, 2.04, 2.06, 3.01, 4.01, 4.02, 5.02 departure lines) + late hour for the firm (above its own 90th percentile, at least 8 prior filings) + no EX-99 press release attached.
- 55% of the filings have no EX-99.

| variant (short) | trades | trades/day | gross bp (t) | cost | net | net at 3 bp | Sharpe g / n | yrs + |
|---|---|---|---|---|---|---|---|---|
| score ≥ 3 (real EX-99 flag) | 9,086 | 4.5 | 3.8 (0.9) | 4.0 | −0.2 | −8.2 | 0.59 / −0.03 | 5/8 |
| score ≥ 3 and Jev down, conf ≥ 0.8 | 29 | 0.01 | 225 (1.4) | 4.0 | 221 | 213 | 0.47 / 0.47 | 6/8 |
| control: Jev down, conf ≥ 0.8 | 275 | 0.14 | 58.3 (1.9) | 4.0 | 54.3 | 46.3 | 0.66 / 0.61 | 6/8 |

Gross by score (short all overnight 8-Ks, not logged):

| score | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| trades | 14,629 | 20,102 | 14,631 | 7,201 | 1,670 | 198 | 17 |
| gross bp | 1.9 | 0.6 | −0.8 | 3.6 | 5.6 | −6.9 | 31.1 |

**Reading.**
- There is no monotone pattern: scores 3-4 are 4-6 bp, 5 is negative.
- Burial timing carries no information that the auction has not priced. The earlier proxy run (9.01 without an exhibit, 3 logged runs) gave the same answer: 5.6 bp (t 1.3).
- The interaction with Jev down (225 bp) rests on 29 trades and t 1.4. The control (Jev down alone) does most of the work, and is covered under I6.

## I6. Overnight 8-Ks scored at the source: **killed** (pre-registered: below 5 bp or t below 2)

**Events:**
- The same 60,791 overnight non-2.02 member 8-Ks.
- Item text and EX-99, anonymised, scored by Jev with the default questions (`source="8k_overnight"`, 62,109 units including second share classes, $4.00).
- Trade the Jev direction at conf ≥ 0.8, MOO→MOC.
- Orphan: no Benzinga article from 3 hours before acceptance to 09:25 of the trade session, on stories naming at most 2 tickers.

| variant | trades | trades/day | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + | capped | top-5% days | longs / shorts bp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| conf ≥ 0.8 | 428 | 0.21 | 19.0 (1.0) | 3.8 | 15.2 | 7.6 | 0.52 | 0.28 / 0.23 | 5/8 | 0.11 | 6.7 | −51.8 / +58.3 |
| conf ≥ 0.6 (extra trial) | 1,593 | 0.79 | 8.1 (1.1) | 3.4 | 4.6 | −2.2 | 0.52 | 0.31 / 0.18 | 5/8 | 0.13 | 6.3 | −26.8 / +40.4 |
| orphan | 119 | 0.06 | 37.9 (0.7) | 3.9 | 33.9 | 26.1 | 0.56 | 0.27 / 0.24 | 5/8 | 0.21 | 3.3 | +27.7 / +43.4 |
| materiality ≥ 2 | 405 | 0.20 | 19.7 (0.9) | 3.8 | 15.8 | 8.2 | 0.53 | 0.28 / 0.23 | 5/8 | 0.11 | 6.7 | −52.7 / +61.8 |
| fresh (filed within a business day of the event) | 359 | 0.18 | 12.6 (0.8) | 3.8 | 8.8 | 1.2 | 0.53 | 0.20 / 0.14 | 4/8 | 0.08 | 10.2 | −59.3 / +60.8 |
| pre-market gap agrees, \|z\| ≥ 1 | 317 | 0.16 | 35.6 (1.4) | 3.9 | 31.7 | 24.0 | 0.53 | 0.44 / 0.39 | 5/8 | 0.12 | 4.3 | −69.3 / +91.3 |
| orphan and materiality ≥ 2 | 114 | 0.06 | 39.1 (0.7) | 3.9 | 35.2 | 27.3 | 0.56 | 0.27 / 0.24 | 5/8 | 0.21 | 3.3 | +26.4 / +46.2 |

Gross bp by year (conf ≥ 0.8): 2012 55, 2013 −34, 2014 59, 2015 −23, 2016 116, 2017 7, 2018 −69, 2019 46. By liquidity group: top 100 −20 (46 trades), 101-300 81 (82), 301-600 −25 (119), 601+ 30 (181).

**Move before acceptance.**
- Daily: the side-signed hedged return on d-1 is +82 bp (t 3.0), and the pre-market gap to 09:25 is +637 bp (t 9.5).
- Extended hours (conf ≥ 0.8, 89% traded before acceptance): +277 bp from the close to acceptance (t 5.3), and +285 bp from acceptance to 09:25 (t 5.6).
- Orphans: +41 bp before acceptance (t 2.7) and +94 bp after it (t 3.5).

So most confident 8-Ks follow a press release that the market has already traded. By the open, nearly everything is priced.

**Reading.**
- No variant reaches t 2. The gross numbers are a sum of a short side that keeps going (+58 bp, the same 275-trade book as the I7 control at t 1.9) and a long side that reverses (−52 bp).
- Short-only overnight 8-Ks scored down at conf ≥ 0.8 are a lead for J-B-style short books, but this was not pre-registered, and the pre-market already moves about 7%.
- The orphan legs have the largest gross (38-39 bp) on 114-119 trades with t 0.7. Too noisy to tell.

## I8. Typed governance and distress 8-Ks: **passes, marginally** (pre-registered: pooled below 10 bp or t below 2)

**Events.**
- A regex prefilter on items 4.01, 4.02, 3.01 and 2.04 and on the phrases (`typed_prefilter`) kept 6,958 overnight and 1,641 in-session 8-Ks.
- Jev classified them with a small custom set (`TYPED_QUESTIONS`, `source="typed"`, $0.47):
  - event: CFO exit, covenant relief, auditor exit, non-reliance, deficiency notice, acceleration, convertible, stock acquisition, other;
  - deal size: large, small or n/a.
- I8 shorts the first six classes at event conf ≥ 0.6.

| variant (short) | trades | trades/day | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + | capped | top-5% days |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **pooled, MOO→MOC** | 893 | 0.44 | **17.4 (2.1)** | 4.0 | 13.4 | 5.4 | 0.54 | 0.69 / 0.53 | 7/8 | 0.22 | 2.8 |
| pooled, in session +1 min → close | 106 | 0.05 | −12.0 (−1.0) | 9.4 | −21.3 | | 0.53 | −0.39 / −0.67 | 2/8 | 0.28 | |

- **By year (overnight):** 2012 2, 2013 27, 2014 39, 2015 −24, 2016 13, 2017 24, 2018 32, 2019 14.
- **By liquidity group:** top 100 10.0 (82 trades); 101-300 34.2 (155); 301-600 7.0 (294); 601+ 20.4 (362).
- **By class (overnight, not logged):**
  - CFO exit: 587 trades, 10.6 bp (t 1.4);
  - covenant relief: 75 trades, −49 (t −1.8);
  - auditor exit: 105 trades, 8.8;
  - non-reliance: 40 trades, 130 (t 2.4);
  - deficiency notice: 68 trades, 2.6;
  - acceleration: 18 trades, 373 (t 1.5).

**Move before acceptance.**
- Overnight, extended hours: +31 bp from the close to acceptance (t 3.0), then +42 bp to 09:25 (t 4.5). The daily pre-market gap is +141 bp (t 5.1).
- In session: +3 bp from −60 to −30 minutes; +15.5 bp in the 30 minutes before acceptance (t 2.1).

**Reading.**
- The pooled overnight book clears the bar, but only just: t 2.1, with 7 of 8 years positive.
- Two-thirds of the trades are CFO exits at about 11 bp. The heavy hitters are non-reliance (restatement) filings and acceleration notices, which are rare: 58 trades in 8 years.
- The in-session version loses money, so the effect, such as it is, lives in the auction book.
- It is a modest candidate. Its daily P&L correlates −0.12 to −0.19 with the liq fades, and it shares at most 3% of name-days with any existing book.

## I14. Convertible issuance: reversal **killed**, day-0 short **candidate** (pre-registered kill: reversal below 30 bp or t below 1.5)

**Events.**
- Overnight convertible offerings, from two sources:
  - 424B prospectuses classified as convertible (85);
  - overnight 8-Ks typed "convertible" by Jev (315).
- First event per company within 5 days. The amount is parsed from the text (`convertible_amount`), and the size is amount over market cap at the prior session.
- The pre-registered set is size ≥ 3% with no buyback mentioned.

| variant | trades | trades/day | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + | capped | top-5% days |
|---|---|---|---|---|---|---|---|---|---|---|---|
| size ≥ 3%, no buyback: short MOO→MOC | 166 | 0.08 | 55.3 (2.0) | 4.0 | 51.3 | 43.3 | 0.60 | 0.71 / 0.66 | 7/8 | 0.16 | 2.3 |
| size ≥ 3%, no buyback: reversal, buy MOC d → MOC d+5 | 166 | 0.08 | 27.7 (0.4) | 4.0 | 23.7 | | 0.46 | 0.21 / 0.18 | 3/8 | 0.02 | 8.0 |
| **all convertibles: short MOO→MOC** | 400 | 0.20 | **51.1 (3.2)** | 4.0 | 47.1 | 39.1 | 0.56 | 1.09 / 1.01 | **8/8** | 0.16 | 2.1 |
| all convertibles: reversal, d → d+5 | 400 | 0.20 | 27.1 (1.0) | 4.0 | 23.1 | | 0.48 | 0.31 / 0.26 | 6/8 | 0.03 | 6.8 |

- **By year** (all convertibles, short MOO→MOC): 2012 58, 2013 60, 2014 30, 2015 8, 2016 91, 2017 59, 2018 60, 2019 50.
- **By liquidity group:** top 100 65 (41 trades); 101-300 64 (104); 301-600 13 (123); 601+ 72 (132).
- **By source:** 424B 63.5 bp (t 1.8, 85 trades); 8-K 47.8 bp (t 2.6, 315).

**Move before acceptance.**
- Extended hours: −78.5 bp from the close to acceptance (t 6.8, signed so that a fall is positive), and nothing from acceptance to 09:25 (−0.4).
- Daily: the pre-market gap is −99 bp (t 4.3), and the stock is up 26 bp on d-1.

The launch is usually announced by press release after the close, and the filing follows. So EDGAR is not first here, but the stock keeps falling through day 0 after the gap.

**Reading.**
- The pre-registered reversal is not there (28 bp, t 0.4, 3/8 years), so the idea as specified is killed.
- The day-0 hedging-pressure short (the first leg of the same spec) is one of the batch's best results:
  - 51 bp, t 3.2, 8/8 years, at 0.2 trades a day;
  - it barely overlaps any existing book (at most 5.8% of name-days, the tug of war);
  - it works in every liquidity group except 301-600.
- The size filter did not help: 55 bp at ≥ 3% against 51 bp for all. The all-convertibles row is a second trial.
- In session there were only 7 large events, which is too few to run.

## I15. Stock-financed acquisitions, short the acquirer: **inconclusive** (pre-registered kill: below 15 bp; it is above, but t is 0.8)

Jev "stock acquisition" with deal size "large" at conf ≥ 0.6. There are 49 overnight trades and 7 in session.

| variant (short) | trades | gross bp (t) | cost | net | net at 3 bp | hit | Sharpe g / n | yrs + |
|---|---|---|---|---|---|---|---|---|
| MOO→MOC | 49 | 21.4 (0.8) | 4.0 | 17.4 | 9.4 | 0.55 | 0.31 / 0.25 | 5/8 |
| MOO→MOC d+2 | 49 | 44.3 (1.2) | 4.0 | 40.3 | 32.3 | 0.47 | 0.37 / 0.33 | 5/8 |
| in session +1 min → close | 7 | 29.1 (0.3) | 6.5 | 22.6 | | 0.57 | 0.10 / 0.08 | |

- **Move before acceptance:** +12 bp before acceptance (t 0.2), then +91 bp from acceptance to 09:25 (t 3.0), with the pre-market gap at +128 bp (t 2.7).
- **Reading:** the gross is above the bar, but on 49 trades in 8 years nothing can be concluded. It is not a candidate, and not worth more data from this universe.

## Trials, usage and notes

**Trials.**
- 77 runs are logged in `runs.parquet` under family `r2_edgar`:
  - I11: 22;
  - I12: 17;
  - I10: 9;
  - I13 and M20: 7;
  - I7: 6;
  - I6: 7;
  - I8: 2;
  - I14: 4;
  - I15: 3.
- Five of them are bad: an I11 script forgot `k=k`, so four "+1" runs duplicate k=0 under the wrong label, and one run was logged twice before a crash. That leaves **72 distinct trials**.
- Per-class tables, score tables, overlaps and extended-hours splits are diagnostics and were not logged.

**Jev (my spend only): $4.49.**
- `8k_overnight`: 62,109 units, $4.00.
- Custom `typed`: 8,599 units, $0.47.
- Custom `nt`: 545 units, $0.02.

The key went from 31.33 to 37.65. The rest is the parent's intraday 8-K scoring.

**EDGAR: about 77,900 requests at 6 a second or less, with 0 errors and 0 missing.**
- Overnight 8-Ks: 60,791 (11.6 GB raw, because bodies are capped at 600 kB).
- 424B heads: 11,396, plus about 5,150 wasted range requests (EDGAR ignores `Range`).
- NT notices: 549.
- About 16 test fetches.

2020-21 overnight 8-Ks were **not** fetched; I prioritised 2012-2019 members. The 424B and NT targets include 2020-21.

**Caveats.**
- The "move before acceptance" for overnight events uses extended-hours minute bars (`r2_edgar.ext_move`, SPY-hedged). After-hours prints are thin: 77-90% of events have a trade between the close and acceptance.
- In-session exits are the last 3-minute VWAP before the close, not the MOC.
- Overnight trades are MOO→MOC on the auction dataset, with SPY hedged at the auctions.

**Requested changes to shared modules** (not made):
1. `eightk.fetch_one` / `download`: a `raw_dir` and manifest parameter, so other fetchers can reuse them.
2. A streamed head fetch in `SecClient` (EDGAR ignores HTTP Range; see `r2_overnight.get_head`). `T.split_submission` should also tolerate a cut body (an unterminated `<DOCUMENT>`).
3. `minute_events`: an MOC exit and a next-open exit; `run_many` should tolerate specs with no trades (it raises `ColumnNotFoundError: session`).
4. `auction.evaluate`: a `family` parameter (it hard-codes "auction").
5. `jev.run`: a `questions` parameter with its own cache key, to replace `r2_edgar.jev_custom`.
6. Panels cut at 2019: `minute_events` maps bar columns with the 2021 panel. `r2_edgar.panel_is` reindexes, but a shared helper would be safer.
7. A sector hedge for M20-type offering trades.
