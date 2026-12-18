# r2_pa25_cluster_rel_rev__1530_c4

(b) with the partial day t and clusters of ~4.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.36 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.42 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.60% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.00 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.00 |
| residual Sharpe after momentum and reversal | 1.36 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.04 |
| rank IC x 100 | 0.37 | 0.35 |
| IC t-stat | 3.14 | 2.69 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.69 |
| Sharpe, gross, best-net half-life | 0.69 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.10 |
| best-net half-life | 40 | 60 |
| style R² | 0.63 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.36 | **1.36** | -0.08 | 0.55 | 0.67 |
| unsmoothed (h0) | 1.27 | 1.10 | 0.01 | 0.60 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.32 | -0.04 | -0.08 | 0.05 | 0.19 | -0.61 | -0.36 | -0.22 | -0.29 | 0.27 | 0.36 | 0.25 | 0.27 | -0.14 | 0.63 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 1.27 | -4.53% | 7.74% | 61.4% |
| 2 | -0.42 | 1.28 | -1.16% | 4.42% | 35.1% |
| 5 | -0.02 | 1.36 | -0.05% | 3.29% | 26.1% |
| 10 | 0.04 | 1.22 | 0.10% | 2.61% | 20.7% |
| 20 | 0.07 | 0.94 | 0.17% | 1.82% | 14.5% |
| 40 | 0.10 | 0.69 | 0.24% | 1.21% | 9.6% |
| 60 | 0.08 | 0.56 | 0.21% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.07 | 0.07 | 0.07 | 0.03 | 0.04 | 0.00 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 | 0.02 | 0.03 | 0.05 | 0.07 | 0.10 | -0.02 | -0.15 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.69 | 0.25 | 2.12 | -3.84 | 2.04 | 1.33 |
| 2013 | 0.65 | 1.94 | -0.92 | 2.85 | -3.84 | 1.23 | 0.41 |
| 2014 | 0.31 | -0.26 | -2.21 | 0.38 | -4.31 | -0.67 | -1.37 |
| 2015 | 0.59 | 0.70 | -1.16 | 2.11 | -2.47 | -0.80 | -1.34 |
| 2016 | 0.18 | 1.71 | -0.48 | 1.21 | -3.37 | 1.96 | 1.22 |
| 2017 | 0.60 | 2.31 | -0.26 | 2.41 | -3.77 | 0.99 | 0.17 |
| 2018 | 0.19 | 1.93 | -0.44 | 1.37 | -4.02 | -0.23 | -0.95 |
| 2019 | -0.11 | 1.36 | -0.67 | -0.18 | -5.03 | 0.60 | -0.08 |
| 2020 | 0.88 | 1.98 | 1.39 | 2.17 | 0.97 | 1.08 | 0.74 |
| 2021 | -0.06 | 1.61 | 0.32 | 0.79 | -2.16 | 1.14 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.36

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 3.51% against 3.49%).
- Against the market: long side 1.89% a year (Sharpe 1.19), short side 1.60% (Sharpe 1.17; positive = its names lagged the market); long share 54%. Raw: long 9.77%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.77% | 0.72 | 0.29 |
| mid | 39% | 1.36% | 1.17 | 0.34 |
| high | 39% | 1.36% | 1.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.048% | -1.4% | 933 |
| GLNG@2004-01-02 | GLNG | 0.047% | 1.4% | 1530 |
| UAUA@2006-02-02 | UAL | 0.045% | 1.3% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.044% | -1.2% | 135 |
| SM@2004-01-02 | SM | -0.043% | -1.2% | 1847 |
| PLUG@2004-01-02 | PLUG | -0.036% | -1.0% | 406 |
| WLT@2004-01-02 | WLT | -0.036% | -1.0% | 667 |
| WOR@2004-01-02 | WOR | -0.033% | -0.9% | 2229 |
| QURE@2014-02-05 | QURE | -0.032% | -0.9% | 455 |
| AMC@2013-12-18 | AMC | -0.032% | -0.9% | 1328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00247 | 95.1% | -0.2344% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00208 | 109.7% | 0.2278% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00167 | 120.1% | -0.2001% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00190 | 95.2% | -0.1810% | -0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00240 | 74.6% | 0.1790% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1682% | 0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00171 | -89.9% | 0.1540% | 0.4% | yes |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00239 | -63.6% | 0.1518% | 0.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00208 | 71.6% | -0.1485% | -0.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00253 | 57.0% | -0.1439% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 3.44% against 3.46%).
- Against the market: long side 1.75% a year (Sharpe 1.03), short side 1.71% (Sharpe 1.14; positive = its names lagged the market); long share 51%. Raw: long 9.63%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.25% | 1.16 | 0.27 |
| mid | 34% | 1.17% | 0.97 | 0.34 |
| high | 30% | 1.04% | 0.89 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.044% | -1.3% | 1290 |
| CWEI@2004-01-02 | CWEI | -0.042% | -1.2% | 803 |
| PAAS@2004-01-02 | PAAS | 0.042% | 1.2% | 2454 |
| GLNG@2004-01-02 | GLNG | 0.042% | 1.2% | 1320 |
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 1656 |
| PLUG@2004-01-02 | PLUG | -0.033% | -1.0% | 396 |
| UAUA@2006-02-02 | UAL | 0.033% | 0.9% | 2517 |
| WYNw@2006-07-19 | TNL | 0.033% | 0.9% | 2343 |
| XHR@2015-02-04 | XHR | 0.032% | 0.9% | 1407 |
| DVN@2004-01-02 | DVN | -0.032% | -0.9% | 1898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00182 | 109.7% | 0.1994% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00196 | 95.2% | -0.1870% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00190 | 95.1% | -0.1806% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00132 | 119.6% | 0.1580% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00118 | 124.5% | 0.1470% | 0.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00251 | -57.8% | 0.1450% | 0.4% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00216 | 53.0% | 0.1142% | 0.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00128 | 86.9% | 0.1114% | 0.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00141 | 78.7% | -0.1109% | -0.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00129 | -81.4% | -0.1053% | -0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.30 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **47,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
