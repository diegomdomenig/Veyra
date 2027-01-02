# Companies seen together: notebook of "peers"

## What I believe now

1. **Companies with a tie by business lead each other, and the market takes it up late.** What 20 companies with similar texts did in 5 days, without the own move, says where a stock goes (#21 1.30). Random stocks of the same industry say nothing (#23 -0.34), so it is the tie, not the industry. Peers of another industry lead as well as those of the same (#122).
2. **It runs from companies that trade more to those that trade less** (#212 1.51 against #214 0.86, which is -0.50 after #212), and what is carried is the **own part** of the move, not market, industry or style (#260-263).
3. **It is fast at first and then slow.** Half of what the linked companies did in the morning is in the price by 09:35, three quarters by 10:00 (#288). The next day is the strongest, after that a small tail of weeks. So a score with a long memory keeps most of it with far fewer trades (#263, #216).
4. **Peers' results say something for the next own release, not at once.** Nothing in the 10 sessions after the own release, most near the next one (#232/#233; control with stale reactions #234 half as good). It doesn't look like anything else here.
5. **A company's figures are better judged against the companies nearest in text** than against its industry (#267 0.83 against #266 0.43). Small, weak in liquid stocks, nearly free to hold.
6. **What leads nothing:** owners' ties since about 2018, fresh mentions together in the news, links of links, leaders learned by statistics from day to day, peers' figures, cash surprises, shorting, insiders and offerings.
7. **Costs are the problem.** The fast forms are gross only. What may live is the slow end: #263, #216, #65, #232, #267, and their mix (cycle 9).

Own looks besides the lab: about 20 scripts with about 150 series, most of them splits of the same few ideas. The t-values of my own tables are therefore flattered; the lab's numbers were asked after the looks and are not fresh evidence either.

## Cycle 1: against whom is a stock judged, and does the group say anything by itself?

**Question.** A week's move is part news that also concerns similar companies (stays) and part pressure (comes back). If that is so, reversal against a closer group should be cleaner than against the industry, and random companies of the industry should be the worst reference. Second: with the own move taken out, does the group's move still forecast (late take-up)?

**Expected.** sic2 < sic3 < similar 10-K texts, correlation; random about sic2. Lead: small and positive, zero for random companies. Wrong if the random group does as well.

20 peers, equal weight, links known at the decision, other share classes of the own company left out. Close.

| # | alpha | Sharpe | t | 2012-17 | 2018-23 | turnover a day |
|---|---|---|---|---|---|---|
| 20 | reversal 5 d against 20 random stocks of sic2 (control) | 0.74 | 2.2 | 0.77 | 0.80 | about 60% |
| 17 | against sic3 | 0.92 | 2.7 | 1.28 | 0.87 | about 60% |
| 19 | against 20 most correlated | 1.16 | 3.3 | 1.79 | 1.04 | about 60% |
| 18 | against 20 similar 10-K texts | 1.28 | 3.7 | 2.14 | 1.09 | 59% |
| 23 | lead: move of the random group, own move out (control) | -0.34 | | 0.00 | -0.60 | |
| 22 | lead: move of the 20 most correlated, own move out | 0.97 | 3.2 | 1.15 | 0.88 | 61% |
| 21 | lead: move of the 20 similar 10-K texts, own move out | 1.30 | 4.2 | 1.61 | 1.09 | 57% |

**What it means.** As expected, and the order is clean. What the closer group adds to reversal *is* the lead: #18 = plain reversal (0.8) + lead (1.3), and the two have correlation -0.01. The lead is the new thing: it is positive in 11 of 12 years (2023 is negative), in calm and stormy markets, not explained by styles (1.38 after them), both sides, 17% of its P&L in the most liquid third.

## Cycle 2: how fast is the move of similar companies taken up?

**Question and expectation.** If a lack of attention is the reason, the lead is made up within days and a long-past move says nothing. Wrong if months 2 to 12 work.

**Own look first** (`lag1.py`, 2012-2023, close): next day's return on the peers' moves and the own moves of every lag at once, sic2 and styles out, ranks, equal weight. Bps a day per deviation, t in brackets.

| lag in sessions | 0 (today to 15:45) | 1 | 2 | 3 | 4 | 5-9 | 10-20 | 21-62 | 63-125 | 126-251 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 text peers | 1.7 (6.3) | 1.2 (4.6) | 0.6 (2.5) | 0.1 | 0.2 | 0.7 (2.9) | 0.3 (1.1) | 0.4 (1.4) | 0.6 (2.2) | 0.5 (1.7) |
| 20 correlated | 1.1 (3.3) | 0.2 (0.5) | 0.6 (2.0) | 0.1 | 0.2 | 0.3 | 0.1 | 0.5 (1.5) | 0.5 (1.4) | 0.3 (0.8) |
| own (text run) | -1.6 (-5.2) | -0.9 | -0.7 | -0.7 | -0.2 | -0.6 (-2.1) | -0.5 (-2.0) | -0.2 | 0.2 | 0.1 |

**Tests** (20 text peers, own move over the same days taken out):

| # | alpha | auction | Sharpe | t | 2012-17 | 2018-23 | turnover | else |
|---|---|---|---|---|---|---|---|---|
| 60 | 1 day | close | 1.39 | 4.1 | 1.58 | 1.27 | 131% | best 1.59 at half-life 2 |
| 61 | 1 day and morning | open | 2.22 | 6.5 | | | 123% | 09:35: 1.15; liquid third 0.62 |
| 62 | 5 days and morning | open | 1.67 | 5.4 | | | 57% | 09:35: 1.11 |
| 63 / 64 | days 6 to 21 | close / open | 0.26 / 0.46 | 0.9 / 1.5 | | | 32% | nothing |
| 65 | months 2 to 12 | close | 0.93 | 3.2 | 1.00 | 0.90 | **9%** | net 0.61; no year below 0; IC the same 20 days later; 0.89 after momentum |

**What it means.** Two different things, uncorrelated (0.00). (a) A lead of about three days, strongest the next day. (b) A slow one: momentum of the peers, which I did not expect; between them days 6 to 21 say little. Correlated stocks lead for one day only: where prices already move together, the news is in. That suggests the lead lives where the link is *not* visible in prices or codes.

**Own look 2** (`race.py`): 5-day move of each kind of peers, own moves beside it. t: text peers of the same sic2 2.0 (2020-23: -0.4), text peers of **another** sic2 5.1 (2.7 / 4.1 / 2.4 by four years), tnic3 4.2, 5 nearest texts 4.2, rank 21-60 3.5, news pairs 3.5, correlation 2.5, customers 2.1. Together: other 5.4, same 1.3. All kinds together keep text 3.3, tnic3 2.6, news 2.1, correlation 1.8, customers 1.7.

## Cycle 3: where is it slow? Visible and hidden links, and which companies lead

**Question.** If people compare a stock with its industry, links across industry codes should be taken up later than links inside. **Expected:** other > same. And if only the code is wrong, the *industry* of the peers leads and not their own part.

20 text peers (10-K), the nearest of another or of the own sic2, own move out, close:

| # | alpha | Sharpe | t | years below 0 | turnover | else |
|---|---|---|---|---|---|---|
| 122 | 5 days, **other** industry | **1.33** | 4.3 | none (0.1 to 3.2) | 57% | net best 0.67 at half-life 60; liquid third 0.60 |
| 123 | 5 days, same industry | 0.90 | 3.1 | 22, 23 | 57% | nothing of its own after #21 |
| 124 | 5 days, other: only the peers' industries | 1.06 | 3.5 | | 57% | |
| 125 | 5 days, other: only the peers' own part | 1.16 | 3.8 | 15 | 58% | liquid third 0.62, middle 1.02 |
| 126 | months 2-12, other | 0.66 | 2.3 | 14, 16, 19 | 9% | |
| 127 | months 2-12, same | 0.63 | 2.2 | 14 | 9% | |
| 128 | months 2-12, other, own part | 0.42 | 1.5 | | 10% | |

The fast lead is stronger over hidden links and has not died there; it holds both for the peers' industries and for their own part, so it is not only a wrong code. For the slow one the kind of link does not matter: each half alone is weaker than all 20 together (#65, 0.93), the noise of few peers counts.

**Own look: who leads and who follows** (`mech.py`, 5-day move of text peers of other industries, own moves of 1, 5, 6-21 days beside it; bps a day per deviation, t):

| leaders | | followers | all 20 peers | other industry |
|---|---|---|---|---|
| peers with more dollar volume than the stock | 1.09 (5.5); by 4 years 3.8 / 3.2 / 2.9 | no news in 5 days | 1.57 (4.7) | 1.37 (5.3) |
| peers with less, both in one regression | 0.14 (0.8) | with news | 1.02 (2.6) | 0.53 (1.7) |
| peers with heavy volume in these days | 0.92 (4.6) | low / middle / high dollar volume | 2.0 / 1.4 / 0.6 | 1.4 / 1.3 / 0.5 |
| peers with light volume | 0.43 (2.0) | low / middle / high volatility | 1.1 / 1.4 / 1.6 | 0.8 / 1.0 / 1.3 |

This is what slow attention looks like: followed companies lead, moves with volume count, and quiet stocks without news of their own follow. Raw mean, mean of ranks and moves over volatility give about the same (1.03, 0.90, 1.00).

**Own look: figures instead of prices** (`figs.py`): the peers' figures (change of profit, gross profit, revenue, growth, margins ...) say nothing about a stock beyond its own: |t| below 1. The peers' *value* has the other sign (earnings yield -2.2, book -2.3, mostly 2012-15): cheap among expensive peers is better than cheap among cheap. Own less peers against own alone: earnings yield t 2.6 against 0.9, return on equity 2.5 against 1.2, issuance -2.5 against -1.2, accruals and profit changes no better. So text peers are the better yardstick for prices over figures, not for the figures' news.

## Cycle 4: peers have spoken

**Question.** Companies with a like business have like quarters. Does the reaction to the peers' results forecast a stock until its own results are out? **Expected:** yes, small, slow; and zero for the control with reactions from before the own last release. Seen before (own look `rel.py`): peers' moves on release days of the last 5 sessions t 3.6, on other days 4.7; for stocks that had not reported in 21 sessions 3.7, for those that had 1.1.

| # | alpha | auction | Sharpe | t | turnover | else |
|---|---|---|---|---|---|---|
| 143 | mean reaction of 20 text peers since the own last release, own 5 and 21 days out | close | **1.12** | 3.7 | **17%** | liquid third 0.86, the best of the three; below 0 only in 2023; 1.21 after styles |
| 166 | the same | open | 1.05 | 3.5 | 18% | 09:35: 1.03 |
| 168 / 169 | peers of another / of the same industry | close | 0.67 / 0.65 | 2.3 / 2.4 | 17% | half the peers, half the strength |
| 167 | control, older reactions | close | failed three times for want of memory | | | repeated as #(spoken_due__stale) |

**Own look by the own clock** (`spk.py`; bps a day per deviation): 1-10 sessions after the own release -0.05 (-0.2); 11-40: 0.26 (1.4); 41-55: 0.91 (2.6); 56 and later: 1.10 (1.6); on the own release day itself **10.2 bps (3.3)**; all without that day 0.38 (3.4). Control with older reactions over all days 0.24 (1.8). The peers' *reported profits* instead of their reactions: 0.21 (1.1). Reactions over volatility 0.50 (4.4) against 0.49 (4.0) raw.

**What it means.** The story fits in the details: nothing right after the own release, more and more towards the next one, a third of the slope on the day itself. The price reaction of the peers is the information, their profit change is not. Next: weigh by the own clock.

## Cycle 5: which ties carry news, and which part of the move?

**Own looks** (`race3.py`, `race4.py`, `race5.py`, `lag2.py`; next day, own moves beside it):

| 5-day move of | raw | own part (Barra residual) | common part |
|---|---|---|---|
| text peers (10-K) | 3.8 | **5.4** (4.0 / 3.7 / 2.2 by four years) | 1.8 |
| product-text peers | 3.8 | 5.0 (3.1 / 4.5 / 1.6) | 1.3 |
| stocks with the same owners (13F) | 5.1 | 4.2 (4.0 / 3.2 / 0.9) | 3.0 |
| named together in the last months | 3.5 | 2.5 | 2.9 |
| all own parts in one regression | | text 4.6, owners 4.1, products 2.7, news 1.6 | |
| named together in an article of the last day / five days (fresh links) | 0.8 / 0.4 | | |
| 20 stocks with the most correlated residuals | 2.6 | | |

Expected was the industries' share of the move to lead; it is the company's own part. And the ties add up. A fresh article that names both companies leads to nothing afterwards: that link everybody sees. The lead of the owners' ties is spread evenly over days 0 to 4 (0.3 to 0.5 bps each), that of the texts is fastest at once (1.7, 1.2, 0.6).

**Tests: who leads** (up to 20 text peers, own move out):

| # | alpha | auction | Sharpe | t | worst year | turnover | low / mid / high liquidity | else |
|---|---|---|---|---|---|---|---|---|
| 212 | 5 days, peers with **more** dollar volume | close | **1.51** | 4.7 | 0.4 (2015) | 58% | 1.06 / 0.88 / 0.92 | 1.54 after styles |
| 213 | the same | open | **1.92** | 6.0 | 1.0 (2023) | 59% | 1.39 / 1.17 / 0.95 | 09:35: 1.32 |
| 214 | control: peers with **less** dollar volume | close | 0.86 | 2.9 | -0.8 | 58% | 0.52 / 0.65 / 0.31 | -0.50 after #212 and others |
| 215 | #212 only for stocks without news of their own | close | 1.38 | 4.3 | 0.4 | 63% | | holding fewer stocks costs more than the better ones bring |
| 216 | larger peers, half-life of 21 sessions | close | **1.44** | 4.3 | 0.3 (2017) | **23%** | 0.96 / 0.86 / 0.91 | net 0.49 at half-life 40; 1.17 after the nearest others |
| 217 / 218 | 5 days, three kinds of links | close / open | 1.51 / 2.07 | 4.7 / 6.5 | 0.3 / 1.1 | 59% | | 09:35: 1.35 |

Every year of these is positive. With larger leaders the lead is as strong in the liquid third as elsewhere: with all peers it was half.

**Own look: other things peers do** (`figs2.py`; own signal beside it). Short volume of the peers -0.8 / owners' peers 2.0, insiders buying -1.7 / -1.0, insiders selling 1.4 / 1.5, offerings -1.0 / 0.1, takeovers 1.3 / -0.7, 13D -0.4 / -1.7, volume, volatility, number of articles: |t| below 1.5. **Nothing but the peers' prices says something about a stock.** (By the way: the *own* signals are strong: offerings in 63 sessions -4.3, short share -3.6, 13D filed -3.1, takeover papers -2.0. That is for "company" and "factor".)

## Cycle 6: what exactly is taken up late?

**Questions.** News days or quiet days of the peers? Large moves or small ones? Do the peers of the peers matter? **Expected:** news and large moves lead, quiet moves are pressure and don't; second-order links lead later.

**Own looks** (`race6.py`, `r7b.py`, `r7c.py`; own part of the peers' move, own moves beside it, bps a day per deviation and t):

| | t | | t |
|---|---|---|---|
| larger text peers, 5 days | 6.0 (3.7 / 4.6 / 2.6) | their days with an article | 5.5 |
| all text peers | 5.4 | their days without one | 4.2 |
| smaller text peers | 2.9 | their large moves (over 2 deviations) | 5.8 |
| peers of the peers, any lag | below 2 | their other moves | 4.2 |

By lag (text peers, own part): today 1.10 (6.5), 1: 0.37 (2.2), 2: 0.33 (2.0), 3-4: -0.10, 5-9: 0.38 (2.3), 10-20: 0.29 (1.7), 21-62: 0.27 (1.6), 63-251: 0.43 (2.3).

Mix of three kinds (texts, products, owners) 0.82 bps (6.3; 4.9 / 4.8 / 2.0): liquid third 3.1, middle 5.6, low 5.4; calm 4.2, stormy 3.7; rising markets 4.9, falling 3.9; much dispersion between stocks 4.3, little 3.3; 0-10 sessions after the own release 1.6, later 4.3; without the own release day 5.9.

**What it means.** I was wrong about quiet days: a move of a peer leads whether an article came or not, large or small, with nearly the same slope. So it is not "news in the paper", it is the peers' price itself that is not read. Only direct links count. The effect holds in every kind of market.

## Cycle 7: the own clock, the slow part, and the peers' cash flow

**Question.** #143 is nothing right after the own release and strong before the next. Weighted by this clock (0 to 10 sessions: nothing, full from 45 on), is it better, and is the control with older reactions nothing? **Expected:** 1.4, control 0.3.

| # | alpha | auction | Sharpe | t | worst year | 2020-23 by year | turnover | liquid third | else |
|---|---|---|---|---|---|---|---|---|---|
| 232 | peers' reactions, by the own clock | close | 1.09 | 3.5 | 0.0 | 2.0 2.6 0.1 0.5 | 18% | 0.81 | 1.15 after styles; no better than #143 (1.12) |
| 233 | the same | open | **1.33** | 4.3 | -0.4 | 1.9 3.4 0.6 0.4 | 18% | 0.85 | 09:35: 1.26 |
| 234 | control: older reactions, same clock | close | 0.54 | 1.8 | -1.1 | | 11% | 0.57 | all of it in 2017-2019 |
| 235 | months 2-12 of peers, four kinds of links | close | 0.94 | 3.1 | -0.2 | 1.7 -0.2 1.4 0.4 | 10% | 0.43 | no better than text peers alone (#65, 0.93) |
| 241 | months 2-12 of stocks with the same owners | close | 0.83 | 2.7 | -1.6 | 2.9 -0.4 1.8 -0.8 | 10% | 0.38 | |

The clock helps at the open, not at the close: I expected more. In ranks the weight is mostly lost (a stock with weight 0 still gets a middle rank), so the form with sizes is the next test. For slow momentum more kinds of links add nothing: the kinds differ in who leads by the day, not in who leads by the year.

**Coordinator's question: does the peers' cash surprise say something?** (own look, `cash.py`; filing-based surprise of operating cash flow, first decision after the filing, 20 text peers.) Peers' surprise filed in the last 3 sessions 0.38 bps (1.5); all since the own last release 0.16 (0.9); the peers' price reaction to these filings 0.31 (2.6), nothing beside their reaction to the *release* (0.8); that one keeps 0.48 (3.8; 2.3 / 2.1 / 2.3 by four years). So no: the surprise in cash concerns the company itself. What carries over is how the market took the results.

**Groups I form myself** (own look, `grp.py`): 20 companies nearest in nine figures (value, margins, growth, debt, size): their 5-day move raw 2.7, own part 1.8; with the same industry only 1.5 and 1.3. Weak. The 20 stocks whose own moves led a stock's most in the past two years (pure statistics, all stocks): today's move -0.1, 5 days 2.9. Among the text peers, those that led in the past two years 0.84 bps (5.7; 4.7 / 3.8 / 2.0), those that did not 0.42 (3.0). So a tie with a reason is needed; past leading sorts the ties a little, it does not make them.

## Cycle 8: a form that is slow by its nature

**Question.** The lead has a tail of months. Is there one score with a long memory that keeps most of it? Own look (`hl.py`): own part of the moves of **larger** linked companies, recent days counting more; own residual of the same memory and own 1, 5, 21 days beside it; bps, t (by four years), day-to-day rank correlation of the score:

| half-life | 1 | 3 | 10 | 21 | 42 | 126 |
|---|---|---|---|---|---|---|
| text peers | 1.25 (7.2) | 1.24 (7.1) | 1.05 (5.9) | 1.00 (5.4; 3.3 / 2.1 / 3.9) | 1.00 (5.2; 3.2 / 2.0 / 3.6) | 0.90 (4.0) |
| mean of texts, products, owners | 0.86 (7.0) | 0.88 (7.2) | 0.76 (6.1) | 0.74 (5.8; 4.6 / 1.9 / 3.7) | 0.76 (5.5; 4.1 / 2.1 / 3.5) | 0.66 (3.8) |
| day-to-day correlation | 0.68 | 0.83 | 0.93 | 0.96 | 0.98 | 0.99 |

Flat from 10 to 42: four fifths of the slope of the fast form, for a small part of its trades. And it is as good in 2020-2023 as before. **Expected in the lab:** half-life 21 about 1.5 at 15% turnover, 42 about 1.4, smaller companies (control) under 0.7. Wrong if the control comes near or if it is plain momentum.

**Controls before the lab** (`adj.py`, half-life 21, larger text peers; own residual, own 1, 5, 21 days and months 2-12 beside it): base 1.00 bps (5.5; 3.2 / 2.1 / 4.1). **20 random larger stocks of the same industry: -0.01 (-0.1).** Beside the peers' months 2-12: 0.96 (5.4). Beside the mean of the three-digit industry: 1.00 (6.0). Peers of another industry 0.79 (4.2), of the same 0.64 (3.3). Only the 5 nearest 0.63 (4.1). Low / middle / high liquidity 1.50 (5.4) / 1.15 (4.1) / 0.45 (2.3).

**Result of the tests of cycle 5** (own part of the moves of linked companies; mix = mean rank over texts, products, owners, news):

| # | alpha | auction | Sharpe | t | 2012-17 / 2018-23 | 2020-23 | worst year | turnover | low / mid / high liquidity | at 09:35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 260 | mix, 5 days | close | 1.71 | 5.3 | 2.43 / 1.18 | 0.98 | -0.6 (2023) | 60% | 1.44 / 1.26 / 0.64 | |
| 261 | mix, 5 days | open | **2.50** | 7.7 | 2.85 / 2.24 | 2.05 | 1.0 | 66% | 2.17 / 1.92 / 0.77 | 1.80 |
| 262 | mix, half-life 10 | close | 1.70 | 5.1 | 2.05 / 1.45 | 1.57 | -0.1 | 32% | 1.46 / 1.21 / 0.85 | |
| 263 | mix, half-life 10 | open | **2.22** | 6.6 | 2.38 / 2.10 | 2.23 | 0.9 | 35% | 2.00 / 1.58 / 0.97 | 1.74 |
| 264 | texts only, 5 days | close | 1.48 | 4.5 | 2.08 / 1.04 | 0.92 | -0.3 | 57% | 1.28 / 1.09 / 0.64 | |
| 265 | owners only, 5 days | close | 1.16 | 3.9 | 2.26 / 0.32 | 0.23 | -0.6 | 58% | 0.72 / 0.57 / 0.52 | |

The own part in place of the whole move raises the texts from 1.30 to 1.48, and the mix stands above each kind, as expected. The longer memory loses nothing at half the turnover and holds better since 2018. Owners' ties stopped leading about 2018. The open is better than the close here too, and most of it is still there at 09:35.
Correlation of my lead with the other areas' best (#186 slow evidence, #209 cash, #151 short share, #69 morning factors): 0.01 to 0.12.

**Result: figures of the company against its group** (cheapness and quality in the figures, minus the mean of the group; closing auction, 4-5% turnover):

| # | group | Sharpe | t | 2012-17 / 2018-23 | 2020-23 | net at no smoothing | after styles |
|---|---|---|---|---|---|---|---|
| 266 | industry (sic2) | 0.43 | 1.4 | 0.58 / 0.37 | 0.64 | 0.20 | 0.21 |
| 267 | 20 companies with the nearest text | **0.83** | 2.6 | 1.20 / 0.67 | 0.89 | 0.46 | 0.89 |
| 268 | 20 most correlated | 0.73 | 2.2 | 1.25 / 0.41 | 0.63 | 0.24 | 0.71 |

The order is the one I wrote down before: the nearer the group by business, the better the figures say what is cheap. It is not strong (three losing years of twelve, 2017, 2019 and 2020, and 57% of the P&L in the least liquid third), but it costs next to nothing to hold.

**Result of the tests of cycle 8** (own moves of larger linked companies with a long memory):

| # | alpha | auction | Sharpe | t | 2012-17 / 2018-23 | 2020-23 | turnover | low / mid / high liquidity | best net (half-life) |
|---|---|---|---|---|---|---|---|---|---|
| 296 | texts, half-life 21 | close | **1.62** | 4.7 | 1.33 / 1.87 | 2.01 | 22% | 1.02 / 0.63 / 1.12 | 0.67 (60) |
| 298 | the same | open | **2.04** | 5.7 | 1.74 / 2.30 | 2.43 | 24% | 1.39 / 0.91 / 1.16 | 0.73 (60) |
| 299 | texts, half-life 42 | close | 1.56 | 4.7 | 1.27 / 1.81 | 1.98 | 17% | 1.12 / 0.65 / 1.00 | 0.73 (40) |
| 300 | control: smaller companies | close | 0.40 | 1.3 | 0.36 / 0.43 | 0.78 | 23% | 0.08 / 0.29 / 0.27 | none |
| 301 | texts, products, owners | close | **1.85** | 5.3 | 1.80 / 1.91 | 2.14 | 23% | 1.32 / 0.65 / 1.01 | 0.75 (40) |

- As expected beforehand (1.5, 1.4, control under 0.7). The turnover is higher than I expected (22% in place of 15%): the own moves of 1, 5 and 21 days that are taken out change faster than the peers' part.
- The difference to the fast forms: it earns in the **liquid** third too (1.0 to 1.2), it is better since 2018 than before, and at the open nothing hurries: 2.04 in the auction, 1.69 from 09:35, 1.56 at the average price of 09:35-10:00.
- Weak points: 2023 is near zero (-0.2 to 0.5), 2020 is the best year (3.5 to 4.4) and lifts the 2020-23 figure. Net of costs about 0.7, not more.

## Cycle 9: one slow score from the four things that are left

**Question.** The slow spill-over, peers' reactions by the own clock, peers' months 2-12 and figures against text peers are each slow by their nature and do not look like each other. Is the plain mean of their ranks worth its costs at the open and at the close? Weights equal, fixed before mixing. **Expected:** gross about 2, turnover about 12%, net near 1 at the close. Wrong if the mix is no better than its best part.

**My mistake:** the first file (job 67, `lab_peers_four`) puts a stock with a missing part at the top of that part instead of the middle. Seen before it ran, but a waiting job cannot be withdrawn. Only `lab_peers_four_fixed` (job 69) counts; both use up a try.

**Result of the two tests that were still waiting** (peers' reactions by size; what linked companies did before 09:25):

| # | alpha | auction | Sharpe | t | 2012-17 / 2018-23 | 2020-23 | turnover | first price 09:35 | average 09:35-10:00 |
|---|---|---|---|---|---|---|---|---|---|
| 286 | reactions, sized | close | 1.18 | 4.0 | 1.36 / 1.04 | 1.12 | 19% | | |
| 287 | reactions, sized | open | 1.30 | 4.3 | 1.64 / 1.05 | 1.27 | 20% | 1.23 | 1.23 |
| 288 | own part of the morning, linked companies with a trade | open | **4.14** | 13.6 | 4.09 / 4.26 | 4.31 | 132% | 2.09 | 1.00 |
| 289 | control: own part of the whole day before | open | 1.38 | 4.3 | 1.85 / 1.03 | 1.27 | 132% | 0.93 | 1.06 |

- The reactions by size add nothing to the same by rank (1.09 and 1.33): same alpha. Spread evenly over liquidity, and it loses nothing until 10:00: patient trading is possible.
- The morning is the quickest spill-over of all: 5.6% a year on a book, every year at least 3, also in the liquid third (2.15). But half of it is gone by 09:35 and three quarters by 10:00, and the whole position turns every day. By itself not tradable with these costs (best net below zero). It says where to look: whoever trades in the opening auction anyway should know what linked companies did before 09:25.
