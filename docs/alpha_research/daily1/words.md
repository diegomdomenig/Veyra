# words: what is written about a company (round 1)

Gross Sharpe, unsmoothed, 2012-2023, neutral to industry, beta, volatility and size, unless said otherwise. "Own" = my own scripts (looks are counted at the end of each cycle). bp = basis points of the stock's own return (without market, industry, beta, volatility, size).

## Cycle 0: what is there, and does any kind of news say where a stock goes?

**The data, as they are.**
- Benzinga: 110,000 to 260,000 articles a year, most about one company. Most are flashes of one line: the median text has 5 to 18 words in 2012-2020 and 60 to 110 since 2021. So a tone of *texts* compares two different things before and after 2020; the headline is the only part that is there in all years.
- Headlines are written from templates. So their kind can be read with plain patterns (47 kinds: target price raised or lowered, upgrade, guidance raised, offering, contract, court, a boss leaves ...). I wrote the patterns from masked templates and counts, before any look at returns.
- The template changes: headlines on target prices are many in 2012-13 and from 2018 on, few in 2014-17 (500 to 4,000 a year). "Beats estimate" is there from 2019 only.
- Massive's articles begin in April 2021, and their sentiment labels are empty before 2024: too short, and closed. Not used.

**Question.** After which kind of headline does a stock go on, after which does it come back, from the first auction on?
**Expected, before the look.** (1) Changes of opinion by analysts go on for weeks, less since 2018. (2) Headlines that only tell of a move ("shares up 8%") come back. (3) Offerings, courts, bosses who leave: down for weeks. (4) Most kinds: nothing. With 47 kinds and 4 windows about 10 of 188 cells have a t over 2 by luck.

**Seen** (own event tables, 47 kinds, close and open, 4 windows, 3 periods; bp after the first auction; t with days as the unit). Most cells are nothing. What stands out at the close:

| Headline | events a year | day 1 | days 2-5 | days 6-21 | days 22-63 | 2018-23 in the same order |
|---|---|---|---|---|---|---|
| **buys back its own shares** | 650 | 12 (5.4) | 6 (1.3) | 20 (2.9) | 36 (2.4) | 17, 9, 30, 26 |
| target price lowered | 4,200 | 1 | 7 (1.9) | 21 (2.4) | 19 (1.1) | 2, 8, 24, 26 |
| upgrade | 2,800 | 5 (3.6) | 5 (2.1) | 2 | 22 (2.4) | 4, 0, 4, 18 |
| downgrade | 3,090 | -2 | 6 (2.2) | 1 | 9 | 0, 9, 4, 31 |
| guidance raised | 550 | 6 (1.8) | 7 (1.5) | 18 (1.9) | 29 (1.9) | 3, 13, 25, 4 |
| company sees the coming quarter at ... | 2,260 | 2 | 3 | 0 | 31 (3.4) | 5, 1, 1, 35 |
| guidance repeated | 400 | 0 | 10 (1.9) | -5 | -57 (-3.2) | -4, 15, -26, -84 |
| sells a part of itself | 690 | -9 (-3.0) | -10 (-2.0) | -11 | -14 | -8, -16, -23, 45 |
| partnership, agreement | 1,400 | -3 (-1.7) | -8 (-2.1) | -20 (-2.2) | -3 | -4, -7, -23, 20 |
| unusual options | 2,360 | -3 (-1.8) | -6 | -24 (-2.2) | -9 | -5, -4, -21, -2 |
| shares move up / down | 1,730 / 1,190 | -3 / -4 | -4 / -7 | -2 / 7 | 5 / 41 | |

- (1) **wrong**: what analysts say does not go on at the close; after bad words from analysts the stock comes back. At the open upgrades and downgrades are worth 9 bp (t 6), 13 before 2018 and 3 since.
- (2) hardly: headlines on moves say nothing at the close.
- (3) mostly wrong: offerings fall for a week (-17, t -2.7), courts and leaving bosses say nothing after the first auction (a boss who leaves: -28 bp, t -6.5, on the first day at the open).
- Takeover headlines fall afterwards (-33, t -3.2), but a target is pinned at its price and has no market risk any more: that is the yardstick, not an alpha.

Looks: 47 kinds x 2 auctions x 4 windows, each in 3 periods.

## Cycle 1: is it the level of the tone or its change? (the owner's question)

**Question.** Good words or words that are better than usual: which of the two says where a stock goes, in which kind of text, and for how long?
**Expected, before the look.** The level says next to nothing: it is style (lawyers, trade, size) and, in the news, what the price has done already. The change says something for days in what the company writes itself, less in the news. Wrong if the level is as good as the change.

**Three sources, each with level and change.** Loughran-McDonald word lists, (good - bad) / words. *News*: sign of the headline, averaged per stock with half-life 3, 21 or 126 sessions, change = fast less slow mean; all headlines, only news of the company (without analysts, options, moves, previews), and analysts alone (+1 raised, upgrade, new with buy; -1 the reverse). *Release* (EX-99) and *10-Q / 10-K* by section: against the last one, the same quarter of last year, the mean of the last eight.

**News, as a book in all stocks** (own copy of the lab's book; Sharpe):

| | close | 12-17 / 18-23 | open | 12-17 / 18-23 | after momentum and reversal, close / open |
|---|---|---|---|---|---|
| all headlines, level, half-life 3 | 0.22 | 0.78 / -0.16 | 0.76 | 1.45 / 0.32 | 0.07 / 0.73 |
| level, 21 | 0.31 | 0.77 / 0.00 | 0.69 | 1.29 / 0.31 | 0.08 / 0.57 |
| level, 126 | 0.25 | 0.50 / 0.09 | 0.38 | 0.68 / 0.21 | -0.08 / 0.07 |
| change, 3 less 126 | -0.31 | -0.29 / -0.34 | 0.08 | 0.26 / -0.02 | 0.03 / 0.53 |
| change, 21 less 126 | -0.19 | 0.27 / -0.51 | 0.44 | 1.01 / 0.07 | -0.03 / 0.65 |
| own news only, all five forms | -0.11 to 0.13 | | -0.04 to 0.35 | | -0.25 to 0.17 / -0.18 to 0.38 |
| analysts, level 3 | 0.32 | 1.35 / -0.14 | 0.90 | 2.44 / 0.20 | 0.36 / 1.22 |
| analysts, change 3 less 126 | -0.35 | -0.72 / -0.15 | -0.21 | | 0.14 / 0.41 |
| number of articles, 21 | 0.48 | 0.55 / 0.45 | 0.76 | 1.07 / 0.56 | 0.41 / 0.68 |

Both level and change of the news are dead at the close. The level is momentum (correlation 0.57 to 0.87). At the open analysts were worth a lot until 2017 (2.4) and nothing since.

**What the company writes** (bp per unit held, ranks among the filings of the last 63 sessions, close; t):

| | day 1 | days 2-5 | days 6-21 | days 22-63 |
|---|---|---|---|---|
| release: level | 2.3 (2.1) | 1 | 3 | 11 (1.5) |
| release: against the last | 3.6 (3.1) | -2 | 0 | 4 |
| release: against the same quarter | 3.9 (3.4) | 2 | 0 | 11 (1.6) |
| release: against its own mean | **4.1 (3.7)** | 0 | 0 | 12 (2.2) |
| 10-Q, management's part: level | 0 | 2 | 5 | 15 (1.6) |
| against the last / same quarter / mean | 3.1 (2.6) / 1 / 1 | -2 / 2 / 2 | -5 / -6 / -3 | 8 / 17 (1.9) / 13 (1.8) |
| 10-K, management's part: level | 3 | 1 | 5 | 4 |
| against the last / mean | 1 / 3.8 (2.1) | 5 / -1 | 8 / 12 (2.0) | -5 / -13 |

**Answer so far.** In releases the change beats the level on the first day, as I expected; the best yardstick is the company's own mean, not the last release. After that day neither says anything until the weeks before the next release. In the news and in the parts of 10-Q and 10-K neither does.

**A surprise in the same table.** Not the tone but **how much is rewritten**: 10-Q management's part like the last one, days 6-21: +10.7 (t 3.4; 9 / 12 in the halves); risk factors of the 10-Q like the last: +14 (2.3) and +16 (1.7); risk factors of the 10-K that got longer: -10 (-1.6) and -20 (-3.5; -20 / -20). That is a slow effect, and slow is what the costs allow. Cycle 3.

Looks: 19 news forms x 2 auctions; 70 filing forms x 4 windows at the close.

## Cycle 2: words against the price, and two kinds of headline that last

**Question.** "resid" found that moves with an article do not come back. Does it matter whether the words agree with the move?
**Expected, before the look.** A move with words of the same sign stays, a move against the words comes back (nobody knows a reason for it). Wrong if the two are alike.

**Seen** (own event table; own move of the day to 15:45 of one deviation or more, no release that day or the day before; + goes on; bp, t):

| | a year | day 1 | days 2-5 | days 6-21 |
|---|---|---|---|---|
| own news, words with the move | 1,215 | -1 | 2 | -14 (-1.6) |
| words say nothing | 5,124 | 2 | -2 | -1 |
| words against the move | 897 | 1 | -2 | -1 |
| no article | 78,000 | -2.1 (-3.5) | -4.1 (-2.5) | -4.0 (-2.8) |
| **analysts, with a rise** | 1,906 | -1 | 3 | **11 (2.1)**; 9 / 13 |
| **analysts, with a fall** | 1,465 | 0 | **-10 (-1.8)** | **-30 (-3.6)**; -11 / -46, 2020-23 -55 |
| analysts against the move | 700 | -3 | -4 | -8 |
| release, change of tone with the move | 1,872 | **8.0 (3.6)**; 13 / 3 | -2 | 4 |
| flat / against | 1,938 / 1,542 | 1 / 1 | 0 / -1 | 6 / 9 |

**Meaning.** Wrong for the news: whether the words agree with the move makes no difference. Right for releases, for one day only, and mostly before 2018. What I did not expect: **a fall that analysts confirm (target cut, downgrade) comes back in the next weeks, a rise that they confirm goes on.** So their words push sellers out too late after a fall. Cells: 27 x 3.

**The two kinds that last, looked at closely** (own, about 45 rows x 4 windows, before the lab; bp, t, close):

| | a year | day 1 | days 2-5 | days 6-21 | days 22-63 |
|---|---|---|---|---|---|
| **buyback headline**, first in 21 days | 607 | 12 (5.2) | 6 | 21 (3.0) | 38 (2.6) |
| amount under 3% of the market cap | 98 | 6 | -13 | 25 | -28 |
| 3 to 7% | 167 | 11 | -6 | 16 | 25 |
| **7% and more** | 168 | **24 (5.0)** | **31 (3.8)** | **38 (2.8)** | **44 (1.5)** |
| after a fall that day / after a rise | 131 / 337 | 21 / 11 | 24 / -2 | 54 (3.3) / 13 | 39 / 38 |
| control: a release, no buyback | 8,423 | 0 | 1 | -4 | 5 |
| control: dividend raised | 478 | 6 (2.9) | 3 | -4 | -17 |
| **target cut or downgrade**, 5-day own move under -3 deviations | 1,509 | 5 | 16 (2.0) | 32 (2.9) | 39 (1.8) |
| -3 to -1 / -1 to 1 / 1 to 3 | | 1 / -3 / -7 | 5 / 4 / 1 | 17 / 7 / 3 | -3 / 8 / -4 |
| control: the same fall, no analyst | 30,336 | 2 | 6 | 11 (2.7) | -3 |

Buybacks: more when it is larger, both halves, all thirds of liquidity (liquid: 9, 4, 20, 27), 11 of 12 years above zero over 63 days. The market reads the headline and not how large it is against the company. Cuts after a fall: the comeback is about four times that of a fall that no analyst confirms; best in 2016, 2018 and 2020, below zero in 2013 and 2015.
