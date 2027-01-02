# Releases of results: notebook of "release"

Newest cycle last. All numbers 2012-2023, gross, neutral to industry, beta, volatility and size. "Own" = without these (model `core`).

## What I believe now

(after the second part, cycles 9 to 14: honest costs, $100,000)

1. **One morning book is left standing.** In at 09:35-10:00 after a release or a filing with new cash numbers, out at the third close, only where a regression on earlier years expects twice the costs. 2018-23: 21 bp gross and 12 net per dollar traded, Sharpe 1.71 marked daily (t 4.3); 2020-23 5 net (0.66, t 1.4). In the most liquid third 12.5 and 1.76, 2020-23 9 (1.09, t 2.4), and there $1 million still earns 8 (1.14). **It is the cash line of "company"**; my own inputs (large move, tone) add little.
2. **It has a hole** from the end of 2020 to the middle of 2021, when cash was compared with the quarters of the shutdown. It came back.
3. **The night after a morning release goes on with a large move**, and after no other news. Gross Sharpe 4, but 24 bp against 31 of costs; where it pays it is a trifle (at best 1 to 5% a year).
4. **The eve is not good enough**: 57 to 62 bp gross a position, very good net until 2017, then 2020 and 2023 were bad years. Prices are too hopeful before a release for names that jumped on earlier ones, but it fades and I don't know why (#161, #120).
5. The large morning move alone (#302, #252) is real before costs (Sharpe 1.9, all 12 years) and about nothing after them. The gross Sharpe of a daily book misled me in the first part.
6. The drift after the reaction is gone since 2018; the run-up before the next release fades too.

## Cycle 0: a clock, and what prices do on average (own event study, no lab tests)

**Clock.** Benzinga's list is thin before 2013 and its times poor before 2015. 8-Ks with item 2.02 give about 7,600 releases of members a year from 2009 on, with the second of acceptance. I use these, and Benzinga's list from 2015 for the 8% without such a filing. First event in 10 sessions counts. Check: the median own move is 0.8% the session before, 2.6% to 3.4% on the day, 1.1% to 1.5% the day after. No sign that the day is wrong.

**98,900 releases, slope in basis points from the middle to the top rank, t clustered by day** (seen before any lab test, so these are looks as well):

| Known at the close of the release day | next day | days 2-5 | days 6-20 | days 21-60 | 2012-17, 20 days | 2018-23, 20 days |
|---|---|---|---|---|---|---|
| own move of the day over volatility | 5 (2.3) | -1 (-0.5) | 8 (1.7) | 0 | 27 (4.2) | -4 (-0.4) |
| own move of the 21 days before | -1 | -7 (-2.0) | -21 (-3.9) | 8 | -23 (-3.0) | -36 (-3.7) |
| own moves of the last 4 releases | -12 (-6.0) | -10 (-3.4) | 4 | 19 (2.8) | -28 (-4.0) | -11 (-1.3) |

- The drift after the reaction existed until 2017 and is gone since.
- What does forecast: the stock's **earlier** releases, with the wrong sign for the textbook. And it is a matter of the hour: own moves of the last 4 releases forecast +41 bp (t 11.5) in the release night, -31 bp (t -10.6) in the session after it, -16 bp (t -10) in the next one.

## Cycle 1: the habit of release nights

**Question.** Is a stock that jumped on its last release nights too dear at the open after the next one? Is it about releases, or about nights?
**Expected.** Negative after the release, at the open more than at the close; ordinary nights say little. Wrong if ordinary nights do as well.

| Test | What | Auction | Sharpe | t | At 09:35 | Turnover | 2012-17 | 2018-23 |
|---|---|---|---|---|---|---|---|---|
| 38 | minus own move of the last 4 release nights | open | **1.97** | 6.4 | 1.23 | 172% | 2.29 | 1.78 |
| 37 | same | close | 0.33 | 1.2 | | 172% | | |
| 41 | minus own move of the last 4 whole release days | open | 1.27 | 4.6 | 0.85 | 172% | 1.08 | 1.43 |
| 40 | same | close | 0.52 | 1.8 | | 172% | | |
| 42 | control: minus 63 ordinary nights | open | 0.62 | 2.3 | 0.34 | 171% | 0.64 | 0.63 |
| 43 | with the move before 09:25 | open | 0.51 | 1.7 | 0.52 | 167% | 0.30 | 0.67 |
| 46 | with that move, less the habit | open | **2.13** | 7.0 | 1.71 | 172% | 2.49 | 1.92 |

It is about releases. The book holds only 32 stocks a day, and a quiet day counts as much as one with 200 releases: that is why the event study has t 13 and the book 6.

## Cycle 2: the whole round

**Question.** If buyers come back each time, the night itself must go their way too, and that can be bought the morning before. The date: Benzinga prints a list of the day's releases about 4:00 every morning (95% of the names are right; 12% of all releases in 2012, 45% in 2022), and last year's date plus 52 weeks hits the exact morning in 40%.

| Test | What (open) | Sharpe | t | At 09:35 | Turnover | Worst years |
|---|---|---|---|---|---|---|
| 74 | before, by this morning's list | 0.99 | 3.4 | 0.53 | 142% | 2023, 2013 |
| 75 | before, by last year's date only | 1.48 | 5.4 | 1.15 | 99% | 2023 |
| 76 | control: 5 weeks too early | 0.17 | 0.7 | | 91% | |
| 78 | after: own days less own nights | 1.36 | 4.6 | 0.92 | 172% | |
| 77 | **before and after** | **3.00** | 10.0 | 2.10 | 89% | 2023 -0.4, 2020 0.6 |

The night gives +44 bp, the 24 hours after it take back 39, the next day 12, the days after 7. So it is no news: a price push that comes and goes.

## Cycle 3: who, and the slow parts

Event study of the after-part (bp, middle to top rank): retail share of volume low -20, middle -33, high **-64** (t -11, both halves); calm stocks -17, wild ones -68; evening releases -49, morning ones -28; also for the most traded third (-28, t -7.5). Releases 5 to 12 back say nothing: a memory of a year. The number of beats of sales consensus in the last 4 releases says the same, weaker (-21), and is independent of it. Momentum of a year, too (-20, evenings -43).

| Test | What | Auction | Sharpe | t | Turnover |
|---|---|---|---|---|---|
| 115, 116 | with the habit in the 15 sessions before the due date | close, open | 0.65, 1.24 | 2.2, 4.2 | 28% |
| 117, 118 | against it in the 5 sessions from the release on | close, open | 1.14, **2.08** | 3.9, 7.4 | 55% |
| 119, 120 | both | close, open | **1.38, 2.54** | 4.7, 8.1 | 34% |
| 121 | control: with it from session 10 to 40 | close | 0.25 | 0.9 | 18% |

At the close only the slow parts are left, and since 2019 they are weak.

## Looks between the cycles (own event studies, no lab tests)

- **Season.** Is the coming quarter the good one of the year (rank of the same quarter's earnings in the three years before)? Nothing: -4 bp in the night (t -1.2), 0 in the 20 sessions before. Dropped.
- **Late.** Own return per day of stocks whose release is overdue by last year's date: -3 (2-3 sessions), -5 (4-6), -7 (7-10, t -2.3), -10 (26-60, t -2.9). A release night that comes 3 or more sessions late: -21 bp (t -4.8); also one that comes early (-21, t -3.2).
- **The eve.** Close before the release: the own move of that day is undone by 17 bp (t -4.9), of names on the morning's list by 30 (t -3.6). A move of five days: 17 and 27. So and Wang (2014) hold here.
- **Numbers.** Growth of sales and profit says nothing in the five weeks after its release, and 17 to 25 bp (t 3.2 to 4.2) in the last three weeks before the next one. So does the surprise against consensus (15 bp, t 3), and "numbers better than the reaction" (17, t 4.4, without consensus).
- **Headlines on the outlook** (raised or cut): 31 bp (t 2.7) from day 6 to the next release, 42 in the liquid two thirds. Few names: 8,400 releases.
- **Words.** Change of the tone of the release against the one before: +80 bp in the night, **+25 (t 8.5) from that open to the next**, then nothing. In the liquid two thirds 13 (t 4). Length, similarity, uncertainty: little. 
- **All together on the morning after** (one regression, bp per rank unit): habit -34 (t -11), move before the open +24 (8), change of tone +24 (8), sales beats -12 (-4), move of the day before -11 (-4), winners -9 (-2.4). About the same in both halves. At the close of that day only crumbs are left: -5 for habit and for winners, +5 for tone.
- **Short sellers** (own study, honest delay of a day): the share of short sales of the last 21 sessions forecasts -33 bp (t -10) in the release night, and it does not come back (next day 0, next 20 sessions -10). On the days a release is expected: -23 open to open (t -8), -13 close to close (t -4). Five weeks before: -2 per day. So about a fifth of what short sellers know a year comes out in four nights. Net buying of small investors: nothing once the evening itself is not counted.

## Cycle 4: size by time, and whose habit

Mistake of mine in 162 and 163: the retail rank ran from -0.5 to 0.5 instead of 0 to 1, so 162 buys the habit in retail stocks and sells it in the others, 163 is the plain cycle again. As it stands 162 is the test of the difference, and the difference is there (Sharpe 1.28, t 4.0). The intended forms are in the next job.

| Test | What (open, z-scores) | Sharpe | t | At 09:35 | Turnover | Net 5 bp |
|---|---|---|---|---|---|---|
| 161 | the round of cycle 2, size by what it should earn | **3.22** | 10.6 | 2.12 | 104% | 1.09 |
| 162 | retail stocks with it, others against it | 1.28 | 4.0 | 0.74 | 105% | -0.84 |
| 164 | winners of the year in place of the habit, same timing | 2.28 | 7.4 | 1.43 | 104% | 0.14 |
| 165 | releases of this morning only: with the move so far | 1.30 | 4.3 | **1.45** | 162% | -0.11 |

165 is the first whose profit is not in the opening print, and it sits in the liquid two thirds (92%). Evening releases have no such continuation (+3 bp against +37): they had the whole night.
| 170 | the round, size by the retail share (right form) | 3.23 | 10.5 | 2.14 | 104% | 1.23 |
| 171 | the round, size by one minus the retail share | 3.08 | 10.4 | 2.09 | 105% | 0.90 |

**What it means.** The habit pays more where small investors trade (21.5% against 19.0% a year), but per unit of risk it is nearly the same: retail stocks are simply wilder. My story of "the small investor with a memory" is at best half of it. By industry it is clearer: software, drugs, electronics, instruments have it in full; **banks, utilities and oil have none** (night -17, +11, +26 bp; after +9, -13, +10). It needs companies with a story of their own. Each of the 12 years has a negative after-part (-22 to -69 bp), and the share of short sales has a negative sign on the eve in each year, too. Quiet and busy days alike.

## Cycle 5: the eve, and the overdue

| Test | What | Auction | Sharpe | t | Turnover | 2012-17 | 2018-23 |
|---|---|---|---|---|---|---|---|
| 173 | release due tonight: against today's own move | close | 0.96 | 3.3 | 153% | 1.32 | 0.69 |
| 174 | against the move of five sessions | close | 0.31 | 1.1 | 126% | | |
| 175 | control: 173 five weeks early | close | -0.03 | -0.1 | 140% | | |
| 177 | 173, only names on the morning's list | close | 0.54 | 1.9 | 141% | | |
| 189, 190 | overdue by 2 sessions or more | close, open | 0.80, **1.01** | 2.6, 3.3 | 42% | -, 1.67 | -, 0.75 |
| 191, 192 | 20 sessions after a notice of late filing | close, open | -0.04, 0.14 | -0.1, 0.5 | 15% | | |

The overdue: nearly all on the short side (as it must be), the same at 09:35 (1.11), and better when slow: 1.29 at a half-life of 20 sessions with 6% turnover, net 0.88. Lost money in 2020, when everybody was late, and in 2022. Notices of late filing: the fall is over before one can trade.

## Cycle 6: the run-up before the next release, and words about the outlook

**Question.** Are the last numbers remembered in the weeks before the next ones? **Expected:** nothing in weeks 2 to 7, something in the last four. Wrong if the early weeks do as well.

| Test | What | Auction | Sharpe | t | Turnover | 2012-17 good, 2018-23? |
|---|---|---|---|---|---|---|
| 172, 176 | 20 sessions before the due date: growth of sales and profit | close, open | 0.35, 0.91 | 1.2, 3.0 | 23% | fades: 2018-22 near 0 |
| 178 | control: sessions 5 to 35 after the release | close | -0.01 | 0.0 | 17% | |
| 179 | headlines raised or cut the outlook, until the next release | close | 0.73 | 2.5 | 6% | 2012-17 better |
| 180, 183 | run-up with numbers, outlook and habit | close, open | 0.63, 1.42 | 2.0, 4.6 | 23% | fades |

The order is as expected, the size is not: what looked like 17 to 25 bp in the event study (t 3 to 4) is a Sharpe of 0.35 at the close. I had picked these windows after seeing them, and the 20 sessions before the due date are not the same as the 20 before the true date. A third of it is momentum. **A failure**; only the headlines are slow and cheap (6%), and they are weak.

## Look: what tells the mornings apart (own event study)

Own move before 09:25 of stocks that traded, against the 24 hours from the open, by the time of the release: 6:30-7:30 **+84 bp** (t 9), 7:30-8:30 +43 (4.6), 8:30-9:25 +45 (2.8), 16:00-16:30 the evening before +9 (1.2), 16:30-18:00 +36 (2.9). On busy mornings 77, on quiet ones 43; most liquid third 26 (t 4.6), middle 82, lowest 111; both halves. Small moves say nothing, the largest third goes on by 58 bp. The change of tone is worth about 25 at any hour.

## Cycle 7: short sellers before the release, and a night trade the lab can't test

**Expected.** The share of short sales forecasts the release night and the fall stays; five weeks earlier it says little. Wrong if the fall comes back or the control does as well.

| Test | What | Auction | Sharpe | t | At 09:35 | Turnover | Where |
|---|---|---|---|---|---|---|---|
| 223, 224 | release due tonight: against the short share of 21 sessions | close, open | 0.70, **1.30** | 2.5, 4.5 | 1.15 | 111% | most liquid third 96%, 60% |
| 225 | control: five weeks before | close | 0.36 | 1.3 | | 93% | |
| 226 | short share of 5 sessions less 63 | close | 0.71 | 2.4 | | 119% | |

As expected. It is the only part that lives in the most liquid third, and it loses in no year at the open. But long-short it is mostly the short side.

**In at the close, out at the next open** (own analysis after the coordinator's note; the lab holds 24 hours and can't do it). Plain mean of four ranks at the close before the night: habit, low short share, winners, against today's move. Highest fifth long, lowest short, equal money, before costs:

| Names | bp per position | 2012-19 | 2020-23 | 2020 | 2021 | 2022 | 2023 | next day, top / bottom fifth |
|---|---|---|---|---|---|---|---|---|
| on the morning's list (2,350 a year) | 40 | 54 | 37 | 19 | 51 | 47 | 25 | -38 / +41 |
| list or last year's date (7,650 a year) | 28 | 32 | 23 | 10 | 29 | 35 | 16 | -18 / +20 |
| of these the most liquid third | 20 | | | | | | | |

The next day takes back what the night gave, so 24 hours from the close earn nothing and the exit at the open is the trade. With about 3 bp for the closing and 10 to 20 for the opening trade, only the listed names leave something. Sharpe of this book on nights with ten or more names (its other days are empty): 1.2 and 2.3.

(Number of own looks so far: 17 scripts, about 60 signals times 4 to 7 horizons. Anything with t under 3 in them is worth nothing by itself.)

**Look: why is the habit weak in 2020 and 2023?** I expected a turn of the leaders (habit and momentum are 0.3 correlated), so that the habit next to winners would be steady. **Wrong.** Night of the release, basis points from middle to top rank, by year 2012 to 2023: 52, 33, 46, 53, 41, 46, 63, 86, **15**, 48, 33, **12**. Next to winners: the same picture (2020: 20, 2023: 3). By quarter it is thin from the second quarter of 2020 to the year's end and again in four of the five quarters from the end of 2022 (-23, 33, -7, 13, 8). I have no explanation. The last five quarters of the sample are the weakest, and that should lower one's trust in the part before the release. The fall after it (two days, close to close) was the largest in 2022 and is there in 2023.

## Cycle 8: the morning after, its words, and the whole round

**Question 1.** Is the move before the open on news of the same morning unfinished? **Expected:** yes for releases between midnight and 09:25, nothing for those of the evening, which had the whole night. Wrong if the evening does as well.

| Test | What | Auction | Sharpe | t | At 09:35 | Turnover | 2012-17 | 2018-23 | 2020-23 |
|---|---|---|---|---|---|---|---|---|---|
| 252 | releases of the morning that traded before the open: with that move, sized by it | open | **1.50** | 5.0 | **1.72** | 156% | 1.41 | 1.59 | 1.74 |
| 253 | only releases until 7:30 | open | 1.37 | 4.5 | 1.65 | 133% | 1.25 | 1.48 | 1.43 |
| 254 | control: releases of the evening | open | 0.18 | 0.6 | 0.05 | 147% | | | |

As expected, and the best-behaved result of my round: positive in all 12 years, no weaker in 2020-2023, 96% in the two more liquid thirds, both sides, and it pays **more** at 09:35 than in the auction. Gross 6.3 bp per dollar traded at 09:35.

**Where it sits** (own look, 27,400 mornings, slope from middle to top rank): open to close +32 bp (t 6), **the night after +23 (t 16.5, each period, all liquidity thirds)**, next day -9, then nothing. By size of the move: under two days' volatility nothing, 2 to 3: 18 bp to the close, 3 to 5: 35, over 5: 72 (48 in the liquid two thirds). So it is a matter of the large moves. The night after is a second case for "in at the close, out at the open".

**Question 2.** Do the words of the release say more than the move before the open? **Expected:** the change of tone is taken in slowly, also where the stock has not traded yet; the level says little (it is the lawyer's style). 

| Test | What | Auction | Sharpe | t | 09:35 | 2012-17 | 2018-23 | 2020-23 | Check |
|---|---|---|---|---|---|---|---|---|---|
| 227 | change of tone from the release before | close | 0.22 | 0.7 | | | | 0.00 | |
| 292 (228) | same | open | 1.33 | 4.4 | 1.24 | 1.57 | 1.17 | 1.16 (2021-23: 0.40) | pass |
| 229 | control: level of tone | open | 0.65 | 2.1 | 0.73 | | | -0.05 | flagged, not sent again |
| 294 (230) | mean rank of minus habit, move so far, change of tone | open | 2.38 | 7.9 | 2.10 | 3.07 | 1.92 | 1.62 (2021-23: 1.15) | pass |

The tone works as expected but mostly in the least liquid third and hardly since 2021. Three equal ranks are no better than the move less the habit alone (#46: 2.13) by more than luck.

**A flag of the look-ahead check, and its cause.** 228 to 231 and 278 came back as "look-ahead suspected". All differences were in January to March 2008. Cause: `ctx.events` puts every filing from before the panel on its first row, and my code kept one of them per stock in no fixed order; so the "release before" of the first release of 2008 depended on the order of the file. Without the first row and with a fixed order the same alphas pass, with the same Sharpe. No test year was touched. **For others: rows of `ctx.events` with `_t` = 0 are a heap of old events; drop them, and never `unique` without a sort.**

**Question 3.** Is it the large moves? (bound of two days' volatility picked after the look above, so the gain is partly luck)

| Test | What | Sharpe | t | 09:35 | Mean of 09:35-10:00 | Turnover | 2012-17 | 2018-23 | 2020-23 |
|---|---|---|---|---|---|---|---|---|---|
| 302 | morning move of two days' volatility or more | **1.86** | 6.0 | **2.19** | **1.92** (27.9% a year) | 123% | 2.01 | 1.73 | 1.72 |
| 303 | control: smaller moves | 0.57 | 1.9 | 0.47 | 0.58 | 143% | 0.07 | 0.97 | 1.38 |

Positive in all 12 years, half of it in the most liquid third. But three names a day: a narrow book, good material for a mix and not one by itself. Against the forecast, small moves were not worthless in 2020-2023.

**The whole round, traded as one score** (the parts were chosen after they had been tested: the sum is partly in hindsight)

| Test | What | Auction | Sharpe | t | 09:35 | Mean of 09:35-10:00 | 2012-17 | 2018-23 | 2020-23 | 2023 | Turnover |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 295 (231) | before, morning mix, two days after | open | 3.81 | 12.4 | 3.07 | 2.32 | 4.55 | 3.28 | 2.54 | 0.9 | 112% |
| 278 | four ranks before, three on the morning, two for three days more | open | 4.52 | 14.1 | 3.80 | 3.08 | 5.16 | 4.11 | 3.41 | 1.3 | 100% |
| 279 | the same round without the tone | close | 1.76 | 6.1 | | | 2.69 | 1.07 | 0.96 | -0.4 | 77% |

(278 was flagged for the reason above; its corrected version #293 passes with the same numbers.)

**Costs.** With the costs measured for 09:35-10:00 and a book of $1M each one checked loses (net Sharpe): 295 -6.7, 302 -3.8, 293 -5.7, 294 -9.8. The round earns 8 to 10 bp per dollar traded in the auction, 5 to 6.5 from 09:35 to 10:00 (302: 9), and a trade there costs about 9 and more around reports. The close is the cheap auction, and there the round is about even: -0.19 after modelled costs.

**Mixes at equal risk** (daily P&L): #302, 120, 190, 224: 1.9, 2.5, 1.0, 1.3 alone, together 3.27, 2020-23 1.97. #302, #293 and company's cash line #208: 6.36, 2020-23 4.83; the cash line is uncorrelated with everything here (0.00 to 0.07).

**Next questions.** (1) A holding from close to open in the lab, with the closing and opening costs: eve mix on listed names, and the night after a morning release with a large move. (2) Mornings: the large move, the change of tone and the cash line in one book from 09:35 on, with limit orders. (3) Better dates in advance (the list knows 45%), and what broke the habit in 2020 and 2023.

(Lab tests of this round: about 60, controls and resent ones included. Own looks: 19 scripts, about 65 signals.)

# Second part: what is left after honest costs (own event studies; the lab can't hold a night alone)

## Rules, written before any look (2027-01-02)

**Prices.** In at the closing auction (its own price where 100 shares or more traded inside the day's range, else the close), out at the opening auction (`opening.prices`) or at the average price of 09:35-10:00; morning books in at that average, out at closing auctions. Dividends and splits included. Returns less those of the mean member over the same hours.
**Costs.** The lab's model by time of day (`trading.costs_at`): spread and impact of each leg, half as much again on the morning after a report, 1% a year for shorts. Sizes $100,000 and $1 million. The opening auction's slip (half the nearby half spread) is an assumption: always also shown twice as large.
**Book.** A position is 5% of the capital, all together at most 100%: on a busy night everything is scaled down. Empty nights earn 0 and count in the Sharpe.
**Judged by** net basis points per dollar traded and net Sharpe at $100,000 in 2018-2023, then 2020-2023 by itself and each year. Good enough to go on: net above 0 in 2018-2023 with t above 2, above 0 in 2020-2023, and above 0 with the double slip. t by nights.

**A, the eve of a release on the public list.** Score: mean of four ranks among all members at 15:45: habit, low share of short sales, winners of the last year without the last month, against today's own move until 15:45. Long the names over +0.15, short those under -0.15 (ranks run from -0.5 to 0.5; mean of four, about the outer thirds). Earlier looks of this mix used ranks within the quarter and the move until the close: both knew a little too much. I expect 20 to 30 bp gross a position in 2018-23, 10 net at $100,000.
**B, the night after a morning release with a large move.** Own move at 09:25 of two days' volatility or more, in at the close of that day with the sign of the move. I expect 20 bp gross, less than 10 net. Then the same for other large moves before the open: after an evening release, after another 8-K, after other news, without news. If those without news do the same it is a thing of nights and not of releases.
**C, one morning book.** In at 09:35-10:00 with the large move (two days' volatility) and with the cash surprise of "company" (its own score), out at the close of session 1, 2 or 3. I expect the large move to be made on the first day and in the night after, so the second close to be best, and net above 0 in the liquid two thirds only.

## Cycle 9: the two nights with real prices and costs

Net of costs at $100,000, basis points per dollar traded (gross > net), net Sharpe, t by nights:

| Book | positions a year | gross a position | cost in + out | all | 2018-23 | 2020-23 | slip x2, 2018-23 | $1M, 2018-23 |
|---|---|---|---|---|---|---|---|---|
| A1 eve mix, out at the opening auction | 905 | 62 bp | 8 + 31 | 31 > 11 (S 0.91, t 3.1) | 26 > 5 (0.42, t 1.0) | 24 > 1 | -3 | -22 |
| A2 same, out 09:35-10:00 | 905 | 41 | 8 + 20 | 21 > 6 | 14 > -2 | -3 | | -17 |
| B1 night after a large morning move | 671 | 24 | 7 + 24 | 12 > -4 | 14 > -2 (t -1.6) | 17 > 1 | -7 | -25 |
| B2 the same after an evening release | 841 | -3 | 9 + 30 | loses | loses | loses | | |
| B3 after another 8-K | 285 | 0 | 11 + 37 | loses | loses | loses | | |
| B4 after another article | 592 | -3 | 10 + 29 | loses | loses | loses | | |
| B5 no news | 937 | 4 | 8 + 24 | loses | loses | loses | | |

**Both fail the rule as written.** The effects are as large as I said before costs, even larger on the eve; I had the costs wrong: a position of $5,000 pays 24 to 31 bp to get out in the opening auction, most of it the model's impact in small auctions. What is new: **the night after belongs to releases of the morning alone** (gross Sharpe 4.0, each half alike). Large moves on other news, or on none, have no such night. So it is not a habit of nights.

**Rule for the next look, written before it.** A trade only where the expected gain covers the costs known beforehand: expected = slope times score times the stock's volatility, slope from all earlier years only (2012-13 to learn), traded when it is above the modelled round trip of a $5,000 position. I expect half the positions to go, mostly small names, and 2018-23 at $100,000 to be above +5 bp a dollar.

**With the cost rule.** Model against measurement first: on the 144 days with quotes the effective half spread on these very mornings is 28 bp in the first five minutes after the eve (model 13 for the auction, meant as half of it) and 12 until 10:00 (model 12); after a morning release 14 (9) and 7 (8). The model is fair.

| Book | positions a year | all | 2018-23 | 2020-23 | slip x2, 2018-23 | $1M, 2018-23 |
|---|---|---|---|---|---|---|
| A3 eve mix where it pays | 1,160 | 26 > 12 (S 1.05) | 18 > 3 (0.28, t 0.7) | 15 > -2 | -3 | -16 |
| A1 in the liquid third | 354 | 29 > 20 (1.07) | 21 > 12 (0.62, t 1.5) | 22 > 12 (t 1.3) | 8 | 0 |
| B6 night after a morning release where it pays | 361 | 9 > 3 (1.05, t 3.6) | 10 > **3.5** (**1.24**, t 3.0) | 13 > **6** (1.85, t 3.7) | 1.5 | -5 |
| B1 in the liquid third | 325 | 8 > 2 | 10 > 4 (0.91, t 2.2) | 12 > 6 (1.23, t 2.5) | 2 | -5 |

- **The eve fails.** At $100,000 it was very good until 2017 and made about nothing since: 2020 -15% and 2023 -24%, both years of the faded habit. The liquid third is above zero, but with t 1.5.
- **The night after a morning release passes the rule, barely and small**: positive in each year since 2019, 2 to 5% a year in 2021-23 with 7% of the capital at work, and only at $100,000. As a trade by itself it is a trifle; as a reason not to sell at the close of the release day it may be worth more (cycle 10).

## Cycle 10: one morning book, in at 09:35-10:00

Basis points per dollar traded, gross > net at $100,000 (net Sharpe, t):

| Book, and way out | all | 2018-23 | 2020-23 | $1M, 2018-23 |
|---|---|---|---|---|
| C1 large morning move (670 a year), first close | 9 > -3 | 10 > -2 | 9 > -3 | -14 |
| next open | 21 > 0 | 24 > 3 (0.30) | 27 > 5 (0.47) | -22 |
| second close | 16 > 4 | 14 > 2 (0.19) | 13 > 0 | -11 |
| third close | 20 > **8** (0.64, t 2.2) | 19 > **7** (0.52, t 1.3) | 20 > 7 (0.50, t 1.0) | -6 |
| C2 cash surprise over 0.25 (3,330 a year), first close | 18 > 4 | 16 > 1 | 8 > -8 | -14 |
| next open | 20 > -5 | 18 > -8 | 11 > -16 | -36 |
| second close | 32 > 18 (3.4) | 27 > 13 (2.0, t 4.9) | 16 > 0 | -2 |
| third close | 35 > **21** (3.3) | 28 > **14** (1.7, t 4.2) | 16 > 1 (0.1) | 0 |
| cash, liquid two thirds, third close | 27 > 17 | 21 > 11 (1.4, t 3.4) | 13 > 2 (0.3) | |

- "Leave at a later close, not at the next open" holds for the large move too, but it only lifts it from nothing to a little: **not passed** (t 1.3). My expectation of the second close was wrong, the third is best. In the liquid two thirds it is no better: wrong as well.
- The cash line: my independent event book gives what "company" found, and the same hole: nothing after costs in 2020-2023, -17% in 2020.
- For both the move after the first close is as large as what is earned before it, and the close costs a third of the morning. Hence the next question.

**Rule for cycle 11, before the look.** In at the **closing** auction of the first day, out at the closing auction one, two, four sessions later: cash surprise over 0.25; large morning move; for the cash line also apart by what the price did from before the open until 15:45 (with the surprise by one day's volatility or more, less than that either way, against it). Expected: cash in at the close earns about 20 bp a position in two days for 15 of cost in 2018-23, more where the price has not moved yet (the news is not read); large move 15. Passes on the rule of this part.

## Cycle 11: in at the first close; and everything known in the morning as one expectation

| In at the closing auction of the first day | all | 2018-23 | 2020-23 |
|---|---|---|---|
| D1 cash, out one close later | 13 > 3 | 10 > 1 | 6 > -3 |
| two closes later | 16 > 7 (1.55) | 11 > 2 (0.44, t 1.1) | 6 > -2 |
| four closes later | 16 > 8 | 7 > -1 | 3 > -6 |
| D2 cash, two closes: price moved with it / little / against it | 8 / 2 / 9 | 4 / -1 / 2 | 1 / -4 / -5 |
| D3 large morning move, two closes later | 11 > 4 | 9 > 2 (0.25) | 13 > 6 (0.55, t 1.1) |

**Nothing passes.** What is earned after the first close is real but 21 to 31 bp a position for 17 of cost, and it faded most. My guess that the unread news (price hardly moved) pays best is wrong: it pays least.

**Rule for the combined morning book, before the look.** All releases of the last night and morning. Regression (ordinary, no selection) of the return from 09:35-10:00 to the third close, in volatilities, on three things: cash surprise, the large morning move (0 under two days' volatility and for evening releases), change of tone. Slopes from the **four calendar years before** only. Traded where the expectation covers the modelled round trip of $5,000. Expected: 2018-23 net above 10 bp a dollar at $100,000, and 2020-23 above 0 because the slopes shrink with the fading. Shown as well, as a check and not to choose from: slopes from all earlier years.

| One morning book where it pays, third close | positions a year | all | 2018-23 | 2020-23 | $1M, 2018-23 |
|---|---|---|---|---|---|
| E1 slopes of the four years before | 5,520 | 23 > 13 (2.45, t 8.4) | 18 > **8** (1.18, t 2.9) | 11 > **-1** (-0.13) | -2 |
| E2 slopes of all earlier years (check) | 5,750 | 24 > 13 | 20 > 8 (1.33, t 3.2) | 13 > 1 (0.08) | -2 |

Net % a year at $100,000, E1, 2012 to 2023: 20, 27, 21, 23, 24, 28, 36, 26, **-18, -6**, 4, 15.

- **Half passed**: 2018-23 yes (less than the 10 I expected), 2020-23 no. The expectation was 88 bp where the trade was surest, and 33 came: slopes that look back are too high while an effect fades. Shorter memory did not help.
- **Where the hole is** (own look, returns also less industry, beta, volatility and size): not in the exposures, the numbers are the same without them. It is the cash line from the fourth quarter of 2020 to the second of 2021, above all its long side (2020-21: +12 bp on the day and -27 after; 2018-19: +107 and +32; 2022-23: +79 and +22). That was when this year's cash was compared with the quarters of the shutdown. So it may be the base of the comparison and not a fading; this is for "company" to test. Since the second half of 2021 the gross gain is back at about two thirds of the old one.

## Cycle 12: why does the night after belong to morning releases?

**Idea.** A company that reports in the morning talks to analysts during the day; they write in the evening and their notes come out before the next open. For a release of the evening the notes are there on the first morning. **If so:** the night after pays where notes come (known only afterwards, an explanation and no trade), and where many analysts usually write (notes of the last 250 sessions, known before): more in the upper half by that count, also within the liquid third. Wrong if the count says nothing.
**Rule of the trade:** B1 in the upper half by the count of notes among the names of the last 21 sessions' morning releases, on the rule of this part.

| Night after a large morning move (bp gross a position, t) | all | low third | middle | liquid |
|---|---|---|---|---|
| a note came before the next open | 36 (11.7) | 74 | 45 | 24 |
| none came | 15 (7.4) | 18 | 22 | 6 |
| many notes usually | 23 (10.8) | 74 | 37 | 15 |
| few notes usually | 25 (8.8) | 26 | 26 | 20 |
| evening releases: a note / none | -4 / -3 | | | |

**The idea fails where it matters.** Notes come with the larger nights, but how many a stock usually gets says nothing in advance, and after evening releases a note changes nothing. The trade with many notes: 13 > 2.9 in 2018-23 (0.77, t 1.9), -0.2 with double slip: not passed, no better than B6. I don't know why only morning releases have this night.

## Cycle 13: a higher bar, and the three books together

**Rule, before the look.** In cycle 11 the expectation was about twice what came. So one bar for all three books: trade only where the expectation is at least **twice** the modelled round trip (of a $5,000 position; for $1 million of a $50,000 one). One try for each book, no other bar. Expected: E above 10 bp a dollar in 2018-23 and about 0 in 2020-23; B6 better and much smaller; the eve no better, since its trouble is two bad years and not its costs. Then the three together at $100,000, each its own 100% of capital at most, and how alike their days are.

Net at $100,000 (and $1 million with its own bar), bar at twice the cost:

| Book | positions a year | all | 2018-23 | 2020-23 | slip x2, 2018-23 | $1M, 2018-23 |
|---|---|---|---|---|---|---|
| A eve | 637 | 27 > 16 (1.15) | 20 > 8 (0.65, t 1.6) | 19 > 6 (0.52, t 1.0) | 3 | 25 > 11 (0.51, t 1.2) |
| B night after a morning release | 101 | 8 > 4 (0.79) | 8 > **4** (0.94, t 2.3) | 11 > **7** (1.28, t 2.5) | **3** (t 1.6) | 5 a year: nothing |
| E morning book, third close | 3,520 | 23 > 15 (2.76, t 9.4) | 21 > **12** (**1.83**, t 4.5) | 14 > **5** (0.70, t 1.4) | no opening auction | 16 > 5 (0.66, t 1.6) |

E by year 2012 to 2023, net %: 12, 21, 17, 20, 27, 23, 33, 24, **-15, -1**, 13, 23. The three books have nothing to do with each other (daily net 0.01 to 0.02). Together: 2018-23 1.59 and 20% a year, 2020-23 0.88, worst day -3.9%.

**E and B pass the rule, the eve does not.** As expected, except that E is above zero in 2020-23 as well. The bar was set because expectations had been too high by half: one try for each, but it is a rule found after a failure on the same years.

## Cycle 14: is the morning book what it seems?

**Before the look.** Four attacks on E with the bar at two: (1) profit marked day by day instead of booked on the day of entry, with Newey-West t, and the index hedge paid (1 bp of the net exposure each way); (2) which of the three inputs carries it: each left out and each alone; (3) the expectations dealt out at random among the releases of the same day, keeping each name's costs: must lose about its costs; (4) entry costs half as much again. Also by liquidity and by side. Expected: nearly all of it is the cash line; the move adds a little in 2020-23; attacks 1 and 4 take a quarter.

| E with the bar at two, $100,000, marked daily, hedge paid | positions a year | all | 2018-23 | 2020-23 | 2022-23 |
|---|---|---|---|---|---|
| all | 3,520 | 23 > 15 (2.55, t 9.1) | 21 > 12 (1.71, t 4.3) | 15 > 5 (0.66, t 1.4) | 27 > 20 (2.68) |
| entry costs x1.5 | | 12 (2.06) | 9 (1.26, t 3.1) | 2 (0.25) | 17 |
| $300,000 / $1M, same names | | 12 / 7 | 9 / 4 (1.32 / 0.56) | 2.5 / -3 | 18 / 14 |
| without cash | 550 | 4 (0.34) | 2 (0.14) | 3 (0.19) | -3 |
| without the move / without tone | 3,280 / 3,450 | 15 / 15 | 13 / 12 | 5.5 / 3.4 | 20 / 16 |
| cash alone | 3,180 | 16 (2.68) | 13 (1.82, t 4.4) | 3 (0.37) | 16 |
| move alone | 460 | 5 (0.40) | 3 (0.24) | 6 (0.36) | 1.5 |
| tone alone | 130 | -6 | -4 | -6 | -9 |
| low / middle / **liquid** third | 400 / 1,160 / 1,970 | 28 / 13 / 11 | 20 / 1 / **12.5 (1.76, t 4.6)** | 1 / -10 / **9 (1.09, t 2.4)** | 25 / 17 / 16 |
| long / short only | | 15 / 12 | 10 / 12 | -1 / 9 | 26 / 8 |
| dealt at random (three times) | 3,320 | -8, -5, -5 | -10, -4, -4 | -11, -6, -3 | |

- It stands the attacks. At random it loses, as it must (gross 1 to 4 bp instead of 23). Worst fall 29%, all of it in 2020-21.
- **It is the cash line.** The large move adds nothing to it, tone a little since 2020 and nothing alone. My part of the morning book is the way it is traded, not what it knows.
- **The liquid third** (median stock $198 million a day, 8 positions a day, costs 8 in and 3 out), one look more: net % a year 2012 to 2023: 7, 9, 4, 5, 14, 10, 18, 18, **-2**, 8, 8, 16; worst fall 8%. Entry costs x1.5: 2018-23 11 (1.50). $300,000: 11 (1.55). $1 million: 8 (1.14, t 3.0), 2020-23 4 (0.51). Without cash 0. I picked this third after seeing the three, but "company" found the same on a different book.

**What is weak in this.** The book takes each morning with a release *or* with new cash numbers from a filing (about 11,700 a year), more than the releases alone that my rule of cycle 11 spoke of. The rule "twice the costs" came after a failure on the same years. An average price of 09:35-10:00 is assumed for every trade. The opening auction's slip is assumed, not measured. Shorts always borrowed at 1%. The hole of 2020-21 is explained by a story, not by a test.

**Next questions.** (1) Cash against a base that leaves the shutdown quarters out (two years back, or the mean of the last years): does the hole close, without harm elsewhere? (2) The liquid third, twice the costs, as one frozen rule: real quotes and fills of 09:35-10:00 on the days with trades. (3) The night after a morning release as a way out for positions that are there anyway.

(Second part: no lab tests. Own looks: 11 scripts, about 80 books, each in several periods.)


# Frozen rule: the liquid-third morning book (frozen 2027-01-02, not to be tuned)

**Decision and trades.** Decided at 09:25 of session t. In at the volume-weighted average price of 09:35-10:00 of t, out in the closing auction of t+2 (the third close). No other exit.

**Names.** Members of the universe on t with a daily bar and a price from 09:35 on, in the upper third of the members by mean dollar volume of the 63 sessions through t-1, and with an event: (a) a release of results first usable at 09:25 of t: 8-K with item 2.02 by its acceptance time (company by CIK in the periods of `security_ciks`), or from 2015 a Benzinga earnings row with an actual figure; a second one within 10 sessions does not count; or (b) new cash numbers: age 0 of the score of "company" at the open (first page that shows the quarter's cash: exhibit of the release, or 10-Q/10-K).

**Three inputs, as of 09:25.**
1. *Cash*: `early(p, ctx)` of `lab_company_cash_once` (#208), its `x` at the open where its age is 0; rank -0.5 to 0.5 among the members, less what the `core` factor model explains (industry, beta, volatility, size; equal weights). 0 when there is none.
2. *Move*: the stock's own move from yesterday's close to 09:25 (residual of `core`, open view) over its daily volatility of 63 sessions through t-1. Only for releases between 00:00 and 09:25 of t (hour by EDGAR acceptance, else Benzinga from 2015), only if the stock has traded from 04:00 to 09:25, and only if it is 2 or more in size; cut at 5, divided by 5. Else 0.
3. *Tone*: change of the tone (share of positive less negative words) of the release's EX-99 (the longest one) against the release before, if that was less than 150 sessions ago; divided by the standard deviation of all such changes of the 252 sessions before t, cut at 2, divided by 2. Else 0.

**Regression.** Each January, on all events (all thirds of liquidity) of the four calendar years before: ordinary least squares with a constant of y on the three. y = return from 09:35-10:00 to the third close, each leg less the mean member over the same hours, over the same 63-session volatility, cut at 10. Expected return = (the three slopes times the inputs, without the constant) times volatility. Used slopes (cash/move/tone): 2018 1.08/0.43/0.16, 2019 1.16/0.44/0.09, 2020 1.10/0.34/0.07, 2021 0.86/0.25/0.05, 2022 0.59/0.23/0.07, 2023 0.39/0.21/0.10.

**Bar.** Trade if the size of the expected return is **more than twice** the modelled round trip of a $5,000 position, whatever the capital; sign = sign of the expectation.

**Size.** 5% of the capital each; if n names enter on a day, the smaller of 5% and one third of the capital divided by n. So at most 100% is held over the three days. The rest of the book is the index against the net exposure (average 14% of the capital).

**Costs.** `trading.costs_at`: in `"1000"` (1.1 half spreads, 1.5 times that after a report, plus 0.5 x volatility x square root of trade over the mean dollars of 09:35-10:00), out `"close"` (0.175 half spreads, impact on the closing auction), 1% a year on shorts, 1 bp of each change of the index hedge.

**What it gave** (2012-2023, marked daily): at $100,000 net Sharpe 2012-17 2.00, 2018-23 1.76, 2020-23 1.09; net bp per dollar traded 9, 12.5, 9; worst fall 8%. Code: scratch folder `round1/release`, `f6.py` (inputs, slopes), `f10.py`, `f11.py` (book), `rb.py` (prices, costs), `b2.py`, `b3.py`, `b4.py` (arrays).
