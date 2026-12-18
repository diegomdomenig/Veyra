# r2_nw7_large_move_no_news_reversal__up_hold42

Up leg held flat for 42 sessions (the event study's up-move reversal runs through k+63), against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.95 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.18 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 14% / 6% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.93% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.96 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.93 | 0.59 |
| residual Sharpe after momentum and reversal | 0.95 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.02 |
| rank IC x 100 | -0.06 | 0.14 |
| IC t-stat | -0.58 | 1.32 |
| P&L t-stat, gross, unsmoothed | 2.70 | 1.80 |
| Sharpe, gross, best-net half-life | 1.09 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.54 |
| best-net half-life | 20 | 40 |
| style R² | 0.16 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.12 | **0.95** | 0.02 | 0.07 | 0.05 |
| unsmoothed (h0) | 0.93 | 0.60 | 0.04 | 0.19 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.00 | 0.07 | -0.05 | 0.01 | 0.28 | 0.07 | -0.14 | 0.18 | -0.16 | -0.06 | -0.07 | 0.04 | -0.02 | 0.14 | 0.16 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.93 | 0.27% | 0.94% | 7.5% |
| 2 | 0.31 | 0.97 | 0.45% | 0.72% | 5.7% |
| 5 | 0.41 | 1.05 | 0.57% | 0.63% | 5.0% |
| 10 | 0.49 | 1.12 | 0.65% | 0.57% | 4.6% |
| 20 | 0.51 | 1.09 | 0.65% | 0.50% | 4.0% |
| 40 | 0.47 | 0.99 | 0.61% | 0.43% | 3.4% |
| 60 | 0.44 | 0.92 | 0.59% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.06 | -0.09 | -0.08 | -0.11 | -0.11 | -0.09 | -0.11 | -0.12 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.20 | -0.23 | -0.27 | -0.24 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 2.14 | 1.32 | 2.52 | 1.38 | 1.67 | 0.93 |
| 2013 | 0.07 | 0.91 | 0.10 | 0.80 | -0.34 | 1.06 | 0.28 |
| 2014 | -0.40 | 1.53 | 0.58 | 1.58 | 0.46 | 1.56 | 0.69 |
| 2015 | 0.45 | 1.48 | 0.72 | 1.39 | 0.33 | 1.69 | 1.00 |
| 2016 | 0.14 | -0.82 | -1.40 | -1.49 | -2.43 | -0.49 | -1.01 |
| 2017 | -0.33 | 1.41 | 0.75 | 0.91 | -0.01 | 1.35 | 0.73 |
| 2018 | -0.25 | 0.70 | -0.08 | 1.16 | 0.15 | 0.93 | 0.18 |
| 2019 | -0.20 | 1.48 | 0.84 | 0.46 | -0.41 | 1.46 | 0.85 |
| 2020 | 0.01 | 1.75 | 1.30 | 1.75 | 1.29 | 1.78 | 1.33 |
| 2021 | 0.02 | 1.20 | 0.71 | 0.84 | 0.17 | 0.72 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.12

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.50% against 1.48%).
- Against the market: long side 0.57% a year (Sharpe 0.78), short side 0.92% (Sharpe 0.84; positive = its names lagged the market); long share 38%. Raw: long 8.43%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.53% | 0.64 | 0.37 |
| mid | 37% | 0.54% | 0.65 | 0.34 |
| high | 27% | 0.40% | 0.52 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.052% | 3.5% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.042% | 2.8% | 985 |
| ICPT@2012-10-11 | ICPT | 0.041% | 2.8% | 2014 |
| MVIS@2004-01-02 | MVIS | -0.037% | -2.5% | 232 |
| SM@2004-01-02 | SM | -0.036% | -2.5% | 2307 |
| ENDP@2004-01-02 | ENDP | -0.030% | -2.0% | 1948 |
| GME@2004-01-02 | GME | -0.030% | -2.0% | 2285 |
| CONN@2004-01-02 | CONN | 0.030% | 2.0% | 1970 |
| NLNK@2011-11-11 | NLNK | 0.030% | 2.0% | 1049 |
| CWH@2016-10-07 | CWH | 0.029% | 2.0% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00132 | 172.2% | -0.2279% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1918% | -1.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00198 | 88.3% | -0.1745% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00149 | 109.7% | -0.1634% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00151 | 106.0% | -0.1602% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00165 | 95.2% | -0.1571% | -1.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00273 | 57.2% | -0.1562% | -1.1% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00260 | -54.9% | 0.1426% | 1.0% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | -0.00355 | -39.7% | 0.1412% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00101 | 134.8% | -0.1360% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: -2% of the gross P&L (15% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.53% against 1.46%).
- Against the market: long side 0.68% a year (Sharpe 0.81), short side 0.80% (Sharpe 0.60; positive = its names lagged the market); long share 46%. Raw: long 8.54%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.44% | 0.48 | 0.38 |
| mid | 49% | 0.71% | 0.81 | 0.34 |
| high | 21% | 0.31% | 0.37 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.053% | -3.6% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.051% | 3.5% | 2014 |
| AVII@2004-01-02 | SRPT | 0.040% | 2.8% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.038% | 2.6% | 985 |
| BE@2018-07-25 | BE | -0.036% | -2.5% | 547 |
| MVIS@2004-01-02 | MVIS | -0.035% | -2.4% | 232 |
| SM@2004-01-02 | SM | -0.035% | -2.4% | 2307 |
| GME@2004-01-02 | GME | -0.034% | -2.3% | 2285 |
| PCRX@2011-02-03 | PCRX | -0.029% | -2.0% | 2347 |
| W@2014-10-02 | W | 0.028% | 1.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00230 | 193.5% | -0.4452% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00272 | 95.2% | -0.2589% | -1.8% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00363 | 57.2% | -0.2078% | -1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00227 | 85.3% | -0.1939% | -1.3% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | -0.00444 | -39.7% | 0.1763% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00147 | 119.6% | -0.1758% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1690% | -1.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00258 | 65.4% | -0.1690% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1652% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00149 | 109.7% | -0.1633% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.12 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **53,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
