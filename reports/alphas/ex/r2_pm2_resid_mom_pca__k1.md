# r2_pm2_resid_mom_pca__k1

Main with 1 PCA factor (bridge to PM1: market only).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.09 |
| residual Sharpe after momentum and reversal | 0.13 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.12 |
| rank IC x 100 | 0.88 | 1.01 |
| IC t-stat | 4.40 | 3.82 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.29 |
| Sharpe, gross, best-net half-life | 0.40 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.13** | 0.86 | -0.00 | 0.89 |
| unsmoothed (h0) | 0.37 | 0.02 | 0.92 | -0.01 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.18 | -0.00 | -0.03 | 0.02 | 0.91 | -0.00 | 0.47 | 0.11 | -0.30 | -0.38 | -0.30 | -0.20 | 0.33 | 0.88 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.37 | 0.11% | 1.23% | 9.8% |
| 2 | 0.17 | 0.37 | 0.73% | 0.60% | 4.7% |
| 5 | 0.20 | 0.37 | 0.87% | 0.45% | 3.5% |
| 10 | 0.21 | 0.36 | 0.89% | 0.37% | 3.0% |
| 20 | 0.21 | 0.35 | 0.89% | 0.33% | 2.6% |
| 40 | 0.24 | 0.37 | 0.98% | 0.30% | 2.4% |
| 60 | 0.27 | 0.40 | 1.10% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.85 | 0.84 | 0.84 | 0.84 | 0.82 | 0.81 | 0.81 | 0.82 | 0.82 | 0.82 | 0.80 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.28 | 0.10 | 0.14 | -0.33 | 0.28 | 0.10 |
| 2013 | 0.60 | 0.73 | 0.53 | 0.77 | 0.23 | 0.73 | 0.53 |
| 2014 | 0.64 | 0.24 | 0.03 | 0.55 | 0.02 | 0.24 | 0.03 |
| 2015 | 2.28 | 1.57 | 1.46 | 1.50 | 1.21 | 1.57 | 1.46 |
| 2016 | -0.20 | -1.50 | -1.63 | -1.33 | -1.74 | -1.50 | -1.63 |
| 2017 | 1.07 | 0.91 | 0.75 | 0.95 | 0.54 | 0.91 | 0.75 |
| 2018 | 1.10 | 0.43 | 0.28 | 0.77 | 0.41 | 0.43 | 0.28 |
| 2019 | 0.17 | -0.31 | -0.43 | -0.55 | -0.88 | -0.31 | -0.43 |
| 2020 | 1.32 | 0.63 | 0.53 | 0.18 | -0.03 | 0.63 | 0.53 |
| 2021 | 1.23 | 1.03 | 0.91 | 1.00 | 0.63 | 1.03 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -65% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.67% against 1.65%).
- Against the market: long side 0.91% a year (Sharpe 0.40), short side 0.74% (Sharpe 0.37; positive = its names lagged the market); long share 55%. Raw: long 8.75%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.09 | 0.32 |
| mid | 59% | 0.98% | 0.56 | 0.34 |
| high | 35% | 0.57% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.054% | 3.2% | 695 |
| SHOP@2015-05-21 | SHOP | 0.043% | 2.6% | 1251 |
| SDRL@2010-04-15 | SDRL | 0.040% | 2.4% | 1151 |
| AMC@2013-12-18 | AMC | -0.038% | -2.3% | 1398 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.3% | 989 |
| INHX@2004-06-04 |  | 0.036% | 2.2% | 40 |
| BLDP@2004-01-02 | BLDP | 0.036% | 2.2% | 525 |
| ARWR@2004-09-03 | ARWR | 0.036% | 2.2% | 1429 |
| AMD@2004-01-02 | AMD | 0.035% | 2.1% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00248 | 140.1% | 0.3469% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00179 | 145.0% | 0.2601% | 1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00214 | 87.3% | 0.1871% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00261 | 70.5% | 0.1843% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00176 | 101.1% | 0.1781% | 1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00175 | 97.6% | -0.1709% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00208 | -81.2% | -0.1685% | -1.0% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00186 | 87.7% | -0.1630% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00077 | 199.7% | 0.1536% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1324% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -83% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.56% against 1.59%).
- Against the market: long side 1.04% a year (Sharpe 0.45), short side 0.55% (Sharpe 0.26; positive = its names lagged the market); long share 65%. Raw: long 8.88%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.02 | 0.32 |
| mid | 65% | 1.03% | 0.60 | 0.34 |
| high | 36% | 0.58% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.044% | 2.8% | 695 |
| SHOP@2015-05-21 | SHOP | 0.037% | 2.3% | 1251 |
| TROX@2012-06-18 | TROX | 0.036% | 2.3% | 1502 |
| ARIA@2004-01-02 |  | 0.035% | 2.2% | 1257 |
| LL@2007-11-09 | LL | 0.034% | 2.1% | 2075 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.1% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.033% | 2.1% | 1151 |
| TCK@2006-06-29 | TECK | 0.032% | 2.0% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.0% | 1650 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00200 | 140.1% | 0.2799% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 230.9% | -0.2587% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00158 | 145.0% | 0.2291% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00146 | 130.0% | -0.1903% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00174 | 97.6% | -0.1698% | -1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00209 | 70.5% | 0.1472% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00177 | -81.2% | -0.1440% | -0.9% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00204 | 69.6% | 0.1420% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00162 | 87.3% | 0.1416% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1398% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.88 | 1.22 |

## Trials

Trials in this window, every evaluation counted: **3,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
