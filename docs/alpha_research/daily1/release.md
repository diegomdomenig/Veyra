# Releases of results: notebook of "release"

Newest cycle last. All numbers 2012-2023, gross, neutral to industry, beta, volatility and size. "Own" = without these (model `core`).

## What I believe now
1. **Prices are too hopeful before a release, by stock.** Names that jumped in their last four release nights rise again in the next one (+44 bp from middle to top rank, t 12.5) and give it back from the open on (-39, t -13). It is about releases: ordinary nights say little. Not in banks, utilities, oil. #161, #120, #119.
2. **That part is fading.** The night was thin in 2020 (15 bp) and 2023 (12 bp), in four of the last five quarters, and I don't know why.
3. **A large move before the open on news of the same morning is unfinished**, for news of the evening it is not. #302, #252: all 12 years, liquid names, about as good since 2020 (1.72), best after 09:35. The part I trust most.
4. Two slow or independent helpers: a release overdue by two sessions or more (#190), the share of short sales before the release (#224).
5. **Nobody can live on it alone at the open.** With the measured costs of 09:35-10:00 each of the four I could check (#293, 294, 295, 302) loses at $1M. What might earn is the night alone: in at the close, out at the next open. That is my own analysis, before costs; the lab can't hold it.
6. The textbook drift after the reaction is gone since 2018. The run-up of good numbers before the next release fades too.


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
