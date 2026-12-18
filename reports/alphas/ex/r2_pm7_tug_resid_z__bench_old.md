# r2_pm7_tug_resid_z__bench_old

Benchmark: raw 12-1 sum of intraday minus overnight log returns, ranked (old tug_12m, sign flipped).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.07 |
| residual Sharpe after momentum and reversal | 0.75 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.27 |
| rank IC x 100 | 0.42 | 0.50 |
| IC t-stat | 4.17 | 3.40 |
| P&L t-stat, gross, unsmoothed | 2.04 | 0.20 |
| Sharpe, gross, best-net half-life | 0.80 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.75** | 0.26 | -0.01 | 0.38 |
| unsmoothed (h0) | 0.68 | 0.62 | 0.28 | -0.02 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | -0.09 | 0.02 | -0.02 | -0.21 | 0.57 | 0.04 | 0.25 | 0.17 | -0.22 | -0.25 | -0.08 | -0.16 | 0.08 | 0.44 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.68 | 0.12% | 0.97% | 7.7% |
| 2 | 0.30 | 0.68 | 0.59% | 0.51% | 4.1% |
| 5 | 0.37 | 0.70 | 0.73% | 0.40% | 3.2% |
| 10 | 0.40 | 0.71 | 0.79% | 0.35% | 2.8% |
| 20 | 0.44 | 0.73 | 0.85% | 0.31% | 2.5% |
| 40 | 0.49 | 0.77 | 0.94% | 0.29% | 2.3% |
| 60 | 0.52 | 0.80 | 1.01% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.43 | 0.42 | 0.43 | 0.44 | 0.45 | 0.46 | 0.45 | 0.45 | 0.46 | 0.45 | 0.45 | 0.46 | 0.47 | 0.47 | 0.48 | 0.49 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.67 | 1.38 | 1.06 | 0.40 | 1.67 | 1.38 |
| 2013 | 0.36 | 1.90 | 1.55 | 1.65 | 0.80 | 1.90 | 1.55 |
| 2014 | 0.20 | 1.36 | 0.98 | 1.40 | 0.52 | 1.36 | 0.98 |
| 2015 | 0.61 | 1.22 | 0.91 | 1.77 | 1.09 | 1.22 | 0.91 |
| 2016 | 0.19 | 1.23 | 0.91 | 1.34 | 0.60 | 1.23 | 0.91 |
| 2017 | 0.12 | 1.51 | 1.17 | 1.41 | 0.63 | 1.51 | 1.17 |
| 2018 | 1.23 | 1.94 | 1.65 | 2.24 | 1.61 | 1.94 | 1.65 |
| 2019 | 0.41 | -0.41 | -0.64 | 0.16 | -0.40 | -0.41 | -0.64 |
| 2020 | 0.21 | -0.23 | -0.46 | -0.90 | -1.30 | -0.23 | -0.46 |
| 2021 | 0.33 | -0.08 | -0.32 | -0.62 | -1.24 | -0.08 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 11% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.46% against 1.55%).
- Against the market: long side 0.60% a year (Sharpe 0.42), short side 0.93% (Sharpe 0.75; positive = its names lagged the market); long share 39%. Raw: long 8.47%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.00% | 1.06 | 0.36 |
| mid | 35% | 0.54% | 0.53 | 0.34 |
| high | 0% | 0.01% | 0.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.050% | -3.2% | 525 |
| CVNA@2017-04-28 | CVNA | 0.048% | 3.1% | 903 |
| GME@2004-01-02 | GME | 0.048% | 3.1% | 2285 |
| ARWR@2004-09-03 | ARWR | 0.048% | 3.1% | 1429 |
| NVAX@2004-01-02 | NVAX | -0.045% | -2.9% | 985 |
| TGH@2007-10-10 | TGH | 0.042% | 2.7% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.039% | 2.5% | 2517 |
| CYTK@2004-04-29 | CYTK | 0.037% | 2.4% | 1155 |
| CLVS@2011-11-16 | CLVS | 0.037% | 2.4% | 1913 |
| TEAM@2015-12-10 | TEAM | 0.036% | 2.3% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00095 | 281.1% | 0.2669% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00167 | 145.0% | 0.2428% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2231% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1763% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1722% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1650% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00122 | 134.8% | 0.1648% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1641% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00145 | 110.5% | 0.1601% | 1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00210 | 74.3% | -0.1563% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 21% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.26% against 1.34%).
- Against the market: long side 0.58% a year (Sharpe 0.41), short side 0.73% (Sharpe 0.59; positive = its names lagged the market); long share 44%. Raw: long 8.45%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.73% | 0.77 | 0.36 |
| mid | 50% | 0.67% | 0.70 | 0.34 |
| high | -5% | -0.06% | -0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.044% | -3.3% | 985 |
| CVNA@2017-04-28 | CVNA | 0.043% | 3.2% | 903 |
| BE@2018-07-25 | BE | 0.042% | 3.2% | 547 |
| UNFI@2004-01-02 | UNFI | 0.041% | 3.0% | 2517 |
| CONN@2004-01-02 | CONN | 0.040% | 3.0% | 1970 |
| MRNA@2018-12-07 | MRNA | -0.036% | -2.7% | 525 |
| TGH@2007-10-10 | TGH | 0.035% | 2.6% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.034% | 2.5% | 989 |
| ARWR@2004-09-03 | ARWR | 0.033% | 2.4% | 1429 |
| CAND@2004-01-02 | ICON | 0.031% | 2.3% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00086 | 281.1% | 0.2408% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1939% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00132 | 145.0% | 0.1910% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1897% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00138 | 130.0% | 0.1799% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1565% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1456% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00120 | 120.1% | 0.1441% | 1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00189 | 74.3% | -0.1404% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00125 | 110.5% | 0.1381% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.43 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **17,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
