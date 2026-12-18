# r2_xs11_unfiled_news_move__allmoves

Control: every non-earnings |z[k]| >= 1.5 move with no 8-K from k-2 through k+4, article or not; -z[k] held 10 from k+5.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.15 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.82% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.73 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.76 | 0.50 |
| residual Sharpe after momentum and reversal | 1.08 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.72 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 2.92 | 2.70 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.56 |
| Sharpe, gross, best-net half-life | 0.94 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.25 |
| best-net half-life | 40 | 40 |
| style R² | 0.38 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.15 | **1.08** | -0.09 | 0.15 | 0.15 |
| unsmoothed (h0) | 0.76 | 0.52 | 0.01 | 0.20 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.24 | -0.04 | -0.07 | 0.05 | 0.16 | -0.47 | -0.19 | -0.15 | -0.22 | 0.23 | 0.29 | 0.29 | 0.23 | -0.08 | 0.38 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.76 | -3.03% | 4.49% | 35.7% |
| 2 | -0.68 | 0.81 | -1.44% | 2.89% | 23.0% |
| 5 | -0.23 | 1.00 | -0.44% | 2.11% | 16.8% |
| 10 | 0.17 | 1.15 | 0.32% | 1.53% | 12.2% |
| 20 | 0.39 | 1.11 | 0.72% | 1.10% | 8.7% |
| 40 | 0.39 | 0.94 | 0.77% | 0.81% | 6.5% |
| 60 | 0.33 | 0.81 | 0.66% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.23 | 0.22 | 0.17 | 0.20 | 0.27 | 0.21 | 0.21 | 0.15 | 0.18 | 0.18 | 0.16 | 0.17 | 0.13 | 0.10 | -0.01 | 0.08 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 2.62 | 1.28 | 0.99 | -2.20 | 2.37 | 1.68 |
| 2013 | 0.06 | 0.95 | -0.57 | -0.07 | -3.39 | 0.50 | -0.29 |
| 2014 | 0.17 | 0.15 | -0.81 | 0.42 | -2.03 | -0.01 | -0.50 |
| 2015 | -0.07 | 0.49 | -0.53 | -0.60 | -3.00 | 0.50 | -0.04 |
| 2016 | 0.77 | 2.61 | 1.46 | 2.02 | -0.24 | 2.21 | 1.50 |
| 2017 | 0.41 | 1.20 | -0.06 | 1.72 | -0.96 | 1.06 | 0.37 |
| 2018 | 0.02 | 0.06 | -1.19 | 0.34 | -2.48 | -0.02 | -0.69 |
| 2019 | 0.39 | 1.92 | 0.98 | 1.42 | -0.86 | 1.43 | 0.89 |
| 2020 | 0.21 | 0.69 | 0.13 | 0.45 | -0.76 | 1.13 | 0.77 |
| 2021 | 0.18 | 1.93 | 0.97 | 1.35 | -0.56 | 0.89 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.15

- Top 1% of name-days: 37% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.03% against 2.10%).
- Against the market: long side 1.25% a year (Sharpe 1.11), short side 0.86% (Sharpe 0.80; positive = its names lagged the market); long share 59%. Raw: long 9.12%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.66% | 0.76 | 0.34 |
| mid | 35% | 0.73% | 0.78 | 0.34 |
| high | 34% | 0.72% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.067% | 3.2% | 2014 |
| ALLK@2018-07-19 | ALLK | 0.052% | 2.5% | 610 |
| MSTR@2004-01-02 | MSTR | -0.036% | -1.7% | 2517 |
| X@2004-01-02 | X | -0.035% | -1.7% | 2517 |
| CARA@2014-01-31 | CARA | 0.035% | 1.7% | 1381 |
| CSIQ@2006-11-09 | CSIQ | 0.034% | 1.6% | 2140 |
| MOXC@2016-11-15 | MOXC | -0.033% | -1.6% | 85 |
| CLVS@2011-11-16 | CLVS | -0.032% | -1.5% | 1862 |
| MNK@2013-07-01 | MNK | -0.031% | -1.5% | 1290 |
| HEES@2006-01-31 | HEES | 0.029% | 1.4% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00224 | 281.1% | 0.6295% | 3.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00352 | 110.5% | 0.3885% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00135 | 193.5% | -0.2607% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2433% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00160 | 121.7% | 0.1949% | 0.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00206 | 92.5% | -0.1906% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00171 | 99.8% | 0.1705% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00151 | 106.0% | -0.1595% | -0.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00187 | -82.8% | 0.1550% | 0.7% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00105 | 146.0% | 0.1538% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.79% against 1.71%).
- Against the market: long side 1.09% a year (Sharpe 0.71), short side 0.63% (Sharpe 0.43; positive = its names lagged the market); long share 63%. Raw: long 8.96%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.38% | 0.31 | 0.34 |
| mid | 34% | 0.58% | 0.49 | 0.33 |
| high | 44% | 0.75% | 0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.075% | -4.4% | 565 |
| MGNX@2013-10-10 | MGNX | -0.067% | -3.9% | 699 |
| SNTA@2007-02-06 | MDGL | 0.051% | 3.0% | 571 |
| MYOK@2015-10-29 | MYOK | -0.047% | -2.8% | 366 |
| ALLK@2018-07-19 | ALLK | 0.045% | 2.7% | 238 |
| ZONA@2004-01-02 | RPRX | -0.045% | -2.7% | 153 |
| CARA@2014-01-31 | CARA | 0.044% | 2.6% | 457 |
| ZGNX@2010-11-23 | ZGNX | 0.041% | 2.4% | 476 |
| RUBI@2014-04-02 | MGNI | 0.040% | 2.3% | 330 |
| BLUE@2013-06-19 | BLUE | 0.039% | 2.3% | 491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00337 | 230.9% | -0.7791% | -4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00276 | 130.0% | 0.3587% | 2.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00289 | 106.0% | -0.3061% | -1.8% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00502 | 58.6% | -0.2945% | -1.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00445 | 65.4% | -0.2909% | -1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00244 | 110.5% | 0.2693% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00156 | 170.8% | -0.2664% | -1.6% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00358 | -73.5% | -0.2633% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00128 | 193.5% | -0.2480% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00138 | 172.2% | 0.2384% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.22 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **17,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
