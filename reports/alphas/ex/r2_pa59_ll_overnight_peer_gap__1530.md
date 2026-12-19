# r2_pa59_ll_overnight_peer_gap__1530

PA59 at 15:30: (b x the peers' residual from the close of t-1 to 15:30 of t - the stock's own) / sd; b on full-day residuals.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.79 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.12 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.70 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 20.9% |
| cost-model cost a year | 7.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.69% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.73 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.78 | 0.45 |
| residual Sharpe after momentum and reversal | 0.79 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.76 |
| rank IC x 100 | 0.49 | 0.47 |
| IC t-stat | 3.31 | 2.77 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.38 |
| Sharpe, gross, best-net half-life | 0.51 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.70 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.06 | **0.79** | -0.04 | 0.78 | 0.69 |
| unsmoothed (h0) | 0.78 | 0.51 | 0.03 | 0.26 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.00 | -0.11 | 0.09 | 0.21 | -0.53 | -0.55 | -0.17 | -0.32 | 0.25 | 0.34 | 0.22 | 0.25 | -0.10 | 0.70 | -1.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.73 | 0.78 | -15.05% | 16.86% | 133.8% |
| 2 | -1.98 | 1.04 | -6.75% | 10.04% | 79.7% |
| 5 | -0.96 | 1.06 | -3.36% | 6.85% | 54.3% |
| 10 | -0.51 | 1.01 | -1.76% | 4.98% | 39.6% |
| 20 | -0.35 | 0.80 | -1.18% | 3.60% | 28.6% |
| 40 | -0.34 | 0.51 | -1.16% | 2.63% | 20.9% |
| 60 | -0.39 | 0.34 | -1.31% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | -0.06 | -0.06 | 0.06 | -0.15 | -0.16 | 0.02 | -0.00 | -0.04 | -0.18 | -0.08 | 0.08 | 0.10 | 0.07 | -0.07 | -0.08 | 0.05 | 0.04 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 2.02 | -2.26 | 0.01 | -12.49 | 2.07 | 0.78 |
| 2013 | 0.35 | 2.13 | -3.03 | 0.62 | -12.09 | 0.46 | -1.02 |
| 2014 | 0.64 | 0.26 | -2.71 | 0.69 | -9.21 | -0.52 | -1.68 |
| 2015 | 0.82 | 0.82 | -2.36 | 1.54 | -7.85 | -0.88 | -1.76 |
| 2016 | 1.23 | 2.10 | -0.97 | 2.91 | -4.94 | 2.60 | 1.39 |
| 2017 | 0.72 | 1.38 | -2.96 | 1.73 | -9.71 | 0.37 | -0.94 |
| 2018 | 0.12 | 1.40 | -2.43 | 1.14 | -9.30 | -0.64 | -1.75 |
| 2019 | 0.31 | -0.16 | -3.41 | -0.29 | -9.57 | 0.50 | -0.52 |
| 2020 | 0.50 | 1.94 | 1.09 | 0.68 | -2.18 | 1.03 | 0.62 |
| 2021 | 0.33 | 0.61 | -1.10 | 0.43 | -5.05 | 0.26 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.06

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.79% against 3.74%).
- Against the market: long side 1.99% a year (Sharpe 1.04), short side 1.75% (Sharpe 1.01; positive = its names lagged the market); long share 53%. Raw: long 9.86%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.17% | 0.81 | 0.32 |
| mid | 36% | 1.34% | 1.00 | 0.34 |
| high | 33% | 1.22% | 0.91 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.035% | 0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -0.9% | 1340 |
| SUPN@2012-05-01 | SUPN | 0.034% | 0.9% | 1509 |
| MBI@2004-01-02 | MBI | -0.033% | -0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.029% | 0.8% | 2160 |
| GLNG@2004-01-02 | GLNG | 0.029% | 0.8% | 2517 |
| MW@2004-01-02 | TLRD | -0.029% | -0.8% | 1942 |
| MGNX@2013-10-10 | MGNX | 0.029% | 0.8% | 1385 |
| INSM@2004-01-02 | INSM | 0.027% | 0.7% | 1908 |
| NAV@2004-01-02 | NAV | 0.027% | 0.7% | 2234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00231 | 103.9% | -0.2395% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00158 | 130.4% | 0.2065% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00140 | 119.6% | 0.1679% | 0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00165 | 96.0% | -0.1586% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1485% | 0.4% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.00355 | -39.4% | 0.1396% | 0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00236 | -58.4% | -0.1377% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00121 | 112.4% | -0.1358% | -0.4% |  |
| 2019-05-09 | SAIL@2017-11-17 | SAIL | 0.00439 | -29.6% | -0.1299% | -0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1298% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.10% against 2.06%).
- Against the market: long side 0.79% a year (Sharpe 0.56), short side 1.27% (Sharpe 0.93; positive = its names lagged the market); long share 38%. Raw: long 8.67%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.74% | 1.47 | 0.32 |
| mid | 15% | 0.31% | 0.26 | 0.34 |
| high | 0% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.044% | 2.2% | 2517 |
| MBI@2004-01-02 | MBI | -0.039% | -1.9% | 2517 |
| HNI@2004-01-02 | HNI | 0.031% | 1.5% | 2517 |
| Z@2011-07-20 | Z | -0.030% | -1.5% | 2192 |
| ASPS@2009-08-10 | ASPS | -0.030% | -1.4% | 2039 |
| TMSTw@2014-06-19 | TMST | 0.027% | 1.3% | 1046 |
| IGT@2004-01-02 | IGT | 0.026% | 1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.026% | -1.3% | 1336 |
| BAS@2005-12-09 | BAS | -0.025% | -1.2% | 1255 |
| INCY@2004-01-02 | INCY | -0.025% | -1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2021% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2013% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00160 | 108.0% | 0.1731% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1409% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1348% | -0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00141 | -89.9% | 0.1267% | 0.6% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00127 | 99.8% | 0.1265% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1254% | 0.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00122 | 87.7% | -0.1073% | -0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00119 | 89.7% | -0.1071% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.26 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **87,621**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
