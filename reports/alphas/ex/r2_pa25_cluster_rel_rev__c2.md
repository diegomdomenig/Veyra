# r2_pa25_cluster_rel_rev__c2

PA25 (a) with clusters cut to about n / 2.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 1.01 |
| residual Sharpe after momentum and reversal | 1.03 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.04 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 1.71 | 1.45 |
| P&L t-stat, gross, unsmoothed | 3.31 | 2.87 |
| Sharpe, gross, best-net half-life | 0.53 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **1.03** | -0.03 | 0.29 | 0.45 |
| unsmoothed (h0) | 1.25 | 1.03 | -0.03 | 0.29 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.21 | -0.03 | -0.08 | 0.04 | 0.17 | -0.55 | -0.17 | -0.16 | -0.29 | 0.24 | 0.24 | 0.16 | 0.17 | -0.13 | 0.44 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 1.25 | -3.46% | 5.25% | 41.7% |
| 2 | -0.43 | 1.23 | -0.69% | 2.43% | 19.3% |
| 5 | -0.26 | 1.07 | -0.38% | 1.69% | 13.4% |
| 10 | -0.29 | 0.79 | -0.40% | 1.28% | 10.1% |
| 20 | -0.14 | 0.65 | -0.21% | 0.89% | 7.0% |
| 40 | -0.04 | 0.53 | -0.07% | 0.64% | 5.1% |
| 60 | -0.16 | 0.33 | -0.26% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.10 | 0.06 | 0.04 | 0.07 | 0.04 | 0.05 | 0.03 | 0.02 | 0.04 | -0.01 | 0.01 | -0.02 | -0.00 | -0.01 | -0.04 | -0.08 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 3.19 | -1.79 | 3.19 | -1.79 | 2.31 | 1.65 |
| 2013 | 0.20 | 1.10 | -4.81 | 1.10 | -4.81 | -0.89 | -1.63 |
| 2014 | -0.06 | 0.05 | -4.42 | 0.05 | -4.42 | -0.10 | -0.73 |
| 2015 | 0.26 | 1.09 | -3.41 | 1.09 | -3.41 | -1.60 | -2.18 |
| 2016 | 0.40 | 1.00 | -2.99 | 1.00 | -2.99 | 1.74 | 1.04 |
| 2017 | 0.29 | 2.72 | -2.15 | 2.72 | -2.15 | -0.04 | -0.72 |
| 2018 | -0.16 | 0.69 | -3.65 | 0.69 | -3.65 | 0.25 | -0.38 |
| 2019 | -0.14 | 0.30 | -3.64 | 0.30 | -3.64 | 1.60 | 0.93 |
| 2020 | 0.14 | 2.11 | 0.45 | 2.11 | 0.45 | 1.33 | 0.96 |
| 2021 | 0.03 | 0.92 | -2.22 | 0.92 | -2.22 | 0.27 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.06% against 2.04%).
- Against the market: long side 0.88% a year (Sharpe 0.78), short side 1.18% (Sharpe 1.01; positive = its names lagged the market); long share 43%. Raw: long 8.75%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.47% | 0.55 | 0.30 |
| mid | 45% | 0.92% | 1.00 | 0.33 |
| high | 32% | 0.65% | 0.85 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.054% | 2.6% | 369 |
| WYNw@2006-07-19 | TNL | 0.049% | 2.4% | 1736 |
| UAUA@2006-02-02 | UAL | 0.040% | 2.0% | 1878 |
| URI@2004-01-02 | URI | 0.038% | 1.9% | 1892 |
| DVN@2004-01-02 | DVN | 0.036% | 1.8% | 1605 |
| SEDG@2015-03-26 | SEDG | 0.034% | 1.7% | 1104 |
| SNCR@2006-06-15 | SNCR | -0.033% | -1.6% | 971 |
| IMMU@2004-01-02 | IMMU | 0.033% | 1.6% | 499 |
| KSS@2004-01-02 | KSS | 0.033% | 1.6% | 1735 |
| ANGI@2011-11-17 | ANGI | -0.031% | -1.5% | 1022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00210 | 98.0% | 0.2058% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 130.4% | 0.1779% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1592% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00114 | 130.0% | 0.1486% | 0.7% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00206 | 67.1% | -0.1385% | -0.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00252 | -52.9% | 0.1331% | 0.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00165 | 74.3% | -0.1226% | -0.6% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00166 | -72.3% | -0.1200% | -0.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00180 | 64.9% | 0.1165% | 0.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00157 | -73.9% | 0.1162% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.23 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **46,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
