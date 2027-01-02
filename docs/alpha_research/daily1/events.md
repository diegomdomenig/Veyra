# events: what happens to a company besides its results

All numbers 2012-2023. "Residual" = the stock's return without market, industry (sic2), beta, volatility and size (model `core`), in basis points (bp). Event tables are my own scripts (looks are counted here); Sharpe ratios come from the lab. The book is $1 million: gross first, then the lab's modelled net at that size, and the size of the stocks concerned.
Time of a table row: "day 0" is the session of the first closing decision that may know the event; the columns after it begin at that close. `o->c` and `10->c`: from the opening auction, or from the average of 09:35-10:00, to the close, in the session of the first opening decision that may know it.

## What I believe now

(empty: nothing tested yet)

## Cycle 1: every kind of filing once

Written before any look (2027-01-02, 10:55).

**Question.** Which events besides results go on moving the price after one could know them? I look at every kind once with a sign and a horizon said before, so that luck can be counted.

| Kind | Sign | Where I expect it | Reason, and who is on the other side |
|---|---|---|---|
| Shares sold at a fixed price (424B5, 424B4) | - | days 22-63; in days 1-5 rather a small relief (+) | companies sell when the price is high; the buyers of the deal believe the story told. The relief: the stock was pressed until the deal was placed |
| Resale by holders (424B7), private sale (8-K 3.02) | - | 6-63 | holders who got shares cheaply sell for weeks |
| Shelf S-3 | - | 6-63 | a small company that files one needs money soon. S-3ASR (large companies, a formality) is the control: nothing |
| Lock-up end | - | days -5 to +1 | known date, sellers all at once. Should be known to everybody by now |
| New listing | - | 22-63 | optimists set the price, shorts are dear |
| Spin-off listed | + | 22-63 | holders of the parent throw away what they never chose |
| Buyer in a takeover (S-4, 425, proxy) | - | 6-63 | overpaying; in deals for shares arbitrageurs short the buyer |
| Target | + | 1-63, small | the spread to the offer price is the pay for the risk that it fails |
| Own tender offer | + | 1-21 and after | the company knows its value |
| 13D, proxy fight | + | 1-21 | somebody makes the managers work; the price takes weeks to believe it |
| 8-K: agreement signed 1.01, new control 5.01 | + | 1-21 | good news without a number is hard to value |
| 8-K: agreement ended 1.02, debt due 2.04, restructuring 2.05, impairment 2.06, listing at risk 3.01, auditor 4.01, old accounts 4.02, officers 5.02 | - | 2-63 | bad news told in dry words late in the day; funds that hold it sell slowly |
| 10-K/A, late filing, form 25, form 15 | - | 2-63 | trouble with the books |
| 7.01, 8.01, 5.03, 5.05, 5.07, 5.08, 13G | + / - | nothing | controls |

Wrong if: no kind outside the controls is beyond a t of 3 in the window named, or the controls are as strong as the rest.

**What came out** (own table `c1`, 416 cells; residual bp per event from the close at which it is known, t by day; "said" = the sign I had written down)

| Kind | a year | days 22-63 | 2012-17 / 18-23 / 20-23 | said? |
|---|---|---|---|---|
| Purchase or sale of a business done (8-K 2.01) | 444 | -90 (t 4.3) | -125 / -43 / +25 | yes, but not since 2020 |
| New debt (2.03) | 1,383 | -39 (3.4) | -50 / -29 / -17 | yes |
| Agreement signed (1.01) | 2,848 | -26 (2.9), days 6-21 -13 (2.6) | -37 / -14 / -19 | no, I said + |
| Late filing | 67 | -165 (2.8) | -131 / -210 / -141 | yes |
| Shelf S-3 | 71 | -144 (2.3) | -44 / -267 / -316 | yes |
| Proxy fight | 321 | -135 (2.6) | -52 / -245 / -224 | no |
| New 13D | 140 | -91 (2.1) | -68 / -122 / -84 | no; only the first day is up |
| Other news (7.01) | 5,637 | -17 (2.3), days 6-21 -8 (2.6) | -13 / -21 / -12 | "nothing" |
| Form 144 | 1,175 (nearly all 2022-23) | days 1-5 -25 (4) | | yes, sooner than I said |

Nothing in: accounts withdrawn, auditor, restructuring, agreements ended, own tender offers, S-4, 10-K/A, form 25 and 15 (few events, no t of 2.5). Changes of directors and officers are followed by -6 bp from the open to the close (t 6) and -4 from 10:00 (t 5.4): real and far below the costs.

In the lab, each kind held 63 sessions at the close: sold shares #605 0.42, shelf #607 0.56 (19 names), private sale #608 0.63, trouble #609 0.67, buyer #611 0.54; target #612 -0.58, activist #613 -0.60; my control "housekeeping" #614 **0.60**.

**What it means.** The signs for bad news were right, but the control is as good as the rest, and events I took for good news are followed by losses as well. So it is not about good and bad. Almost whatever a company files besides its results, the stock does a little worse for a quarter. That is the surprise to follow. (A drawback of plain forms: one kind alone is a weak score.)

## Cycle 2: the busy company

**Question.** Is it the filing as such, or what is in it? **Expectation** (before the test): the number of unscheduled 8-K filings, with a minus, beats any single kind; filings with money in them carry it; scheduled ones (votes, bylaws) show nothing. If the votes are as good, it is only a style (small, complicated, widely held).

| Test (close) | Gross | 12-17 / 18-23 / 20-23 | after styles | turnover | net $1M |
|---|---|---|---|---|---|
| #653 all unscheduled, 63 days | 1.11 | 1.16 / 1.09 / 0.86 | 1.50 | 7% | 0.65 |
| #654 a year | 0.75 | 0.48 / 0.96 / 0.90 | 1.27 | | |
| #655 change of it | 0.56 | 0.94 / 0.27 / 0.10 | 0.57 | | |
| **#656 deals and money only, 126 days** | **1.31** | 1.58 / 1.14 / 0.87 | **1.82** | 4% | 0.87 |
| #657 other news only | 1.02 | 0.83 / 1.19 / 1.14 | 1.47 | | |
| #659 people only | 0.98 | 0.54 / 1.33 / 1.44 | 1.14 | | |
| #660 control: votes, bylaws | 0.44 | 0.27 / 0.58 / 0.34 | 0.61 | | |

As expected: the filings with money in them are the best, no losing year, the scheduled ones weak. Two doubts: all of it comes from the less liquid two thirds (the most liquid: -0.3), and companies that are being taken over file deals too and don't move any more.

Also learned here (own table `c2`, 268 cells): a headline that shares are sold was followed by -79 bp in days 22-63 (t 2.8; liquid third -141, t 3.1), a **priced** sale by +21 on the next day and -55 in days 2-5 (t 4.5; 2018-23 -88); a 13D of a **known activist** (34 a year) by +79 from open to close (t 5.2), +41 from 10:00 (t 3.8), +31 on the next day and +98 in days 6-21 (t 2.8), all other 13D by -129 in days 22-63 (t 2.6). Purchases done: -117 in days 22-63 without takeover targets.

**What can't be tested here: new companies and companies in deep trouble.** The universe takes a stock after 240 sessions of history and above $5. So new listings, ends of lock-ups (day 180) and spin-offs in their first months are never in it, and bankruptcies are rare: 11 stops with a real loss since 2008 (the delisting returns are in the panel). Reverse splits: 2 a year. Forward splits (26 a year): +31 on the day after (t 2.6), -43 in days 2-5 (t 1.9), then nothing.

## Cycle 3: whose deals, which deals, and when the bill comes

I had seen the event table `c3` (232 cells, the same years) before I wrote the tests, so this is a description, not a fresh check. In it: a contract with money in the filing or a press release on top is followed by losses for half a year, a contract filed alone by nothing (+2, -6 bp).

| Test | Gross | 12-17 / 18-23 / 20-23 | after styles | turnover | net $1M |
|---|---|---|---|---|---|
| #807 deals without takeover targets | 1.23 | 1.40 / 1.12 / 0.93 | 1.79 | 4% | |
| **#809 deals told** (money in it, or press release on top), targets out | **1.47** (t 4.7) | 1.94 / 1.16 / 0.93 | **2.05** | 4% | 1.03 |
| #810 the same at the open | 1.38 (10:00: 1.46) | 1.84 / 1.08 / 0.84 | 1.92 | | below 0.4 |
| #813 control: contract filed silently | 0.23 | 0.37 / 0.14 / 0.10 | 0.43 | | |
| #819 deals ranked among companies of like size | 1.22 | 1.79 / 0.84 / 0.64 | 1.62 | | |
| #815 held only when the next results are near | 0.88, but 2.8% a year per gross | 0.89 / 0.89 / 0.59 | 0.85 | | |
| #817 held only when they are far | 1.00, 1.1% a year | 1.27 / 0.81 / 0.68 | 1.49 | | |

**The bill comes with the results** (own table `c5`, 32 cells; residual of the session that first reacts to a release):

| Deals told in the last 126 sessions | release day | 12-17 / 18-23 / 20-23 | the night of it alone | all other days |
|---|---|---|---|---|
| none (18 releases a day) | **+12 bp** (t 3.7) | 14 / 10 / 7 | +1 | +0.2 a day |
| one | -4 (0.9) | 2 / -11 / -14 | 0 | 0 |
| two or more (4 a day) | **-26 bp** (t 4.0) | -31 / -22 / -24 | -6 | -0.5 a day |

It holds in every third by liquidity (38 to 46 bp in the lower two, 20 in the liquid one). Nothing is made in the night of the release, all of it in the session after.

## Cycle 4: trade it there? and the sale of shares

**Expectation.** At the open after the release the deals should earn several times what they earn on other days; contracts filed silently and votes nothing. And a headline on a sale of shares should be a good short for a quarter when the company sells, not when holders sell.

| Test | Gross | 12-17 / 18-23 / 20-23 | |
|---|---|---|---|
| #842 deals told, morning after results, open | 1.04 (13% a year) | 1.13 / 1.00 / 0.72 | half is in the opening print: 09:35 0.57, average to 10:00 0.47; turnover 162% |
| #843 changes of people, same | 0.61 | 0.61 / 0.62 / 0.57 | |
| #844 both, two sessions | 0.89 | 1.25 / 0.65 / 0.88 | 10:00 0.81, net far below zero |
| #845, #846 controls: silent contracts, votes | 0.57, 0.18 | | the first is no clean nothing |
| #829 headline on a sale of shares, 63 days | 0.17 | 0.12 / 0.21 / 0.09 | #831 126 days -0.05, #834 count of a year 0.08 |
| #832 by the company, #833 by holders | 0.23, -0.17 | | the order is right, the size is nothing |
| #835 days 2-5 after the pricing | 0.87 (t 3.0) | 0.47 / 1.16 / 1.09 | turnover 43%, net below zero |
| #836 control: new debt | -0.59 | | |

**What it means.** The gain sits on the release day, but it can't be picked out: 38 bp between the extremes is too little for two trades in the morning. One has to hold the slow score through the release. And the sale of shares, the event everybody writes about, is nothing after momentum and value (the -79 bp of the event table were mostly these). Dropped.
