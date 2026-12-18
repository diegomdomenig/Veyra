# r2_nw8_soft_news_reversal__ctrl_all_hold21_vsall

Control for the hold-21 books: every move with |z[k]| >= 1, news or not, held 21, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.77 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.97 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.09% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.69 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.50 |
| residual Sharpe after momentum and reversal | 0.77 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.74 |
| rank IC x 100 | 0.16 | 0.27 |
| IC t-stat | 1.48 | 2.12 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.55 |
| Sharpe, gross, best-net half-life | 0.95 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.95 | **0.77** | -0.16 | 0.47 | 0.53 |
| unsmoothed (h0) | 0.77 | 0.22 | -0.01 | 0.57 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.39 | 0.09 | -0.13 | 0.07 | 0.29 | -0.24 | -0.60 | -0.02 | -0.28 | 0.13 | 0.26 | 0.16 | 0.15 | 0.01 | 0.57 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.77 | -3.38% | 5.06% | 40.1% |
| 2 | -0.25 | 0.94 | -0.71% | 3.12% | 24.8% |
| 5 | 0.03 | 0.93 | 0.09% | 2.28% | 18.1% |
| 10 | 0.19 | 0.95 | 0.50% | 1.73% | 13.7% |
| 20 | 0.18 | 0.80 | 0.46% | 1.29% | 10.3% |
| 40 | 0.02 | 0.49 | 0.04% | 0.97% | 7.7% |
| 60 | -0.09 | 0.31 | -0.25% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.22 | 0.20 | 0.03 | 0.06 | 0.08 | 0.07 | 0.09 | 0.04 | 0.05 | 0.16 | 0.15 | 0.07 | 0.01 | 0.07 | 0.12 | 0.14 | 0.14 | 0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.59 | 0.47 | 2.48 | -1.73 | 1.59 | 0.47 |
| 2013 | -0.01 | -0.07 | -1.49 | -0.32 | -5.21 | -0.07 | -1.49 |
| 2014 | -0.31 | -0.68 | -1.65 | -1.83 | -5.02 | -0.68 | -1.65 |
| 2015 | -0.19 | -0.37 | -1.28 | -0.25 | -3.29 | -0.37 | -1.28 |
| 2016 | 0.11 | 2.09 | 1.02 | 0.71 | -2.46 | 2.09 | 1.02 |
| 2017 | 0.41 | 0.80 | -0.43 | 0.71 | -3.06 | 0.80 | -0.43 |
| 2018 | 0.37 | 0.42 | -0.91 | 1.95 | -2.05 | 0.42 | -0.91 |
| 2019 | 0.07 | 1.77 | 0.73 | 1.04 | -2.30 | 1.77 | 0.73 |
| 2020 | 0.63 | 2.06 | 1.71 | 2.09 | 1.18 | 2.06 | 1.71 |
| 2021 | 0.07 | 1.13 | 0.29 | 0.36 | -1.71 | 1.13 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.95

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.47% against 2.49%).
- Against the market: long side 1.41% a year (Sharpe 0.95), short side 1.09% (Sharpe 0.86; positive = its names lagged the market); long share 56%. Raw: long 9.26%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.77% | 0.77 | 0.34 |
| mid | 35% | 0.87% | 0.82 | 0.34 |
| high | 34% | 0.85% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.049% | -2.0% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.033% | 1.3% | 1826 |
| NVAX@2004-01-02 | NVAX | 0.032% | 1.3% | 985 |
| PLAY@2014-10-10 | PLAY | 0.031% | 1.2% | 1574 |
| CRC@2014-12-01 | CRC | 0.030% | 1.2% | 943 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.2% | 2331 |
| ECYT@2011-02-04 |  | 0.028% | 1.1% | 985 |
| GME@2004-01-02 | GME | -0.027% | -1.1% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.1% | 1951 |
| FARO@2004-01-02 | FARO | 0.026% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3329% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2287% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00160 | 140.1% | 0.2236% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00180 | 110.5% | 0.1988% | 0.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00275 | 70.0% | -0.1928% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1422% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1376% | 0.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00223 | 56.9% | 0.1268% | 0.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00200 | 63.2% | -0.1266% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1257% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.91% against 1.93%).
- Against the market: long side 1.05% a year (Sharpe 0.77), short side 0.89% (Sharpe 0.73; positive = its names lagged the market); long share 54%. Raw: long 8.91%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.53% | 0.55 | 0.34 |
| mid | 44% | 0.85% | 0.76 | 0.34 |
| high | 29% | 0.55% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.033% | -1.7% | 1340 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.4% | 901 |
| MNTA@2004-06-22 |  | 0.027% | 1.4% | 2224 |
| MAXR@2017-10-10 | MAXR | 0.025% | 1.3% | 756 |
| CSTM@2013-05-23 | CSTM | 0.024% | 1.3% | 1702 |
| BWS@2004-01-02 | CAL | 0.024% | 1.3% | 2517 |
| SIG@2004-11-16 | SIG | 0.024% | 1.2% | 2517 |
| HYH@2014-11-03 | AVNS | 0.024% | 1.2% | 1552 |
| PCRX@2011-02-03 | PCRX | -0.023% | -1.2% | 2347 |
| AMBC@2013-05-01 | AMBC | -0.023% | -1.2% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00141 | 121.7% | 0.1710% | 0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00174 | 85.3% | -0.1483% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00143 | 95.2% | -0.1359% | -0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00141 | -87.3% | -0.1230% | -0.6% | yes |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00223 | 52.9% | 0.1181% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1142% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00067 | 170.8% | -0.1138% | -0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00106 | 106.0% | -0.1124% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1088% | 0.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00149 | 70.0% | -0.1047% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **66,607**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
