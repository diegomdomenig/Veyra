# r2_pm2_resid_mom_pca__k5

Main with 5 PCA factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.15 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | -0.01 |
| residual Sharpe after momentum and reversal | -0.15 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.06 |
| rank IC x 100 | 0.73 | 0.80 |
| IC t-stat | 4.35 | 3.77 |
| P&L t-stat, gross, unsmoothed | 0.90 | -0.04 |
| Sharpe, gross, best-net half-life | 0.31 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **-0.15** | 0.74 | 0.03 | 0.85 |
| unsmoothed (h0) | 0.27 | -0.31 | 0.80 | 0.01 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.21 | 0.01 | -0.04 | 0.00 | 0.89 | -0.04 | 0.43 | 0.12 | -0.35 | -0.36 | -0.25 | -0.32 | 0.30 | 0.85 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.27 | -0.44% | 1.21% | 9.6% |
| 2 | 0.04 | 0.26 | 0.15% | 0.59% | 4.7% |
| 5 | 0.08 | 0.26 | 0.29% | 0.44% | 3.5% |
| 10 | 0.09 | 0.26 | 0.33% | 0.37% | 2.9% |
| 20 | 0.10 | 0.26 | 0.37% | 0.33% | 2.6% |
| 40 | 0.13 | 0.28 | 0.45% | 0.30% | 2.4% |
| 60 | 0.16 | 0.31 | 0.57% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.71 | 0.71 | 0.70 | 0.70 | 0.70 | 0.71 | 0.70 | 0.69 | 0.68 | 0.69 | 0.68 | 0.67 | 0.66 | 0.65 | 0.66 | 0.66 | 0.66 | 0.65 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.25 | 0.07 | 0.14 | -0.34 | 0.25 | 0.07 |
| 2013 | 0.48 | 0.19 | -0.05 | 0.46 | -0.13 | 0.19 | -0.05 |
| 2014 | 0.54 | 0.11 | -0.13 | 0.39 | -0.22 | 0.11 | -0.13 |
| 2015 | 1.74 | 1.47 | 1.32 | 1.44 | 1.08 | 1.47 | 1.32 |
| 2016 | -0.15 | -1.40 | -1.55 | -1.44 | -1.86 | -1.40 | -1.55 |
| 2017 | 1.11 | 1.29 | 1.12 | 1.21 | 0.76 | 1.29 | 1.12 |
| 2018 | 1.00 | 0.21 | 0.05 | 0.64 | 0.26 | 0.21 | 0.05 |
| 2019 | -0.03 | -0.39 | -0.53 | -0.68 | -1.06 | -0.39 | -0.53 |
| 2020 | 0.92 | 0.17 | 0.06 | -0.23 | -0.47 | 0.17 | 0.06 |
| 2021 | 1.17 | 1.34 | 1.21 | 1.26 | 0.88 | 1.34 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -115% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.13% against 1.12%).
- Against the market: long side 0.67% a year (Sharpe 0.34), short side 0.44% (Sharpe 0.25; positive = its names lagged the market); long share 60%. Raw: long 8.54%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.06 | 0.32 |
| mid | 71% | 0.79% | 0.50 | 0.34 |
| high | 23% | 0.26% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.048% | 4.3% | 695 |
| SHOP@2015-05-21 | SHOP | 0.040% | 3.6% | 1251 |
| SDRL@2010-04-15 | SDRL | 0.038% | 3.4% | 1151 |
| PCYC@2004-01-02 |  | 0.037% | 3.3% | 857 |
| INHX@2004-06-04 |  | 0.034% | 3.1% | 40 |
| ENPH@2012-03-30 | ENPH | 0.034% | 3.1% | 989 |
| ARIA@2004-01-02 |  | 0.034% | 3.0% | 1257 |
| AR@2013-10-10 | AR | 0.033% | 3.0% | 1291 |
| AMC@2013-12-18 | AMC | -0.033% | -3.0% | 1398 |
| BLDP@2004-01-02 | BLDP | 0.033% | 3.0% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00234 | 140.1% | 0.3278% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2557% | 2.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00201 | 87.3% | 0.1755% | 1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00170 | 101.1% | 0.1716% | 1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00206 | -81.2% | -0.1674% | -1.5% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00230 | 70.5% | 0.1623% | 1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00184 | 87.7% | -0.1617% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00162 | 97.6% | -0.1579% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1398% | -1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00126 | 103.9% | 0.1309% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -155% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.99% against 1.02%).
- Against the market: long side 0.75% a year (Sharpe 0.37), short side 0.27% (Sharpe 0.15; positive = its names lagged the market); long share 73%. Raw: long 8.61%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.01 | 0.32 |
| mid | 74% | 0.75% | 0.48 | 0.34 |
| high | 24% | 0.25% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.042% | 4.1% | 1257 |
| AXSM@2015-11-19 | AXSM | 0.039% | 3.9% | 695 |
| SHOP@2015-05-21 | SHOP | 0.035% | 3.5% | 1251 |
| NVDA@2004-01-02 | NVDA | 0.033% | 3.3% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.033% | 3.3% | 1151 |
| PCYC@2004-01-02 |  | 0.033% | 3.2% | 857 |
| LL@2007-11-09 | LL | 0.032% | 3.2% | 2075 |
| PLT@2004-01-02 | POLY | -0.031% | -3.1% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.030% | 3.0% | 817 |
| AR@2013-10-10 | AR | 0.029% | 2.9% | 1291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2644% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2213% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00167 | 130.0% | -0.2171% | -2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2169% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00183 | 83.0% | -0.1515% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00155 | 97.6% | -0.1509% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00174 | -81.2% | -0.1409% | -1.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1387% | -1.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00156 | 87.3% | 0.1361% | 1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00130 | 103.9% | 0.1349% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.77 | 0.96 |

## Trials

Trials in this window, every evaluation counted: **9,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
