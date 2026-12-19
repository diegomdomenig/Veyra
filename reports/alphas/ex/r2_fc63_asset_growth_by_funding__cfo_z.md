# r2_fc63_asset_growth_by_funding__cfo_z

__cfo with a winsorised z-score.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -188% / 18% / -38% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.82 |
| IC t-stat (Newey-West, 10 lags) | 6.39 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.68% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.29 |
| residual Sharpe after momentum and reversal | 0.49 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.41 |
| rank IC x 100 | 0.41 | 0.57 |
| IC t-stat | 6.39 | 6.51 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.84 |
| Sharpe, gross, best-net half-life | 0.42 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.49** | -0.05 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.49 | -0.05 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.34 | 0.06 | 0.03 | -0.29 | -0.12 | 0.04 | -0.16 | 0.21 | 0.07 | 0.09 | 0.45 | 0.13 | -0.10 | 0.30 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.42 | 0.60% | 0.56% | 4.4% |
| 2 | 0.08 | 0.30 | 0.28% | 0.46% | 3.7% |
| 5 | 0.03 | 0.24 | 0.12% | 0.43% | 3.4% |
| 10 | -0.00 | 0.19 | -0.02% | 0.40% | 3.2% |
| 20 | -0.03 | 0.16 | -0.09% | 0.37% | 2.9% |
| 40 | -0.02 | 0.17 | -0.05% | 0.34% | 2.7% |
| 60 | 0.01 | 0.20 | 0.02% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.38 | 0.38 | 0.37 | 0.37 | 0.36 | 0.36 | 0.37 | 0.37 | 0.35 | 0.35 | 0.35 | 0.34 | 0.35 | 0.34 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.57 | -0.98 | -0.57 | -0.98 | -0.57 | -0.98 |
| 2013 | 0.07 | 0.27 | -0.02 | 0.27 | -0.02 | 0.27 | -0.02 |
| 2014 | 0.35 | 0.07 | -0.13 | 0.07 | -0.13 | 0.07 | -0.13 |
| 2015 | 0.39 | 0.57 | 0.35 | 0.57 | 0.35 | 0.57 | 0.35 |
| 2016 | 0.54 | 1.76 | 1.49 | 1.76 | 1.49 | 1.76 | 1.49 |
| 2017 | 0.57 | -0.32 | -0.60 | -0.32 | -0.60 | -0.32 | -0.60 |
| 2018 | 0.95 | 1.75 | 1.49 | 1.75 | 1.49 | 1.75 | 1.49 |
| 2019 | 0.05 | -1.95 | -2.25 | -1.95 | -2.25 | -1.95 | -2.25 |
| 2020 | 0.39 | -0.53 | -0.73 | -0.53 | -0.73 | -0.53 | -0.73 |
| 2021 | 0.72 | 2.19 | 2.00 | 2.19 | 2.00 | 2.19 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -188% of the gross P&L (18% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.84% against 1.41%).
- Against the market: long side 0.71% a year (Sharpe 0.26), short side 0.68% (Sharpe 0.15; positive = its names lagged the market); long share 51%. Raw: long 8.59%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 1.44% | 0.80 | 0.31 |
| mid | -14% | -0.19% | -0.08 | 0.37 |
| high | 11% | 0.16% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.164% | -11.7% | 1287 |
| CVNA@2017-04-28 | CVNA | -0.142% | -10.1% | 855 |
| ICPT@2012-10-11 | ICPT | -0.120% | -8.5% | 1269 |
| RCAP@2013-06-05 | RCAP | 0.115% | 8.2% | 238 |
| HTI@2004-11-01 | HALO | -0.115% | -8.2% | 1538 |
| TSLA@2010-06-29 | TSLA | -0.110% | -7.8% | 2238 |
| WFR@2004-01-02 | SUNE | 0.105% | 7.5% | 534 |
| AVII@2004-01-02 | SRPT | -0.103% | -7.3% | 1545 |
| SOLR@2008-07-24 |  | 0.100% | 7.1% | 164 |
| NBIX@2004-01-02 | NBIX | -0.099% | -7.1% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00494 | 281.1% | -1.3888% | -9.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00469 | 295.4% | -1.3870% | -9.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00424 | 171.6% | -0.7272% | -5.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00399 | 130.0% | -0.5185% | -3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00516 | -92.8% | 0.4787% | 3.4% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00520 | 86.9% | -0.4516% | -3.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00496 | 85.8% | -0.4258% | -3.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00443 | 87.3% | -0.3863% | -2.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00520 | 72.0% | -0.3748% | -2.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00520 | 67.6% | -0.3516% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.40 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **88,727**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
