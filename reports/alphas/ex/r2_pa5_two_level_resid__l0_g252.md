# r2_pa5_two_level_resid__l0_g252

__l0 with gamma fitted over 252 sessions.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.17 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 1.14% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.89 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.89 |
| residual Sharpe after momentum and reversal | 0.96 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.94 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.20 | -0.09 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.94 |
| Sharpe, gross, best-net half-life | 0.94 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.12 | **0.96** | -0.12 | 0.53 | 0.59 |
| unsmoothed (h0) | 0.98 | 0.64 | -0.01 | 0.60 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.03 | -0.11 | 0.08 | 0.26 | -0.46 | -0.49 | -0.11 | -0.31 | 0.21 | 0.32 | 0.21 | 0.23 | -0.08 | 0.61 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.98 | -5.13% | 7.37% | 58.5% |
| 2 | -0.65 | 1.07 | -1.66% | 4.16% | 33.0% |
| 5 | -0.11 | 1.12 | -0.28% | 2.99% | 23.7% |
| 10 | 0.19 | 1.11 | 0.52% | 2.25% | 17.9% |
| 20 | 0.26 | 0.94 | 0.75% | 1.67% | 13.2% |
| 40 | 0.18 | 0.67 | 0.54% | 1.26% | 10.0% |
| 60 | 0.10 | 0.52 | 0.33% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.00 | 0.04 | -0.01 | -0.03 | -0.04 | 0.01 | 0.05 | 0.09 | 0.10 | 0.09 | 0.06 | 0.04 | -0.00 | -0.05 | -0.02 | -0.12 | -0.22 | -0.19 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.36 | 0.26 | 2.82 | -3.24 | 2.97 | 2.04 |
| 2013 | 0.03 | 1.12 | -1.35 | 1.89 | -5.01 | 0.60 | -0.51 |
| 2014 | -0.07 | 1.79 | -0.22 | 0.49 | -4.59 | 1.23 | 0.11 |
| 2015 | -0.01 | 0.28 | -1.50 | 0.83 | -4.23 | -0.71 | -1.50 |
| 2016 | -0.54 | 2.04 | 0.15 | -0.32 | -5.12 | 2.71 | 1.80 |
| 2017 | 0.30 | 0.77 | -1.70 | 1.63 | -5.03 | 0.36 | -0.75 |
| 2018 | 0.08 | 0.10 | -1.86 | 1.49 | -3.66 | -0.86 | -1.71 |
| 2019 | -0.58 | 0.87 | -1.00 | -0.79 | -6.01 | 1.45 | 0.58 |
| 2020 | 0.24 | 1.46 | 0.95 | 1.75 | 0.53 | 1.30 | 0.99 |
| 2021 | -0.04 | 1.99 | 0.79 | 1.40 | -1.55 | 1.08 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.12

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 3.03% against 2.95%).
- Against the market: long side 1.53% a year (Sharpe 1.04), short side 1.43% (Sharpe 1.06; positive = its names lagged the market); long share 52%. Raw: long 9.40%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.49% | 0.48 | 0.32 |
| mid | 40% | 1.19% | 1.09 | 0.33 |
| high | 43% | 1.27% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 1.2% | 2502 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.1% | 1346 |
| BTE@2006-03-27 | BTE | -0.030% | -1.0% | 943 |
| INSM@2004-01-02 | INSM | 0.029% | 1.0% | 1869 |
| TDSC@2004-01-02 | DDD | -0.029% | -1.0% | 2390 |
| UAUA@2006-02-02 | UAL | 0.029% | 1.0% | 2517 |
| MTW@2004-01-02 | MTW | 0.029% | 1.0% | 2328 |
| X@2004-01-02 | X | -0.026% | -0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 886 |
| INSP@2004-01-02 | BCOR | -0.026% | -0.9% | 2431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1864% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00159 | 112.4% | -0.1788% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00220 | 74.6% | 0.1644% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1527% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1292% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1256% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00125 | 95.1% | -0.1193% | -0.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00169 | 70.5% | -0.1192% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00141 | 83.0% | 0.1173% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1170% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.51% against 2.50%).
- Against the market: long side 1.27% a year (Sharpe 0.92), short side 1.23% (Sharpe 0.92; positive = its names lagged the market); long share 51%. Raw: long 9.15%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.47% | 0.47 | 0.32 |
| mid | 39% | 0.98% | 0.88 | 0.33 |
| high | 42% | 1.04% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.033% | -1.3% | 1338 |
| GCO@2004-01-02 | GCO | 0.030% | 1.2% | 2453 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.2% | 1336 |
| MTW@2004-01-02 | MTW | 0.029% | 1.1% | 2328 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.1% | 876 |
| BAS@2005-12-09 | BAS | 0.028% | 1.1% | 1216 |
| CLF@2004-01-02 | CLF | -0.027% | -1.1% | 1966 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.1% | 2492 |
| TEX@2004-01-02 | TEX | 0.026% | 1.1% | 2517 |
| BZH@2004-01-02 | BZH | 0.026% | 1.0% | 2121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1482% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1398% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1348% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1237% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1142% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1125% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1053% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1023% | -0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00116 | 81.1% | -0.0938% | -0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00111 | -84.5% | 0.0936% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.01 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **11,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
