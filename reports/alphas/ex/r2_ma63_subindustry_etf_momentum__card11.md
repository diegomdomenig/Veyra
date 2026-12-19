# r2_ma63_subindustry_etf_momentum__card11

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: the card's eleven industry ETFs only (as available).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 23% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | -0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.30 |
| residual Sharpe after momentum and reversal | 0.15 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | -0.15 |
| rank IC x 100 | -0.01 | 0.01 |
| IC t-stat | -0.11 | 0.05 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.91 |
| Sharpe, gross, best-net half-life | 0.19 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **0.15** | 0.18 | -0.07 | 0.22 |
| unsmoothed (h0) | -0.20 | -0.19 | 0.10 | -0.07 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.00 | -0.06 | 0.05 | -0.08 | 0.39 | 0.16 | -0.09 | 0.16 | -0.11 | -0.11 | -0.18 | -0.05 | 0.01 | 0.28 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.20 | -2.56% | 1.92% | 15.2% |
| 2 | -0.70 | -0.12 | -1.37% | 0.87% | 6.9% |
| 5 | -0.52 | -0.07 | -1.00% | 0.61% | 4.8% |
| 10 | -0.44 | -0.06 | -0.83% | 0.48% | 3.8% |
| 20 | -0.34 | 0.01 | -0.62% | 0.39% | 3.1% |
| 40 | -0.20 | 0.12 | -0.37% | 0.33% | 2.6% |
| 60 | -0.12 | 0.19 | -0.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.00 | 0.03 | 0.05 | 0.05 | 0.07 | 0.07 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.06 | 0.08 | 0.05 | 0.05 | 0.03 | 0.03 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | -0.42 | -0.73 | -2.00 | -3.39 | -0.42 | -0.73 |
| 2013 | -0.28 | 0.48 | 0.01 | -1.28 | -2.95 | 0.48 | 0.01 |
| 2014 | -0.18 | -0.58 | -1.05 | -1.06 | -3.42 | -0.58 | -1.05 |
| 2015 | 0.25 | 0.82 | 0.53 | 0.58 | -0.64 | 0.82 | 0.53 |
| 2016 | -0.19 | -0.34 | -0.73 | -0.79 | -2.12 | -0.34 | -0.73 |
| 2017 | 0.37 | 1.31 | 0.93 | 0.79 | -0.76 | 1.31 | 0.93 |
| 2018 | 0.12 | 0.23 | -0.11 | 0.22 | -1.09 | 0.23 | -0.11 |
| 2019 | -0.13 | -0.84 | -1.14 | -0.26 | -1.17 | -0.84 | -1.14 |
| 2020 | -0.00 | 0.45 | 0.16 | -0.64 | -1.32 | 0.45 | 0.16 |
| 2021 | 0.36 | 0.52 | 0.31 | 1.11 | 0.46 | 0.52 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.34% against 0.35%).
- Against the market: long side 0.71% a year (Sharpe 0.56), short side -0.37% (Sharpe -0.28; positive = its names lagged the market); long share 208%. Raw: long 8.58%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.10% | 0.10 | 0.30 |
| mid | -16% | -0.05% | -0.06 | 0.32 |
| high | 88% | 0.31% | 0.30 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVYA@2018-01-17 | AVYA | 0.043% | 12.2% | 438 |
| TRGP@2010-12-07 | TRGP | 0.040% | 11.5% | 2223 |
| GEB@2004-01-02 | INO | -0.037% | -10.6% | 987 |
| COWN@2006-07-13 | COWN | -0.037% | -10.5% | 442 |
| AMPw@2005-09-15 | AMP | 0.034% | 9.8% | 2517 |
| X@2004-01-02 | X | 0.033% | 9.3% | 2517 |
| BYD@2004-01-02 | BYD | 0.033% | 9.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 9.2% | 2331 |
| AIR@2004-01-02 | AIR | -0.030% | -8.7% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.029% | -8.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00150 | 98.0% | 0.1471% | 4.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00162 | 83.0% | -0.1345% | -3.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00126 | 95.2% | 0.1198% | 3.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00137 | -87.3% | -0.1197% | -3.4% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1193% | -3.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1180% | 3.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00096 | 119.6% | -0.1153% | -3.3% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00256 | 41.0% | -0.1050% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00068 | 151.2% | 0.1034% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00058 | 171.6% | -0.0989% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.44% against -0.40%).
- Against the market: long side 0.18% a year (Sharpe 0.14), short side -0.59% (Sharpe -0.42; positive = its names lagged the market); long share -45%. Raw: long 8.05%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.08% | -0.08 | 0.30 |
| mid | 69% | -0.28% | -0.28 | 0.32 |
| high | 11% | -0.04% | -0.04 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.060% | 15.0% | 2517 |
| KRA@2009-12-17 | KRA | 0.041% | -10.3% | 2475 |
| RRC@2004-01-02 | RRC | 0.035% | -8.9% | 2330 |
| X@2004-01-02 | X | 0.032% | -8.0% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.029% | -7.3% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.029% | 7.3% | 2096 |
| BYD@2004-01-02 | BYD | 0.027% | -6.8% | 2517 |
| IMMU@2004-01-02 |  | 0.027% | -6.7% | 607 |
| BAS@2005-12-09 | BAS | -0.026% | 6.5% | 1383 |
| COWN@2006-07-13 | COWN | -0.026% | 6.5% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00136 | 112.2% | 0.1520% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00139 | 98.0% | 0.1367% | -3.4% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00361 | -37.6% | -0.1360% | 3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1333% | -3.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00138 | 95.9% | -0.1320% | 3.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00142 | -87.3% | -0.1244% | 3.1% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1231% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1204% | 3.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00133 | -89.9% | 0.1195% | -3.0% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1191% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **84,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
