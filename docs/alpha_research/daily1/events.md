# events: what happens to a company besides its results

All numbers 2012-2023. "Residual" = the stock's return without market, industry (sic2), beta, volatility and size (model `core`), in basis points (bp). Event tables are my own scripts (looks are counted here); Sharpe ratios come from the lab. The book is $1 million: gross first, then the lab's modelled net at that size, and the size of the stocks concerned.
Time of a table row: "day 0" is the session of the first closing decision that may know the event; the columns after it begin at that close. `o->c` and `10->c`: from the opening auction, or from the average of 09:35-10:00, to the close, in the session of the first opening decision that may know it.

## What I believe now

1. **One thing here is worth keeping: the busy company.** Companies that filed many 8-Ks about deals (and told them in a press release) and about changes of people in the last half year do worse than quiet ones. #1061: gross 2.14, net 1.56 at $1 million, turnover 6% a day, both halves and 2020-2023 alike. The form with fewer choices is #809 (deals told alone, styles left in): gross 1.47, net 1.03.
2. **It is not proven.** My one prediction for fresh years (October 2009 to 2011, form #1054) failed: 0.63 where I had said above 1. I guess 1.3 to 1.5 gross and about 1 net. The lab's look-ahead checks are still waiting; my own rebuild from the raw filings, a day later, gives the same.
3. **Where it is lost, but not why.** About half of it is lost around the next results, most of that in the session after the release (-31 bp between busiest and quietest, t 5.4), the rest drop by drop. No number of the quarter explains it, nor the surprise against the estimate, nor the outlook, nor the "adjusted" profit; all numbers together take away a fifth. The count is not a stand-in: growth of debt, goodwill, assets, interest and shares gives 0.06 (#1064), the count without them 2.13 (#1065).
   It does not pay to hold it larger around the results: the added trades earn about 6 bp a dollar, the plain ones 15.
4. **Single events are weak as alphas.** In the lab, sales of shares, private sales, shelves, trouble, takeover buyers and activists gave between -0.6 and 0.7 gross. Trading a filing on its day does not pay its costs.
5. **Long event tables mislead.** -79 bp in days 22-63 after news of a sale of shares became 0.17 in the lab. Beyond the first week believe the book, not the table.
6. Takeover targets pay what merger arbitrage pays, with its bad months (cash deals: 2.5% a year, worst month -2.9%; deals in shares: 5.4%, worst -11.7%).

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

## Cycle 5: three kinds of busy, one bill or a kind of company?

**Questions and expectations, before the tests.** (a) Deals, changes of people and other news hardly move together (0.13 to 0.46), so their mean should be steadier than each. (b) If the loss is the surprise over what a deal costs, it is paid once, at the first release after it: deals told since the last release carry all, older ones nothing. (c) Published: prices overreact to good news in 8-Ks; so a jump of 5% on a filing should be given back in months 2 and 3 (my table `c7`: -81 bp, t 3), a jump without a filing not.

A paper on this exists (Zhao, Management Science 2017: companies with many 8-Ks earn less later; he reads it as less pay for less uncertainty). So the direction is not my discovery, and was in the world before my years.

| Test (close) | Gross | 12-17 / 18-23 / 20-23 | after styles | turnover | net $1M |
|---|---|---|---|---|---|
| **#1032 busy mix**: deals told, other news, people, 126 days | **1.56** (t 4.9) | 1.51 / 1.63 / 1.65 | **2.17** | 5% | 1.12 |
| #1033 the same at the open | 1.57 (10:00: 1.57) | 1.45 / 1.70 / 1.74 | 2.18 | 5% | 0.3 to 0.5 |
| #1034 quarter, #1035 year | 1.37, 0.98 | 1.47 / 1.33 / 1.04, 0.89 / 1.08 / 1.08 | 1.83, 1.65 | 7%, 4% | 0.83, 0.65 |
| #1036 without the other news | 1.61 (t 5.1) | 1.66 / 1.60 / 1.56 | 2.09 | 5% | 1.12 |
| #1048 deals told since the last release | 1.11 | 1.34 / 0.97 / 0.45 | 1.52 | 9% | 0.88 |
| #1049 deals told before it | 1.20 | 1.51 / 0.94 / 0.87 | 1.58 | 4% | 0.77 |
| #1050, #1051 deals told in 63, 252 days (126: 1.47) | 1.42, 1.04 | 1.77 / 1.18 / 0.82, 1.30 / 0.85 / 0.71 | 1.88, 1.79 | | |
| #1037 trouble with the books (late filing, amended report, S-3, listing at risk, impairment) | 0.81 | 0.38 / 1.11 / 1.04 | 0.71 | 4% | 0.82 |
| #1045 jumped 5% on a filing; #1046 without one; #1047 fell on a filing | -0.35; 0.55; 0.67 | | -0.50; 0.00; 0.59 | | |

**What it means.** (a) Yes. (b) **No**: old deals tell as much as new ones. So part of it is the kind of company, not the surprise over one deal. The release is where it shows, for both. (c) **No**: the -81 bp of my table did not survive the lab's book. Once more a mean over events with few large numbers and no styles in it misled me: **for horizons beyond a week I trust the book, not the event table.**

## Cycle 6: how a filing is made, and who buys 5% (own tables `c6` to `c8`, 380 cells)

- **Late, in the evening, on a Friday**: nothing. Filings at the legal limit of 4 days, after 17:00, or on Friday after 16:00 are followed by the same as others. Companies don't hide in the calendar, or nobody is fooled.
- **Reaction of the day to a deal**: deals that were liked and deals that were not both lose later (fell 2%: -87 bp in days 22-63, t 2.6; rose a little: -41, t 3.2).
- **Changes of people**: with an exhibit (a press release) -19 bp in days 22-63 (t 2.2), without -2, together with the yearly vote nothing.
- **13D**: the list "known activist" in the table is written today (hindsight). Counted from what was known then (3 or more other targets in the 3 years before, 35 a year): about +67 bp from open to close, +35 from 10:00 (t 3.5), +33 on the next day, then nothing firm. Too few to earn anything: at $20,000 a position about $4,000 a year.
- **Takeovers**: terms are known for 26 targets and 41 buyers a year in our universe, until 2021. Targets for cash, equally weighted, returned 2.5% a year with a worst month of -2.9%, targets for shares 5.4% with a worst month of -11.7% (-7.3, -7.1 next). No merger-arbitrage book in this data. Buyers: no t of 2.
- **Can the busy ones be borrowed?** Yes, as others: 14% are dear by short interest (2018-23) in all groups. They are no dwarfs: median market value $4 to 5 billion, $45 to 57 million traded a day.

## Cycle 7: is it real? Gaps in the table, styles, and years nobody has looked at

**Doubt 1: companies that are missing, not quiet.** 5 to 7% of the universe have no 8-K of any kind for a year: foreign companies with other forms, and gaps. In #1032 they stood on the long side. **Doubt 2: styles.** Busy companies are cheaper, more in debt and less liquid than quiet ones, which is another bet. Expectation: leaving the missing out and taking 15 styles out of the score makes it better, if the story is about filings; the missing alone earn nothing.

| Test (close) | Gross | 12-17 / 18-23 / 20-23 | turnover | net $1M | low / mid / liquid third |
|---|---|---|---|---|---|
| #1052 busy mix, only companies with an 8-K in the last year | 1.73 (t 5.4) | 1.87 / 1.68 / 1.68 | 5% | 1.29 | 1.84 / 0.74 / 0.06 |
| #1053 control: the missing | -0.09 | | | | |
| **#1054 and without 15 styles** | **2.22** (t 7.1) | 2.17 / 2.30 / 2.47 | 6% | **1.64** | 1.61 / 1.11 / 0.78 |
| #1055 the same, only the more traded two thirds | 1.53 | 1.46 / 1.62 / 1.77 | 6% | 1.07 | |
| #1056 deals told alone, same treatment | 1.77 | 2.29 / 1.39 / 1.31 | 5% | 1.21 | 0.68 / 1.20 / 0.70 |

No losing year (the weakest: 2019 0.6, 2014 1.1). The dose fits (own table `c9`, all unscheduled 8-Ks in 126 sessions, targets and missing out; residual a day):

| Filings | 0 | 1-2 | 3-4 | 5-7 | 8 and more |
|---|---|---|---|---|---|
| names a day | 113 | 473 | 492 | 425 | 262 |
| all days | +0.7 (t 1.9) | +0.7 (4.3) | +0.3 (2.1) | +0.1 (0.8) | -1.0 (3.6) |
| session after the release | +27 (2.4) | +13 (2.6) | 0 | -4 | -18 (2.9) |

**The fresh test, written down before I run it (12:25).** 8-Ks are complete from 2008, and prices before 2012 have not been looked at by me or shown by the lab. Prediction for October 2009 to 2011, own scorer, the form of #1054 unchanged: gross above 1, both sides positive, the release days earning several times the others. Below 0.5 it would be a product of 2012-2023.

**What came out: the prediction failed.** October 2009 to 2011, the form of #1054: gross **0.63** (t 0.95), long side 0.80, short side 0.02. I had said above 1 with both sides positive. It is above the 0.5 that I had called the end of it, but two and a quarter years are too short to prove either. By part: deals told 1.14, people 0.76, talk alone -0.77. Counting all unscheduled filings alike: -0.16 there against 1.69 in 2012-2023. So how much of this belongs to 2012-2023 is open, and the size found there is too good.

Neighbours of the look-back (all unscheduled filings, without styles, 2012-2023): 63 sessions 1.57, 126: 1.69, 189: 1.30, 252: 1.13. No lonely peak.

## Cycle 8: the form I would hand on, and attempts to break it

**Question.** Talk (7.01, 8.01) lost in the fresh years and has the weakest reason. Does the score need it? Warning: I ask this *after* seeing 2009-2011, so those years are no fresh test for the answer. Expectation: without talk about the same in 2012-2023; trouble with the books adds something.

| Test (close, without 15 styles) | Gross | 12-17 / 18-23 / 20-23 | net $1M | low / mid / liquid third |
|---|---|---|---|---|
| **#1061 deals told + people** | **2.14** (t 6.9) | 2.14 / 2.16 / 2.29 | 1.56 (half-life 2) | 1.56 / 1.10 / 0.64 |
| #1062 trouble with the books alone | 0.19 | | | |
| #1063 deals, people and talk, equal thirds | 2.15 | | 1.57 (half-life 5) | |

Talk is not needed; trouble with the books is a style bet and nothing else: dropped. #1061: turnover 6%, long side 2.04, short side 1.21, no losing year (weakest 2014 and 2019, 0.8 each). The lab calls it a copy of #1054: count them as one alpha.

**Attempts to break it** (own scorer, `f12`, `f3`, `f4`; net here = 5 bp a side, no smoothing):

| | 12-23 | 12-17 / 18-23 / 20-23 | 09-11 (not fresh) | net |
|---|---|---|---|---|
| as it is | 2.14 | 2.13 / 2.17 / 2.29 | 1.41 | 1.25 |
| built again from the raw filings table, one session later, takeover targets left in | 2.18 | 2.23 / 2.18 / 2.28 | 1.30 | 1.30 |
| one session late | 2.08 | 2.17 / 2.04 / 2.19 | 1.29 | 1.20 |
| five sessions late | 2.14 | 2.27 / 2.07 / 2.28 | 0.90 | 1.26 |
| 21 sessions late | 1.50 | 1.49 / 1.54 / 1.74 | 0.57 | 0.61 |
| without shares that are dear to borrow | | - / 1.76 / 1.96 | | |
| only 100 names a side | 1.12 | - / - / 1.22 | 0.75 | 0.90 |
| only 250 names a side | 1.19 | - / - / 1.41 | 1.34 | 0.86 |

- A mistake in the hour of publication cannot explain it: a week later it is as good. The lab's own look-ahead checks for #809, #1054 and #1061 were **still waiting** when I finished.
- It is spread out: 46 of 65 industries earn; the largest gives 22% of the gain, the largest two 39%.
- It needs breadth. With 100 or 250 names a side about half of the Sharpe is gone.
- Size: the median company is worth $4 to 5 billion and trades $45 to 57 million a day. It is strongest in the least traded third and weak in the most traded (0.64).
- Against #476, 488, 484, 395, 306, 604, 394 and 35 together, #1054 keeps 1.80 (1.60 / 1.98 / 2.20); every correlation is 0.1 or less. I did not run this for #1061.

**Looks altogether:** about 1,400 cells in event tables, about 16 scores on the own scorer, and the lab tests listed above. #1054 and #1061 are the best of a line that I improved over several cycles on the same years, so 2.1 to 2.2 is too high. My guess for new years (a judgement, not a calculation) is a gross of 1.3 to 1.5 and a net of about 1; the fresh years alone would say less (0.63).

# Second part (from 12:40): the coordinator's three questions

## Cycle 9: which number disappoints at busy companies?

**Written before any look (12:45).** At each release I take how busy the company was at the close before (#1061's score) and the numbers of the quarter that is told, against the same quarter a year before, and sales and profit per share against the analysts' estimate. Three steps: (a) which numbers are worse at busy companies, (b) which of these move the price *in the session after* the release and not already in the night, (c) how much of the busy effect in that session is left when the numbers are held equal.

**Expectation.** Busy companies show more shares, more interest, more one-off charges (profit by the accounting rules below the "adjusted" one), lower margins and less cash than a year before. Against the estimate little: analysts know the deals. In the session after the release cash is the number that is read late (the finding of "company"), so cash should explain most of what numbers can explain. But #1054 kept 1.80 of 2.22 beside the cash alphas, so I expect numbers to explain less than a half.

**Wrong if** no number differs with a t above 3, or if the busy effect vanishes (then the count is a stand-in and the number should be traded instead).

**What came out** (own tables `d2`, `d3`, about 150 looks; 81,000 releases 2012-2023; "busy effect" = busiest less quietest by rank, own return in bp, t by session)

| Busy effect | bp (t) | 12-17 / 18-23 / 20-23 | all 19 numbers and the night's move held equal |
|---|---|---|---|
| night of the release | -14 (2.0) | -18 / -10 / -10 | -5 (0.7) |
| **session after** | **-31 (5.4)** | -29 / -33 / -32 | **-25 (4.4)**: -28 / -24 / -25 |
| next day | -8 (2.2) | -3 / -13 / -11 | -5 (1.4) |
| days 2-5 | -11 (2.1) | -9 / -13 / -22 | -10 (1.9) |

| Number of the quarter (high = good) | at busy companies, rank | what it is worth in the night | in the session after | busy effect with it held equal |
|---|---|---|---|---|
| operating cash | -0.018 (t 4.7) | 197 | **164 (23.6)** | -32 -> -29 |
| operating margin | -0.034 (8.1) | 310 | 47 (6.5) | -38 -> -37 |
| less debt than a year before | **-0.086 (18.5)** | 12 | 26 (3.6) | -30 -> -28 |
| smaller balance sheet; less goodwill | -0.061; -0.048 (16; 12) | -40; -10 | 36; 40 (5) | about -2 each |
| fewer shares | -0.033 (8.6) | -9 | 2 | no change |
| GAAP profit not below the "adjusted" one | -0.051 (13.0) | 55 | 29 (4.7) | -33 -> -32 |
| profit per share; sales, against the estimate | -0.007; -0.003 (1.9; 0.8) | 692; 549 | 54; 28 | no change |
| outlook raised less lowered | 0.001 (0.2) | | 3 (0.6) | no change |

**No number does it.** As expected the busy have more debt, more goodwill, more interest, more shares, lower margins, a little less cash, and more profit that is only "adjusted"; and analysts know it, they are not surprised. But what is different hardly moves the price in the session after the release, and what moves the price there (cash) is hardly different. All numbers together take away a fifth of the effect. **So the number of filings is not a stand-in for a number.** My story "holders believe until the numbers come" is not supported: the numbers come, and it is not they.
Correction of cycle 3: it is not quite true that nothing happens in the night. For #1061 it is -14 bp (t 2.0), and this part *is* explained by the numbers. Of the two halves of the score, deals make the session after (-28, t 4.9), people little of it (-9, t 1.6).

Three lab tests follow: the five balance-sheet changes instead of the count, the count with them taken out, and both side by side. **Expected:** 0.3 to 0.6 alone (asset growth gave "company" 0.02), 1.9 to 2.1 for the count without them, no gain from adding.

## Cycle 10: hold it larger around the results?

**Written before any look (12:55).** First a check of the place: is the session after a release special, or does a busy company lose after every loud night? Comparison: sessions after a night with an own move of more than 3% and no release within five sessions. Expected: about half the effect, so that the release is special.
Then the book. The expected release is last year's date plus 52 weeks (63 sessions after the last release where there is none). Weight k times the normal one from K sessions before it until one session after the release is seen; k = 2, 3, 5 and "only then"; K = 1, 3, 5, 10. Also: the score is renewed only before results and left alone otherwise. Also with the true dates, which is hindsight and only an upper bound (companies announce the date some two weeks ahead, we have no table of that).
I judge by gross and by **bp per dollar traded of what is added**: (gain with less gain without) / (turnover with less turnover without). Expected: the gross Sharpe rises a little, to 2.3; the added trades earn 6 to 8 bp a dollar, half of what the plain score's trades earn (15), because a position that lives for some days pays twice for 45 bp at most between the extremes. Wrong if the added trades earn more than the plain ones.

**Cycle 9, the three lab tests** (12:42)

| Test (close, without 15 styles) | Gross | 12-17 / 18-23 / 20-23 | turnover | net $1M |
|---|---|---|---|---|
| #1064 the five numbers instead of the count | 0.06 | 0.45 / -0.22 / 0.11 | 5% | -0.30 |
| #1065 the count, the numbers taken out (the lab: a copy of #1061) | 2.13 (t 6.9) | 2.11 / 2.18 / 2.30 | 6% | 1.54 |
| #1066 both, half each | 1.41 | 1.78 / 1.18 / 1.54 | 6% | 0.81 |

Plain: the numbers are worth nothing and the count loses nothing without them. Don't mix them in. I did not build a score on the *expected* number: for cash, the best of them, the whole difference between the busiest and the quietest (0.018 of a rank) times what cash is worth (164 bp) is 3 of the 31 bp.

**Cycle 10, what came out** (own scorer, `d4`, 31 looks). Is the release special?

| Busy effect in the session (open to close) | a year | bp (t) | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| after a release, night move above 3% | 2,743 | -41 (3.9) | -45 / -38 / -29 |
| after a release, night below 3% | 4,020 | -23 (3.7) | -19 / -28 / -34 |
| after a night above 3% without a release | 2,986 | -12 (1.2) | -1 / -20 / -10 |
| another 8-K in the night, no release | 12,266 | 0 | 2 / -3 / -2 |
| all other sessions | 365,000 | -1.2 (4.2) | -0.8 / -1.5 / -2.0 |

Yes: it takes the results; a loud night alone does about a third of it, without certainty. But the many quiet sessions count as well: 58 a quarter at -1.2 make -70 bp.

| Held larger around the results | Gross | 12-17 / 18-23 / 20-23 | a year, per gross | turnover | bp a dollar traded | **of the added trades** | net of 5 bp and borrowing |
|---|---|---|---|---|---|---|---|
| plain (#1061) | 2.14 | 2.13 / 2.17 / 2.29 | 2.1% | 5.7% | 14.7 | | 1.03 |
| 2 times, from 3 sessions before | 2.27 | 2.35 / 2.23 / 2.31 | 2.6% | 8.6% | 11.9 | **6.3** | 0.99 |
| 3 times, from 3 before | 2.26 | 2.38 / 2.19 / 2.24 | 2.9% | 11.3% | 10.3 | 5.8 | 0.87 |
| 5 times, from 3 before | 2.16 | 2.30 / 2.08 / 2.08 | 3.5% | 15.8% | 8.9 | 5.6 | 0.71 |
| 3 times, from 1 / 5 / 10 before | 2.26 / 2.19 / 2.21 | | | 11% | 10 to 11 | 6.2 / 5.2 / 4.9 | 0.91 / 0.82 / 0.81 |
| only then (3 before) | 0.98 | 1.03 / 0.95 / 0.74 | 8.7% | 66% | 5.2 | | 0.00 |
| with the true dates (hindsight): 2 times, 3 before | 2.26 | 2.28 / 2.27 / 2.43 | 2.6% | 8.9% | 11.6 | 6.2 | 0.97 |
| with the true dates: only then, 3 before | 1.31 | 1.02 / 1.55 / 1.60 | 14.6% | 87% | 6.7 | | 0.29 |
| score renewed only in the 10 sessions before results | 1.54 | 1.41 / 1.71 / 1.91 | 1.9% | 4.5% | 16.4 | | 0.77 |

**What it means.** As expected almost to the number: gross goes from 2.14 to 2.27 (within chance), and each dollar added earns about 6 bp, against 15 for the plain score and about 5 of cost. **It does not pay to hold it larger around the results**, not as a book and not inside a larger one, unless the trades cost the big book less than about half of 5 bp because others cancel them. Better dates would not change it. Renewing the score only before results saves too little turnover for what it loses.
One thing for the combined book: when a trade in a busy or quiet name is due anyway, it is better done before the results than after.

## Cycle 11: what happens in that session?

**Written before any look (13:05).** If no number is behind it, two stories are left. (a) *The adjusted headline*: busy companies show a good "adjusted" profit, the night buys it, the session reads the rest. Then the effect should sit where the profit beat the estimate **and** the accounting profit is well below it (-50 bp or more), and be near zero where both are the same. (b) *Cash is read more slowly where there is more to read*: then the cash line (164 bp in the session) should be worth about half as much again at busy companies, and that would be of use to the alphas on cash. I also look at when it happens: until 10:00 (the call) or later. Wrong if the products have a t below 2.

**What came out** (own table `d6`, about 35 looks)

| | session after the release, bp (t) | 12-17 / 18-23 / 20-23 |
|---|---|---|
| busy effect, open to 9:35-10:00 | -14 (3.8) | -11 / -16 / -21 |
| busy effect, from there to the close | -17 (4.1) | -18 / -16 / -11 |
| busy x operating cash | -2 (0.1) | 25 / -27 / -45 |
| busy x cash less profit | -60 (2.5), the wrong way | -25 / -93 / -45 |
| busy x accounting profit less "adjusted" | -7 (0.3) | -41 / 28 / 42 |
| beat the estimate, accounting profit well below it (10,124) | -55 (2.9) | |
| beat the estimate, both about the same (16,424) | -23 (1.8) | |
| beat the estimate, accounting profit above (8,532) | -47 (2.5) | |
| missed the estimate: below, same, above | -21, -19, -60 (0.8, 1.3, 2.6) | |

**Both stories fail.** The headline "adjusted" profit has nothing to do with it: where the accounting profit is *above* the adjusted one the busy lose as much. And cash is worth the same at the busiest third (171 bp) as at the quietest (174): nothing to gain for the alphas on cash. Half of the loss comes before 10:00 and half after, so it is not the call alone.
So I know *where* the loss comes (session after the results, more at smaller companies, product with size t 2.9) but not *why*. An effect without a known reason deserves less trust, also because the fresh years were weak.

## Count: spin-offs, new listings, lock-up ends (13:10, no returns looked at)

| 2012-2023, a year | In our lists | traded enough and above $5 | median traded a day, first 60 sessions | median market value | prices |
|---|---|---|---|---|---|
| New listings (`ipo`) | 80 (9 in 2022, 146 in 2021) | 68 | $5.3M (upper quarter above $14M) | $1.0bn (known for 72%) | daily from the first session |
| Lock-up ends (nearly all day 180) | 82 | 66 just before the end | $5.0M just before the end | | daily, all; the end is session 119, known since the listing |
| Spin-offs | 12 (7 to 23) | 11 | $24M (upper quarter above $50M) | $2.2bn | daily from the first session |
| Other new listings (direct, moved, from other markets) | 35 | 18 | $1.5M | $0.6bn (44% known) | daily |

"Traded enough" = more than the least traded member of the universe at that time ($0.5M a day in 2012, $2.5M in 2021).

**Two faults that must be mended before any test:**
1. **The lists were made with hindsight.** They hold only companies that joined our universe later. The price table has 3,600 more new common stocks in these years; not one of them ever joined, and none is in a list. About 870 of them (73 a year) traded enough and above $5 in their first 90 days; some are "when issued" lines and old companies under a new name, but new listings that soon failed must be there too. A test on the lists of today would buy survivors: new listings would look too good and shorts at the lock-up end too bad. The list must be made again from the prospectuses and the price table.
2. **No minute data**: for new listings none of the first 240 sessions are in `daily_features`, for spin-offs 10%. So no 9:35 price, no spread, no measured auction cost; only open and close of the day.

Also: some spin-offs stand under their "when issued" line (a ticker with "w" or "WV"), not under the later one.
**Is it worth it?** Spin-offs are large enough, but 12 a year will not give a proof in 12 years. New listings and lock-up ends are 65 to 70 a year, small, and a short at a lock-up end is the dearest kind to borrow. With the list mended, lock-up ends are the one of the three I would test.

## Next questions

1. Is it the company or its people? The text of the 8-Ks (which departures, which contracts) is the only place left for a reason. It is not in the clean tables.
2. A list of new listings made without hindsight, then lock-up ends.
3. A true fresh test of #1061 exactly as it stands; only 2024 onward is left, and the owner decides about those years.

# Third part (from 13:05): the text of the 8-Ks, and new listings without hindsight

**A correction first.** I had written that the text of 8-Ks without results is not to be had. Wrong: `data/raw/sec/eightk` and `eightk_overnight` hold it, from earlier rounds. Of the 89,870 filings of members with an agreement (1.01), new debt (2.03) or a change of people (5.02) in 2012-2023, 96% are on disk (91% in 2012, 98% since 2021). What is missing came mostly together with results or between 15:30 and 15:50. **So nothing has to be downloaded.**

## Cycle 12: which departures, which contracts?

**Written before any look at prices (13:05).** Sample of 3,000 filings, seed 20270102, drawn evenly over years, thirds of busy, and agreement, debt or people. Plain rules sort them. I build the rules on 60 of them and check them on 60 others that I read only then. A kind is used if at least 80% of what the rule calls so is so.
For a judgement on prices 3,000 filings are far too few (own returns over a quarter scatter by 18%, so a thousand filings give a mean to within 60 bp). As reading the rest costs no download, I then sort all of them. Each kind is counted over 126 sessions per company, without the 15 styles, targets and companies never seen left out, exactly as #1061, and scored on my own scorer.

| Kind | Expected, as a score "many is bad" |
|---|---|
| chief or finance chief leaves, at once or with no successor named | strongest, 0.8 or more |
| chief or finance chief leaves, planned, successor named | 0.3 |
| other officer leaves | 0.5 |
| only a director leaves or joins | 0.2 |
| only pay, plans and bonuses (also an item 5.02) | 0: control |
| only somebody hired | 0.2 |
| loan or credit line, new or changed | 0.5 |
| bond or note | 0.5 |
| purchase of a company or its assets | 0.8 |
| sale of a business | 0 |
| shares sold, underwriting | 0.5 |
| customer, supply, licence, partnership | 0 |
| lease or property; settlement or court; employment contract | 0 |

**What would mean what.** If one or two kinds have it and the controls are near zero, the text gives the reason, and a score on them should beat the count. If the controls (pay, directors, leases) do as well as the serious ones, it is the kind of company and not the news, and the text says nothing. With 13 kinds one has to reach about 0.9 to be more than luck.
