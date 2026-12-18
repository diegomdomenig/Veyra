# r2_pa5_two_level_resid__l0_c4

__l0 (specific leg alone) with clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.36 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.37 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 12.8% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.36% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.06 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 1.17 | 0.95 |
| residual Sharpe after momentum and reversal | 1.36 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.04 |
| rank IC x 100 | 0.13 | 0.12 |
| IC t-stat | 1.12 | 0.90 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.19 |
| Sharpe, gross, best-net half-life | 1.23 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.47 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.39 | **1.36** | -0.14 | 0.38 | 0.45 |
| unsmoothed (h0) | 1.17 | 0.89 | 0.00 | 0.52 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | -0.00 | -0.09 | 0.06 | 0.25 | -0.38 | -0.46 | -0.08 | -0.26 | 0.17 | 0.26 | 0.17 | 0.19 | -0.04 | 0.47 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 1.17 | -5.05% | 7.66% | 60.8% |
| 2 | -0.73 | 1.13 | -1.78% | 4.28% | 33.9% |
| 5 | -0.10 | 1.33 | -0.23% | 3.16% | 25.0% |
| 10 | 0.23 | 1.39 | 0.54% | 2.43% | 19.3% |
| 20 | 0.40 | 1.23 | 0.90% | 1.62% | 12.8% |
| 40 | 0.34 | 1.05 | 0.71% | 1.23% | 9.8% |
| 60 | 0.18 | 0.78 | 0.39% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.04 | 0.10 | 0.08 | 0.14 | 0.18 | 0.17 | 0.09 | 0.07 | 0.07 | 0.08 | 0.07 | 0.10 | 0.16 | 0.07 | -0.09 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.50 | 0.84 | 2.30 | -3.73 | 2.23 | 1.15 |
| 2013 | 0.33 | 1.10 | -0.81 | 1.93 | -5.21 | 1.04 | -0.12 |
| 2014 | -0.20 | 0.62 | -1.04 | -0.55 | -5.90 | 0.26 | -0.79 |
| 2015 | 0.20 | 0.02 | -1.43 | 1.28 | -3.62 | -0.58 | -1.50 |
| 2016 | -0.30 | 2.19 | 0.67 | 0.30 | -4.45 | 2.22 | 1.23 |
| 2017 | 0.42 | 1.32 | -0.41 | 2.87 | -3.45 | 0.63 | -0.49 |
| 2018 | -0.14 | 0.53 | -1.17 | 0.47 | -5.05 | 0.50 | -0.58 |
| 2019 | -0.27 | 2.04 | 0.46 | 0.59 | -4.87 | 2.19 | 1.13 |
| 2020 | 0.59 | 2.04 | 1.51 | 2.19 | 0.88 | 2.18 | 1.75 |
| 2021 | 0.14 | 2.22 | 0.96 | 1.34 | -2.29 | 1.39 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.39

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 3.09% against 3.23%).
- Against the market: long side 1.55% a year (Sharpe 0.86), short side 1.69% (Sharpe 1.07; positive = its names lagged the market); long share 48%. Raw: long 9.42%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.39% | 0.38 | 0.26 |
| mid | 41% | 1.31% | 1.17 | 0.33 |
| high | 47% | 1.53% | 1.30 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.081% | 2.5% | 115 |
| GLNG@2004-01-02 | GLNG | 0.058% | 1.8% | 817 |
| ITMN@2004-01-02 |  | 0.057% | 1.8% | 297 |
| UAUA@2006-02-02 | UAL | 0.050% | 1.6% | 2517 |
| PBF@2012-12-13 | PBF | 0.046% | 1.4% | 1765 |
| CLR@2007-05-15 | CLR | 0.044% | 1.4% | 2156 |
| SPLK@2012-04-19 | SPLK | 0.041% | 1.3% | 1258 |
| VCYT@2013-10-30 | VCYT | 0.040% | 1.2% | 228 |
| BNFT@2013-09-18 | BNFT | -0.039% | -1.2% | 314 |
| SM@2004-01-02 | SM | -0.039% | -1.2% | 1333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00319 | 230.9% | 0.7357% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00355 | 170.8% | 0.6063% | 1.9% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00534 | 53.0% | 0.2829% | 0.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00390 | 59.8% | 0.2333% | 0.7% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | 0.00435 | 47.8% | 0.2080% | 0.6% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00490 | 41.7% | -0.2041% | -0.6% |  |
| 2020-03-16 | MFS@2016-03-04 | WBT | 0.00544 | -33.3% | -0.1810% | -0.6% |  |
| 2020-05-08 | ECPG@2004-01-02 | ECPG | 0.00620 | 29.1% | 0.1803% | 0.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00208 | 83.0% | 0.1723% | 0.5% |  |
| 2021-10-05 | DNJR@2018-03-20 | BTBT | 0.00456 | 36.4% | 0.1659% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.81% against 2.86%).
- Against the market: long side 1.40% a year (Sharpe 0.72), short side 1.46% (Sharpe 0.80; positive = its names lagged the market); long share 49%. Raw: long 9.28%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.45% | 0.46 | 0.22 |
| mid | 34% | 0.99% | 0.83 | 0.33 |
| high | 50% | 1.43% | 1.12 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | -0.053% | -1.8% | 627 |
| PAAS@2004-01-02 | PAAS | 0.051% | 1.8% | 2426 |
| UAUA@2006-02-02 | UAL | 0.049% | 1.7% | 2517 |
| DB@2004-01-02 | DB | -0.048% | -1.7% | 1651 |
| CVI@2007-10-23 | CVI | -0.043% | -1.5% | 2517 |
| GCO@2004-01-02 | GCO | 0.043% | 1.5% | 1130 |
| CLR@2007-05-15 | CLR | 0.042% | 1.5% | 2011 |
| FANG@2012-10-12 | FANG | 0.042% | 1.5% | 1928 |
| SCTY@2012-12-13 |  | -0.042% | -1.5% | 619 |
| CAKE@2004-01-02 | CAKE | 0.041% | 1.4% | 2492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00340 | 53.0% | 0.1799% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00157 | 108.0% | -0.1690% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00189 | 87.0% | 0.1642% | 0.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00251 | 59.8% | 0.1503% | 0.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00207 | 71.5% | 0.1482% | 0.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00283 | -49.7% | 0.1408% | 0.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00253 | 52.9% | 0.1339% | 0.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00211 | -62.2% | -0.1313% | -0.5% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00207 | 62.4% | 0.1290% | 0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00218 | -58.4% | -0.1274% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.05 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **12,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
