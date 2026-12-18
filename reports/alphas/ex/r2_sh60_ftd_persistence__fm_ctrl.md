# r2_sh60_ftd_persistence__fm_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control: raw = -fm_42, the mean of fs over the 42 dates (the level, spikes included).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.07 |
| residual Sharpe after momentum and reversal | 0.54 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.25 |
| rank IC x 100 | 0.12 | 0.50 |
| IC t-stat | 1.41 | 3.34 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.20 |
| Sharpe, gross, best-net half-life | 0.46 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.54** | -0.08 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.27 | 0.29 | -0.05 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.03 | -0.40 | -0.10 | 0.22 | -0.69 | -0.15 | -0.04 | -0.07 | 0.12 | 0.15 | 0.21 | 0.32 | 0.16 | -0.26 | 0.64 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.27 | -0.57% | 0.79% | 6.3% |
| 2 | -0.21 | 0.30 | -0.38% | 0.65% | 5.1% |
| 5 | -0.12 | 0.33 | -0.21% | 0.56% | 4.4% |
| 10 | -0.01 | 0.38 | -0.03% | 0.48% | 3.8% |
| 20 | 0.09 | 0.43 | 0.17% | 0.41% | 3.3% |
| 40 | 0.15 | 0.45 | 0.31% | 0.36% | 2.8% |
| 60 | 0.18 | 0.46 | 0.37% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.45 | 1.11 | 1.55 | 0.86 | 1.45 | 1.11 |
| 2013 | -0.04 | -0.40 | -0.78 | -0.65 | -1.46 | -0.40 | -0.78 |
| 2014 | 0.08 | 1.74 | 1.38 | 1.59 | 0.83 | 1.74 | 1.38 |
| 2015 | 0.12 | 1.11 | 0.76 | 0.56 | -0.16 | 1.11 | 0.76 |
| 2016 | 0.74 | 3.17 | 2.87 | 2.99 | 2.35 | 3.17 | 2.87 |
| 2017 | 0.02 | 0.79 | 0.44 | 1.01 | 0.30 | 0.79 | 0.44 |
| 2018 | -0.08 | -0.23 | -0.58 | 0.36 | -0.41 | -0.23 | -0.58 |
| 2019 | 0.16 | 0.83 | 0.47 | 0.70 | -0.09 | 0.83 | 0.47 |
| 2020 | -0.71 | -2.20 | -2.40 | -2.62 | -3.02 | -2.20 | -2.40 |
| 2021 | 0.57 | 1.15 | 0.93 | 0.28 | -0.20 | 1.15 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.95% against 0.95%).
- Against the market: long side 0.86% a year (Sharpe 0.75), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 8.73%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 287% | 2.74% | 0.96 | 0.36 |
| mid | -87% | -0.83% | -0.59 | 0.33 |
| high | -100% | -0.95% | -0.66 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.073% | -7.6% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.040% | 4.1% | 1911 |
| CTRN@2005-05-18 | CTRN | 0.039% | 4.1% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.039% | -4.0% | 213 |
| CD@2004-01-02 | CAR | -0.038% | -4.0% | 2517 |
| SZI@2004-05-12 | XPO | -0.035% | -3.7% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.035% | -3.7% | 1449 |
| SQ@2015-11-19 | SQ | -0.032% | -3.4% | 1279 |
| PBYI@2012-10-19 | PBYI | 0.032% | 3.4% | 1951 |
| Z@2011-07-20 | Z | -0.032% | -3.3% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00101 | 295.4% | 0.2976% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2472% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00139 | 110.5% | -0.1535% | -1.6% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00321 | 45.1% | 0.1446% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1370% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00159 | 83.0% | 0.1316% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1253% | 1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00138 | 84.2% | 0.1159% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1076% | -1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00118 | -87.3% | 0.1031% | 1.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.55% against 0.47%).
- Against the market: long side 0.64% a year (Sharpe 0.59), short side -0.21% (Sharpe -0.24; positive = its names lagged the market); long share 149%. Raw: long 8.51%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 447% | 2.11% | 0.91 | 0.34 |
| mid | -157% | -0.74% | -0.67 | 0.33 |
| high | -190% | -0.90% | -0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.056% | -11.9% | 2517 |
| CD@2004-01-02 | CAR | -0.035% | -7.4% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 6.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.029% | -6.1% | 2328 |
| SEDG@2015-03-26 | SEDG | -0.027% | -5.7% | 1449 |
| PANL@2004-01-02 | OLED | -0.027% | -5.6% | 2517 |
| AIR@2004-01-02 | AIR | 0.027% | 5.6% | 2517 |
| CDIS@2004-01-02 | HLX | -0.026% | -5.6% | 1968 |
| SQ@2015-11-19 | SQ | -0.026% | -5.5% | 1279 |
| SPWRA@2008-09-30 | SPWR | -0.026% | -5.5% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2365% | 5.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00132 | 146.0% | 0.1928% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1733% | -3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1409% | 3.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00194 | -61.9% | -0.1200% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1176% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1108% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1107% | 2.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00094 | 110.5% | -0.1039% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00078 | 130.0% | -0.1011% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **71,703**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
