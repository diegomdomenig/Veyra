# r2_sh60_ftd_persistence__run

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; raw = -the longest run of consecutive dates with fs >= 0.05% in the 42 (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 14% / -16% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | -0.0094 / -3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.10 |
| residual Sharpe after momentum and reversal | 0.65 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.33 |
| rank IC x 100 | -0.08 | 0.20 |
| IC t-stat | -0.85 | 2.15 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.27 |
| Sharpe, gross, best-net half-life | 0.56 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.65** | -0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.23 | -0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.03 | -0.41 | -0.07 | 0.21 | -0.68 | -0.13 | -0.01 | -0.04 | 0.13 | 0.12 | 0.17 | 0.29 | 0.12 | -0.22 | 0.62 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.24 | -0.54% | 0.70% | 5.6% |
| 2 | -0.23 | 0.27 | -0.40% | 0.62% | 4.9% |
| 5 | -0.14 | 0.30 | -0.26% | 0.55% | 4.4% |
| 10 | -0.04 | 0.35 | -0.08% | 0.50% | 3.9% |
| 20 | 0.11 | 0.45 | 0.22% | 0.44% | 3.5% |
| 40 | 0.23 | 0.53 | 0.51% | 0.39% | 3.1% |
| 60 | 0.29 | 0.56 | 0.66% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.06 | -0.07 | -0.06 | -0.07 | -0.05 | -0.03 | -0.02 | -0.02 | -0.01 | -0.03 | -0.05 | -0.07 | -0.06 | -0.06 | -0.04 | -0.06 | -0.06 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.40 | 1.08 | 1.75 | 1.16 | 1.40 | 1.08 |
| 2013 | -0.36 | -0.55 | -0.92 | -0.83 | -1.58 | -0.55 | -0.92 |
| 2014 | 0.03 | 2.44 | 2.10 | 2.35 | 1.65 | 2.44 | 2.10 |
| 2015 | -0.32 | 1.73 | 1.37 | 1.13 | 0.45 | 1.73 | 1.37 |
| 2016 | 0.52 | 2.89 | 2.58 | 1.77 | 1.15 | 2.89 | 2.58 |
| 2017 | -0.20 | 0.18 | -0.15 | 0.00 | -0.58 | 0.18 | -0.15 |
| 2018 | -0.07 | -0.00 | -0.34 | 0.71 | 0.01 | -0.00 | -0.34 |
| 2019 | -0.01 | 0.81 | 0.47 | 0.45 | -0.23 | 0.81 | 0.47 |
| 2020 | -0.42 | -2.12 | -2.33 | -2.72 | -3.14 | -2.12 | -2.33 |
| 2021 | 0.04 | 1.13 | 0.95 | 0.22 | -0.18 | 1.13 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -70% of the gross P&L (14% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.25% against 1.28%).
- Against the market: long side 0.72% a year (Sharpe 0.66), short side 0.55% (Sharpe 0.29; positive = its names lagged the market); long share 57%. Raw: long 8.59%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 213% | 2.73% | 1.00 | 0.36 |
| mid | -37% | -0.47% | -0.32 | 0.34 |
| high | -76% | -0.97% | -0.66 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.100% | -7.8% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.051% | 4.0% | 1911 |
| SZI@2004-05-12 | XPO | -0.049% | -3.8% | 2370 |
| GPRO@2014-06-26 | GPRO | 0.048% | 3.8% | 1244 |
| ICPT@2012-10-11 | ICPT | 0.046% | 3.6% | 2014 |
| SEDG@2015-03-26 | SEDG | -0.045% | -3.5% | 1449 |
| LCC@2005-09-27 | AAL | -0.041% | -3.2% | 2516 |
| AVII@2004-01-02 | SRPT | -0.041% | -3.2% | 2328 |
| W@2014-10-02 | W | -0.040% | -3.1% | 1574 |
| STRP@2013-08-01 |  | -0.039% | -3.1% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00145 | 281.1% | 0.4073% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3646% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00168 | 171.6% | -0.2891% | -2.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00174 | 110.5% | -0.1927% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1651% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1615% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1599% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1580% | 1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00194 | 74.3% | 0.1444% | 1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00163 | 86.9% | -0.1418% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -269% of the gross P&L (12% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.43% against 0.41%).
- Against the market: long side 0.20% a year (Sharpe 0.20), short side 0.17% (Sharpe 0.11; positive = its names lagged the market); long share 54%. Raw: long 8.07%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 466% | 1.91% | 0.95 | 0.34 |
| mid | -153% | -0.63% | -0.58 | 0.35 |
| high | -213% | -0.87% | -0.73 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -18.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.047% | -11.4% | 2328 |
| NVAX@2004-01-02 | NVAX | -0.039% | -9.5% | 985 |
| PANL@2004-01-02 | OLED | -0.038% | -9.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.038% | -9.3% | 2331 |
| NTLA@2016-05-06 | NTLA | -0.036% | -8.9% | 1048 |
| W@2014-10-02 | W | -0.036% | -8.8% | 1574 |
| GHQ@2008-03-20 | IRDM | -0.035% | -8.5% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.034% | -8.3% | 903 |
| ICPT@2012-10-11 | ICPT | 0.032% | 7.9% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3343% | 8.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2317% | 5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1904% | -4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1885% | -4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1564% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1527% | 3.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1425% | -3.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1248% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1226% | -3.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1162% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.00 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **71,381**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
