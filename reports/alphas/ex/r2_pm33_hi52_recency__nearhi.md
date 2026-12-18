# r2_pm33_hi52_recency__nearhi

Recency among the half of the universe nearest its 252-session high only.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.05 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.27 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 14% / 44% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.21 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.01 | 0.06 |
| residual Sharpe after momentum and reversal | -0.05 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.18 |
| rank IC x 100 | 0.17 | 0.16 |
| IC t-stat | 1.96 | 1.66 |
| P&L t-stat, gross, unsmoothed | 0.03 | 0.20 |
| Sharpe, gross, best-net half-life | 0.24 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **-0.05** | 0.43 | -0.00 | 0.72 |
| unsmoothed (h0) | 0.01 | -0.35 | 0.31 | -0.01 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | 0.20 | 0.05 | -0.08 | 0.05 | 0.81 | -0.04 | 0.42 | 0.16 | -0.38 | -0.34 | -0.31 | -0.27 | 0.33 | 0.76 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.01 | -3.50% | 3.27% | 25.9% |
| 2 | -0.93 | 0.05 | -1.80% | 1.65% | 13.1% |
| 5 | -0.52 | 0.17 | -1.04% | 1.13% | 9.0% |
| 10 | -0.24 | 0.27 | -0.51% | 0.84% | 6.6% |
| 20 | -0.09 | 0.29 | -0.21% | 0.62% | 4.9% |
| 40 | -0.05 | 0.25 | -0.13% | 0.48% | 3.8% |
| 60 | -0.03 | 0.24 | -0.07% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.17 | 0.18 | 0.18 | 0.19 | 0.20 | 0.21 | 0.22 | 0.18 | 0.21 | 0.22 | 0.24 | 0.24 | 0.27 | 0.27 | 0.30 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.70 | 0.20 | -0.12 | -2.02 | 1.14 | 0.77 |
| 2013 | 0.20 | -0.19 | -1.02 | -0.10 | -5.61 | -0.29 | -0.83 |
| 2014 | 0.05 | -1.25 | -1.93 | -0.10 | -3.29 | -1.48 | -1.97 |
| 2015 | 0.33 | 1.33 | 0.89 | 0.64 | -1.22 | 1.32 | 1.00 |
| 2016 | -0.00 | -0.89 | -1.33 | -0.86 | -2.70 | -1.32 | -1.62 |
| 2017 | 0.18 | 0.69 | 0.18 | -0.43 | -3.21 | 1.11 | 0.78 |
| 2018 | 0.48 | 1.54 | 1.12 | 1.00 | -0.92 | 1.23 | 0.94 |
| 2019 | 0.20 | -0.38 | -0.66 | -0.05 | -1.20 | -0.74 | -0.95 |
| 2020 | 0.25 | 0.33 | 0.12 | 0.02 | -0.79 | 0.55 | 0.39 |
| 2021 | 0.16 | 0.65 | 0.28 | -0.07 | -2.33 | 0.43 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: -53% of the gross P&L (14% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.61% against 0.66%).
- Against the market: long side 0.59% a year (Sharpe 0.18), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 89%. Raw: long 8.44%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.06% | -0.09 | 0.28 |
| mid | 65% | 0.43% | 0.41 | 0.34 |
| high | 45% | 0.29% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWST@2018-10-31 | TWST | 0.039% | 5.9% | 464 |
| NVDA@2004-01-02 | NVDA | 0.037% | 5.6% | 2517 |
| CIR@2004-01-02 | CIR | 0.030% | 4.5% | 2454 |
| ODFL@2004-01-02 | ODFL | 0.028% | 4.2% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.027% | 4.1% | 958 |
| FTNT@2009-11-18 | FTNT | 0.026% | 4.0% | 2517 |
| FRPT@2014-11-07 | FRPT | 0.026% | 4.0% | 796 |
| QDEL@2004-01-02 | QDEL | 0.026% | 4.0% | 2517 |
| TREE@2008-08-21 | TREE | 0.025% | 3.8% | 1720 |
| REGI@2012-01-19 | REGI | 0.024% | 3.6% | 2097 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00148 | 98.0% | 0.1452% | 2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00149 | -87.3% | 0.1299% | 2.0% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00169 | 71.5% | -0.1205% | -1.8% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | -0.00239 | 45.6% | -0.1089% | -1.7% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00155 | 65.8% | -0.1019% | -1.5% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00193 | 52.1% | 0.1006% | 1.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00113 | 83.4% | 0.0944% | 1.4% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | -0.00244 | -38.4% | 0.0936% | 1.4% |  |
| 2018-12-14 | OEH@2004-01-02 | BEL | 0.00228 | 39.8% | 0.0910% | 1.4% |  |
| 2020-03-18 | SPB@2010-03-18 | SPB | -0.00297 | -29.7% | 0.0883% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -2307% of the gross P&L (11% of the absolute contributions); top 10 names: 680%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.02%).
- Against the market: long side 0.13% a year (Sharpe 0.04), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 412%. Raw: long 7.99%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | -0.01% | -0.02 | 0.28 |
| mid | 672% | 0.14% | 0.15 | 0.34 |
| high | -500% | -0.10% | -0.10 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSIQ@2006-11-09 | CSIQ | 0.041% | 201.9% | 555 |
| TWST@2018-10-31 | TWST | 0.038% | 186.7% | 220 |
| GNRC@2010-02-11 | GNRC | 0.031% | 152.1% | 1455 |
| QDEL@2004-01-02 | QDEL | 0.031% | 151.4% | 975 |
| CRBP@2015-04-16 | CRBP | -0.030% | -144.9% | 162 |
| SCST@2004-01-02 | SAIA | 0.029% | 141.7% | 1438 |
| COT@2004-01-02 | PRMW | -0.028% | -134.9% | 1296 |
| OCN@2004-01-02 | OCN | 0.027% | 129.2% | 372 |
| UNFI@2004-01-02 | UNFI | -0.026% | -125.4% | 681 |
| AXSM@2015-11-19 | AXSM | 0.025% | 122.4% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00204 | -82.8% | -0.1689% | -82.3% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00181 | -87.3% | 0.1582% | 77.1% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00217 | 71.5% | -0.1550% | -75.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00199 | -75.9% | -0.1513% | -73.7% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | -0.00275 | 45.6% | -0.1257% | -61.2% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00241 | -49.9% | 0.1203% | 58.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00184 | 62.9% | -0.1158% | -56.4% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00267 | -42.8% | 0.1144% | 55.7% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00186 | 57.8% | 0.1077% | 52.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00108 | 98.0% | 0.1060% | 51.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.22 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **26,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
