# resid: what is left of a return without the common factors (round 1)

All numbers: gross Sharpe, unsmoothed, 2012-2023, neutral to industry, beta, volatility and size. "Own analysis" means a script of mine with a quick copy of the evaluation (rank, neutral, inverse volatility; yardstick 0.76 there against 0.81 in the lab). Such looks don't count in the lab's number of tests, so I say how many there were.

## What I believe now
1. **A stock's own move comes back only when nobody can explain it** (sure). Days without report and article: 1.41 over 5 days, days with an article 0.13, with a report 0.21.
2. **Who was on the other side tells as much, independently** (sure for 2012-2018, fairly sure after). Private investors against the move: it comes back. Along with it: it stays, and after news it goes on. In all ten kinds of day I could tell apart the order is the same.
3. **Betting on both answers beats betting on reversal** (fairly sure). Own move times evidence: 2.05 at 5 days, positive every year; plain own reversal 1.10, which lives on stormy markets only.
4. **Pressure takes about two months to go away** (sure). So the slow form works: half-life 10 gives 1.96 with 26% turnover, 20 gives 1.74 with 18%.
5. **How the common part is taken out matters somewhat** (sure): nothing or industry 0.8, 15 styles 1.0, 15 or more statistical factors 1.1. Beyond 15 factors, or styles and then components, no gain. The common part itself does not come back.
6. **The pressure is made while the market is open.** Own moves of the night don't come back (fairly sure).
7. **The own part has no other memory**: no residual momentum, no long reversal, no use in its skew, largest day, trend, own volume (fairly sure).
8. Before the open the order is the same, but most of the gain is in the opening print (fairly sure).
9. All of it is **small per unit traded** (about 3% a year on gross 1) and **weaker since 2018** (1.4 to 1.6 against 2.4 to 2.9).

**After round 2**

10. **Many small and slow bets pay better than few large ones** (fairly sure). Bets grow with the size of the move, but roughly in proportion, and need as much hedge: 3.7 bp per dollar traded against 5.6 to 7.2 for the slow score in all stocks.
11. **The slow score pays for its trades in the closing auction** if the lab's cost model is right (about 3 bp a dollar for $1M): net about 1.0 at half-life 10 to 40 (not sure: the slip of an auction is assumed). At 5 bp a side 0.6 to 0.7. At the dearest third of stocks nothing is left, and at $10M little.
12. In every size a move with nothing new said comes back and one with something new does not (sure). Finer kinds of news do not improve the score (fairly sure).
13. Very large unexplained moves (4 deviations and more) came back only in 2020 and 2021. No law.
14. Pressure is more common at the turn of a quarter (fairly sure, 48 quarters), and since 2020 it is paid mainly when VIX is high (not sure: not so before).
15. Industries' moves are not sorted by the same questions. Pressure is a matter of the single stock.

## Cycle 1: does the way of taking out the common part matter?

**Question.** The plain 5-day reversal has Sharpe 0.81. It bets against the stock's own move and against the common part (styles, industries). If reversal is pay for taking the other side of someone who must trade one stock, only the own part should come back.
**Expected.** More factors out: better. The common part alone: about zero. Wrong if the common part comes back as well as the own part.

| Test (close) | Taken out | Sharpe | t | 12-17 / 18-23 | Turnover | Net, best half-life |
|---|---|---|---|---|---|---|
| #1 | nothing (yardstick) | 0.81 | 2.4 | 0.99 / 0.82 | 61% | 0.06 at 10 |
| #5 | industry | 0.79 | 2.4 | 0.90 / 0.82 | 58% | 0.07 at 10 |
| #6 | industry, beta, vol, size | 0.77 | 2.3 | 0.80 / 0.83 | 57% | 0.06 at 10 |
| #7 | industry and 15 styles | 1.00 | 2.8 | 1.03 / 1.09 | 57% | 0.13 at 20 |
| #8 | 15 statistical factors | 1.06 | 2.9 | 1.55 / 0.99 | 58% | 0.17 at 10 |
| #9 | as #7, over specific risk | 1.02 | 2.8 | 1.13 / 1.09 | 58% | 0.15 at 20 |
| #10 | as #8, over specific risk | 1.10 | 3.0 | 1.71 / 1.00 | 59% | 0.21 at 20 |
| #11 | control: the part explained by #7 | -0.35 | -1.2 | -0.39 / -0.34 | 69% | -0.52 |

**Meaning.** It matters, but less than papers say, because the evaluation already takes out industry, beta, volatility and size from the score. What the evaluation does not do is remove momentum, value and the like, and the moving clusters that statistical factors see. The common part goes on rather than back (weak).

Own analysis (one rule, 15 models; all days 5 | quiet days 5 | quiet days 21): market 0.78 | 0.93 | 0.84, core 0.80 | 0.97 | 0.84, core with sic3 0.92 | 1.14 | 0.91, five quality factors without industries 1.01 | 1.19 | 0.98, 15 styles 1.05 | 1.28 | 1.05, 5 components 0.97 | 1.17 | 1.01, 15: 1.14 | 1.42 | 1.19, 30: 1.13 | 1.41 | 1.19, 60: 1.15 | 1.45 | 1.27, with a window of 126 days instead of 252 about 0.15 less. So from 15 factors on the number does not matter, and the value, profit and investment styles matter more than finer industries.

**When.** All eight versions earn in the stormy third of the days (1.7 to 2.0), and about nothing in the calm and the middle third (0.0 to 0.6). Pay for liquidity is paid when liquidity is short.

## Cycle 2: which leftovers come back?

**Question.** News or pressure? Own move = residual of 15 statistical factors over its risk, split by the kind of day: a report (release seen that day or the day before), news without a report (an article since the last decision), quiet (neither). News in 37% of the 6-day windows, a report in 9%.
**Expected.** Only the quiet part comes back. Wrong if the news part comes back as much.

| Test | Auction | What | Sharpe | t | 12-17 / 18-23 | Turnover | Net, best half-life |
|---|---|---|---|---|---|---|---|
| #39 | close | quiet days, 5 days | 1.41 | 3.9 | 2.33 / 1.18 | 59% | 0.28 at 20 |
| #44 | open | the same | 1.32 (09:35: 1.31) | 3.4 | 1.78 / 1.21 | 67% | 0.16 at 20 |
| #45 | close | control: news days | 0.13 | 0.4 | | 49% | - |
| #47 | close | control: report days | 0.21 | 0.7 | | 67% | - |
| #48 | close | quiet days, 21 days | 1.12 | 3.4 | 1.95 / 0.89 | 29% | 0.36 at 10 |
| #49 | open | the same | 1.01 (0.98) | 3.0 | | 31% | 0.23 at 10 |
| #50 | close | quiet days, 42 days | 1.06 | 3.3 | 1.55 / 0.92 | 21% | 0.33 at 2 |
| #51 | open | the same | 0.98 (0.95) | 3.0 | | 22% | 0.21 at 2 |
| #52 | close | control: all days, 42 days | 0.77 | 2.5 | | 19% | 0.24 at 2 |

**Meaning.** Clean: with the same rule the quiet days give 1.41, the days of news 0.13, of a report 0.21. Both sides, all three liquidity thirds (1.1 each), 11 of 12 years above 0.7 (2023: 0.2). After all styles 1.21. At the open nothing is lost when the book is traded at 09:35, so it is not the opening print. And the memory is long: days 6 to 42 back still come back (own analysis: -0.88 for 6-21, -0.62 for 22-42), which makes a form with 21% turnover about as good as the yardstick with 61%.

Own analyses of this cycle (about 120 looks at Sharpes of pieces):
- **Lags.** Quiet own moves come back from day 1 to 42, then it stops; days 43-63 back have the opposite sign (+0.5, both halves), nothing systematic after that up to two years. Own moves near a report: nothing at 1-21, go on at 22-42 (+0.56).
- **Night and day** (night and day returns each without industry, beta, volatility, size; 1-5 days, quiet days): the move made during the session comes back (-0.93), the move made in the night does not (-0.06). Pressure is made while the market is open.
- **Volume and jumps.** The reversal is weaker after unusual volume and when one day made the move, but inside the quiet days both no longer matter: news was behind them.
- **Seasons** of a quarter or a year in own moves: +0.7 at 63 and 189 days back, about 0 at 126 and 252. No story, left alone.

**Next question.** News is one sign. What else tells pressure from information? Who traded, what kind of stock, when in the quarter?

## Cycle 3: who was on the other side?

**Question.** Private investors buy what falls and sell what rises. Where they lean against an own move, someone large asked for liquidity and got it from them. Does the own move come back then, and only then?
**Expected.** Quiet days with private investors against: strongest. Loud days with them along: zero.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | Turnover | Net, best half-life |
|---|---|---|---|---|---|---|
| #92 | 5 days, only quiet days with retail against | **1.76** | 4.9 | 2.80 / 1.37 | 54% | 0.23 at 20 |
| #93 | 5 days, days weighted 0, 1/2, 1 by the two signs | 1.50 | 4.2 | | 58% | 0.36 at 20 |
| #95 | the same over 21 days | 1.20 | 3.6 | | 27% | 0.41 at 5 |
| #96 | the same over 42 days | 1.07 | 3.3 | | 19% | 0.38 at 2 |
| #94 | control: loud days with retail along | **-0.86** | -2.7 | -1.82 / -0.28 | 51% | |
| #97 / #100 | retail buys less sells alone, 5 days (close / open) | 1.34 / 1.23 | 4.8 / 4.3 | 2012-15 mostly, about 0 from 2019 | 51% | -0.17 at 40 |
| #101 | the same, 21 days | 1.02 | 3.5 | | 22% | -0.02 |

**Meaning.** My expectation for the control was wrong, and that is the best part: where there is news and private investors go along, the own move does not stop, it **goes on**. So the two signs order the days from "goes on" to "comes back" (own analysis, move of today up to 15:45, next day's Sharpe, + goes on):

| | retail along | retail against |
|---|---|---|
| report | +1.06 (1.9 / 0.5) | -0.14 |
| article | +0.53 (1.2 / 0.2) | -0.73 |
| nothing | -0.37 | -1.96 (-3.3 / -1.4) |

Each sign works within each level of the other. At 1 to 21 days back the order stays, with less and less distance.

**What did not help** (own analysis, about 250 looks): unusual share of block trades, trade size, odd lots, the closing auction's share, order flow of the last half hour, tick-rule order flow. None of them tells a move that comes back from one that stays. Short volume as a signal of its own was strong until 2017 (3.5) and dead since.
**For which stocks** (fifths, quiet 5 days): the further from the last report the more comes back (0.1, 1.0, 1.1, 1.5, 1.6), calm volume against its own year 1.8 to 0.6, winners 1.5 against losers 0.6. Not: the stock's own past autocorrelation (no memory of that kind), size, cheapness. As weights they add little: 1.42 becomes 1.75 with three of them together, most of it before 2018. Not sent.

**Fault of the lab:** the look-ahead check can't judge alphas that read `_ix_data.trades(p, "retail_oib_1530")` (array not stored, and the idea may not write it). So #92 to #101 say "not ruled out". Later versions read the table with `ctx.events`.

## Cycle 4: bet on both answers

**Question.** If some own moves go on and others come back, a book that bets on both should be better than either, because the risk common to all reversal books cancels in part. Score of a day = own move times evidence; evidence = half of (report +1, article 0, nothing -1) + (retail along +1, against -1). Plain counts, no fitted weights, but the order of the kinds of day was seen before.
**Expected.** About 2 at 5 days; each kind of evidence alone about 1 to 1.5; retail on days on which the stock hardly moved by itself: weaker, if retail is paid for liquidity and not for knowledge.

| Test | Auction | What | Sharpe | t | 12-17 / 18-23 | Turnover | Net, best half-life |
|---|---|---|---|---|---|---|---|
| #135 | close | evidence, 5 days | 1.73 | 4.9 | 2.95 / 1.24 | 60% | 0.30 at 20 |
| #136 | open | the same | 1.65 (09:35: 1.70) | 4.5 | 2.61 / 1.19 | 60% | 0.29 at 40 |
| #142 | close | the same, with retail of today up to 15:30 | **2.05** | 5.7 | 3.33 / 1.50 | 55% | 0.35 at 20 |
| #137 / #138 | close / open | evidence, 21 days | 1.45 / 1.46 | 4.3 | 2.33 / 1.07 | 25% | 0.28 at 5 |
| #139 | close | only what was published | 1.46 | 4.1 | 2.68 / 1.10 | | |
| #140 | close | only retail's side, times the size of the move | 1.03 | 3.2 | 1.44 / 0.73 | 60% | -0.44 |
| #141 | close | control: retail's side on days without an own move | 0.85 | 3.1 | 1.47 / 0.36 | 61% | -0.33 |

**Meaning.** The two kinds of evidence are independent (correlation of #139 and #140: -0.05) and add up. #142 is positive in all 12 years (lowest 1.07), in calm (2.0), middle (1.5) and stormy markets (2.7); plain reversal had 0.6, 0.0 and 2.0. So the evidence takes away most of the dependence on storms. After all styles 2.00 is left. Retail alone is a fading signal; what is left of it after 2018 sits on the days with a large own move, where they supply liquidity.

**Session or night** (own analysis, 15 statistical factors for each part): the reversal of quiet days is all made during the session (session part 1.44, night part 0.17 at 5 days; 1.23 and 0.19 at 21). Leaving out the night changes little, though (1.42 to 1.44).

**Memory** (own analysis, evidence as in #142):

| | 1 | 3 | 5 | 10 | 21 | 42 | 63 |
|---|---|---|---|---|---|---|---|
| sum over so many sessions | 2.31 | 2.22 | 2.05 | 1.89 | 1.78 | 1.75 | 1.38 |
| turnover | 147% | 70% | 52% | 35% | 22% | 15% | 11% |
| half-life | 1: 2.43 | 2: 2.34 | 5: 2.20 | 10: 2.08 | 20: 1.92 | | |
| turnover | 76% | 57% | 35% | 24% | 16% | | |

A smooth slope, no lucky number: pressure goes away over about two months.

**Dead ends of this cycle** (own analysis, about 90 looks): 22 slow shapes of the own return (largest day, skew, fat tails, change of risk, distance from the high of the own index, share of up days, trend, moves on market down days ...): all between -0.6 and +0.4, except the share of the variance that is made in the night (+0.77, 0.69 / 0.85, turnover 6%). The own part of volume: nothing. Long memory of own moves (64 to 504 days back), also split by reports, articles, night and day: nothing steady. So there is no residual momentum here.

## Cycle 5: the slow form

**Question.** Does the evidence still work when the score is slow by its nature (half-life 10 or 20 sessions)?
**Expected.** About 2.0 and 1.9 with retail of today, turnover 24% and 16%; the control without evidence 0.9. Wrong if the control comes near.

**Is it robust?** (own analysis, half-life 20; the base is 1.92, 3.17 / 1.49) Retail by rank instead of sign 1.86, against its own 63 days 1.70; an article counted as nothing 1.71, as +1 2.10, a report as an article 1.66; weights 2:1 1.76, 1:2 2.04; own moves ended at 2 deviations 1.93. Controls: the retail side of another stock 1.51 (only what was published works), both of another stock 0.91 (plain reversal). Residual of the market 1.55, core 1.48, 15 styles 1.78, 15 statistical factors 1.92: the model matters here as well. I keep the base as it was written down first.

**Every kind of day** (own analysis, own move of 5 days, + goes on; retail against | along): report -0.33 | 0.96, article on this stock alone -1.33 | 0.38, on 2-3 stocks -0.63 | -0.16, on 4-50 stocks -0.59 | 0.01, 8-K without an article -0.56 | 0.12, 8-K just after -0.91 | -0.05, offering -0.34 | 0.36, 13D/G -0.33 | -0.24, form 144 -0.22 | 0.23, nothing at all -1.81 | -0.69. In all ten the move with retail along does better than the one against. That is what makes me believe the story more than any Sharpe.

**Linked firms** (own analysis). If pressure were the sale of a whole fund, firms with the same owners should share it and come back together. They don't (own13f: -0.03 to -0.4). What carries over between firms with similar reports is the own move on **report** days (0.57 the next day, 0.83 at 22-63 days), not pressure. That belongs to "peers" (#143).

**Result.**

| Test | Auction | What | Sharpe | t | Lowest year | Turnover | Net unsmoothed; best | After all styles |
|---|---|---|---|---|---|---|---|---|
| #186 | close | half-life 10, with retail of today | **1.96** | 5.6 | 0.9 | 26% | 0.07; 0.57 at 2 | 1.80 |
| #187 | close | half-life 20, with retail of today | **1.74** | 5.0 | 0.7 | 18% | 0.34; 0.62 at 2 | 1.52 |
| #181 | close | half-life 10, retail only of earlier days | 1.67 | 4.8 | 0.3 | 28% | -0.28; 0.50 at 5 | 1.38 |
| #184 | close | half-life 20, the same | 1.51 | 4.4 | 0.3 | 19% | 0.05; 0.52 at 2 | 1.19 |
| #182 | open | half-life 10 | 1.72 (09:35: 1.70) | 4.9 | 0.4 | 25% | -0.18; 0.50 at 5 | 1.48 |
| #185 | open | half-life 20 | 1.55 (1.54) | 4.5 | 0.5 | 17% | 0.15; 0.53 at 2 | 1.29 |
| #188 | close | control: all own moves, no evidence, half-life 20 | 0.79 | 2.4 | -0.6 | 22% | -0.05; 0.25 at 2 | 0.17 |

**Meaning.** As expected, a little lower than my own copy said. The evidence doubles the Sharpe and, more telling, after all styles the control is nothing (0.17) and the evidence is 1.5. Every year from 2012 to 2023 is positive. All three liquidity thirds earn (1.0, 1.5, 1.0). The weak side: the return is small, about 3% a year on a book of gross 1, or some 7 bps per unit traded; so costs eat most of it even at 18% turnover. It is a part of a mix, not a book of its own.
What private investors do until 15:30 of the day is worth 0.2 to 0.3.

## Cycle 6: does the story hold where I did not look for it?

**Question.** The kinds of day were ordered with daily moves. The same story must hold for the own move before the open (04:00 to 09:25), traded open to open: with a report it goes on, with an article a bit, with nothing it comes back, and the more so the fewer dollars made it.
**Expected** (written before looking): that order. Wrong if the move without anything published goes on, or if dollars don't matter.
**Seen in my own analysis:** report +1.81 (1.5 / 2.1), article +0.58, nothing -1.45 (-0.9 / -1.8); nothing with under 0.1% of a day's dollars -1.79 (-1.1 / -2.3), 0.1% to 1% -0.80, over 1% +0.14. Fading all: 0.3. The order holds in both halves, and here it gets stronger with the years.

**Up against down** (own analysis, the move comes back: +; 1 to 21 days back; retail against | along):

| | fall | rise |
|---|---|---|
| report | 0.50 \| -0.50 | 0.03 \| -0.15 |
| article | **1.09** (1.1 / 1.1) \| 0.52 | 0.16 \| -0.44 |
| nothing | 1.14 \| 0.44 | 1.14 \| 0.40 |

Without anything published falls and rises come back alike. After an article only the falls do. That is new to me and has a story (fear by headline), so it gets a test of its own. The side of retail orders the two columns in all six cells.
Also looked at: the side of short sellers as a third sign. Until 2017 very strong (quiet, both retail and shorts against: 3.1), since 2018 no help at all (1.0, the same as with shorts along). Left out.

**Together** (own analysis). At the open: weeks (half-life 10) 1.72, this morning 2.18, their sum 2.18 (3.1 / 1.9) with a turnover of 25%, half-life 20 in place of 10: 2.01 with 17%, mean of ranks 2.68 (3.1 / 2.6) with 56%. Other borders for the dollars: 0.05% and 0.5% 2.35, 0.2% and 2% 1.90 (I keep the first ones). At the close: weeks 1.76, today 2.31, sum 2.08, ranks 2.48 (4.3 / 1.9), ranks without retail of today 1.89.

**Result of the lab: only half of it.**

| Test (open) | What | Sharpe | t | 12-17 / 18-23 | At 09:35 | Liquid third | Turnover |
|---|---|---|---|---|---|---|---|
| #219 | nothing published: fade | 0.73 | 2.3 | 0.18 / 1.24 | 0.33 | 1.56 | 148% |
| #220 | times what was published | 1.08 | 3.5 | 0.50 / 1.64 | 0.66 | 1.66 | 148% |
| #221 | and the dollars behind it | 1.33 | 4.4 | 0.61 / 2.04 | 0.42 | 1.70 | 146% |
| #222 | control: fade every move | -0.11 | -0.3 | -0.58 / 0.33 | -0.54 | 1.04 | 140% |
| #204 / #205 | slow evidence, half-life 10 / 20, articles of the session counted for it | 1.72 / 1.55 | 4.9 / 4.5 | 2.25 / 1.47 | 1.68 | 0.81 | 25% / |
| #206 | control: evidence of five sessions before | 1.02 | 3.0 | 1.12 / 1.03 | 1.05 | 0.47 | 23% |

**Mistakes of my copy, found here.** It gave 2.0 for #220, the lab 1.08. (1) It took the opening price from the daily bars (first trade on any exchange), the lab takes the auction; a first trade that is a tick too high makes a move "come back". With auction prices: 1.67. (2) It did not bring the book to the same size each day; a score that is 0 for most stocks has a small book on quiet days there. With gross 1 every day: 1.42. (3) The last 0.3 I could not explain. So **my own numbers on moves before the open are too high**, and those on rare pieces (reports, articles) lean towards busy days. Where my copy and the lab can be compared on full scores they agree (1.72 and 1.72 at the open, 1.42 and 1.41, 2.05 and 2.05, 2.08 and 1.96 at the close).
**Meaning.** The order of the story is confirmed outside of where it was found, but it is no alpha to trade: a third to a half of the edge is left at 09:35, 2012, 2013 and 2023 are negative, turnover is 148%. What stands is the liquid third (1.6 to 1.7).
Counting the articles of the session for the right session changed nothing (1.72 and 1.72).

## Cycle 7: 2020-2023 by itself, and everything together

(after the coordinator's note) Sharpe by period:

| | 2012-15 | 2016-19 | 2020-23 | 2021-23 | return a year 2012-19, 2020-23 |
|---|---|---|---|---|---|
| #10 own reversal, 5 days | 1.75 | 1.51 | 1.01 | 0.52 | 2.6%, 4.7% |
| #39 quiet days, 5 days | 2.56 | 1.71 | 1.21 | 0.91 | 3.2%, 5.1% |
| #142 evidence, 5 days | 3.64 | 2.19 | 1.57 | 1.40 | 3.5%, 4.2% |
| #186 slow evidence, half-life 10 | 3.01 | 2.20 | 1.64 | 1.63 | 3.3%, 4.5% |
| #187 slow evidence, half-life 20 | 2.47 | 1.83 | 1.55 | 1.48 | 2.7%, 3.9% |
| #182 slow evidence 10, open | 2.36 | 1.83 | 1.55 | 1.25 | 2.6%, 3.9% |
| #188 control without evidence | 0.49 | 1.10 | 0.93 | 0.58 | 1.7%, 5.0% |
| #97 retail alone, 5 days | 3.05 | 1.12 | 0.43 | -0.05 | 1.9%, 0.6% |

So the return of the evidence scores did not shrink; their risk grew. Retail's side as a signal of its own is dead since 2020, as a sign on own moves it is not (own analysis, half-life 10, 2020-23: no evidence 1.07, published only 1.32, retail only 1.34, both 1.68; in 2021-23 0.57, 1.40, 0.83, 1.73).
The kinds of day in 2020-23 (5 days, + goes on; retail against | along): report -0.29 | 1.20, article -1.77 | -0.26, nothing -1.34 | -0.84. Same order within each row.

**Number of looks.** In all cycles together I looked at roughly 1,400 Sharpes of pieces (most of them halves and lags of the same few questions). The 2.0 of #142 and #186 is so far above what luck gives for that many (about 1.0) that the effect is no accident; differences of 0.2 between versions mean nothing.

**The weeks and this morning in one score (open).** Expected from my copy: 2.2, 2.0, 2.7; knowing its mistakes, less.

| Test | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | First price from 09:35 | Liquid third | Turnover |
|---|---|---|---|---|---|---|---|---|
| #257 | sum, half-life 10 | 1.85 | 5.2 | 2.45 / 1.56 | 1.63 | 1.74 | 0.95 | 27% |
| #258 | sum, half-life 20 | 1.67 | 4.9 | 2.17 / 1.40 | 1.53 | 1.59 | 0.80 | 18% |
| #259 | mean of the two ranks, half-life 10 | **2.21** | 6.3 | 2.37 / 2.16 | **2.25** | 1.60 | 1.58 | 61% |

**Meaning.** The morning adds 0.13 to the slow form at no cost in turnover. As half of the book it adds 0.5, does not fade with the years and sits more in liquid stocks, but that gain is gone for who trades at 09:35 (1.60 against 1.68 for #204). Every year is positive in all three. To trade: #257 or #258.

## Cycle 8: two side questions

| Test | Auction | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net unsmoothed; best |
|---|---|---|---|---|---|---|---|---|
| #269 / #270 | close | falls with an article are bought, 21 / 5 days | 0.35 / 0.14 | 1.2 / 0.4 | | 0.80 / 0.83 | | |
| #271 | close | control: rises with an article are sold | -0.03 | -0.1 | | 0.02 | | |
| #272 / #273 | close / open | share of the night in a stock's variance, 63 sessions | 0.85 / 1.01 (09:35: 1.02) | 2.8 / 3.3 | 0.83 / 0.90, 0.93 / 1.10 | 1.11 / 1.28 | 9% | 0.03; 0.52 at 20 / 0.19; 0.63 at 20 |
| #274 | close | the same over 126 sessions | 0.96 | 3.2 | 0.66 / 1.19 | 1.49 | 6% | 0.32; 0.46 at 2 |
| #275 | close | the same over 63, without the days of reports | 0.54 | 1.8 | 0.31 / 0.69 | 1.01 | 10% | |

**Fear by headline: wrong.** The difference between falls and rises was one cell of a table, and my copy weighs busy days too much. Dropped.
**Share of the night:** real but lumpy (2015 and 2022 make much of it, 2012, 2013, 2017 about nothing). Little of it in the least liquid third, 1.0 after styles, no correlation with the evidence scores (-0.04). The story is open: "moved by information" would not lose a third to a half without the days of reports. It may stand for a premium on earnings risk. Worth a look by "release" or "company".

## Where I would go next
1. Evidence on other leftovers: the same two questions (was something published, who was on the other side) for the moves of industries, styles and linked firms.
2. Better evidence: an article is now one mark for all. 10-Q and 10-K days ("company") count as "nothing" here. Kind of 8-K, new against repeated news, size of the retail imbalance in dollars.
3. Fewer, larger bets: trade only where all evidence agrees and the move is large, held until it is undone, to earn more per unit traded.

---

# Round 2: where is the same story large enough to pay for its trades?

## Cycle 9: size and evidence, in basis points per bet

**Written before the first look.**
**Question.** The slow evidence score earns about 7 bp per dollar traded because it holds a small bet in everything. Is there a place where one bet earns several times its cost?
**Finer evidence**, decided beforehand from what others found and from the story, not from a table:
- *figures*: a release today or yesterday, or a 10-Q/10-K first usable today or yesterday ("company": they are news);
- *new*: an 8-K today, or an article with none in the five sessions before;
- *old*: an article, and there was one in the five sessions before too (what is written again is known already);
- *nothing*: none of it.
The side of private investors as before: sign of today's rank of buys less sells until 15:30.
**The bet.** Own move of today (until 15:45, without 15 statistical factors) of at least 2 deviations. *Fade* when nothing was published and retail is against. *Follow* when figures were published and retail is along. Held 10 sessions. No other form is looked at before the lab has judged this one.
**Expected.** (1) In every size class the order figures > new > old > nothing, and along > against. (2) Basis points per bet grow with the size of the move, but less than in proportion, because a large move without visible news often has a reason that I can't see. (3) At least 30 bp for the bet over 10 sessions, against 5 to 10 bp for going in and out at the close.
**Wrong if** large unexplained moves bring no more per bet than small ones, or if the controls (large moves with mixed evidence; small moves with full evidence) bring as much.

**What the event table said** (own analysis, one table: 4 kinds, 2 sides, 5 sizes, 3 horizons, two periods; about 240 cells), bp in the direction of the move after 10 sessions, t by months:

| | 0.5 to 1 dev. | 1 to 2 | 2 to 3 | 3 to 5 | over 5 |
|---|---|---|---|---|---|
| nothing, retail against | -5 (-4.8) | -7 (-3.9) | -19 (-3.1) | -31 (-2.1) | -141 (-1.6) |
| nothing, along | -1 | -5 (-2.7) | -9 (-1.9) | -21 (-1.7) | -90 (-1.2) |
| old article, against | -8 (-2.2) | -2 | -31 (-2.4) | -55 (-2.8) | -14 |
| old article, along | -5 | -11 (-2.1) | 3 | -9 | -109 (-2.6) |
| new, against | -6 (-2.0) | 4 | -4 | -2 | -46 (-1.9) |
| new, along | 7 (2.1) | 8 (2.2) | 17 (2.1) | 21 (1.9) | -19 |
| figures, against | -4 | -9 (-2.2) | 7 | 10 | -1 |
| figures, along | 0 | 2 | 6 | 13 (2.0) | 19 (2.0) |

- (1) holds: along above against in 17 of 20 pairs. Old articles behave like nothing at all: what is written again tells nobody anything.
- (2) holds: bp per bet grow with size, roughly in proportion.
- (3) **does not hold.** The bet: fade 25 bp (2012-19 12, 2020-23 49, and without 2020 about 17), follow 12 (10, 14). I had asked for 30. The fade is broad: both sides, 11 of 12 years, all liquidity thirds, median 22. It is paid, but not several times its cost: every dollar of bet needs a dollar of hedge.

## Cycle 10: hold on until the evidence is gone

**Written before the look.** The costs of the lab at the close are now about 3 bp a dollar for a book of $1 million. My copy of its book (same weights, checked: 1.92 against 1.96, turnover 25.7% against 26%) gives the slow evidence score 5.6 bp gross per dollar traded. So it is paid, but half goes away. Two ways to earn more per dollar, both from the story and not from a table:
- **A cleaner question** for what was published: "was anything new said today?" Yes (+1): figures, an 8-K, the first article in five sessions. No (-1): nothing, or one more article. Two values instead of three.
- **Hold until it is undone.** Each stock is long, short or nothing. In: when its score comes into the outer tenth of the universe. Out: when it crosses the middle, which is when the pressure is used up or the evidence has turned. No trade between.
**Correction:** only the holding rule was written down before it was looked at. The clean question was not: it came from the event table above (old articles behave like nothing), and I had already seen it in 12 rows of an own analysis (half-life 10, 2.30 against 2.08 in my quicker copy; old article counted as 0: 2.37; published only: 1.79 against 1.58; alone: nothing -1.49, old article -0.86, new +0.05, figures +0.45). So its gain of 0.2 is seen, not predicted. What I had written down before, in cycle 9, was the order of the four kinds.
**Expected.** The holding rule: a little less gross (fewer names), turnover about half, so more bp per dollar and the best net. Neighbours (outer twentieth or fifth in; out at the middle or a fifth away from it) must look alike. **Wrong if** net does not rise, or if only one corner works.

**Seen** (own analysis with the lab's book and costs, 13 versions; bp/$ = gross per dollar traded; "net" for $1M at the close):

| | gross | 12-17 / 18-23 | 20-23 | turnover | bp/$ | net of 5 bp | net, modelled | the same 20-23 |
|---|---|---|---|---|---|---|---|---|
| evidence of round 1, half-life 10 | 1.92 | 2.87 / 1.55 | 1.64 | 26% | 5.6 | 0.21 | 0.75 | 0.81 |
| clean question, 10 | 2.15 | 3.27 / 1.67 | 1.74 | 25% | 5.7 | 0.28 | 0.87 | 0.82 |
| clean question, 20 | 1.96 | 2.80 / 1.56 | 1.67 | 17% | 7.2 | 0.61 | **1.11** | 1.05 |
| held, 10: in at 1/10, out at the middle | 1.62 | 2.17 / 1.32 | 1.53 | 10% | 9.9 | 0.80 | 0.99 | 1.06 |
| in at 1/20 - in at 1/5 | 1.47 - 1.73 | | 1.34 - 1.61 | 9 - 12% | 10.4 - 8.5 | 0.77 - 0.71 | 0.90 - 0.96 | |
| held, 20 | 1.31 | 1.52 / 1.21 | 1.28 | 6% | 12.5 | 0.79 | 0.92 | 0.99 |
| in at 1/20 - in at 1/5 | 1.21 - 1.54 | | 1.27 - 1.45 | 5 - 7% | 13.7 - 12.0 | 0.77 - 0.90 | 0.87 - 1.07 | |
| only the outer tenth, no holding, 10 / 20 | 1.85 / 1.62 | | 1.70 / 1.55 | 41 / 28% | 4.1 / 4.9 | -0.42 / -0.04 | -0.46 / -0.02 | |

The holding rule does what it should per dollar (5.7 to 9.9, 7.2 to 12.5), and the neighbours agree. But it is only better at 5 bp a side. At the real costs of the closing auction the plain slow score is as good: what the rule saves in trades it loses by holding fewer stocks. Fewer and larger is not better here; **many small and slow is**.

**Linked firms (my question 1) is dropped before a test:** "peers" has looked (their cycle 6): a linked firm's move leads by the same slope on quiet days as on days with an article. That speaks against my expectation (only information carries over), and the area is theirs.

## Cycle 11: the very large move that nobody explains

**Written before the look.** In the event table moves of over 5 deviations with nothing published came back by 90 to 140 bp in 10 sessions, whoever was on the other side. They also went on during the first day (+11, +13). Both fit one picture: a squeeze or a forced sale runs until it is over, and a reason that is there but not yet written would be written within a day.
**The bet.** Own move of a whole session of at least 4 deviations, nothing new said that day **nor until the decision of the next day**. Then fade it, equal size, held 10 or 21 sessions. Retail's side is not asked.
**Expected.** More than 60 bp a bet in 10 sessions; in both periods; rises and falls. Control: the same move with something new said: not faded with a gain (0 or the other sign). Moves of 3 to 4: between. **Wrong if** 2012-19 alone has less than 20 bp, or if it is one side or one year (2021).

**Seen** (fade, entered a session later, bp after 10 sessions, t by months; 42 cells):

| | a year | 2012-23 | 2012-19 | 2020-23 |
|---|---|---|---|---|
| nothing new, 2 to 3 deviations | 8,519 | 13 (3.0) | 8 (2.7) | 23 (2.2) |
| something new, 2 to 3 | 4,662 | 0 | -3 | 6 |
| nothing new, 3 to 4 | 1,595 | 31 (2.3) | 13 (2.0) | 57 (2.3) |
| something new, 3 to 4 | 1,882 | 3 | -6 | 20 |
| **nothing new, 4 and more (the bet)** | 866 | 87 (1.4) | **-14** (-1.1) | 181 (3.0) |
| something new, 4 and more | 3,054 | 1 | -1 | 7 |

By year the bet has 27, -8, -10, -22, 49, -14, -39, -129, **246, 100**, 31, -22. By my own rule it is **wrong**: it is the years 2020 and 2021, not a law. Not sent to the lab. What stands is the control: in every size "nothing new" comes back and "something new" does not.

## Cycle 12: when is pressure paid well?

**Written before the look.** No kind of stock-day pays several times its cost at all times. So perhaps times do. Two ideas with a reason:
- **The state of the market.** Who supplies liquidity asks for more when risk is high and capital short. VIX of the evening before, in thirds of its own last two years (so the limits are known in advance): expect bp per dollar traded of the slow score in the high third at least twice that of the low.
- **The calendar of forced trades.** At the end of a quarter and of a month funds rebalance, on the third Friday of March, June, September and December index funds and options do. Own moves *made* on such days should be pressure more often. Expect unexplained moves of the last three sessions of a month, and of these Fridays, to come back by at least half more than those of other days; moves with something new: no difference.
**Wrong if** the differences are below that or only in one half.

**Seen** (26 numbers and their halves):

| VIX against its own two years | days | Sharpe of the slow score (half-life 20) | bp per dollar traded, gross | net | gross 2012-19 | 2020-23 |
|---|---|---|---|---|---|---|
| low third | 40% | 2.41 | 6.5 | 3.5 | 8.3 | 1.4 |
| middle | 30% | 1.84 | 5.7 | 2.6 | 4.6 | 7.3 |
| high | 30% | 1.95 | 9.7 | 6.3 | 6.3 | 14.6 |

Not as I expected: 1.5 times, not twice, and before 2020 no difference at all. Since 2020 it is paid only when VIX is above its usual (Sharpe 0.5 in the low third, 2.2 in the high). Worth knowing for the size of a book, not a rule I trust.

| own moves (1 to 4 deviations) made on | nothing new: bp that come back in 10 sessions per deviation | 12-17 / 18-23 | something new | 12-17 / 18-23 |
|---|---|---|---|---|
| other days | 5.2 (4.2) | 3.2 / 7.2 | -1.5 | -4.0 / 0.9 |
| last 3 sessions of a month, no quarter's end | 5.7 (1.2) | 6.5 / 4.9 | -3.4 | |
| **last 3 of a quarter** | **13.5** (2.5) | 8.4 / 18.8 | 4.6 (0.6) | |
| **third Friday of the last month of a quarter** | **11.0** (2.5) | 11.8 / 10.3 | 15.6 (1.7) | 12.2 / 19.2 |
| third Friday of other months | 0.6 | -0.5 / 1.9 | 3.7 | |

The calendar holds in both halves: at the turn of the quarter pressure comes back 2 to 2.5 times as much. On the quarter's Friday it does not even matter whether something was said: then everybody must trade. At the end of a plain month nothing: there I was wrong. 48 quarters are few (t 2.5), so the lab gets this with the same dates of the other months as the control.
**Expected in the lab** (fade of own moves with nothing new, made on these days, held 10 sessions, no book in between): about 0.7 at 6% turnover, 10 bp or more per dollar; control about 0.2.

## Cycle 13: do the same two questions sort the moves of industries?

**Written before the look.** An industry's move (its part in the model with beta, volatility, size, before the next day) can be news about the industry or the trade of a fund. The same two questions, asked of the members: is something new said about more of them than usual (share of members with something new today against its mean of 63 sessions), and are private investors along with the move (mean of their side over the members)?
**Expected.** Moves with more news than usual and retail along go on; with neither they come back; the score "move times evidence" (half the sum of the two signs, half-life 10) has a Sharpe of 0.7 or more, and the plain reversal of industries none. A dollar traded in a basket earns little, so it is a mix part at best. **Wrong if** under 0.4 or if the two signs don't order the four cells.

**Seen** (own analysis, 46 industries with 8 members or more, book neutral to the market, 24 rows): the evidence score has 0.26 at every half-life from 3 to 20 (2012-17 -0.3, 2018-23 +0.7), the plain move 0.0 to 0.15. The four cells are in the right order (more news and retail along +0.27, less news and against +0.03 to -0.09), but nothing comes back. **Wrong by my own limit.** Not sent. Only since 2020 private investors along with an industry's move say that it goes on (1.2 to 1.5; before 2018 -0.3); noted, no more. So pressure is a matter of the single stock. That agrees with cycle 1: the common part does not come back.

## Cycle 14: what does the slow score earn after costs, and where do they come from?

**Written before the look.** The slow score is the one that stands. Here only its use: how long a memory, which stocks, which size of book, and what the evidence is worth after costs. No new signal. **Expected.** Net Sharpe about the same for half-lives from 20 to 40 (less edge, fewer trades); the liquid two thirds as good after costs as all, since the rest costs most; the control without evidence about 0 after costs. **Wrong if** the net number hangs on one choice.

**Seen** (own analysis with the lab's book and costs; 14 rows; turnover and bp per dollar gross; net with the costs of the closing auction for $1M):

| | gross | 20-23 | turnover | bp/$ | cost bp/$ | net | net 20-23 |
|---|---|---|---|---|---|---|---|
| half-life 10 | 2.15 | 1.74 | 25% | 5.7 | 3.4 | 0.87 | 0.82 |
| half-life 20 | 1.96 | 1.67 | 17% | 7.2 | 3.2 | 1.11 | 1.05 |
| half-life 40 | 1.67 | 1.63 | 12% | 8.6 | 2.9 | 1.10 | 1.20 |
| half-life 80 | 1.27 | 1.54 | 8% | 9.2 | 2.8 | 0.89 | 1.24 |
| 20, cheaper two thirds | 1.92 | 1.69 | 18% | 5.7 | 2.3 | 1.16 | 1.13 |
| 20, dearest third | 1.32 | 1.19 | 20% | 6.0 | 6.7 | -0.15 | 0.02 |
| 20, size by 1/volatility | 2.23 | 1.75 | 18% | 6.9 | 2.5 | 1.42 | 1.17 |
| control: no evidence, 20 | 0.77 | 0.94 | 22% | 5.1 | 3.2 | 0.29 | 0.62 |

Size of the book, half-life 10 / 20 / 40, net: $100,000 1.35 / 1.41 / 1.29; $1M 0.87 / 1.11 / 1.10; $10M -0.67 / 0.16 / 0.52.

**Meaning.** As expected for the half-life (flat from 20 to 40) and the liquid part. The control is above zero (0.29), against my expectation. The dearest third earns as much gross per dollar and gives all of it to its costs: leave it out, or trade it rarely. Equal risk per stock was not in my expectation; it has a plain reason (moves are counted in units of risk, calm stocks are cheap to trade), and most of its gain is before 2018. About $10M is the end of it.
**These costs are a model.** That an auction slips by half the nearby half spread is an assumption of the lab. At 5 bp a side half-life 20 has 0.61 and 40 has 0.70 left.
**My fault:** 21 alphas wait in the lab, the limit is 12. No more until they are through.

**Is the finer evidence really better?** (own analysis, half-life 20, 11 rows; gross, net $1M) First article in 1, 2, 5, 10, 21 sessions: 2.07, 2.02, 1.96, 1.94, 1.91 (net 1.11 to 1.17). Every article counts as new: 2.05 (1.11). No article does, only figures and 8-K: 1.83 (1.06). Controls: what was said about another stock 1.14 (0.50), what was said ten sessions before 1.22 (0.52), only what was said 1.54 (0.77), only retail 1.23 (-0.03).
**So new against repeated makes no difference in the score**, though old articles by themselves are followed by a comeback (-0.86): they are 4% of the days. I take back "a cleaner question" as an improvement: all these forms are one and the same within luck. What counts is that it is this stock and this day (the controls lose 0.8), and that both kinds of evidence are there.

**The turn of the quarter as a book, while the lab is busy** (own analysis with the lab's book, 4 rows): quarter's turn held 10 sessions 1.46 gross (2.14 / 1.14; 2020-23 0.76), 21 sessions 1.09; control, the same dates of the first month of a quarter 0.86, of the second 0.21. Gross is more than I expected (0.7), but bp per dollar traded 5.4, not 10, and net 0.39 (2020-23 0.01; by year 2021 2.9 bp, 2022 -1.4, 2023 2.5). So the calendar does say when pressure is common, but it does not pay for its trades better than the slow score does.
**Correlation of the slow score (half-life 20) with the best of the others at the close** (daily P&L): #186 0.94, #209 cash -0.03, #216 larger peers 0.01, #240 slow four -0.11, #143 peers' reactions 0.02, #24 styles -0.11, #274 night share -0.04, #151 short selling 0.30.

## Answers of the lab

**Order flow of the day, sent again:** #92, #142, #186, #187 all pass the check on the real data (now #297, #304, #305, #306, same Sharpes). The check on made-up data still can't run for them (it wants to store an array). Best net for $1M with the new costs: 0.54, 0.67, 0.99, 0.93.

**Cycle 9, the bets** (close; bp/$ = yearly return over turnover):

| Test | What | Sharpe | t | 12-17 / 18-23 | 20-23 | turnover | bp/$ | net $1M, best |
|---|---|---|---|---|---|---|---|---|
| #308 | both signs agree, 2 deviations and more, 10 sessions | 1.13 | 3.9 | 1.00 / 1.26 | 1.42 | 30% | 3.7 | 0.58 |
| #309 | only the fades | 0.81 | 2.8 | 0.54 / 1.01 | 1.08 | 30% | 3.2 | 0.41 |
| #310 | only the follows | 0.47 | 1.7 | 0.85 / 0.21 | 0.47 | 36% | 1.9 | -0.11 |
| #311 | as #308, 21 sessions | 1.09 | 3.6 | 1.09 / 1.12 | 1.16 | 17% | 4.9 | 0.50 |
| #312 | control: any move of 2 deviations faded | 0.29 | 0.9 | -0.46 / 0.66 | 0.82 | 31% | 1.2 | 0.24 |
| #313 | control: small moves (0.5 to 1), both signs agree | 1.42 | 4.6 | 2.38 / 0.80 | 0.63 | 33% | 2.2 | 0.06 |

Both controls earn less per dollar, as written down before (1.2 and 2.2 against 3.7). But the slow score in all stocks earns 5.6 to 7.2 per dollar. **Few and large is worse, not better.** One thing for the bets: in 2020-23 they hold (1.42) where the small moves fade (0.63).

**Still waiting when this round was closed:** job 70 (`lab_resid_new10`, `new20`, `new10_hold`, `new20_hold`, `own10_hold`), job 71 (`lab_resid_quarter10`, `quarter21`, `quarter10_other`), job 72 (`lab_resid_new20_risk`, `new40_risk`, `own20_risk`). All numbers on them above are from my own copy of the lab's book and have passed **no look-ahead check**. My copy gave 1.92 where the lab has 1.96 (#186). The text of job 70 says its rules were written down before the look; that is true of the holding rule only (see the correction in cycle 10). The queue stood still because job 67 ran out of memory again and again.

**Number of looks in round 2:** 17 new alphas sent (6 answered), and roughly 600 numbers in own analyses, most of them cells of the event tables with their halves. With round 1 about 2,000.

## Where I would go next (after round 2)
1. What does the closing auction really cost? The whole net result hangs on an assumed 1.5 bp. Compare the auction price with the quotes just before it, for orders of our size, by stock and by day.
2. Put the slow score into a mix with the other slow scores (peers, cash, night share) and count costs on the trades of the mix: opposite trades cancel, and correlations are near zero.
3. Use pressure to time other trades: when another alpha wants to buy a stock that has just been pushed up without news, wait. That earns the edge without a trade of its own.
