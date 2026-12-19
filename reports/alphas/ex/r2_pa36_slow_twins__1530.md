# r2_pa36_slow_twins__1530

PA36 with the gap ending at 15:30 of t: the last 4 full sessions plus the partial day (same beta and sd).

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.18 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.30 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 1.65% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.94 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 0.94 |
| residual Sharpe after momentum and reversal | 1.18 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 0.97 |
| rank IC x 100 | 0.48 | 0.49 |
| IC t-stat | 3.41 | 3.04 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.58 |
| Sharpe, gross, best-net half-life | 1.02 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.15 |
| best-net half-life | 20 | 40 |
| style R² | 0.54 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.26 | **1.18** | -0.08 | 0.59 | 0.66 |
| unsmoothed (h0) | 1.25 | 1.03 | 0.02 | 0.59 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.31 | 0.01 | -0.09 | 0.06 | 0.21 | -0.40 | -0.52 | -0.08 | -0.28 | 0.19 | 0.29 | 0.18 | 0.20 | -0.07 | 0.54 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 1.25 | -4.76% | 7.93% | 62.9% |
| 2 | -0.42 | 1.20 | -1.20% | 4.39% | 34.8% |
| 5 | 0.01 | 1.26 | 0.02% | 3.21% | 25.4% |
| 10 | 0.11 | 1.15 | 0.28% | 2.51% | 19.9% |
| 20 | 0.20 | 1.02 | 0.52% | 1.85% | 14.7% |
| 40 | 0.20 | 0.80 | 0.51% | 1.30% | 10.3% |
| 60 | 0.17 | 0.67 | 0.46% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.19 | 0.18 | 0.16 | 0.17 | 0.09 | 0.05 | 0.07 | 0.05 | 0.06 | 0.10 | 0.03 | 0.03 | -0.03 | -0.07 | -0.06 | -0.04 | -0.13 | -0.21 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 2.46 | 0.28 | 1.75 | -3.57 | 2.80 | 1.61 |
| 2013 | 0.62 | 1.03 | -1.29 | 2.06 | -4.39 | 0.40 | -0.85 |
| 2014 | 0.36 | -0.39 | -2.14 | 0.16 | -4.41 | -0.35 | -1.38 |
| 2015 | 0.77 | -0.08 | -1.54 | 0.92 | -2.92 | -1.25 | -2.08 |
| 2016 | 0.16 | 0.97 | -0.64 | 0.60 | -2.87 | 1.00 | 0.02 |
| 2017 | 0.59 | 3.34 | 0.97 | 2.48 | -3.12 | 1.75 | 0.49 |
| 2018 | 0.14 | 0.63 | -1.39 | 0.58 | -4.30 | 0.27 | -0.83 |
| 2019 | 0.11 | 2.36 | 0.37 | 0.47 | -4.41 | 2.53 | 1.30 |
| 2020 | 1.30 | 2.27 | 1.69 | 2.88 | 1.49 | 2.28 | 1.85 |
| 2021 | 0.05 | 1.28 | 0.24 | 0.65 | -1.76 | 0.99 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.26

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 3.49% against 3.47%).
- Against the market: long side 1.40% a year (Sharpe 0.64), short side 2.09% (Sharpe 1.08; positive = its names lagged the market); long share 40%. Raw: long 9.26%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.75% | 0.75 | 0.22 |
| mid | 40% | 1.39% | 1.18 | 0.32 |
| high | 38% | 1.34% | 0.81 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.064% | -1.9% | 893 |
| FSLR@2006-11-17 | FSLR | -0.060% | -1.7% | 2231 |
| UAUA@2006-02-02 | UAL | 0.052% | 1.5% | 2517 |
| CWEI@2004-01-02 |  | -0.050% | -1.4% | 949 |
| PDC@2004-01-05 | PES | 0.046% | 1.3% | 730 |
| MTDR@2012-02-02 | MTDR | -0.046% | -1.3% | 1676 |
| X@2004-01-02 | X | -0.045% | -1.3% | 2506 |
| BAS@2005-12-09 | BAS | 0.045% | 1.3% | 1223 |
| WLT@2004-01-02 | WLT | -0.044% | -1.3% | 667 |
| MLHR@2004-01-02 | MLKN | 0.041% | 1.2% | 2261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00392 | 112.4% | -0.4403% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00301 | -84.5% | 0.2546% | 0.7% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00327 | 71.5% | 0.2335% | 0.7% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00566 | 40.4% | 0.2287% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00205 | 108.0% | -0.2218% | -0.6% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00384 | 55.9% | -0.2147% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00286 | 74.6% | 0.2133% | 0.6% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00340 | 61.9% | -0.2105% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00158 | 124.5% | 0.1971% | 0.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00256 | -75.9% | 0.1941% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 3.42% against 3.42%).
- Against the market: long side 0.98% a year (Sharpe 0.46), short side 2.43% (Sharpe 1.14; positive = its names lagged the market); long share 29%. Raw: long 8.87%, short -5.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.18% | 1.16 | 0.21 |
| mid | 37% | 1.25% | 1.04 | 0.32 |
| high | 29% | 0.98% | 0.62 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.064% | -1.9% | 895 |
| BTE@2006-03-27 | BTE | -0.059% | -1.7% | 849 |
| PDC@2004-01-05 | PES | 0.058% | 1.7% | 707 |
| SABR@2014-04-17 | SABR | 0.054% | 1.6% | 480 |
| WFT@2004-01-02 | WFT | 0.049% | 1.4% | 1276 |
| CNC@2004-01-02 | CNC | 0.049% | 1.4% | 2205 |
| CRUS@2004-01-02 | CRUS | 0.045% | 1.3% | 1589 |
| BZH@2004-01-02 | BZH | 0.042% | 1.2% | 2202 |
| CLF@2004-01-02 | CLF | -0.041% | -1.2% | 1940 |
| TXRH@2004-10-05 | TXRH | 0.041% | 1.2% | 2183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00309 | 71.5% | 0.2207% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00172 | 119.6% | 0.2054% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00241 | -81.4% | -0.1958% | -0.6% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00205 | -86.4% | 0.1772% | 0.5% | yes |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00283 | 61.9% | 0.1752% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00182 | 92.6% | 0.1690% | 0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00200 | -84.5% | 0.1690% | 0.5% | yes |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00296 | 55.9% | -0.1658% | -0.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00339 | -44.4% | 0.1507% | 0.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00284 | -52.4% | -0.1488% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.31 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **78,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
