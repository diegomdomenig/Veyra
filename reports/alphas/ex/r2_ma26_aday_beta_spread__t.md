# r2_ma26_aday_beta_spread__t

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the spread over its standard error (t-statistic), not shrunk.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.43 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.45 | 0.24 |
| residual Sharpe after momentum and reversal | 0.58 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.44 |
| rank IC x 100 | 0.34 | 0.19 |
| IC t-stat | 1.57 | 0.67 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.76 |
| Sharpe, gross, best-net half-life | 0.45 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.07 |
| best-net half-life | 40 | 10 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.58** | -0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.45 | 0.48 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.08 | -0.02 | 0.07 | -0.24 | 0.08 | 0.11 | 0.05 | 0.06 | -0.07 | -0.07 | -0.10 | -0.04 | -0.10 | 0.11 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.29 | 0.45 | -2.76% | 2.98% | 23.6% |
| 2 | -1.42 | 0.49 | -1.73% | 2.18% | 17.3% |
| 5 | -0.48 | 0.36 | -0.71% | 1.02% | 8.1% |
| 10 | 0.08 | 0.44 | 0.11% | 0.27% | 2.2% |
| 20 | 0.08 | 0.44 | 0.11% | 0.26% | 2.1% |
| 40 | 0.08 | 0.45 | 0.11% | 0.26% | 2.0% |
| 60 | 0.08 | 0.45 | 0.11% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.58 | 0.07 | 0.18 | 0.26 | 0.56 | 0.02 | 0.31 | 0.09 | 0.09 | -0.02 | 0.28 | 0.86 | 0.37 | 0.30 | 0.23 | 0.48 | 0.26 | -0.23 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.22 | -2.32 | 0.55 | -5.70 | 1.01 | 0.62 |
| 2013 | 0.25 | 0.18 | -3.61 | -0.14 | -6.62 | -0.72 | -1.21 |
| 2014 | -0.11 | 1.82 | -1.62 | -0.08 | -5.34 | 1.62 | 1.14 |
| 2015 | -0.50 | 0.29 | -2.46 | -0.70 | -5.42 | 1.10 | 0.63 |
| 2016 | -0.33 | -0.24 | -2.26 | -0.40 | -4.21 | -0.94 | -1.37 |
| 2017 | 0.23 | 1.43 | -0.65 | 0.02 | -4.87 | -1.25 | -1.66 |
| 2018 | 1.76 | 2.27 | 0.28 | 2.80 | -3.87 | 2.75 | 2.41 |
| 2019 | 0.45 | -0.16 | -2.22 | 0.93 | -5.28 | 0.19 | -0.18 |
| 2020 | 1.22 | 0.67 | -0.26 | 1.32 | -1.63 | 0.71 | 0.40 |
| 2021 | -0.01 | -0.37 | -1.71 | -0.02 | -4.24 | -0.18 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: -32% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.59% against 0.59%).
- Against the market: long side 0.29% a year (Sharpe 0.39), short side 0.30% (Sharpe 0.53; positive = its names lagged the market); long share 49%. Raw: long 3.54%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.20% | 0.29 | 0.18 |
| mid | 43% | 0.25% | 0.34 | 0.18 |
| high | 23% | 0.14% | 0.24 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.040% | -6.9% | 541 |
| GTT@2013-06-17 | GTT | -0.026% | -4.4% | 425 |
| CODX@2017-07-12 | CODX | -0.024% | -4.1% | 237 |
| SEDG@2015-03-26 | SEDG | 0.023% | 3.9% | 639 |
| TSLA@2010-06-29 | TSLA | -0.023% | -3.9% | 1303 |
| AVII@2004-01-02 | SRPT | -0.023% | -3.9% | 1252 |
| BZH@2004-01-02 | BZH | 0.020% | 3.4% | 1237 |
| THC@2004-01-02 | THC | 0.020% | 3.3% | 1332 |
| ASPS@2009-08-10 | ASPS | 0.020% | 3.3% | 1194 |
| ISIS@2004-01-02 | IONS | -0.019% | -3.3% | 1356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00124 | 114.4% | -0.1419% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00116 | 87.3% | -0.1010% | -1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00104 | 92.4% | 0.0963% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00052 | 170.8% | 0.0895% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00059 | 151.2% | -0.0892% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00088 | 99.8% | 0.0880% | 1.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00144 | 60.2% | 0.0867% | 1.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00110 | 77.5% | 0.0851% | 1.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00112 | 74.6% | -0.0832% | -1.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00123 | 65.8% | 0.0810% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.27% against 0.25%).
- Against the market: long side 0.13% a year (Sharpe 0.35), short side 0.12% (Sharpe 0.46; positive = its names lagged the market); long share 51%. Raw: long 2.21%, short -1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.18% | 0.56 | 0.04 |
| mid | 41% | 0.10% | 0.33 | 0.04 |
| high | -14% | -0.04% | -0.13 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.013% | -5.3% | 284 |
| EGY@2004-07-21 | EGY | 0.013% | 5.3% | 95 |
| EXAS@2004-01-02 | EXAS | -0.011% | -4.3% | 310 |
| GEB@2004-01-02 | INO | -0.011% | -4.3% | 159 |
| SNCR@2006-06-15 | SNCR | -0.011% | -4.2% | 199 |
| LRN@2007-12-13 | LRN | 0.010% | 4.1% | 310 |
| RCII@2004-01-02 | RCII | -0.010% | -4.1% | 310 |
| CWEI@2004-01-02 | CWEI | -0.010% | -4.0% | 165 |
| SAGE@2014-07-18 | SAGE | 0.010% | 4.0% | 170 |
| YELL@2004-01-02 | YRCW | -0.009% | -3.7% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00078 | 87.7% | -0.0682% | -2.7% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00109 | -61.9% | -0.0672% | -2.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00114 | 51.7% | 0.0589% | 2.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00113 | 50.1% | 0.0567% | 2.3% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00090 | 61.9% | -0.0557% | -2.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00087 | 62.5% | -0.0541% | -2.2% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00146 | 35.9% | -0.0524% | -2.1% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00117 | 43.3% | -0.0508% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00050 | 101.1% | -0.0506% | -2.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00105 | 46.3% | 0.0485% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.38 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **63,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
