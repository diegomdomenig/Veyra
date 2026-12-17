# r2_pm1_resid_mom_beta__etf

Residual on SPY and the sector SPDR, loadings fitted.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 13% / 28% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0079 / 4.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.06 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.06 |
| residual Sharpe after momentum and reversal | -0.18 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.06 |
| rank IC x 100 | 0.79 | 0.89 |
| IC t-stat | 4.14 | 3.51 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.18 |
| Sharpe, gross, best-net half-life | 0.31 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **-0.18** | 0.81 | 0.02 | 0.89 |
| unsmoothed (h0) | 0.30 | -0.34 | 0.87 | 0.00 | 0.95 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.19 | -0.02 | -0.02 | 0.03 | 0.91 | -0.02 | 0.45 | 0.11 | -0.29 | -0.38 | -0.30 | -0.20 | 0.34 | 0.88 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.30 | -0.27% | 1.23% | 9.8% |
| 2 | 0.07 | 0.28 | 0.27% | 0.60% | 4.8% |
| 5 | 0.10 | 0.28 | 0.42% | 0.45% | 3.6% |
| 10 | 0.12 | 0.27 | 0.47% | 0.38% | 3.0% |
| 20 | 0.11 | 0.26 | 0.43% | 0.33% | 2.6% |
| 40 | 0.13 | 0.27 | 0.50% | 0.31% | 2.5% |
| 60 | 0.17 | 0.31 | 0.66% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.77 | 0.77 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.75 | 0.75 | 0.73 | 0.71 | 0.71 | 0.73 | 0.72 | 0.73 | 0.71 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 0.16 | -0.02 | 0.07 | -0.40 | 0.16 | -0.02 |
| 2013 | 0.54 | 0.60 | 0.38 | 0.68 | 0.11 | 0.60 | 0.38 |
| 2014 | 0.64 | 0.19 | -0.03 | 0.45 | -0.10 | 0.19 | -0.03 |
| 2015 | 2.22 | 1.65 | 1.53 | 1.60 | 1.29 | 1.65 | 1.53 |
| 2016 | -0.29 | -1.48 | -1.62 | -1.40 | -1.82 | -1.48 | -1.62 |
| 2017 | 1.03 | 0.89 | 0.72 | 1.16 | 0.72 | 0.89 | 0.72 |
| 2018 | 1.06 | 0.37 | 0.21 | 0.73 | 0.34 | 0.37 | 0.21 |
| 2019 | 0.08 | -0.38 | -0.50 | -0.72 | -1.07 | -0.38 | -0.50 |
| 2020 | 0.93 | 0.29 | 0.18 | -0.05 | -0.28 | 0.29 | 0.18 |
| 2021 | 1.11 | 0.96 | 0.82 | 0.93 | 0.54 | 0.96 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -73% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.20% against 1.21%).
- Against the market: long side 0.65% a year (Sharpe 0.30), short side 0.56% (Sharpe 0.29; positive = its names lagged the market); long share 54%. Raw: long 8.49%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.31 |
| mid | 64% | 0.77% | 0.48 | 0.33 |
| high | 33% | 0.40% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.055% | 4.5% | 559 |
| SHOP@2015-05-21 | SHOP | 0.050% | 4.1% | 1340 |
| ENPH@2012-03-30 | ENPH | 0.049% | 4.0% | 947 |
| AMC@2013-12-18 | AMC | -0.038% | -3.2% | 1351 |
| OMI@2004-01-02 | OMI | 0.037% | 3.1% | 2367 |
| SDRL@2010-04-15 | SDRL | 0.036% | 3.0% | 1151 |
| BLDP@2004-01-02 | BLDP | 0.036% | 3.0% | 525 |
| NVDA@2004-01-02 | NVDA | 0.036% | 3.0% | 2517 |
| ARWR@2004-09-03 | ARWR | 0.036% | 3.0% | 1293 |
| TGTX@2013-05-30 | TGTX | 0.036% | 2.9% | 1422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00240 | 140.1% | 0.3362% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00189 | 145.0% | 0.2742% | 2.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00238 | 101.1% | 0.2406% | 2.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00108 | 188.8% | 0.2043% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00107 | 170.8% | -0.1820% | -1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00206 | 87.3% | 0.1795% | 1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00178 | 97.6% | -0.1739% | -1.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00244 | 70.5% | 0.1720% | 1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00195 | 87.7% | -0.1708% | -1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00194 | -81.2% | -0.1574% | -1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -104% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.18% against 1.21%).
- Against the market: long side 0.87% a year (Sharpe 0.41), short side 0.34% (Sharpe 0.17; positive = its names lagged the market); long share 72%. Raw: long 8.71%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.04 | 0.30 |
| mid | 70% | 0.85% | 0.54 | 0.34 |
| high | 34% | 0.41% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.044% | 3.7% | 1340 |
| ENPH@2012-03-30 | ENPH | 0.043% | 3.6% | 827 |
| NVDA@2004-01-02 | NVDA | 0.041% | 3.4% | 2517 |
| ARIA@2004-01-02 |  | 0.040% | 3.3% | 1257 |
| TGTX@2013-05-30 | TGTX | 0.038% | 3.2% | 1302 |
| LL@2007-11-09 | LL | 0.036% | 3.0% | 2075 |
| TROX@2012-06-18 | TROX | 0.033% | 2.7% | 1333 |
| ARWR@2004-09-03 | ARWR | 0.033% | 2.7% | 1173 |
| GNRC@2010-02-11 | GNRC | 0.032% | 2.7% | 2261 |
| SDRL@2010-04-15 | SDRL | 0.032% | 2.6% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00206 | 140.1% | 0.2884% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00174 | 145.0% | 0.2526% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2251% | -1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00164 | 130.0% | -0.2134% | -1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00185 | 97.6% | -0.1807% | -1.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00204 | 69.6% | 0.1418% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1398% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00170 | -81.2% | -0.1378% | -1.1% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00157 | 87.3% | 0.1369% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00164 | 83.0% | -0.1361% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.82 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **1,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
