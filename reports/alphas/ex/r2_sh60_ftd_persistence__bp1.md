# r2_sh60_ftd_persistence__bp1

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; threshold c = 0.01% of shares (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 12% / -16% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.21 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.35 | 0.14 |
| residual Sharpe after momentum and reversal | 0.64 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.30 |
| rank IC x 100 | 0.16 | 0.48 |
| IC t-stat | 2.05 | 3.66 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.41 |
| Sharpe, gross, best-net half-life | 0.56 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.64** | -0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.35 | 0.35 | -0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.04 | -0.39 | -0.08 | 0.22 | -0.68 | -0.13 | -0.03 | -0.04 | 0.12 | 0.13 | 0.19 | 0.30 | 0.13 | -0.25 | 0.63 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.35 | -0.52% | 0.85% | 6.7% |
| 2 | -0.17 | 0.40 | -0.28% | 0.71% | 5.6% |
| 5 | -0.05 | 0.45 | -0.08% | 0.60% | 4.8% |
| 10 | 0.06 | 0.49 | 0.11% | 0.51% | 4.0% |
| 20 | 0.17 | 0.53 | 0.31% | 0.43% | 3.4% |
| 40 | 0.24 | 0.55 | 0.47% | 0.37% | 2.9% |
| 60 | 0.27 | 0.56 | 0.55% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.20 | 0.19 | 0.19 | 0.20 | 0.18 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.38 | 1.00 | 1.21 | 0.35 | 1.38 | 1.00 |
| 2013 | 0.04 | -0.27 | -0.67 | -0.55 | -1.44 | -0.27 | -0.67 |
| 2014 | 0.29 | 2.10 | 1.75 | 2.13 | 1.34 | 2.10 | 1.75 |
| 2015 | 0.19 | 1.58 | 1.21 | 1.23 | 0.44 | 1.58 | 1.21 |
| 2016 | 0.68 | 2.93 | 2.61 | 2.31 | 1.60 | 2.93 | 2.61 |
| 2017 | 0.04 | 0.67 | 0.32 | 0.80 | 0.03 | 0.67 | 0.32 |
| 2018 | 0.00 | 0.13 | -0.23 | 0.53 | -0.31 | 0.13 | -0.23 |
| 2019 | 0.27 | 0.65 | 0.27 | 1.09 | 0.28 | 0.65 | 0.27 |
| 2020 | -0.64 | -2.05 | -2.26 | -2.61 | -3.07 | -2.05 | -2.26 |
| 2021 | 0.48 | 1.18 | 0.97 | 0.32 | -0.19 | 1.18 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -26% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.13% against 1.14%).
- Against the market: long side 0.89% a year (Sharpe 0.84), short side 0.23% (Sharpe 0.18; positive = its names lagged the market); long share 80%. Raw: long 8.76%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 223% | 2.55% | 0.92 | 0.37 |
| mid | -47% | -0.54% | -0.38 | 0.33 |
| high | -76% | -0.87% | -0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.078% | -6.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.037% | 3.3% | 1951 |
| SEDG@2015-03-26 | SEDG | -0.036% | -3.2% | 1449 |
| PRTA@2012-12-21 | PRTA | 0.036% | 3.2% | 1911 |
| CD@2004-01-02 | CAR | -0.036% | -3.1% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.035% | 3.1% | 2517 |
| Z@2011-07-20 | Z | -0.035% | -3.1% | 2391 |
| CDIS@2004-01-02 | HLX | -0.034% | -3.0% | 1968 |
| SPWRA@2008-09-30 | SPWR | -0.034% | -3.0% | 2331 |
| W@2014-10-02 | W | -0.034% | -3.0% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00116 | 295.4% | 0.3438% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00146 | 171.6% | -0.2510% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00144 | 130.4% | 0.1883% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1564% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00119 | 119.6% | 0.1418% | 1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00156 | 83.0% | 0.1292% | 1.1% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00173 | -73.5% | -0.1274% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00111 | 110.5% | -0.1223% | -1.1% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00207 | 59.0% | 0.1220% | 1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00137 | -87.3% | 0.1194% | 1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -52% of the gross P&L (11% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.68% against 0.58%).
- Against the market: long side 0.55% a year (Sharpe 0.56), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.43%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 301% | 1.75% | 0.84 | 0.34 |
| mid | -78% | -0.45% | -0.45 | 0.33 |
| high | -123% | -0.71% | -0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.055% | -9.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.035% | -6.1% | 2328 |
| CD@2004-01-02 | CAR | -0.035% | -6.0% | 2517 |
| SQ@2015-11-19 | SQ | -0.028% | -4.8% | 1279 |
| SEDG@2015-03-26 | SEDG | -0.027% | -4.7% | 1449 |
| CWH@2016-10-07 | CWH | -0.026% | -4.5% | 1070 |
| TEN@2004-01-02 | TEN | -0.026% | -4.4% | 2181 |
| SPWRA@2008-09-30 | SPWR | -0.025% | -4.4% | 2331 |
| W@2014-10-02 | W | -0.025% | -4.3% | 1574 |
| HRIw@2016-06-20 | HRI | 0.025% | 4.3% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2442% | 4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1903% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1668% | -2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1613% | 2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1518% | 2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1290% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1154% | -2.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00168 | -61.9% | -0.1044% | -1.8% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00140 | 73.1% | 0.1023% | 1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00081 | 124.5% | -0.1007% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.22 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **71,017**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
