# Companies seen together: notebook of "peers"

## What I believe now

(after round 2, cycle 16)

1. **Companies of a like business take each other's moves up late**, and what they take up is the peer's *own* part, not market, industry or style. Random stocks of the same size say nothing (0.1 to 0.6 gross, net far below zero).
2. **The tie that carries is: similar 10-K text, weighted by nearness and by how much larger the peer is.** In that form, half-life 42, the lead earns 1.89 gross and 1.16 net for $1M at the close (#395; the first form, #299, had 1.56 and 0.79), and as much in the two liquid thirds (0.99 net of 1.05 in my own run). Market value for dollar volume, past leadership, other ties at once, mutual ties, age of the text, brokers in common, customers, names in the news, owners: none adds.
3. **It is there in every kind of follower and year that I can cut**; 2023 was an ordinary weak year, not a break.
4. **It is fast at its front.** One day late costs a quarter of the net; of the morning's moves half is gone by 09:35 (#288). The score is slow, its newest day is not.
5. **A move that near peers don't share comes back, one they share stays** (t -4.2 against -1.2 at a half-life of 5; the same in liquid stocks). A book that holds the lead and #306 has all of it: 2.62 gross, 1.63 net, 1.52 in liquid stocks, no losing year.
6. **Everything else a group says slowly is in the peers' prices already**: signed and retail flow, price targets, ratings, new companies, seasons, customers, figures, cash, short sales, insiders. Peers' reactions to results are real but don't pay their trades at the close.
7. **Whom a stock is judged against hardly matters for other scores.** I take back the general form of what I said in round 1: #267 beats #266, but six other slow scores gain nothing or lose when judged against near texts.
8. **Costs**: with costs twice as high the lead alone keeps 0.38. It belongs in a mix: #396 (four of mine) 2.34 gross, 1.61 net; in the book of ten it adds 0.15 in place of #299.

Own looks: round 1 about 20 scripts with 150 series; round 2 about 20 scripts with 230 series (traits 50, forms of the lead 75, other ideas 105). Most are splits and variants of a few ideas, all on 2012-2023. Nothing here is fresh evidence.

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

**Result of the tests of cycle 9:**

| # | alpha | auction | Sharpe | t | 2012-17 / 2018-23 | 2020-23 | worst year | turnover | low / mid / high liquidity | net of 5 bps, best (half-life) | net, book of $1M with modelled slippage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 314 | mix of four, corrected | close | **2.18** | 6.6 | 2.21 / 2.20 | 2.37 | 0.9 (2023) | 16% | 1.90 / 0.94 / 1.29 | 0.77; 1.09 (2) | **1.36** |
| 316 | the same | open | **2.51** | 7.4 | 2.62 / 2.46 | 2.64 | 1.3 (2019) | 17% | 2.17 / 1.26 / 1.30 | 1.00; 1.24 (2) | 0.11 |
| 307 / 315 | faulty first file, doesn't count | close / open | 2.05 / 2.38 | | | | | 15% | | | |

- As expected (gross about 2, net near 1), and better than its best part (1.62 at the close). No losing year. Both sides earn. Nothing of it is a known style (2.14 after styles).
- At the open 2.28 is left from 09:35 and 2.21 at the average price of 09:35-10:00. But the modelled spread at the open takes nearly all of it (0.11), at the close not (1.36). **So this one belongs to the closing auction.**
- What flatters it: the four parts were chosen after I had seen each of them on the same twelve years, and the half-life of 21 after my own table. The weights were not chosen. I would expect clearly less than 2.18 on new years. About half of the P&L at the close comes from the least liquid third.

**Look-ahead check.** All single parts passed on the real data at the close (#296, #232, #65, #267), at the open #298 and #233. The check of the mix itself (#314, #316) was broken off for lack of memory and waits again (job 69); look at it before the mix is used. The check on made-up data is not possible for alphas with links.

## Best next questions

1. The mix of four at the close with real costs: fewer trades (only trade large differences, leave out the least liquid third), and next to the other areas' slow scores.
2. What peers say on the night of the own release: reactions of the peers together with the event signals of "release" and "company".
3. Better ties in place of the plain 20 nearest texts: newer texts, customers and suppliers, and peers that led this stock in past years.

---

# Round 2: slow forms at the close, judged by the modelled net for $1M and by 2018-2023

My own studies now run through the lab's own engine and cost model (`q0.py`: #299 gives gross 1.56 and net 0.68 without smoothing, as in the lab). So gross and net below are comparable with the lab's; they are not lab tests, and I count the looks at the end.

## Cycle 10: what makes a tie carry?

**Written before the look.** x = own part of a company's moves (Barra-like residual), half-life 21 or 42. Each follower has up to 60 companies with the nearest texts. For each kind of tie the sum of x over the peers of that kind, divided by the number of all peers: so the slope is the worth of **one** peer of that kind, and the kinds can be compared. Own moves, industry and styles taken out. Followers: all; the two liquid thirds; 2012-17 and 2018-23.

| Trait | What I expect | Would change my mind |
|---|---|---|
| A. strength (rank 1-5, 6-20, 21-60) | falls with rank, still above zero at 21-60 | flat: then the group counts, not the tie |
| B. size of the peer over the follower (dollar volume: under 1/3, 1/3-1, 1-3, over 3) | rises | |
| C. other ties at once (also among the 60 by products, by news, by owners) | each adds | flat |
| D. age of the texts | newer is a little better | |
| E. mutual (each among the other's 60) or one way | mutual is better: a peer of everybody says little | |
| F. did this peer lead this stock in the past two years | yes is better (0.84 against 0.42 for fast moves) | |
| G. brokers in common (names in the headlines on ratings, a year) | more in common = the same analyst looks at both = taken up **faster**, so less is left for a slow form; or the analyst carries it over slowly, and more is left. I lean to more | |
| H. customer to supplier, supplier to customer | the first carries, few pairs, noisy | |
| I. attention to the follower (articles in 63 sessions, given its size) | little attention = slower = more | |

**2023.** With a true Sharpe of 1.6 a single year has an error of about 1. The worst of twelve such years is expected near 0.0. So -0.2 needs no reason. I look at it all the same: by liquidity, by industry, and whether the links themselves got thin. I will believe in a reason only if it also explains other weak years (2016, 2017).

**Result** (`pairs.py`, `traits.py`; 4.9 million ties in 53 quarters; worth of one peer, bps a day for a full share of the peers; t; half-life 21):

| Trait | share of ties | all, 12-23 | 12-17 | 18-23 | two liquid thirds, 12-23 | 18-23 |
|---|---|---|---|---|---|---|
| all 60 | | 6.0 (3.9) | 2.5 | 3.1 | 5.3 (3.4) | 2.5 |
| rank 1-5 / 6-20 / 21-60 | 10 / 30 / 60% | 15.0 (4.3) / 6.5 (3.1) / 4.1 (2.5) | 4.1 / 2.1 / 1.2 | 2.3 / 2.3 / 2.3 | 10.7 / 5.2 / 4.4 | 0.8 / 2.0 / 2.1 |
| peer's size under 1/3 / 1/3-1 / 1-3 / over 3 | 28 / 21 / 22 / 29% | 1.8 (1.1) / 2.7 (1.2) / 6.1 (2.5) / **15.1 (6.5)** | 1.2 / 0.9 / 1.2 / 4.0 | 0.4 / 0.7 / 2.3 / 5.2 | 1.8 / 3.4 / 7.8 / **19.3 (5.1)** | 0.3 / 1.1 / 2.4 / 3.8 |
| led before / middle / the reverse | thirds | 8.5 (4.2) / 5.5 (3.0) / 4.0 (2.1) | 2.4 / 2.2 / 1.3 | 3.5 / 2.0 / 1.7 | 7.0 / 6.3 / 2.6 | 2.3 / 2.3 / 1.0 |
| other ties at once: none / one / two | 59 / 34 / 6% | 5.7 / 6.3 / 10.3 | | | 5.7 / 4.1 / 11.9 | |
| mutual / one way | 59 / 41% | 6.7 / 5.4 | | | 5.3 / 5.7 | |
| both texts under 6 months old / older | 31 / 69% | 5.0 / 6.6 | | | 3.7 / 6.4 | |
| brokers in common: many / some / none / too few known | | 5.4 / 6.2 / 4.5 / 8.2 | | | 4.8 / 6.3 / 3.1 / 14.0 | |
| same two-digit industry / another | 44 / 56% | 4.4 (1.8) / 7.3 (4.9) | | | 2.0 / 7.8 | |

- **Size of the peer is what counts**, in both halves, and for liquid followers just as much per peer. They only have fewer peers above them. Smaller peers add noise.
- The nearest count more, as expected, but the far ones are not worthless. Having led before sorts the ties a little. Mutual, age, brokers and other ties: nothing worth a parameter. (Brokers: my guess was wrong.)
- The links did not get thin in 2023 (50 per stock in every year, same nearness).

**Next look, written before.** Weight of a peer = by how much it is larger (log of the ratio, cut at ten times, nothing below the own size), times nearness, over all 60 instead of "the 20 nearest larger ones, all alike". And a question of form: mean over the peers (a stock with one large peer gets as extreme a score as one with 20), sum, or sum over the root. I expect the root to be best, since it makes the noise alike. Expected: net of 2018-23 up by a quarter for all stocks, more for liquid ones.

**Result** (`form.py`, `slowc.py`; 18 forms of weights, 19 of memory and controls; gross > net for $1M, no smoothing, half-life 42):

| Weight of a peer, form | whole book | 12-17 | 18-23 | liquid two thirds only | 18-23 |
|---|---|---|---|---|---|
| 20 nearest larger, mean (#299) | 1.52 > 0.57 | > 0.07 | > 0.97 | 1.26 > 0.50 | > 0.87 |
| all 60 by nearness, no size, mean | 1.25 > 0.42 | > 0.06 | > 0.73 | 0.95 > 0.30 | > 0.43 |
| log size, mean | 1.62 > 0.72 | > 0.01 | > 1.29 | 1.28 > 0.55 | > 0.94 |
| **log size x nearness, root** | **1.82 > 0.90** | > 0.34 | > 1.35 | **1.56 > 0.80** | > 1.15 |
| the same, only the own slow part taken out (not the own week and month) | **1.85 > 1.05** | > 0.53 | > 1.47 | **1.65 > 0.99** | > 1.31 |

- As expected, and by more: the net rises by half, in both halves, for the liquid stocks too. Each of the three steps (size, nearness, root) was named before the look, and each helps a little in nearly every pair of rows. The root helps the liquid stocks most, as it must: they have few peers above them.
- Taking out the own week and month only cost trades (1.0 to 1.5 points a day). If *nothing* of the own move is taken out the net halves: a company that has already gone along has nothing left to do.
- Half-life 21 to 84 gives the same net (0.82 to 1.05). I stay with 42, which I had fixed before. Smoothing the score (5 sessions) gives the same net at a third of the trades (1.37 > 1.02, 5%): a third of the gross is in the newest day.
- Weak until 2017 after costs in every form (0 to 0.7).
- **Liquid stocks alone carry the idea now**: a book of the 1,330 most liquid earns 0.99 net against 1.05.

## Cycle 11: which moves of the large peer, and what do liquid followers need?

**Written before the look.** Base: log size x nearness, root, half-life 42, own slow part out.
1. *Size by market value instead of dollar volume.* If attention is the reason, dollar volume is better. Expected: volume a little better.
2. *Peers that led this stock before count more* (weight x (1 + past lead), from 0 to 2.5). Expected: a little better.
3. *The move in units of the peer's own volatility.* Expected: a little better, a calm company's 3% says more.
4. *The move counts by the volume of its day* (volume over its usual, 0.5 to 3). Expected: better, heavy days are news.
5. *Night or day part of the peer's move.* Expected: both lead, the night more.
6. *More kinds of ties for liquid followers*, all weighted in the same way: products, named together, owners. Large companies are seldom near in text but often named together. Expected: named together helps liquid stocks, owners nothing since 2018.

**Result** (`moves.py`, `kinds.py`; 17 forms; whole book / two liquid thirds, net, then 18-23):

| Change to the base (net 1.05 / 0.99; 18-23 1.47 / 1.31) | net | 18-23 | my guess |
|---|---|---|---|
| 1. size by market value | 0.84 / 0.81 | 0.94 / 0.79 | right, but before 2018 the other way round: no clear winner |
| 2. times past lead / only those that led / only those that did not | 0.95 / 0.77 / 0.32 | 1.28 / 1.05 / 0.75 | wrong: past lead sorts a little, but leaving peers out costs more |
| 3. in own volatility / its root | 1.04 / 1.12 | 1.38 / 1.51 | nothing |
| 4. heavy days / quiet days / only large moves / only other moves | 0.69 / 0.68 / 0.65 / 0.35 | | wrong: every part is worse than the whole. For liquid stocks the large moves carry most (0.75 against 0.18) |
| 6. products instead of texts | 0.71 / 0.80 | 0.86 / 0.78 | |
| 6. named together / owners | -0.71 / 0.07 | -0.26 / 0.01 | wrong on the first: nothing, for liquid stocks neither |
| 6. texts + products | 1.08 / 1.05 | 1.37 / 1.22 | a little; but the product links end in 2023, so it can't be used from now on |

**So the tie is: similar text, weighted by nearness and by how much larger the peer is. Nothing else I tried improves it.** That so many changes do no better is a good sign for the base and a warning not to go on turning the knobs.

**Next, written before.** (a) Weak years (2012, 2016, 2017, 2023) against strong ones: by third of liquidity, by sector. I expect noise. (b) Which *followers* take it up late? Traits, each split at the middle within the two liquid thirds: how near the peers are (near = more), articles for its size (few = more), own volatility (high = more bps, not more Sharpe), sessions since the own release (long ago = more), share of retail trades (high = more), the part of its moves that peers explain (high = more). If one of them is strong in both halves, the score is sized by it.

**Result** (`who.py`, `who2.py`; 22 looks):

- **2023 is no riddle.** With the new weights and every stock counted alike the slope has a Sharpe of 0.9 in 2023 (0.8 in the middle third, 0.7 in the low one), between 0.5 (2016) and 3.7 (2020). The links are as many and as near as before. Weak years are weak in different sectors and thirds each time. I see noise round a mean, and no reason.
- Followers, within the two liquid thirds (t of 12-17 / 18-23): near peers 3.5 / 4.3, far ones 1.5 / 3.4; volatile 3.2 / 3.8, calm 1.6 / 3.5; released long ago 1.9 / 3.0, lately 3.0 / 4.1; many articles 2.4 / 4.4, few 3.1 / 2.6; retail share high 2.5 / 3.8, low 3.6 / 2.7; moves with its peers 3.2 / 2.6, little 0.7 / 4.1. **It is there in every half I can cut.** My guesses on attention and the clock were wrong. Only nearness is stronger in both halves; sizing by it gives 1.08 / 1.06 against 1.05 / 0.99: not worth a parameter.

**What liquid stocks need, then:** not another idea but less noise: peers weighted by how much larger they are, and the root. Net 0.50 to 0.99.

## Cycle 12: do the other three scores of the mix gain from the same ties?

**Written before the look.** Log size x nearness, root, in place of 20 alike: for the peers' months 2-12 (#65) and for the reactions to their results (#232) I expect a gain, since both are leads. For the figures against text peers (#267) I expect none from size: that is a comparison, not a lead; there weight by nearness alone. Then the mix of four again.

**Result** (`three.py`, `spw1.py`, `spw2.py`, `mix.py`; 22 looks; net for $1M, whole book / liquid two thirds; 18-23):

| Score | as it was | with the new ties | my guess |
|---|---|---|---|
| peers' months 2-12 | 0.51 / 0.26; 0.54 / 0.32 | 0.51 / 0.33; 0.25 / 0.10 | wrong: no gain. Months-old moves do not need a large peer |
| peers' reactions | -0.66 / -0.33 | -0.61 / -0.52; nearness alone -0.45 / -0.32; without the clock -0.22 / -0.10 | wrong. **By itself this score does not pay its trades at the close at all**, in any form, and the clock does not help at the close |
| figures | 0.55 / 0.25 | 0.52 / 0.22 by nearness, 0.43 / 0.12 by size | right |

| Mix, ranks, equal weights | gross > net | 12-17 | 18-23 | 20-23 | traded | liquid two thirds | 18-23 |
|---|---|---|---|---|---|---|---|
| old four (#299 in it) | 2.13 > 1.28 | > 1.07 | > 1.46 | > 1.69 | 13.7% | 1.61 > 0.93 | > 1.08 |
| **four, new lead in it** | **2.35 > 1.51** | > 1.21 | > 1.77 | > 2.11 | 13.4% | 1.83 > 1.15 | > 1.29 |
| three, without the reactions | 2.12 > 1.50 | > 1.26 | > 1.70 | > 1.99 | 10.8% | 1.61 > 1.10 | > 1.22 |
| lead + figures | 2.10 > 1.39 | > 1.09 | > 1.64 | > 2.08 | 11.7% | 1.58 > 1.04 | > 1.14 |

Only the lead changes; the other three stay as they were. The reactions add gross and no net: for a book that pays costs they can be left out. Sent to the lab: `lab_peers_larger` (expected 1.85 > 1.05) and `lab_peers_four_larger` (2.35 > 1.5).

## Cycle 13: slow things a group can say that nobody has looked at

**Written before the look.** Ties as above unless said. Each in one or two round forms, beside the own value and, where it could be the same thing, beside the new lead.

| | Idea | Why it might hold | Expected sign, strength | What kills it |
|---|---|---|---|---|
| a | **Where the money goes first**: signed order flow of the larger peers over 21 and 63 sessions | funds build a position in a kind of business over weeks and begin where it is easy to trade | +, t 2-3 beside the peers' price | nothing beside the peers' price |
| b | **Analysts of the peers**: price targets raised less lowered, up- less downgrades, for the peers in 63 sessions (counted from headlines) | analysts revise one company after the other | +, t 2-3 | nothing beside the lead |
| c | **The season of a group**: what similar companies did in the same weeks of earlier years | seasons of a business are shared; the mean over peers has less noise than the own | +, t 2 | own season does as well |
| d | **New companies in the field**: share of the near peers listed for less than a year | new supply of shares and new competition | -, t 2 | |
| e | **Customers** (reported in the 10-K): the slow own move of customers for the supplier, and the other way | known from the literature, few pairs | +, weak | |
| f | **Night or day**: own part of the large peers' moves over night against those in the session | night = news, day = trading. News should lead | night > day | (left from cycle 11) |

**Lab:** #395 `lab_peers_larger` 1.89 gross, modelled net for $1M 1.16, 2018-23 2.17, 15% a day (#299: 1.56, 0.79). #396 `lab_peers_four_larger` **2.34 gross, net 1.61**, 2018-23 2.47, 2020-23 2.76, worst year 0.9, 13% a day, liquid third 1.08 (#314: 2.18, 1.36). Both as expected. #316 has passed the look-ahead check.

**Result of cycle 13** (`g13.py`; 32 looks; bps a day per deviation, t of 12-17 / 18-23; net = as a score by itself, whole book):

| | Idea | peers' value beside the own | beside the lead | net | Verdict |
|---|---|---|---|---|---|
| a | signed flow of larger peers, 21 / 63 sessions | -0.03 (-0.9 / 0.4) / -0.15 (-0.9 / -0.5) | -0.9 / -1.8 (t, all years) | -1.4 / -0.9 | nothing. The peers' price says it all |
| a | retail flow of larger peers | 0.05, -0.06 | 0.7 / 0.1 | -1.0 / -0.6 | nothing |
| b | price targets of the peers, 63 sessions | 0.78 (2.3 / 2.3) | 0.30 (1.2) | 0.35 | real, but it is the peers' price again |
| b | up- and downgrades of the peers | 0.24 (1.4 / 0.8) | 0.7 | -0.6 | nothing |
| c | season of the group | 0.21 (2.1 / -0.8) | 1.0 | -1.0 | dead since 2018, and so is the own season (4.8 / -2.0) |
| d | share of near peers that are new | 0.15 to 0.32 (0.5 to 1.1) | | -0.3 to 0.2 | nothing, and the wrong sign |
| e | customers, suppliers | 106 and 72 stocks a day; Sharpe -0.2 to 0.1 | | | nothing; too few pairs |
| f | night / day part of the large peers' moves | nights 0.48 (1.1 / 2.4), days 0.86 (2.6 / 3.4) | | -0.20 / 0.21 | both lead, the day more: my guess was wrong |

Seven ideas, none stands by itself. **What a group says to a stock slowly is said in the peers' own prices**; flow, analysts and results are in them already.

## Cycle 14: against whom is a stock judged, for the other slow scores?

**Written before the look.** Figures doubled when judged against the nearest texts in place of the industry (#266, #267). So:
1. *Every slow score of the book less its mean over the 60 nearest texts* (weight nearness), same form for all, nothing chosen. I expect a gain for traits of a business or its owners (#240 four slow figures, #151 short share, #274 share of the night), none for moves and events (#306, #207, #197).
2. *A move that the peers share stays, one they don't share comes back.* Own part of the own moves, half-life 5, 20 and 42, split by whether the near peers' own parts moved to the same side. Expected: not shared t under -4, shared about 0. It would sharpen #306.
3. *More peers for liquid followers*: 100 in place of 60. Expected: a little for liquid stocks.

**Result of cycle 14** (`h14.py`; 46 looks)

*1. Judged against the near peers: no.* Net for $1M, as it is > less the mean of the near peers > less half of it: slow figures #240 1.08 > 0.87 > 0.99; short share #151 0.35 > 0.31 > 0.33; night share #274 0.47 > 0.12 > 0.33; #306 0.82 > 0.78 > 0.80; cash #207 1.35 > 0.92 > 0.97; #197 0.17 > 0.11 > 0.18; #65 0.51 > 0.36 > 0.46. Nothing gains, some lose. **So I take back the general form of my belief 5**: that #267 beats #266 holds for that one set of seven figures, and since four other slow figures get worse by the same step, part of it was luck.

*2. A move the peers don't share comes back, one they share stays: yes.* Own part of the own moves beside the lead, bps (t; t of 12-17 / 18-23):

| half-life | near peers clearly the same way | peers quiet | clearly the other way | the same in liquid stocks: same / quiet / other |
|---|---|---|---|---|
| 5 | -0.7 (-1.2; 0.4 / -1.6) | -1.4 (-2.9) | **-2.4 (-4.2; -4.0 / -2.5)** | -0.2 / -1.3 / **-2.6 (-4.1)** |
| 20 | -0.8 (-1.3; 0.2 / -1.7) | -1.3 (-2.6) | **-2.1 (-3.7; -3.0 / -2.6)** | -0.5 / -1.2 / **-2.6 (-4.1)** |
| 42 | -0.3 (-0.5; 0.5 / -0.9) | -1.2 (-2.1) | **-1.9 (-3.4; -2.3 / -2.6)** | -0.1 / -1.1 / **-2.0 (-3.1)** |

In order at every memory, in both halves, and no weaker in liquid stocks. As a score with a yes-or-no split it trades too much (25 to 56% a day, no net).

## Cycle 15: a slow form of it

**Written before the look.** The smooth form of "sized by how much the peers disagree" is: own reversal x (one half - agreement) = half the own reversal + lead x size of the own move. So the only new thing in it is the **lead sized by how far the stock itself has moved**. Controls: the plain sum of the lead and the own reversal. Tried on my own slow own part (half-life 42) and on #306, which is the same idea made better (moves without news). Expected: the sized form beats the plain sum by 0.1 to 0.2 net. If not, the book already has all of it by holding both scores.
Also left from before: 100 near texts in place of 60 (expected: a little better for liquid stocks).

**Result of cycle 15** (`i15.py`; 11 looks; net, whole book / liquid two thirds; 18-23): lead 1.05 / 0.99; #306 0.82 / 0.82. Plain sum of the two **1.63 / 1.52 (1.76 / 1.72), gross 2.62 / 2.30, 18% a day, no losing year in either book**. With the product added 1.59 / 1.50; sized form 1.39 / 1.35; #306 only where the peers don't share it 1.40 / 1.33 (against 0.82 / 0.82 alone). So the effect is there, but it is the sum of two effects and nothing more: **my guess was wrong; a book that holds the lead and #306 has it all.** The two scores are unrelated (-0.01).
100 near texts can't be tried: the table ends at rank 63.

## Cycle 16: is the new lead what I say it is?

**Written before the look.** Controls with the same sizes, the same weights and the same number of peers, but the wrong companies: (1) each peer replaced by a random stock of the same size (a twentieth of the universe) from any business; (2) by one of the same size and the same two-digit industry. If size alone were the reason (large stocks lead small ones), these would earn. Expected: both under 0.4 gross, three draws each. Then: the score 1, 5 and 10 sessions late; costs twice as high; the ten scores of `book.md` with the new lead in place of #299 and without #232.

**Result of cycle 16** (`k16.py`; 20 looks; gross > net; net of 18-23):

| | whole book | liquid two thirds |
|---|---|---|
| lead | 1.85 > 1.05 (1.47) | 1.65 > 0.99 (1.31) |
| chance: peers of the same size, any business (three draws) | 0.11, 0.14, 0.57 > -1.7, -1.7, -1.2 | -0.19, -0.12, 0.30 |
| chance: same size and same two-digit industry (three draws; 15% are true peers by chance) | 0.65, 0.80, 0.90 > -0.9, -0.7, -0.6 | 0.66, 0.50, 1.04 |
| 1 / 2 / 5 / 10 / 21 sessions late, net | 0.77 / 0.55 / 0.39 / 0.17 / -0.02 | 0.73 / 0.58 / 0.52 / 0.26 / 0.04 |
| costs twice as high: lead / #299 / lead + #306, net | 0.38 / -0.07 / 0.79 | 0.46 / 0.04 / 0.89 |
| ten scores of the book | 3.77 > 2.81 (2.48) | 3.07 > 2.33 (2.12) |
| **the same with the new lead for #299** | 3.91 > **2.96** (2.67) | 3.20 > **2.46** (2.25) |
| and without #232 | 3.80 > 2.93 (2.59) | 3.08 > 2.40 (2.18) |

- Size alone explains nothing. Size within the industry earns more than I expected (0.5 to 1.0 gross against my line of 0.4), but never its costs: a large stock of the same industry is a poor man's peer. The text adds 1.0 gross and turns -0.7 net into +1.0.
- One day late costs a quarter of the net: the score is slow, its newest day is not. It should be traded the day it is made.
- **By itself the lead does not survive costs twice as high with comfort** (0.38). In a mix it does.
- The book gains 0.13 to 0.15 net. All ten scores were chosen on these years (see `book.md`), so the level means little, the difference a little more.

## Best next questions (after round 2)

1. Trading the newest day of the lead at once and the old part slowly: two speeds in one book, with the band of `book.md`. The fast front is a third of the gross.
2. Newer texts than the yearly 10-K (10-Q, releases) for young companies and those that change their business; the tie is as good as the text.
3. Why does a large stock of the same size and industry earn 0.5 to 1.0 gross without a near text? A tie for companies whose texts say little (banks, insurers, real estate) may be missing.

## Cycle 17: two speeds

**Written before the look.** A third of the gross is in the newest day, and waiting costs. Leads of half-life 2, 42 and 126 as ranks: fast + slow in equal parts, and 42 + 126; each also with the score smoothed over 3 sessions. Expected: fast + slow has more gross and no more net; nothing here beats 42 alone by more than 0.1. If so, the form is finished.

**Result of cycle 17** (`l17.py`; 12 looks; net whole book / liquid two thirds): half-life 2: -1.64 / -1.23 (gross 1.93, 55% a day); 10: 0.31 / 0.45; **42: 1.05 / 0.99**; 126: 0.78 / 0.81. Two speeds: 2 + 126 -0.32, a third of 2 + 42 0.66, 10 + 126 0.76, 42 + 126 0.98. Smoothed over 2 sessions: 42 gives **1.13 / 1.01 with half the trades** (7% a day, gross 1.55 / 1.38). As expected: no mix of speeds beats 42. The newest day earns gross, not net. Where costs may be higher than modelled, take 42 smoothed by 2 sessions: the same net from half the trades. The form is finished; question 1 below is answered by this.

**Look-ahead checks:** #314, #316 and #396 pass on the real data. #396 holds the new lead of #395; #395's own check was still waiting when I wrote this.
