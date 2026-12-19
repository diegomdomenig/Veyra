# r2_an79_sr_confirmed_move__pre

Contrast: as main with conf counted on the items published before the open of d only (the likely cause of the move, not a response).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.90 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 19% / 9% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.42% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.64 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.39 | 0.25 |
| residual Sharpe after momentum and reversal | 0.63 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.68 |
| rank IC x 100 | 0.17 | 0.19 |
| IC t-stat | 2.92 | 2.78 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.83 |
| Sharpe, gross, best-net half-life | 0.83 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.36 |
| best-net half-life | 20 | 60 |
| style R² | 0.14 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.83 | **0.63** | 0.02 | 0.14 | 0.07 |
| unsmoothed (h0) | 0.39 | 0.03 | 0.10 | 0.36 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.17 | 0.06 | -0.08 | 0.04 | 0.13 | 0.08 | -0.25 | 0.12 | -0.10 | -0.02 | 0.05 | 0.08 | 0.04 | 0.12 | 0.14 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.39 | -2.13% | 3.19% | 25.3% |
| 2 | -0.29 | 0.45 | -0.89% | 1.99% | 15.8% |
| 5 | -0.05 | 0.59 | -0.14% | 1.44% | 11.5% |
| 10 | 0.16 | 0.72 | 0.37% | 1.05% | 8.3% |
| 20 | 0.34 | 0.83 | 0.70% | 0.74% | 5.9% |
| 40 | 0.34 | 0.77 | 0.62% | 0.54% | 4.3% |
| 60 | 0.27 | 0.67 | 0.47% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.20 | 0.18 | 0.13 | 0.12 | 0.10 | 0.12 | 0.11 | 0.14 | 0.17 | 0.15 | 0.14 | 0.17 | 0.19 | 0.16 | 0.14 | 0.11 | 0.09 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.58 | 0.99 | 0.29 | -0.88 | 1.58 | 0.99 |
| 2013 | 0.10 | 1.52 | 0.79 | -0.31 | -1.97 | 1.52 | 0.79 |
| 2014 | 0.04 | -0.12 | -0.58 | -0.56 | -1.83 | -0.12 | -0.58 |
| 2015 | -0.16 | 0.43 | -0.06 | -0.53 | -1.75 | 0.43 | -0.06 |
| 2016 | 0.33 | 0.73 | 0.23 | 1.15 | 0.09 | 0.73 | 0.23 |
| 2017 | 0.08 | 0.23 | -0.32 | 0.83 | -0.58 | 0.23 | -0.32 |
| 2018 | 0.19 | 1.77 | 1.19 | 0.26 | -1.16 | 1.77 | 1.19 |
| 2019 | 0.27 | 0.25 | -0.27 | 0.86 | -0.34 | 0.25 | -0.27 |
| 2020 | 0.04 | 1.01 | 0.67 | -0.44 | -1.02 | 1.01 | 0.67 |
| 2021 | 0.47 | 1.35 | 0.92 | 2.77 | 1.78 | 1.35 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.83

- Top 1% of name-days: 30% of the gross P&L (19% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.78% against 1.69%).
- Against the market: long side 1.28% a year (Sharpe 0.69), short side 0.42% (Sharpe 0.26; positive = its names lagged the market); long share 75%. Raw: long 9.14%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.26% | 0.29 | 0.15 |
| mid | 19% | 0.32% | 0.27 | 0.35 |
| high | 66% | 1.12% | 0.89 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.075% | 4.4% | 2517 |
| FB@2012-05-18 | FB | 0.066% | 3.9% | 2122 |
| SOLR@2008-07-24 |  | 0.065% | 3.8% | 436 |
| MNTA@2004-06-22 |  | 0.057% | 3.4% | 2224 |
| URBN@2004-01-02 | URBN | -0.054% | -3.2% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.051% | -3.0% | 147 |
| FOSL@2004-01-02 | FOSL | -0.048% | -2.8% | 2053 |
| TWTR@2013-11-07 | TWTR | -0.047% | -2.8% | 1757 |
| JUNO@2014-12-19 |  | 0.047% | 2.8% | 541 |
| NFX@2004-01-02 |  | 0.047% | 2.8% | 1801 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00498 | 74.1% | -0.3692% | -2.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00481 | 69.2% | 0.3324% | 2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00345 | -92.8% | 0.3204% | 1.9% | yes |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00796 | 36.2% | 0.2885% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00297 | 87.7% | -0.2608% | -1.5% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.00660 | -36.7% | 0.2426% | 1.4% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | 0.00890 | 27.2% | 0.2422% | 1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00218 | 106.0% | -0.2306% | -1.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00306 | 72.9% | 0.2231% | 1.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00489 | 45.4% | -0.2218% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -77% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.59% against 1.30%).
- Against the market: long side 1.00% a year (Sharpe 0.35), short side 0.34% (Sharpe 0.12; positive = its names lagged the market); long share 75%. Raw: long 8.84%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.26% | 0.17 | 0.15 |
| mid | -4% | -0.05% | -0.03 | 0.35 |
| high | 84% | 1.09% | 0.53 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSG@2004-01-02 | OSG | -0.122% | -9.4% | 80 |
| SPLK@2012-04-19 | SPLK | -0.107% | -8.2% | 564 |
| SPWRA@2008-09-30 | SPWR | 0.107% | 8.2% | 946 |
| P@2011-06-15 |  | -0.100% | -7.6% | 437 |
| CDLX@2018-02-09 | CDLX | 0.094% | 7.2% | 173 |
| HZNP@2011-07-28 | HZNP | 0.091% | 6.9% | 503 |
| ALLO@2018-10-11 | ALLO | -0.090% | -6.9% | 207 |
| TSLA@2010-06-29 | TSLA | 0.088% | 6.8% | 261 |
| FTNT@2009-11-18 | FTNT | 0.087% | 6.7% | 797 |
| MNK@2013-07-01 | MNK | -0.083% | -6.4% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01685 | -62.2% | -1.0474% | -8.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00399 | 230.9% | -0.9212% | -7.1% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.03231 | 26.3% | -0.8494% | -6.5% |  |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.01973 | 30.6% | 0.6029% | 4.6% |  |
| 2016-04-13 | CONN@2004-01-02 | CONN | 0.03330 | 16.7% | 0.5560% | 4.3% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.01283 | 41.4% | -0.5307% | -4.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00613 | -86.4% | -0.5297% | -4.1% | yes |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.02960 | 17.8% | -0.5268% | -4.0% |  |
| 2020-01-14 | DNLI@2017-12-08 | DNLI | -0.01697 | 29.4% | -0.4981% | -3.8% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01365 | 36.0% | -0.4908% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.20 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **94,453**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
