# r2_sh60_ftd_persistence__n126

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 settlement dates (window curve past the catalogue's).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 12% / -19% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.17 |
| residual Sharpe after momentum and reversal | 0.66 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.30 |
| rank IC x 100 | 0.15 | 0.47 |
| IC t-stat | 1.65 | 3.36 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.47 |
| Sharpe, gross, best-net half-life | 0.50 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.66** | -0.09 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.42 | 0.50 | -0.08 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.04 | -0.42 | -0.10 | 0.24 | -0.68 | -0.20 | 0.03 | -0.11 | 0.13 | 0.19 | 0.20 | 0.33 | 0.15 | -0.29 | 0.65 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.42 | 0.03% | 0.51% | 4.1% |
| 2 | 0.07 | 0.43 | 0.13% | 0.42% | 3.3% |
| 5 | 0.09 | 0.42 | 0.16% | 0.37% | 2.9% |
| 10 | 0.10 | 0.41 | 0.19% | 0.34% | 2.7% |
| 20 | 0.14 | 0.44 | 0.27% | 0.32% | 2.5% |
| 40 | 0.20 | 0.48 | 0.39% | 0.31% | 2.5% |
| 60 | 0.23 | 0.50 | 0.46% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.15 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.15 | 0.16 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.11 | 0.75 | 1.23 | 0.71 | 1.11 | 0.75 |
| 2013 | -0.04 | -0.53 | -0.91 | -0.70 | -1.29 | -0.53 | -0.91 |
| 2014 | 0.05 | 1.73 | 1.38 | 1.52 | 0.97 | 1.73 | 1.38 |
| 2015 | 0.21 | 1.98 | 1.63 | 1.63 | 1.13 | 1.98 | 1.63 |
| 2016 | 0.78 | 2.89 | 2.58 | 3.02 | 2.57 | 2.89 | 2.58 |
| 2017 | 0.05 | 0.14 | -0.19 | 0.24 | -0.22 | 0.14 | -0.19 |
| 2018 | -0.07 | -0.35 | -0.67 | 0.09 | -0.41 | -0.35 | -0.67 |
| 2019 | 0.15 | 0.46 | 0.12 | 0.68 | 0.19 | 0.46 | 0.12 |
| 2020 | -0.73 | -1.73 | -1.92 | -2.09 | -2.37 | -1.73 | -1.92 |
| 2021 | 0.72 | 1.49 | 1.28 | 0.96 | 0.66 | 1.49 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.99% against 1.02%).
- Against the market: long side 0.78% a year (Sharpe 0.73), short side 0.23% (Sharpe 0.19; positive = its names lagged the market); long share 77%. Raw: long 8.64%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 255% | 2.61% | 1.00 | 0.36 |
| mid | -73% | -0.75% | -0.52 | 0.33 |
| high | -82% | -0.84% | -0.66 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.076% | -7.5% | 2501 |
| PRTA@2012-12-21 | PRTA | 0.052% | 5.1% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.052% | 5.1% | 2014 |
| SZI@2004-05-12 | XPO | -0.035% | -3.4% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.033% | -3.2% | 1449 |
| SQ@2015-11-19 | SQ | -0.033% | -3.2% | 1279 |
| LCC@2005-09-27 | AAL | -0.032% | -3.1% | 2516 |
| Z@2011-07-20 | Z | -0.032% | -3.1% | 2391 |
| RUN@2015-08-05 | RUN | -0.031% | -3.0% | 1300 |
| CDIS@2004-01-02 | HLX | -0.030% | -2.9% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00146 | 281.1% | 0.4098% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2054% | -2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00129 | 119.6% | 0.1540% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1503% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1464% | 1.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00192 | 68.7% | 0.1319% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1275% | 1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1159% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00133 | 84.2% | 0.1121% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00092 | 121.7% | 0.1117% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -15% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.80% against 0.79%).
- Against the market: long side 0.65% a year (Sharpe 0.64), short side 0.10% (Sharpe 0.10; positive = its names lagged the market); long share 86%. Raw: long 8.52%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 2.31% | 0.98 | 0.34 |
| mid | -88% | -0.70% | -0.57 | 0.33 |
| high | -105% | -0.83% | -0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.066% | -8.4% | 2501 |
| PRTA@2012-12-21 | PRTA | 0.042% | 5.3% | 1911 |
| MGNX@2013-10-10 | MGNX | 0.041% | 5.2% | 1742 |
| AVII@2004-01-02 | SRPT | -0.032% | -4.1% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.031% | 3.9% | 2014 |
| SZI@2004-05-12 | XPO | -0.031% | -3.9% | 2370 |
| SQ@2015-11-19 | SQ | -0.030% | -3.8% | 1279 |
| SEDG@2015-03-26 | SEDG | -0.030% | -3.8% | 1449 |
| LE@2014-04-07 | LE | 0.030% | 3.8% | 1701 |
| EQT@2004-01-02 | EQT | 0.029% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2865% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2400% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1799% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1655% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00113 | 146.0% | 0.1654% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1497% | 1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1395% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1253% | 1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00123 | -82.8% | -0.1018% | -1.3% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00152 | -64.1% | -0.0974% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.22 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **72,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
