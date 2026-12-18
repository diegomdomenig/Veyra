# r2_pm2_resid_mom_pca__ind

PCA residual minus its industry mean, 12-1 T-stat.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 13% / 30% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 4.20 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 4.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | -0.02 |
| residual Sharpe after momentum and reversal | -0.19 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.06 |
| rank IC x 100 | 0.68 | 0.73 |
| IC t-stat | 4.20 | 3.66 |
| P&L t-stat, gross, unsmoothed | 0.81 | -0.05 |
| Sharpe, gross, best-net half-life | 0.29 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **-0.19** | 0.70 | 0.03 | 0.84 |
| unsmoothed (h0) | 0.25 | -0.32 | 0.76 | 0.00 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.22 | -0.01 | -0.03 | 0.01 | 0.89 | -0.05 | 0.41 | 0.13 | -0.34 | -0.37 | -0.26 | -0.32 | 0.30 | 0.84 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.25 | -0.54% | 1.20% | 9.5% |
| 2 | 0.02 | 0.25 | 0.06% | 0.59% | 4.6% |
| 5 | 0.06 | 0.25 | 0.20% | 0.44% | 3.5% |
| 10 | 0.07 | 0.25 | 0.26% | 0.37% | 2.9% |
| 20 | 0.08 | 0.24 | 0.28% | 0.32% | 2.6% |
| 40 | 0.10 | 0.26 | 0.36% | 0.30% | 2.4% |
| 60 | 0.14 | 0.29 | 0.47% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.66 | 0.66 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.64 | 0.63 | 0.64 | 0.64 | 0.62 | 0.61 | 0.60 | 0.61 | 0.61 | 0.62 | 0.61 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.34 | 0.15 | 0.25 | -0.23 | 0.34 | 0.15 |
| 2013 | 0.45 | 0.36 | 0.12 | 0.58 | -0.02 | 0.36 | 0.12 |
| 2014 | 0.55 | 0.06 | -0.18 | 0.42 | -0.18 | 0.06 | -0.18 |
| 2015 | 1.67 | 1.41 | 1.26 | 1.38 | 1.00 | 1.41 | 1.26 |
| 2016 | -0.22 | -1.54 | -1.70 | -1.48 | -1.91 | -1.54 | -1.70 |
| 2017 | 1.08 | 1.16 | 0.99 | 1.13 | 0.66 | 1.16 | 0.99 |
| 2018 | 1.08 | 0.47 | 0.31 | 0.88 | 0.48 | 0.47 | 0.31 |
| 2019 | -0.11 | -0.48 | -0.63 | -0.80 | -1.19 | -0.48 | -0.63 |
| 2020 | 0.70 | 0.08 | -0.04 | -0.44 | -0.68 | 0.08 | -0.04 |
| 2021 | 1.07 | 1.38 | 1.22 | 1.34 | 0.92 | 1.38 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -127% of the gross P&L (13% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.01% against 1.01%).
- Against the market: long side 0.67% a year (Sharpe 0.36), short side 0.35% (Sharpe 0.20; positive = its names lagged the market); long share 66%. Raw: long 8.53%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.07% | -0.06 | 0.32 |
| mid | 77% | 0.78% | 0.51 | 0.34 |
| high | 30% | 0.30% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.041% | 4.1% | 695 |
| ENPH@2012-03-30 | ENPH | 0.041% | 4.1% | 989 |
| SDRL@2010-04-15 | SDRL | 0.038% | 3.8% | 1151 |
| WLT@2004-01-02 | WLT | 0.037% | 3.7% | 670 |
| SHOP@2015-05-21 | SHOP | 0.037% | 3.7% | 1251 |
| NVDA@2004-01-02 | NVDA | 0.036% | 3.6% | 2517 |
| PCYC@2004-01-02 |  | 0.036% | 3.6% | 857 |
| AMC@2013-12-18 | AMC | -0.036% | -3.5% | 1398 |
| OMI@2004-01-02 | OMI | 0.036% | 3.5% | 2367 |
| ARIA@2004-01-02 |  | 0.035% | 3.5% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00229 | 140.1% | 0.3206% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00172 | 145.0% | 0.2495% | 2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00208 | -81.2% | -0.1687% | -1.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1629% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00079 | 199.7% | 0.1584% | 1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00176 | 87.3% | 0.1534% | 1.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00210 | 70.5% | 0.1482% | 1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00150 | 97.6% | -0.1465% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00163 | 87.7% | -0.1431% | -1.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00192 | 69.2% | 0.1327% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -167% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.86% against 0.91%).
- Against the market: long side 0.72% a year (Sharpe 0.38), short side 0.20% (Sharpe 0.11; positive = its names lagged the market); long share 78%. Raw: long 8.58%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.13% | -0.11 | 0.32 |
| mid | 83% | 0.75% | 0.49 | 0.34 |
| high | 31% | 0.29% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.046% | 5.0% | 2075 |
| ARIA@2004-01-02 |  | 0.043% | 4.7% | 1257 |
| NVDA@2004-01-02 | NVDA | 0.038% | 4.2% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.036% | 4.0% | 695 |
| SCST@2004-01-02 | SAIA | 0.036% | 4.0% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.034% | 3.7% | 989 |
| PCYC@2004-01-02 |  | 0.034% | 3.7% | 857 |
| SHOP@2015-05-21 | SHOP | 0.033% | 3.6% | 1251 |
| PLT@2004-01-02 | POLY | -0.033% | -3.6% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.033% | 3.6% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00183 | 140.1% | 0.2568% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2224% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2035% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00153 | 130.0% | -0.1995% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1844% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1486% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1475% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00181 | -81.2% | -0.1469% | -1.6% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00139 | 97.6% | -0.1358% | -1.5% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00190 | 69.2% | 0.1313% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.75 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **9,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
