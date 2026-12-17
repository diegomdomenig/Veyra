# r2_pm2_resid_mom_pca__common_k30

PCA factor part, 12-1 T-stat, 30 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 1.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.41 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.41 |
| residual Sharpe after momentum and reversal | 0.47 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.47 |
| rank IC x 100 | 0.51 | 0.89 |
| IC t-stat | 3.64 | 3.99 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.28 |
| Sharpe, gross, best-net half-life | 0.58 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.25 |
| best-net half-life | 60 | 5 |
| style R² | 0.39 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.59 | **0.47** | 0.45 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.58 | 0.44 | 0.45 | -0.00 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | -0.07 | 0.07 | -0.02 | -0.06 | 0.54 | 0.07 | 0.37 | 0.09 | -0.20 | -0.27 | -0.17 | -0.08 | 0.16 | 0.39 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.58 | 0.45% | 1.16% | 9.2% |
| 2 | 0.33 | 0.59 | 1.07% | 0.57% | 4.5% |
| 5 | 0.37 | 0.58 | 1.18% | 0.43% | 3.4% |
| 10 | 0.37 | 0.57 | 1.17% | 0.37% | 2.9% |
| 20 | 0.36 | 0.55 | 1.11% | 0.33% | 2.6% |
| 40 | 0.37 | 0.56 | 1.14% | 0.31% | 2.4% |
| 60 | 0.40 | 0.58 | 1.20% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.50 | 0.51 | 0.53 | 0.53 | 0.53 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.49 | 0.47 | 0.48 | 0.48 | 0.49 | 0.49 | 0.47 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.11 | -0.31 | -0.05 | -0.77 | 0.56 | 0.25 |
| 2013 | 0.44 | 1.10 | 0.73 | 1.05 | 0.42 | 1.48 | 1.23 |
| 2014 | 0.36 | 0.35 | -0.04 | 0.51 | -0.17 | 0.29 | 0.01 |
| 2015 | 1.62 | 2.18 | 1.99 | 2.08 | 1.78 | 2.13 | 1.99 |
| 2016 | 0.27 | 0.26 | -0.02 | 0.37 | -0.11 | -0.14 | -0.31 |
| 2017 | 0.13 | 0.20 | -0.11 | 0.28 | -0.28 | 0.05 | -0.18 |
| 2018 | 0.15 | 0.09 | -0.29 | 0.05 | -0.63 | 0.29 | 0.05 |
| 2019 | 0.76 | 0.35 | 0.08 | 0.36 | -0.13 | -0.14 | -0.32 |
| 2020 | 0.63 | 1.25 | 1.06 | 1.16 | 0.88 | 1.35 | 1.19 |
| 2021 | 0.33 | -0.28 | -0.46 | -0.27 | -0.57 | -0.17 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.59

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.96% against 1.89%).
- Against the market: long side 0.59% a year (Sharpe 0.33), short side 1.27% (Sharpe 0.68; positive = its names lagged the market); long share 32%. Raw: long 8.44%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.56% | 0.43 | 0.34 |
| mid | 36% | 0.68% | 0.51 | 0.33 |
| high | 35% | 0.65% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.052% | 2.8% | 1502 |
| PRPL@2018-02-05 | PRPL | 0.048% | 2.5% | 442 |
| AVII@2004-01-02 | SRPT | -0.047% | -2.5% | 2328 |
| ENPH@2012-03-30 | ENPH | -0.045% | -2.4% | 989 |
| GMCR@2004-01-02 |  | -0.042% | -2.2% | 1068 |
| FSLR@2006-11-17 | FSLR | -0.041% | -2.2% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.041% | 2.1% | 336 |
| OMI@2004-01-02 | OMI | -0.039% | -2.1% | 2367 |
| IACI@2004-01-02 | IAC | 0.037% | 2.0% | 2495 |
| ESPR@2004-01-02 | ESPR | -0.036% | -1.9% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00162 | 171.6% | 0.2774% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2514% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2280% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1602% | -0.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00217 | 72.9% | 0.1584% | 0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00233 | 66.2% | -0.1539% | -0.8% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00309 | -47.8% | -0.1480% | -0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00199 | -72.3% | 0.1442% | 0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00169 | 84.4% | -0.1423% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00083 | 168.1% | 0.1388% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 24% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.93% against 1.86%).
- Against the market: long side 0.59% a year (Sharpe 0.33), short side 1.24% (Sharpe 0.66; positive = its names lagged the market); long share 32%. Raw: long 8.44%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.55% | 0.42 | 0.34 |
| mid | 35% | 0.65% | 0.49 | 0.33 |
| high | 35% | 0.66% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.052% | 2.8% | 1502 |
| PRPL@2018-02-05 | PRPL | 0.049% | 2.6% | 442 |
| AVII@2004-01-02 | SRPT | -0.047% | -2.5% | 2328 |
| ENPH@2012-03-30 | ENPH | -0.046% | -2.5% | 989 |
| GMCR@2004-01-02 |  | -0.045% | -2.4% | 1068 |
| FSLR@2006-11-17 | FSLR | -0.042% | -2.2% | 2517 |
| OMI@2004-01-02 | OMI | -0.041% | -2.2% | 2367 |
| BLNK@2018-02-14 | BLNK | 0.041% | 2.2% | 336 |
| PBYI@2012-10-19 | PBYI | -0.038% | -2.0% | 1839 |
| ESPR@2004-01-02 | ESPR | -0.037% | -2.0% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00157 | 171.6% | 0.2696% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2439% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2123% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00116 | 168.1% | 0.1942% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00122 | 145.0% | -0.1763% | -0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00248 | 66.2% | -0.1639% | -0.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00219 | 72.9% | 0.1596% | 0.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00199 | -72.3% | 0.1438% | 0.8% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00299 | -47.8% | -0.1432% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00165 | 84.4% | -0.1393% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.43 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **3,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
