# r2_an79_sr_confirmed_move__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.28 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.45 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 25% / -47% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 6.6% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.35 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.15 | -0.10 |
| residual Sharpe after momentum and reversal | 0.28 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.43 |
| rank IC x 100 | 0.09 | 0.12 |
| IC t-stat | 1.83 | 2.51 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.32 |
| Sharpe, gross, best-net half-life | 0.39 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.13 |
| best-net half-life | 20 | 40 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.39 | **0.28** | 0.06 | 0.11 | 0.02 |
| unsmoothed (h0) | -0.15 | -0.31 | 0.06 | 0.30 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.07 | 0.04 | -0.05 | 0.02 | 0.04 | 0.09 | -0.11 | 0.04 | -0.05 | -0.03 | -0.00 | 0.04 | 0.00 | 0.08 | 0.04 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.15 | -5.05% | 3.88% | 30.8% |
| 2 | -0.56 | -0.11 | -3.17% | 2.27% | 18.0% |
| 5 | -0.32 | 0.05 | -1.60% | 1.60% | 12.7% |
| 10 | -0.09 | 0.24 | -0.37% | 1.15% | 9.2% |
| 20 | 0.10 | 0.39 | 0.39% | 0.83% | 6.6% |
| 40 | 0.10 | 0.36 | 0.34% | 0.63% | 5.0% |
| 60 | 0.05 | 0.30 | 0.15% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.08 | 0.10 | 0.09 | 0.07 | 0.05 | 0.02 | 0.04 | 0.09 | 0.00 | 0.07 | 0.07 | 0.09 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.45 | 0.14 | -0.43 | -1.24 | 0.45 | 0.14 |
| 2013 | 0.21 | 1.67 | 1.29 | -0.23 | -1.04 | 1.67 | 1.29 |
| 2014 | 0.05 | 0.48 | 0.22 | -1.45 | -2.19 | 0.48 | 0.22 |
| 2015 | -0.08 | -0.55 | -0.85 | -0.25 | -0.96 | -0.55 | -0.85 |
| 2016 | 0.26 | 0.24 | -0.04 | 0.30 | -0.31 | 0.24 | -0.04 |
| 2017 | 0.07 | 0.59 | 0.31 | 0.47 | -0.23 | 0.59 | 0.31 |
| 2018 | 0.21 | 2.52 | 2.23 | -0.99 | -1.71 | 2.52 | 2.23 |
| 2019 | 0.04 | -1.63 | -1.92 | -0.26 | -0.87 | -1.63 | -1.92 |
| 2020 | 0.00 | 0.72 | 0.45 | -0.23 | -0.73 | 0.72 | 0.45 |
| 2021 | 0.28 | -0.39 | -0.67 | 1.26 | 0.61 | -0.39 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.39

- Top 1% of name-days: -30% of the gross P&L (25% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.58% against 1.46%).
- Against the market: long side 1.01% a year (Sharpe 0.23), short side 0.43% (Sharpe 0.10; positive = its names lagged the market); long share 70%. Raw: long 8.88%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.62% | 0.27 | 0.40 |
| mid | 97% | 1.42% | 0.49 | 0.52 |
| high | -40% | -0.58% | -0.35 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.356% | -24.3% | 2323 |
| SOLR@2008-07-24 |  | 0.277% | 18.9% | 438 |
| CWEI@2004-01-02 |  | -0.188% | -12.9% | 1194 |
| OIS@2004-01-02 | OIS | 0.175% | 12.0% | 1353 |
| EDMC@2009-10-02 | EDMC | -0.157% | -10.7% | 49 |
| ESPR@2013-06-26 | ESPR | -0.152% | -10.3% | 1650 |
| CLB@2004-01-02 | CLB | -0.142% | -9.7% | 675 |
| MNK@2013-07-01 | MNK | -0.137% | -9.4% | 453 |
| IHP@2004-01-02 | DIN | -0.137% | -9.3% | 1929 |
| ATW@2004-01-02 |  | 0.134% | 9.2% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01817 | -92.8% | 1.6858% | 11.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01514 | 74.1% | -1.1223% | -7.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01804 | 51.2% | -0.9248% | -6.3% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.02079 | 43.2% | -0.8978% | -6.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01674 | 50.0% | -0.8375% | -5.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01800 | -44.4% | 0.8001% | 5.5% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01979 | -38.1% | -0.7530% | -5.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01441 | -51.9% | 0.7472% | 5.1% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.01820 | -39.9% | 0.7268% | 5.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01306 | -55.0% | 0.7181% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 384% of the gross P&L (14% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.68% against -0.92%).
- Against the market: long side -0.50% a year (Sharpe -0.08), short side -0.41% (Sharpe -0.07; positive = its names lagged the market); long share 55%. Raw: long 7.37%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -142% | 1.31% | 0.31 | 0.40 |
| mid | -11% | 0.10% | 0.02 | 0.52 |
| high | 253% | -2.33% | -0.83 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.735% | 79.8% | 327 |
| PTCT@2013-06-20 | PTCT | 0.363% | -39.4% | 394 |
| SEMG@2010-11-11 | SEMG | 0.307% | -33.3% | 184 |
| MNK@2013-07-01 | MNK | -0.291% | 31.6% | 190 |
| NVAX@2004-01-02 | NVAX | 0.285% | -31.0% | 48 |
| VVUS@2004-01-02 | VVUS | -0.256% | 27.8% | 228 |
| BCEI@2011-12-15 | BCEI | 0.250% | -27.1% | 410 |
| IRWD@2010-02-03 | IRWD | -0.246% | 26.7% | 624 |
| REXX@2007-07-25 | REXX | -0.236% | 25.7% | 315 |
| PCRX@2011-02-03 | PCRX | -0.229% | 24.9% | 750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.11146 | 26.3% | -2.9298% | 31.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.02112 | 89.7% | -1.8939% | 20.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.02126 | -86.4% | -1.8359% | 20.0% | yes |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.05721 | 30.6% | 1.7478% | -19.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.04167 | -40.7% | 1.6947% | -18.4% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.03637 | 44.9% | -1.6328% | 17.8% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.04532 | 35.7% | -1.6183% | 17.6% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | -0.08070 | 19.5% | -1.5722% | 17.1% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.04125 | -38.1% | -1.5695% | 17.1% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.03901 | -39.9% | 1.5581% | -16.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.15 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **94,593**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
