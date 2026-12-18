# r2_pm2_resid_mom_pca__k1

Main with 1 PCA factor (bridge to PM1: market only).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.09 |
| residual Sharpe after momentum and reversal | 0.13 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.12 |
| rank IC x 100 | 0.86 | 0.98 |
| IC t-stat | 4.34 | 3.77 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.28 |
| Sharpe, gross, best-net half-life | 0.40 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.13** | 0.86 | 0.00 | 0.89 |
| unsmoothed (h0) | 0.37 | 0.05 | 0.93 | -0.01 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.19 | 0.01 | -0.03 | 0.00 | 0.90 | -0.01 | 0.46 | 0.11 | -0.37 | -0.40 | -0.29 | -0.33 | 0.31 | 0.88 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.37 | 0.12% | 1.23% | 9.8% |
| 2 | 0.17 | 0.37 | 0.74% | 0.60% | 4.8% |
| 5 | 0.21 | 0.37 | 0.87% | 0.45% | 3.6% |
| 10 | 0.21 | 0.36 | 0.90% | 0.38% | 3.0% |
| 20 | 0.22 | 0.35 | 0.90% | 0.33% | 2.6% |
| 40 | 0.24 | 0.37 | 0.98% | 0.31% | 2.4% |
| 60 | 0.27 | 0.40 | 1.11% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.84 | 0.84 | 0.84 | 0.84 | 0.84 | 0.84 | 0.85 | 0.83 | 0.82 | 0.83 | 0.82 | 0.81 | 0.79 | 0.79 | 0.80 | 0.80 | 0.80 | 0.79 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.29 | 0.11 | 0.13 | -0.34 | 0.29 | 0.11 |
| 2013 | 0.61 | 0.68 | 0.48 | 0.71 | 0.17 | 0.68 | 0.48 |
| 2014 | 0.57 | 0.19 | -0.03 | 0.55 | 0.01 | 0.19 | -0.03 |
| 2015 | 2.30 | 1.62 | 1.51 | 1.56 | 1.28 | 1.62 | 1.51 |
| 2016 | -0.15 | -1.43 | -1.57 | -1.27 | -1.68 | -1.43 | -1.57 |
| 2017 | 1.04 | 0.99 | 0.83 | 0.92 | 0.52 | 0.99 | 0.83 |
| 2018 | 1.09 | 0.42 | 0.27 | 0.77 | 0.40 | 0.42 | 0.27 |
| 2019 | 0.11 | -0.36 | -0.48 | -0.60 | -0.93 | -0.36 | -0.48 |
| 2020 | 1.27 | 0.58 | 0.48 | 0.14 | -0.07 | 0.58 | 0.48 |
| 2021 | 1.20 | 1.10 | 0.97 | 1.08 | 0.71 | 1.10 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.66% against 1.66%).
- Against the market: long side 0.96% a year (Sharpe 0.42), short side 0.70% (Sharpe 0.35; positive = its names lagged the market); long share 58%. Raw: long 8.83%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.15% | 0.13 | 0.32 |
| mid | 57% | 0.95% | 0.54 | 0.34 |
| high | 34% | 0.56% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.053% | 3.2% | 695 |
| PCYC@2004-01-02 |  | 0.043% | 2.6% | 857 |
| SHOP@2015-05-21 | SHOP | 0.042% | 2.6% | 1251 |
| SDRL@2010-04-15 | SDRL | 0.040% | 2.4% | 1151 |
| AMC@2013-12-18 | AMC | -0.039% | -2.4% | 1398 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.3% | 989 |
| ARWR@2004-09-03 | ARWR | 0.036% | 2.2% | 1429 |
| BLDP@2004-01-02 | BLDP | 0.036% | 2.2% | 525 |
| AMD@2004-01-02 | AMD | 0.035% | 2.1% | 1532 |
| INHX@2004-06-04 |  | 0.035% | 2.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00240 | 140.1% | 0.3364% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00182 | 145.0% | 0.2634% | 1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00211 | 87.3% | 0.1842% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00258 | 70.5% | 0.1822% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00175 | 101.1% | 0.1769% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00215 | -81.2% | -0.1745% | -1.1% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00173 | 97.6% | -0.1691% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00188 | 87.7% | -0.1652% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1411% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1336% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -78% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.54% against 1.60%).
- Against the market: long side 1.07% a year (Sharpe 0.46), short side 0.53% (Sharpe 0.25; positive = its names lagged the market); long share 67%. Raw: long 8.93%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.02 | 0.32 |
| mid | 62% | 0.99% | 0.57 | 0.34 |
| high | 37% | 0.59% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.043% | 2.7% | 695 |
| PCYC@2004-01-02 |  | 0.040% | 2.5% | 857 |
| SHOP@2015-05-21 | SHOP | 0.036% | 2.3% | 1251 |
| TROX@2012-06-18 | TROX | 0.035% | 2.2% | 1502 |
| ARIA@2004-01-02 |  | 0.035% | 2.2% | 1257 |
| SDRL@2010-04-15 | SDRL | 0.035% | 2.2% | 1151 |
| LL@2007-11-09 | LL | 0.034% | 2.1% | 2075 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.1% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.0% | 1650 |
| AEGR@2010-10-22 | AEGR | 0.031% | 2.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00194 | 140.1% | 0.2717% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2619% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2309% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00148 | 130.0% | -0.1924% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00172 | 97.6% | -0.1675% | -1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00179 | -81.2% | -0.1457% | -0.9% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00205 | 70.5% | 0.1447% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00162 | 87.3% | 0.1414% | 0.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00203 | 69.6% | 0.1411% | 0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00162 | 83.0% | -0.1347% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.86 | 1.23 |

## Trials

Trials in this window, every evaluation counted: **9,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
