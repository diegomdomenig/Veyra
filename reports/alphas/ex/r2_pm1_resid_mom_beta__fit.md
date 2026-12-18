# r2_pm1_resid_mom_beta__fit

Residual on market and loo industry, both loadings fitted.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.05 |
| residual Sharpe after momentum and reversal | 0.04 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.10 |
| rank IC x 100 | 0.76 | 0.89 |
| IC t-stat | 4.26 | 3.71 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.15 |
| Sharpe, gross, best-net half-life | 0.37 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.04** | 0.77 | 0.01 | 0.88 |
| unsmoothed (h0) | 0.34 | -0.09 | 0.84 | 0.00 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.21 | 0.00 | -0.04 | -0.01 | 0.90 | -0.02 | 0.45 | 0.13 | -0.36 | -0.39 | -0.28 | -0.33 | 0.31 | 0.87 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.34 | -0.12% | 1.22% | 9.7% |
| 2 | 0.12 | 0.34 | 0.48% | 0.59% | 4.7% |
| 5 | 0.16 | 0.34 | 0.62% | 0.44% | 3.5% |
| 10 | 0.17 | 0.34 | 0.67% | 0.37% | 3.0% |
| 20 | 0.18 | 0.33 | 0.68% | 0.33% | 2.6% |
| 40 | 0.20 | 0.35 | 0.75% | 0.30% | 2.4% |
| 60 | 0.23 | 0.37 | 0.85% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.73 | 0.72 | 0.73 | 0.72 | 0.71 | 0.70 | 0.69 | 0.71 | 0.71 | 0.71 | 0.70 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.33 | 0.14 | 0.21 | -0.28 | 0.33 | 0.14 |
| 2013 | 0.37 | 0.08 | -0.17 | 0.24 | -0.38 | 0.08 | -0.17 |
| 2014 | 0.55 | 0.17 | -0.07 | 0.49 | -0.10 | 0.17 | -0.07 |
| 2015 | 2.10 | 1.62 | 1.49 | 1.66 | 1.34 | 1.62 | 1.49 |
| 2016 | -0.09 | -1.14 | -1.28 | -1.10 | -1.52 | -1.14 | -1.28 |
| 2017 | 1.06 | 1.07 | 0.90 | 1.06 | 0.61 | 1.07 | 0.90 |
| 2018 | 1.01 | 0.30 | 0.15 | 0.67 | 0.28 | 0.30 | 0.15 |
| 2019 | 0.07 | -0.29 | -0.42 | -0.56 | -0.91 | -0.29 | -0.42 |
| 2020 | 0.94 | 0.44 | 0.33 | -0.04 | -0.28 | 0.44 | 0.33 |
| 2021 | 1.07 | 1.16 | 1.02 | 1.19 | 0.78 | 1.16 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -65% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.39% against 1.40%).
- Against the market: long side 0.79% a year (Sharpe 0.39), short side 0.61% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 8.66%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.21% | 0.18 | 0.32 |
| mid | 60% | 0.83% | 0.51 | 0.34 |
| high | 25% | 0.35% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.045% | 3.2% | 989 |
| AXSM@2015-11-19 | AXSM | 0.041% | 3.0% | 695 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.8% | 1340 |
| SDRL@2010-04-15 | SDRL | 0.037% | 2.7% | 1151 |
| AMC@2013-12-18 | AMC | -0.037% | -2.7% | 1487 |
| GNRC@2010-02-11 | GNRC | 0.035% | 2.5% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.034% | 2.5% | 442 |
| GME@2004-01-02 | GME | -0.034% | -2.4% | 2285 |
| AR@2013-10-10 | AR | 0.033% | 2.4% | 1386 |
| INHX@2004-06-04 |  | 0.031% | 2.2% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00213 | 140.1% | 0.2983% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2308% | 1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00229 | -81.2% | -0.1862% | -1.3% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00187 | 87.3% | 0.1633% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00153 | 97.6% | -0.1493% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00073 | 199.7% | 0.1452% | 1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00141 | 101.1% | 0.1428% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00198 | 70.5% | 0.1397% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1367% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1330% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -91% of the gross P&L (13% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.32% against 1.35%).
- Against the market: long side 0.89% a year (Sharpe 0.43), short side 0.46% (Sharpe 0.24; positive = its names lagged the market); long share 66%. Raw: long 8.75%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.32 |
| mid | 67% | 0.91% | 0.56 | 0.34 |
| high | 29% | 0.39% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.039% | 2.9% | 1257 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.8% | 989 |
| LL@2007-11-09 | LL | 0.037% | 2.7% | 2075 |
| SHOP@2015-05-21 | SHOP | 0.034% | 2.5% | 1340 |
| AXSM@2015-11-19 | AXSM | 0.034% | 2.5% | 695 |
| AEGR@2010-10-22 | AEGR | 0.033% | 2.5% | 817 |
| SDRL@2010-04-15 | SDRL | 0.033% | 2.4% | 1151 |
| CCw@2015-06-19 | CC | 0.033% | 2.4% | 1320 |
| SCST@2004-01-02 | SAIA | 0.032% | 2.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.031% | -2.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2450% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00174 | 140.1% | 0.2435% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00137 | 145.0% | 0.1983% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00151 | 130.0% | -0.1965% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00194 | -81.2% | -0.1576% | -1.2% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1570% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1409% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00143 | 97.6% | -0.1395% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00069 | 199.7% | 0.1369% | 1.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00186 | 69.6% | 0.1293% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.79 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **7,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
