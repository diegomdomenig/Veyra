# r2_pa5_two_level_resid__c4

PA5 (lambda 0.5) with clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.46** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.40 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.43 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 12.8% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 1.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 1.21 | 0.96 |
| residual Sharpe after momentum and reversal | 1.40 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.43 | 1.09 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.43 | 0.14 |
| P&L t-stat, gross, unsmoothed | 2.95 | 2.35 |
| Sharpe, gross, best-net half-life | 1.30 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.46 | **1.40** | -0.10 | 0.26 | 0.33 |
| unsmoothed (h0) | 1.21 | 0.93 | -0.01 | 0.33 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.25 | 0.01 | -0.09 | 0.05 | 0.22 | -0.33 | -0.40 | -0.08 | -0.22 | 0.13 | 0.22 | 0.13 | 0.16 | -0.01 | 0.36 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 1.21 | -5.66% | 7.67% | 60.8% |
| 2 | -1.23 | 1.21 | -2.28% | 4.28% | 34.0% |
| 5 | -0.46 | 1.37 | -0.86% | 3.16% | 25.1% |
| 10 | 0.01 | 1.46 | 0.01% | 2.43% | 19.3% |
| 20 | 0.27 | 1.30 | 0.50% | 1.62% | 12.8% |
| 40 | 0.18 | 1.03 | 0.32% | 1.23% | 9.8% |
| 60 | 0.15 | 0.83 | 0.28% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.05 | 0.00 | 0.06 | 0.07 | 0.11 | 0.12 | 0.08 | 0.03 | 0.06 | 0.07 | 0.08 | 0.10 | 0.08 | 0.12 | 0.01 | -0.12 | -0.13 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.23 | 0.32 | 2.31 | -4.19 | 1.95 | 0.68 |
| 2013 | 0.25 | 1.12 | -1.13 | 2.08 | -5.88 | 0.97 | -0.43 |
| 2014 | -0.40 | 0.14 | -1.93 | -1.63 | -8.03 | -0.46 | -1.78 |
| 2015 | 0.22 | 0.18 | -1.60 | 1.52 | -4.19 | -0.43 | -1.56 |
| 2016 | -0.41 | 2.18 | 0.52 | -0.06 | -5.74 | 2.25 | 1.13 |
| 2017 | 0.34 | 1.16 | -0.77 | 2.52 | -4.13 | 0.53 | -0.74 |
| 2018 | -0.46 | 0.83 | -1.14 | -0.54 | -6.95 | 1.27 | -0.05 |
| 2019 | -0.15 | 2.03 | 0.32 | 1.66 | -4.18 | 2.26 | 1.10 |
| 2020 | 0.38 | 2.15 | 1.44 | 2.31 | 0.42 | 2.32 | 1.74 |
| 2021 | 0.05 | 2.44 | 0.92 | 1.69 | -2.73 | 1.65 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.46

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.43 (return a year 2.57% against 2.70%).
- Against the market: long side 1.33% a year (Sharpe 0.81), short side 1.37% (Sharpe 0.95; positive = its names lagged the market); long share 49%. Raw: long 9.20%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.44% | 0.46 | 0.26 |
| mid | 39% | 1.05% | 1.08 | 0.33 |
| high | 45% | 1.20% | 1.26 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.087% | 3.2% | 115 |
| SM@2004-01-02 | SM | -0.054% | -2.0% | 1333 |
| TLRY@2018-07-19 | TLRY | 0.052% | 1.9% | 286 |
| PBF@2012-12-13 | PBF | 0.052% | 1.9% | 1765 |
| SPR@2006-11-21 | SPR | -0.047% | -1.7% | 2158 |
| CLR@2007-05-15 | CLR | 0.046% | 1.7% | 2156 |
| SGMS@2004-01-02 | SGMS | 0.046% | 1.7% | 1863 |
| GLNG@2004-01-02 | GLNG | 0.046% | 1.7% | 817 |
| UAUA@2006-02-02 | UAL | 0.043% | 1.6% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.042% | -1.5% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00331 | 230.9% | 0.7647% | 2.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00584 | 53.0% | 0.3092% | 1.1% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00344 | 59.8% | 0.2058% | 0.8% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | 0.00416 | 47.8% | 0.1990% | 0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00218 | -86.4% | -0.1882% | -0.7% | yes |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00449 | 41.7% | -0.1870% | -0.7% |  |
| 2020-03-16 | MFS@2016-03-04 | WBT | 0.00512 | -33.3% | -0.1706% | -0.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00201 | 83.0% | 0.1665% | 0.6% |  |
| 2021-10-29 | DNJR@2018-03-20 | BTBT | 0.00397 | 41.8% | 0.1661% | 0.6% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | 0.00671 | -23.5% | -0.1577% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.19% against 2.26%).
- Against the market: long side 1.04% a year (Sharpe 0.59), short side 1.22% (Sharpe 0.73; positive = its names lagged the market); long share 46%. Raw: long 8.92%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.52% | 0.61 | 0.22 |
| mid | 28% | 0.64% | 0.62 | 0.33 |
| high | 49% | 1.10% | 1.05 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | -0.059% | -2.6% | 627 |
| UNFI@2004-01-02 | UNFI | 0.054% | 2.4% | 1366 |
| UAUA@2006-02-02 | UAL | 0.050% | 2.2% | 2517 |
| DB@2004-01-02 | DB | -0.049% | -2.2% | 1651 |
| TLRY@2018-07-19 | TLRY | 0.046% | 2.1% | 266 |
| CLR@2007-05-15 | CLR | 0.044% | 2.0% | 2011 |
| GCO@2004-01-02 | GCO | 0.044% | 2.0% | 1130 |
| PAAS@2004-01-02 | PAAS | 0.044% | 1.9% | 2426 |
| CCL@2004-01-02 | CCL | 0.043% | 1.9% | 1915 |
| EVR@2006-08-11 | EVR | 0.042% | 1.9% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00350 | 53.0% | 0.1855% | 0.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00248 | -62.2% | -0.1539% | -0.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00285 | 52.9% | 0.1507% | 0.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00219 | 64.9% | 0.1420% | 0.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00237 | 57.0% | 0.1350% | 0.6% |  |
| 2020-03-16 | PENN@2004-01-02 | PENN | -0.00295 | -44.8% | 0.1322% | 0.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00215 | 59.8% | 0.1284% | 0.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00185 | 69.1% | 0.1278% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00113 | 108.0% | -0.1223% | -0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00208 | -58.4% | -0.1214% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.01 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **13,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
