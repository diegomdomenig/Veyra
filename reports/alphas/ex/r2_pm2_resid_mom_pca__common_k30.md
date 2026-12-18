# r2_pm2_resid_mom_pca__common_k30

PCA factor part, 12-1 T-stat, 30 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 15% / 6% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.46% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.45 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.45 |
| residual Sharpe after momentum and reversal | 0.61 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.51 |
| rank IC x 100 | 0.54 | 0.90 |
| IC t-stat | 3.88 | 4.10 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.41 |
| Sharpe, gross, best-net half-life | 0.67 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.30 |
| best-net half-life | 60 | 5 |
| style R² | 0.39 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.61** | 0.39 | -0.04 | 0.35 |
| unsmoothed (h0) | 0.65 | 0.54 | 0.45 | -0.01 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | -0.07 | 0.08 | -0.01 | -0.08 | 0.53 | 0.07 | 0.34 | 0.10 | -0.28 | -0.29 | -0.16 | -0.14 | 0.14 | 0.39 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.65 | 0.69% | 1.16% | 9.2% |
| 2 | 0.41 | 0.66 | 1.31% | 0.57% | 4.5% |
| 5 | 0.45 | 0.66 | 1.43% | 0.43% | 3.4% |
| 10 | 0.45 | 0.65 | 1.42% | 0.37% | 2.9% |
| 20 | 0.44 | 0.62 | 1.35% | 0.33% | 2.6% |
| 40 | 0.46 | 0.64 | 1.38% | 0.31% | 2.5% |
| 60 | 0.49 | 0.67 | 1.46% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.54 | 0.55 | 0.56 | 0.56 | 0.56 | 0.57 | 0.57 | 0.55 | 0.55 | 0.53 | 0.51 | 0.52 | 0.53 | 0.54 | 0.53 | 0.52 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.99 | 0.69 | 0.10 | -0.58 | 0.99 | 0.69 |
| 2013 | 0.57 | 1.88 | 1.64 | 1.41 | 0.78 | 1.88 | 1.64 |
| 2014 | 0.42 | 0.70 | 0.42 | 0.84 | 0.14 | 0.70 | 0.42 |
| 2015 | 1.68 | 2.15 | 2.01 | 2.16 | 1.86 | 2.15 | 2.01 |
| 2016 | 0.34 | -0.09 | -0.26 | 0.47 | -0.01 | -0.09 | -0.26 |
| 2017 | 0.13 | 0.02 | -0.22 | 0.27 | -0.29 | 0.02 | -0.22 |
| 2018 | 0.17 | 0.44 | 0.19 | 0.17 | -0.53 | 0.44 | 0.19 |
| 2019 | 0.70 | -0.35 | -0.54 | 0.19 | -0.31 | -0.35 | -0.54 |
| 2020 | 0.64 | 1.30 | 1.14 | 1.13 | 0.85 | 1.30 | 1.14 |
| 2021 | 0.30 | -0.08 | -0.22 | -0.22 | -0.52 | -0.08 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: 28% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.11% against 2.01%).
- Against the market: long side 0.70% a year (Sharpe 0.41), short side 1.30% (Sharpe 0.72; positive = its names lagged the market); long share 35%. Raw: long 8.57%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.82% | 0.67 | 0.34 |
| mid | 24% | 0.47% | 0.38 | 0.33 |
| high | 35% | 0.71% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.056% | 2.8% | 1502 |
| BLNK@2018-02-14 | BLNK | 0.056% | 2.8% | 336 |
| GPAC@2015-10-29 | PRPL | 0.050% | 2.5% | 442 |
| STRP@2013-08-01 |  | 0.046% | 2.3% | 565 |
| ENPH@2012-03-30 | ENPH | -0.044% | -2.2% | 989 |
| ZONA@2004-01-02 | RPRX | 0.041% | 2.0% | 674 |
| AVII@2004-01-02 | SRPT | -0.039% | -1.9% | 2328 |
| OMI@2004-01-02 | OMI | -0.037% | -1.8% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.037% | -1.8% | 1839 |
| IPOA@2017-09-29 | SPCE | 0.036% | 1.8% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00115 | 295.4% | -0.3409% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00162 | 171.6% | 0.2781% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00149 | 145.0% | -0.2162% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00172 | 95.9% | 0.1655% | 0.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00181 | 91.1% | 0.1646% | 0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00245 | 66.2% | -0.1619% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00187 | 84.4% | -0.1577% | -0.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00181 | 81.4% | -0.1473% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00105 | 140.1% | -0.1465% | -0.7% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00306 | -47.8% | -0.1462% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.16% against 2.10%).
- Against the market: long side 0.77% a year (Sharpe 0.43), short side 1.31% (Sharpe 0.69; positive = its names lagged the market); long share 37%. Raw: long 8.64%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.68% | 0.52 | 0.34 |
| mid | 34% | 0.71% | 0.53 | 0.33 |
| high | 34% | 0.71% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.051% | 2.4% | 1502 |
| AVII@2004-01-02 | SRPT | -0.051% | -2.4% | 2328 |
| GPAC@2015-10-29 | PRPL | 0.047% | 2.2% | 442 |
| ENPH@2012-03-30 | ENPH | -0.047% | -2.2% | 989 |
| BLNK@2018-02-14 | BLNK | 0.045% | 2.1% | 336 |
| PBYI@2012-10-19 | PBYI | -0.044% | -2.1% | 1839 |
| GMCR@2004-01-02 |  | -0.043% | -2.0% | 1068 |
| OMI@2004-01-02 | OMI | -0.039% | -1.9% | 2367 |
| FSLR@2006-11-17 | FSLR | -0.038% | -1.8% | 2517 |
| AMC@2013-12-18 | AMC | 0.036% | 1.7% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2644% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00141 | 171.6% | 0.2414% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2103% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1771% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00116 | 145.0% | -0.1683% | -0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00225 | 72.9% | 0.1636% | 0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00243 | 66.2% | -0.1609% | -0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00203 | -72.3% | 0.1464% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00151 | 95.2% | 0.1436% | 0.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00220 | -64.0% | 0.1408% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.44 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **9,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
