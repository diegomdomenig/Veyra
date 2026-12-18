# r2_sh60_ftd_persistence__n63

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 63 settlement dates (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 13% / -16% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | -0.0074 / -4.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.12 |
| residual Sharpe after momentum and reversal | 0.67 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.31 |
| rank IC x 100 | 0.02 | 0.32 |
| IC t-stat | 0.30 | 3.05 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.33 |
| Sharpe, gross, best-net half-life | 0.55 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.67** | -0.08 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.27 | 0.30 | -0.06 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.03 | -0.42 | -0.08 | 0.22 | -0.69 | -0.16 | 0.00 | -0.07 | 0.13 | 0.15 | 0.19 | 0.31 | 0.13 | -0.25 | 0.64 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.27 | -0.39% | 0.61% | 4.8% |
| 2 | -0.13 | 0.30 | -0.23% | 0.51% | 4.1% |
| 5 | -0.05 | 0.34 | -0.10% | 0.45% | 3.6% |
| 10 | 0.03 | 0.38 | 0.05% | 0.42% | 3.3% |
| 20 | 0.13 | 0.45 | 0.25% | 0.38% | 3.0% |
| 40 | 0.23 | 0.52 | 0.48% | 0.35% | 2.8% |
| 60 | 0.28 | 0.55 | 0.61% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.02 | 0.03 | 0.03 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.03 | 0.03 | 0.04 | 0.03 | 0.05 | 0.03 | 0.03 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.34 | 1.02 | 1.47 | 0.93 | 1.34 | 1.02 |
| 2013 | -0.21 | -0.62 | -0.99 | -0.32 | -1.00 | -0.62 | -0.99 |
| 2014 | 0.13 | 2.33 | 1.99 | 2.38 | 1.76 | 2.33 | 1.99 |
| 2015 | -0.20 | 1.82 | 1.46 | 0.81 | 0.20 | 1.82 | 1.46 |
| 2016 | 0.79 | 3.00 | 2.69 | 2.53 | 1.97 | 3.00 | 2.69 |
| 2017 | -0.12 | 0.24 | -0.09 | 0.07 | -0.46 | 0.24 | -0.09 |
| 2018 | -0.12 | -0.30 | -0.64 | 0.21 | -0.41 | -0.30 | -0.64 |
| 2019 | 0.19 | 0.71 | 0.37 | 1.24 | 0.66 | 0.71 | 0.37 |
| 2020 | -0.61 | -2.01 | -2.21 | -2.68 | -3.04 | -2.01 | -2.21 |
| 2021 | 0.19 | 1.26 | 1.06 | 0.01 | -0.34 | 1.26 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -47% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.15% against 1.20%).
- Against the market: long side 0.75% a year (Sharpe 0.72), short side 0.43% (Sharpe 0.26; positive = its names lagged the market); long share 63%. Raw: long 8.62%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 226% | 2.70% | 1.00 | 0.36 |
| mid | -48% | -0.58% | -0.38 | 0.34 |
| high | -78% | -0.93% | -0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.093% | -7.8% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.055% | 4.5% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.048% | 4.0% | 2014 |
| SZI@2004-05-12 | XPO | -0.047% | -4.0% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.043% | -3.6% | 1449 |
| Z@2011-07-20 | Z | -0.037% | -3.1% | 2391 |
| AVII@2004-01-02 | SRPT | -0.037% | -3.1% | 2328 |
| GPRO@2014-06-26 | GPRO | 0.036% | 3.0% | 1244 |
| LCC@2005-09-27 | AAL | -0.036% | -3.0% | 2516 |
| W@2014-10-02 | W | -0.035% | -2.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00142 | 281.1% | 0.3992% | 3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2785% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00150 | 171.6% | -0.2581% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1654% | 1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00149 | 110.5% | -0.1646% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1450% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1446% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00081 | 172.2% | 0.1398% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1359% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1354% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -181% of the gross P&L (11% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.48% against 0.47%).
- Against the market: long side 0.41% a year (Sharpe 0.44), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 93%. Raw: long 8.28%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 435% | 2.04% | 0.94 | 0.34 |
| mid | -116% | -0.54% | -0.47 | 0.34 |
| high | -219% | -1.03% | -0.85 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.073% | -15.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.039% | -8.3% | 2328 |
| SEDG@2015-03-26 | SEDG | -0.033% | -7.1% | 1449 |
| W@2014-10-02 | W | -0.033% | -7.1% | 1574 |
| CWH@2016-10-07 | CWH | -0.030% | -6.4% | 1070 |
| SPWRA@2008-09-30 | SPWR | -0.030% | -6.3% | 2331 |
| CVNA@2017-04-28 | CVNA | -0.029% | -6.3% | 903 |
| PRTA@2012-12-21 | PRTA | 0.028% | 6.0% | 1911 |
| ITCI@2014-01-31 | ITCI | -0.028% | -5.9% | 1595 |
| GPRO@2014-06-26 | GPRO | 0.027% | 5.8% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00120 | 295.4% | 0.3550% | 7.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00087 | 281.1% | 0.2451% | 5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00119 | 193.5% | -0.2311% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1841% | 3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00101 | 170.8% | 0.1726% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1687% | -3.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00073 | 172.2% | -0.1266% | -2.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00137 | 85.2% | 0.1168% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1161% | 2.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00102 | 110.5% | -0.1128% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **71,199**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
