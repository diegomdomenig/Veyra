# The slow daily book, frozen

Ten slow scores in one book, traded before or in the close, as code that runs the same on any day. This page fixes the rule, what it gave in 2012-2023, and what will count as support or failure later. How the book was found is in [book.md](book.md). Nothing here has seen a day after 2023.

## The rule for the next members (a proposal, written before looking at what it would choose)

Written on 2 January 2027, 08:20, before version 2 was discussed in numbers. What I knew then: the ten of version 1 and their own results (some of them lose money alone after costs), and by hearsay #395 (a better form of #299) and #377/#394 (hedge funds). I have not run the rule.

**Who can come in.** (Accepted by the coordinator on 2 January 2027; not run yet.) Every test of the daily research that the lab has done when the coordinator says "closed"; he writes down the last test number first. Only results of 2012-2023 count.

**What a score must have, all of it:**
1. Traded in the closing auction, and computable at 15:30 as well.
2. Turnover under 25% of its own book a day.
3. The look-ahead check passed on real data (`lab show`).
4. A reason that stands in its author's notebook, with the sign, from before its first test.
5. Gross above zero in both halves (2012-17, 2018-23), and modelled net at $1 million above zero over the twelve years. Not net in each half: a half has a standard error of 0.4, and inside the book most of a member's trades net against others, so that rule would choose by luck and by a cost that the book does not pay.

**One form for each idea.** Two scores are the same idea if their authors say so, or if their ranks or their daily gross profits correlate above 0.5. Of each idea comes the form with the best net Sharpe at $1 million over the twelve years; if others are within 0.3 of it, the one with the least turnover among them, for differences under 0.3 mean nothing.

*Addition by the coordinator, 2 January 2027, 09:45:* a mean of several scores and each of its parts count as the same idea (#461 or its parts, #488 or #464 or its parts, #396 or its parts, never both). The rule above then decides between them. What he had seen by then: the lab's single results, and the correlations of #461, #488, #396, #325, #207, #452, #417, #464, #232 and #151 with each other; no book with new members.

**No leaning on one table.** At most four members may use the links between similar 10-K texts (version 1 has four), and at most four any other single source apart from prices. If there are more, those with the highest turnover stay out.

**Weights:** equal, prepared as today. No member is taken, dropped or weighted for what it does to the book.

**Afterwards:**
- The rule is run once. What it chooses is version 2, also if its numbers on 2012-2023 are lower than those of version 1. They are written down and not used.
- Members of version 1 have to pass like all others.
- P0, P5, P6, their settings and the criteria below stay as they are.
- What is found later waits for version 3, and that not before this one was judged.
- If there is a look at 2024-2026, it is one look, at version 2 with version 1 beside it, and version 2 is what is judged.

## The rule of version 1

Code: `src/veyra/research/daily/` (`scores.py` the scores, `book.py` the mix and the books, `market.py` prices, costs and borrowing, `simulate.py` the trading, `run.py` the commands). Where this page and the code differ, the code counts.

**Members** (a table in `scores.VERSIONS`: name, test number, function, sign, rank or z). A new one needs its function and one line.

| Test | Name | Idea | Look-ahead check, real data | Made-up data |
|---|---|---|---|---|
| #306 | slow_evidence | own moves without news come back, half-life 20 | passed | could not run |
| #299 | slow_spill | own moves of larger similar companies, half-life 42 | passed | nothing to test on |
| #197 | leverage_after_big_moves | late credit after large market moves | passed | nothing to test on |
| #151 | short_share (sign -1) | short share of volume, 21 sessions | passed | nothing to test on |
| #267 | figures_against_peers | seven figures against similar companies | passed | passed |
| #65 | peers_momentum | similar companies' months 2 to 12 | passed | nothing to test on |
| #232 | peers_have_spoken | similar companies' reactions, until the own release | passed | could not run |
| #240 | slow_four | gross profit, cash flow, research, buybacks | passed | passed |
| #207 | cash_once (z) | cash at once | passed | could not run |
| #274 | night_share | share of the night in the variance | passed | passed |

**The mix.** Each score over the universe of the day: rank (#207: z-score cut at 3), divided by its spread, unknown = 0, made neutral by least squares to two-digit industries and the beta, volatility and size of the day before. Then the plain mean.

**The books.**
- **P0**, the yardstick: the mean scaled to 100% of the capital, every day, in parts of shares, no rule on borrowing. Nobody can hold it. It shows best whether the scores still forecast, for it has the least noise of its own.
- **P5**, $100,000: 50 stocks a side. In when among the 50 best (worst), out when beyond 150; at most 10 a side from one industry. Equal weights, then least squares to zero sum, beta, volatility and size, each between half and twice the equal weight. Resized only when a quarter off.
- **P6**, $1 million: the P0 target, but a stock moves only if it is further from it than c / (H L s2), and then to that edge. c: half spread and impact of that trade; s2: variance; H and L: days the target lasts and its profit per risk, from earlier years only.
- P5 and P6: whole shares, no order under $200 unless it closes a position. The capital stays the same. Delisted stocks leave with their delisting return.

**Two ways to trade.**

| | `executable` (the one that counts) | `auction` (as the lab) |
|---|---|---|
| Decided on data until | 15:30, all ten, #207 too | 15:45 |
| Filled at | mean price of 15:50 to 16:00; no trade then, no fill (a hole in our data: the close) | closing auction |
| Half spread | the whole one of those minutes | half of it |
| Impact on | the dollars of those ten minutes | the dollars of the auction |
| Shorts hard to borrow | P5, P6: none opened, none added to | no rule |
| Fee on shorts | by name | 1% a year |

On early closes everything is three hours earlier.

**Hard to borrow**, as known at the decision: on a threshold list; short interest of 15% of the shares or of 10 days of volume; price under $5. That is 9 to 20% of the universe from 2018 on. **Before 2018 there is no short interest in our data**: only the list and the price speak, and 0.4% are hard. So 2012-17 is easier than it was.
**Fee a year**: 15% (list, 25% of the shares, or 15% and under $2 billion), 5% (other hard ones), 2% (under $1 billion), else 0.5%. Before 2018: 8, 3 and 0.75%. These are the auditor's estimates, not measurements. The broker's list of today is not used.
**When P6 misses shorts** (6 to 12% of its target since 2018), what they leave in each industry and style is taken from the other stocks, in the smallest changes. P5 takes the next stock.

## Numbers, 2012-2023, from the frozen code

Sharpe before > after costs and fees. **All of them too good: the ten were chosen on these years.**

| executable | 2012-23 | 2012-17 | 2018-23 | 2020-23 | % a year | vol | traded a day | worst fall | net, costs x2 |
|---|---|---|---|---|---|---|---|---|---|
| **P0**, $100,000 | 3.64 > **2.43** | 4.53 > 3.18 | 3.20 > 2.03 | 3.32 > 2.30 | 6.7 > 4.5 | 1.8% | 17% | 2.7% | 1.58 |
| P0, $1 million | 3.64 > 2.22 | 4.53 > 2.92 | 3.20 > 1.86 | 3.32 > 2.14 | 6.7 > 4.1 | 1.8% | 17% | 2.9% | |
| **P5**, $100,000 | 2.38 > **1.95** | 2.62 > 2.15 | 2.22 > 1.82 | 2.38 > 2.02 | 10.6 > 8.7 | 4.4% | 9% (11 orders) | 5.0% | 1.63 |
| **P6**, $1 million | 2.76 > **2.24** | 3.11 > 2.59 | 2.65 > 2.11 | 2.92 > 2.46 | 4.5 > 3.7 | 1.6% | 3% (102 orders) | 2.6% | 2.02 |

| auction | 2012-23 | 2012-17 | 2018-23 | 2020-23 | % a year | vol | traded a day | worst fall | net, costs x2 |
|---|---|---|---|---|---|---|---|---|---|
| P0, $100,000 | 3.63 > 2.86 | 4.56 > 3.56 | 3.16 > 2.51 | 3.26 > 2.67 | 6.7 > 5.2 | 1.8% | 17% | 2.2% | 2.35 |
| P0, $1 million | 3.63 > 2.58 | 4.56 > 3.15 | 3.16 > 2.31 | 3.26 > 2.48 | 6.7 > 4.7 | 1.8% | 17% | 2.4% | |
| P5, $100,000 | 2.37 > 1.98 | 2.64 > 2.15 | 2.20 > 1.88 | 2.24 > 1.93 | 10.8 > 9.0 | 4.5% | 9% (11) | 7.2% | 1.69 |
| P6, $1 million | 2.84 > 2.36 | 3.13 > 2.58 | 2.79 > 2.34 | 3.01 > 2.59 | 4.9 > 4.1 | 1.7% | 4% (134) | 2.6% | 2.15 |

% by year, before > after costs and fees:

| | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| executable P0 | 5.7 > 3.4 | 5.8 > 4.0 | 5.4 > 3.7 | 7.1 > 5.2 | 9.2 > 7.1 | 5.0 > 3.3 | 5.8 > 3.4 | 3.1 > 0.4 | 6.8 > 3.4 | 10.9 > 8.6 | 10.2 > 7.8 | 5.1 > 2.9 |
| executable P5 | 8.2 > 5.9 | 8.3 > 6.6 | 4.8 > 3.2 | 14.7 > 12.8 | 17.8 > 15.6 | 6.9 > 5.4 | 9.5 > 7.6 | 4.7 > 2.6 | 9.8 > 7.3 | 19.2 > 17.5 | 13.8 > 11.9 | 9.1 > 7.4 |
| executable P6 | 2.4 > 2.0 | 2.6 > 2.1 | 2.6 > 2.0 | 5.2 > 4.4 | 7.5 > 6.6 | 3.0 > 2.3 | 4.5 > 3.5 | 0.5 > -0.5 | 6.5 > 5.1 | 9.1 > 8.2 | 7.2 > 6.2 | 3.2 > 2.3 |
| auction P0 | 5.7 > 4.0 | 5.9 > 4.6 | 5.5 > 4.2 | 7.2 > 5.7 | 9.2 > 7.7 | 5.0 > 3.8 | 5.9 > 4.7 | 3.1 > 1.7 | 6.8 > 4.9 | 10.5 > 9.2 | 10.1 > 8.6 | 4.9 > 3.7 |
| auction P5 | 8.4 > 6.1 | 8.0 > 6.2 | 5.2 > 3.5 | 15.1 > 13.1 | 18.6 > 16.5 | 6.5 > 4.9 | 10.5 > 9.1 | 6.8 > 5.1 | 7.5 > 5.4 | 23.2 > 21.7 | 9.5 > 7.8 | 9.9 > 8.5 |
| auction P6 | 2.1 > 1.7 | 2.7 > 2.2 | 2.9 > 2.1 | 5.4 > 4.6 | 7.8 > 6.9 | 3.0 > 2.3 | 5.0 > 4.2 | 1.2 > 0.4 | 5.3 > 4.1 | 10.2 > 9.3 | 8.7 > 7.7 | 4.4 > 3.6 |

- **Deciding a quarter of an hour earlier costs no forecast**: before costs, both ways are alike. What the executable way loses is the whole half spread and the fees.
- P6 stays near neutral without its hard shorts: net 1.6% long on average since 2018, beta, volatility and size near zero, all industries together 6% off.
- **P5 is a noisy book.** Three ways to treat a hole in the prices (below) gave it net 2.11, 1.84 and 1.95, and moved P0 and P6 by 0.04 at most. Read nothing into 0.3.

## What we expect from now on

Count 60 to 65% of the gross of 2018-23, and the full costs:

| executable | gross Sharpe | net Sharpe |
|---|---|---|
| P0 | 1.9 to 2.1 | 0.8 to 0.9 |
| P5 | 1.3 to 1.4 | 0.9 to 1.0 |
| P6 | 1.6 to 1.7 | 1.1 to 1.2 |

**What counts as what, for one look at 2024-2026**, version and settings as frozen, executable way:

| | |
|---|---|
| **Support** | P0 gross Sharpe above 1.5 |
| **Failure** | P0 gross Sharpe below 0.7: the book is given up, not repaired |
| Between | undecided: only time on paper can tell, no money |
| Second | P5: net above 0 goes with support. If P0 supports and P5 does not, that is most likely P5's noise; it does not overturn P0, but P5 is then not traded before the paper account shows it |

Three years have a standard error of 0.6. If the truth is what we expect (say 1.95), P0 shows support with 78% and failure with 2%. If there is nothing at all, it shows support with 0.5% and failure with 89%. P6, the auction way and single years are told and decide nothing.

## How sure the code is

- **The scores are the lab's.** All ten, recomputed in the auction form, equal the lab's code to rounding. One exception: #306 differs on 0.03% of the values (correlation 1.0000).
- **The neutral scores** equal those of the first version to 1e-6. Daily net of P5 and P6 in the auction form correlates 0.997 and 0.999 with the first simulator, which decided on the closing price itself. (P6 sends 134 orders a day; the 183 in `book.md` were counted wrongly.)
- **Nothing later is read.** The panel and all tables were cut at the decision of a day, with no row after it: scores, mix and the orders of P0, P5 and P6 are the same to the last share on 8 May 2014 (both ways) and 3 November 2022 (executable) (run score by score and as a whole, in a script). The same check is a slow test in `tests/test_daily_book.py`; that form needs more than the 2.5 GB allowed to my runs and has not been run to its end yet.
- **The checks of the lab**: all ten passed on real data, so none had to be repeated. On made-up data seven could not be checked: #299, #197, #151 and #65 find nothing there to work on, #306, #232 and #207 stop with an error.
- **A correction to the audit**: its version "decided at 15:30" took the residuals and figures that `factors` and `figures` keep on disk, and those are of 15:45. Here both are made again for 15:30. It changes little (the two forms of a score correlate 0.998 or more).
- **A hole in our data**: the prices of 15:30 and 15:45 lack 2% of the universe each year, mostly small stocks: 129,000 stock days of 1,397 stocks, a few of them for all twelve years (MRTN, PDCO, SPTN). Nine in ten have a daily bar. Without a repair a book can't trade such a stock for years (P5 was stuck in a short of DGII that grew to 4%). The code takes the last five-minute price before the decision, and where that is missing too, yesterday's close to size the order and today's close as its fill. What is missing in the scores stays missing. When the hole is closed in the data, run `history` again: the numbers here will move a little. This touches all lab tests too.

**Not checked, or not known:** our own costs in those ten minutes; the true borrow fees and what could be borrowed on a past day; short interest before 2018; short sale bans after a fall of 10% (rule 201); financing of more than 100%.

## How to run it

    python -m veyra.research.daily history --out FOLDER           # the numbers above
    python -m veyra.research.daily today 2023-06-15 --book P5     # positions and orders of a day
        --own-panel      build a panel that ends on that day
        --held FILE      from the shares of an account (csv: security_id, shares)
    python -m veyra.research.daily holdout --yes --approved "who, when"

The last one is the look at 2024-2026. **It has not been run**, so nobody knows yet whether the data folder it uses holds every table the book needs. If one is missing or ends early, it breaks off before it shows anything and says which (also in the log). It can't notice a hole in the inputs of #306 and #267, which count unknown parts as 0: look at those tables (trades with private investors, figures) by hand before. Without it every command refuses a panel that goes on after 2023. It writes a row into `holdout_log.md` before anything is computed, and the results before anything is shown. A paper account after 2023 needs the same word of the owner first.
