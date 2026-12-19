# r2_pa59_ll_overnight_peer_gap__1530_mkt

PA59 at 15:30, market + style.

Family PX-A, catalogue idea PA59; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.60 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.91 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 28.8% |
| cost-model cost a year | 9.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 1.11% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 93% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.58 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.27 |
| residual Sharpe after momentum and reversal | 0.60 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.60 |
| rank IC x 100 | 0.62 | 0.59 |
| IC t-stat | 3.44 | 2.73 |
| P&L t-stat, gross, unsmoothed | 1.68 | 0.79 |
| Sharpe, gross, best-net half-life | 0.58 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.19 |
| best-net half-life | 20 | 40 |
| style R² | 0.67 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.60** | -0.04 | 0.73 | 0.66 |
| unsmoothed (h0) | 0.60 | 0.39 | 0.02 | 0.21 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.05 | -0.10 | 0.07 | 0.23 | -0.32 | -0.68 | -0.08 | -0.28 | 0.19 | 0.30 | 0.19 | 0.21 | -0.04 | 0.67 | -1.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.68 | 0.60 | -15.02% | 16.68% | 132.4% |
| 2 | -1.69 | 0.86 | -6.86% | 10.11% | 80.2% |
| 5 | -0.83 | 0.87 | -3.50% | 6.92% | 54.9% |
| 10 | -0.47 | 0.79 | -1.97% | 5.04% | 40.0% |
| 20 | -0.36 | 0.58 | -1.48% | 3.63% | 28.8% |
| 40 | -0.39 | 0.30 | -1.62% | 2.63% | 20.8% |
| 60 | -0.44 | 0.14 | -1.87% | 2.20% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | -0.07 | -0.05 | 0.15 | -0.19 | -0.12 | -0.00 | -0.02 | -0.05 | -0.20 | -0.12 | 0.08 | 0.04 | 0.09 | -0.12 | -0.11 | 0.12 | -0.06 | -0.09 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.46 | -2.04 | 0.33 | -10.17 | 1.66 | 0.10 |
| 2013 | 0.08 | 1.37 | -2.79 | -0.20 | -10.73 | 0.26 | -1.57 |
| 2014 | 0.71 | -0.12 | -2.32 | 0.37 | -6.99 | -0.60 | -1.64 |
| 2015 | 0.91 | 0.50 | -1.95 | 1.14 | -5.89 | -0.56 | -1.69 |
| 2016 | 1.38 | 1.50 | -0.84 | 1.99 | -3.67 | 1.84 | 0.53 |
| 2017 | 1.09 | 1.02 | -2.11 | 1.50 | -6.57 | 0.63 | -0.86 |
| 2018 | 0.32 | 1.55 | -1.47 | 1.21 | -7.12 | 0.36 | -1.08 |
| 2019 | 0.46 | 0.18 | -2.35 | -0.31 | -7.66 | 1.01 | -0.32 |
| 2020 | 0.61 | 1.61 | 0.89 | 0.28 | -2.09 | 1.05 | 0.63 |
| 2021 | 0.55 | 0.59 | -0.95 | 0.70 | -4.15 | 0.58 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.72% against 3.67%).
- Against the market: long side 1.89% a year (Sharpe 0.82), short side 1.78% (Sharpe 0.86; positive = its names lagged the market); long share 52%. Raw: long 9.76%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.20% | 0.74 | 0.32 |
| mid | 34% | 1.26% | 0.81 | 0.34 |
| high | 33% | 1.20% | 0.74 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SUPN@2012-05-01 | SUPN | 0.034% | 0.9% | 1509 |
| TGI@2004-01-02 | TGI | 0.033% | 0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.031% | 0.8% | 2160 |
| CWH@2016-10-07 | CWH | -0.031% | -0.8% | 942 |
| CWEI@2004-01-02 |  | -0.031% | -0.8% | 1340 |
| MW@2004-01-02 | TLRD | -0.029% | -0.8% | 1942 |
| TDW@2004-01-02 | TDW | -0.029% | -0.8% | 1336 |
| GLNG@2004-01-02 | GLNG | 0.028% | 0.8% | 2517 |
| LRN@2007-12-13 | LRN | -0.026% | -0.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.7% | 1908 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2174% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00161 | 130.4% | 0.2097% | 0.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00190 | 103.9% | -0.1976% | -0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00159 | 96.0% | -0.1527% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00127 | 112.4% | -0.1432% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1412% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1363% | -0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00232 | -58.4% | -0.1357% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1326% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1207% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -19% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.98% against 1.91%).
- Against the market: long side 0.60% a year (Sharpe 0.35), short side 1.31% (Sharpe 0.80; positive = its names lagged the market); long share 31%. Raw: long 8.48%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.61% | 1.19 | 0.32 |
| mid | 13% | 0.24% | 0.18 | 0.34 |
| high | 3% | 0.07% | 0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.035% | 1.8% | 2517 |
| MBI@2004-01-02 | MBI | -0.031% | -1.6% | 2517 |
| Z@2011-07-20 | Z | -0.030% | -1.5% | 2192 |
| ASPS@2009-08-10 | ASPS | -0.027% | -1.4% | 2039 |
| TDW@2004-01-02 | TDW | -0.027% | -1.4% | 1336 |
| BAS@2005-12-09 | BAS | -0.026% | -1.4% | 1255 |
| BCEI@2011-12-15 |  | -0.026% | -1.3% | 1295 |
| HNI@2004-01-02 | HNI | 0.025% | 1.3% | 2517 |
| IGT@2004-01-02 | IGT | 0.025% | 1.3% | 2517 |
| TMSTw@2014-06-19 | TMST | 0.024% | 1.3% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2454% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1939% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00139 | 108.0% | 0.1506% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00110 | 130.0% | -0.1426% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1380% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1308% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1127% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00086 | 124.5% | 0.1076% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1054% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00115 | -86.4% | 0.0996% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | 0.34 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **87,649**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
